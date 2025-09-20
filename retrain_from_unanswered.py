import os
import json
import argparse
import logging
import textwrap
from collections import defaultdict
from dotenv import load_dotenv
from ml_gemini_chatbot import MLGeminiChatbot
import database_utils

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


def _get_gemini_classification(chatbot: MLGeminiChatbot, question: str, existing_tags: list) -> dict | None:
    """Uses the Gemini API to classify a single question for automated training."""
    prompt = f"""
    You are an expert AI training assistant. Your task is to categorize a user's question to improve a chatbot's intent classifier.

    **Existing Intent Tags:**
    {textwrap.fill(", ".join(existing_tags), 100)}

    **User Question:**
    "{question}"

    **Your Task:**
    1.  Analyze the user's question.
    2.  Decide if it fits well into one of the **Existing Intent Tags**.
    3.  If it doesn't fit, create a concise, new, snake_case intent tag for it (e.g., `faq_gift_cards`, `support_technical_issue`). The new tag should start with a relevant prefix like `faq_`, `support_`, `product_`, `account_`, etc.
    4.  If the question is junk, gibberish, or too short to be meaningful, classify it as 'ignore'.
    5.  Return a JSON object with your decision.

    **JSON Output Format:**
    {{
      "action": "add_to_existing" | "create_new" | "ignore",
      "tag": "the_chosen_or_new_tag" | "junk",
      "confidence": a float from 0.0 to 1.0 representing your confidence
    }}

    **Examples:**
    - User Question: "Can I buy a gift voucher?" -> {{"action": "create_new", "tag": "faq_gift_vouchers", "confidence": 0.95}}
    - User Question: "How long does shipping take?" -> {{"action": "add_to_existing", "tag": "faq_shipping", "confidence": 0.98}}
    - User Question: "asdfjkl;" -> {{"action": "ignore", "tag": "junk", "confidence": 1.0}}

    Now, analyze the user question above and provide ONLY the JSON response.
    """
    try:
        response = chatbot.gemini_model.generate_content(prompt)
        cleaned_text = response.text.strip().replace("```json", "").replace("```", "").strip()
        return json.loads(cleaned_text)
    except (json.JSONDecodeError, Exception) as e:
        logging.error(f"Error classifying question '{question}' with Gemini: {e}")
        return None


def main(args):
    """
    This script automates the model retraining process by:
    1.  Fetching unanswered questions ('general_inquiry') from Firestore.
    2.  Using the Gemini API to intelligently classify each question.
    3.  Grouping questions to either enrich existing intents or create new ones.
    4.  Retraining the intent classifier with the updated data.
    5.  Saving the new model file.
    6.  Marking the processed questions in Firestore to avoid re-training on them.
    """
    logging.info("🤖 Starting intelligent automated retraining process...")

    # --- 1. Initialization ---
    load_dotenv()
    api_key = os.getenv('GEMINI_API_KEY', 'dummy-key-for-training')

    database_utils.init_db()
    chatbot = MLGeminiChatbot(api_key=api_key)

    # --- 2. Load Existing Model and Data ---
    if not chatbot.load_model(args.model_path):
        logging.warning(f"Could not load existing model from '{args.model_path}'.")
        logging.info("Training a new model from scratch using only 'intent_data.py'.")
        chatbot.train_intent_classifier()
    else:
        logging.info(f"✅ Existing model loaded from '{args.model_path}'.")

    # --- 3. Fetch New Training Data ---
    logging.info(f"🔍 Fetching up to {args.limit} new unanswered questions from the database...")
    new_questions_data = database_utils.get_unanswered_for_training(limit=args.limit)

    if not new_questions_data:
        logging.info("✅ No new unanswered questions to train on. Model is up to date.")
        return

    logging.info(f"Found {len(new_questions_data)} new questions to analyze.")

    # --- 4. Classify New Questions with Gemini ---
    logging.info("🤖 Using Gemini to classify unanswered questions...")
    existing_tags = [intent['tag'] for intent in chatbot.intents_data['intents']]
    classified_updates = defaultdict(list)
    doc_id_map = {item['message']: item['id'] for item in new_questions_data}
    processed_doc_ids = set()

    for item in new_questions_data:
        question = item['message']
        classification = _get_gemini_classification(chatbot, question, existing_tags)

        if classification and classification.get('confidence', 0) > 0.75:
            action = classification['action']
            tag = classification['tag']

            if action == 'ignore':
                logging.info(f"Gemini suggested ignoring junk question: '{question}'")
                processed_doc_ids.add(item['id'])
            elif action in ['add_to_existing', 'create_new']:
                classified_updates[tag].append(question)
        else:
            logging.warning(f"Skipping question due to low confidence from Gemini: '{question}'")

    # --- 5. Update Intent Data ---
    logging.info("📝 Updating intent data with new classifications...")
    intents_map = {intent['tag']: intent for intent in chatbot.intents_data['intents']}
    patterns_added_count = 0

    for tag, patterns in classified_updates.items():
        if tag in intents_map:
            intent = intents_map[tag]
            existing_patterns = set(intent["patterns"])
            unique_new_patterns = [p for p in patterns if p not in existing_patterns]
            if unique_new_patterns:
                intent["patterns"].extend(unique_new_patterns)
                logging.info(f"Added {len(unique_new_patterns)} patterns to existing intent '{tag}'.")
                patterns_added_count += len(unique_new_patterns)
                for p in unique_new_patterns:
                    processed_doc_ids.add(doc_id_map[p])
        elif len(patterns) >= args.min_patterns:
            logging.info(f"Creating new intent '{tag}' with {len(patterns)} patterns.")
            chatbot.intents_data["intents"].append({
                "tag": tag,
                "patterns": patterns,
                "answers": ["I've just learned about this. Here's what I know...",],
                "context": "learned"
            })
            patterns_added_count += len(patterns)
            for p in patterns:
                processed_doc_ids.add(doc_id_map[p])
        else:
            logging.info(f"Skipping creation of new intent '{tag}' (has {len(patterns)} patterns, need {args.min_patterns}). Will retry next run.")

    if patterns_added_count == 0:
        logging.info("✅ No new unique patterns were added to the model.")
        if processed_doc_ids: # Still mark any ignored/junk questions as processed
            database_utils.mark_as_retrained(list(processed_doc_ids))
            logging.info(f"Marked {len(processed_doc_ids)} junk/duplicate questions as processed.")
        return

    # --- 6. Retrain and Save Model ---
    logging.info("\n🏋️ Retraining the intent classification model...")
    chatbot.train_intent_classifier()
    chatbot.save_model(args.model_path)
    logging.info(f"✅ New model trained and saved successfully to '{args.model_path}'!")

    # --- 7. Mark Data as Processed ---
    if processed_doc_ids:
        logging.info(f"📝 Marking {len(processed_doc_ids)} questions as processed in the database...")
        database_utils.mark_as_retrained(list(processed_doc_ids))
        logging.info("✅ Database marks updated.")

    logging.info("\n🎉 Intelligent retraining complete!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Automated chatbot retraining script.")
    parser.add_argument(
        "--limit", type=int, default=100,
        help="Maximum number of unanswered questions to fetch for retraining."
    )
    parser.add_argument(
        "--model-path", type=str, default="ml_gemini_chatbot.pkl",
        help="Path to save/load the trained model file."
    )
    parser.add_argument(
        "--min-patterns", type=int, default=3,
        help="Minimum number of similar questions required to create a new intent."
    )
    args = parser.parse_args()
    main(args)