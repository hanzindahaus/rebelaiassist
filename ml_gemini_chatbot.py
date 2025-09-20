import google.generativeai as genai
import numpy as np
import random
import pandas as pd
import json
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import os
import sys
import joblib
import shutil
import spacy  # Import spaCy
from advanced_features import AdvancedMLFeatures
from intent_data import INTENTS_DATA

class MLGeminiChatbot:
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        # The 'gemini-pro' model is often region-specific or has been superseded.
        # 'gemini-1.5-flash-latest' is a more recent and generally available model.
        # Using this model should resolve the "not found" error.
        #self.gemini_model = genai.GenerativeModel('gemini-2.5-pro')
        self.gemini_model = genai.GenerativeModel('gemini-2.5-flash')
        self.intent_classifier = None
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            print("spaCy 'en_core_web_sm' model not found. Please run:")
            print("python -m spacy download en_core_web_sm")
            sys.exit(1)
        self.conversation_history = []
        self.user_profile = {}
        self.current_intent = None
        self.extracted_entities = {}
        self.intents_data = self._load_training_data()
        self.advanced_features = AdvancedMLFeatures(nlp_model=self.nlp)

    def _load_training_data(self):
        """Load or create training data for intent classification"""
        return INTENTS_DATA

    def preprocess_text(self, text):
        # Use spaCy for more advanced and efficient text preprocessing.
        # This replaces NLTK's word_tokenize, stopword removal, and stemming.
        doc = self.nlp(text.lower())
        # Lemmatization is generally preferred over stemming.
        tokens = [token.lemma_ for token in doc if not token.is_stop and not token.is_punct and token.is_alpha]
        return " ".join(tokens)

    def train_intent_classifier(self):
        patterns = [self.preprocess_text(pattern) for intent in self.intents_data["intents"] for pattern in intent["patterns"]]
        labels = [intent["tag"] for intent in self.intents_data["intents"] for _ in intent["patterns"]]
        self.intent_classifier = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=1000, ngram_range=(1, 2))),
            ('classifier', MultinomialNB(alpha=0.1))
        ])
        X_train, X_test, y_train, y_test = train_test_split(patterns, labels, test_size=0.2, random_state=42, stratify=labels)
        self.intent_classifier.fit(X_train, y_train)
        y_pred = self.intent_classifier.predict(X_test)
        print("Intent Classification Report:")
        print(classification_report(y_test, y_pred, zero_division=0))
        return self.intent_classifier

    def analyze_sentiment(self, text):
        prompt = f"""
        You are an expert sentiment analysis model. Analyze the user's message to understand its emotional tone.

        User Message: "{text}"

        Based on the message, provide a JSON object with the following fields:
        1.  `sentiment`: Classify the overall sentiment. Must be one of: "positive", "negative", "neutral".
        2.  `emotion`: Identify the primary emotion. Must be one of: "joy", "anger", "sadness", "fear", "surprise", "disgust", "frustration", "gratitude", "confusion", "curiosity", "neutral".
        3.  `urgency`: Determine the user's need for an immediate response. Must be one of: "high", "medium", "low".
        4.  `confidence`: Your confidence in this analysis, from 0.0 to 1.0.

        Example:
        User Message: "This is ridiculous! My order is late and the tracking number you gave me doesn't even work. I need this fixed now!"
        {{
            "sentiment": "negative",
            "emotion": "frustration",
            "urgency": "high",
            "confidence": 0.95
        }}

        Now, analyze the user message provided above and return only the JSON object.
        """
        try:
            response = self.gemini_model.generate_content(prompt)
            # Clean the response to ensure it's valid JSON
            cleaned_text = response.text.strip().replace("```json", "").replace("```", "").strip()
            return json.loads(cleaned_text)
        except (json.JSONDecodeError, Exception) as e:
            print(f"Error during sentiment analysis: {e}")
            return {"sentiment": "neutral", "emotion": "unknown", "urgency": "low", "confidence": 0.5}

    def generate_faq_prompt(self, user_input, intent, entities, sentiment, answer):
        """Generates a structured prompt for Gemini to present a pre-defined answer conversationally."""
        
        # Create a clear, structured prompt using a multi-line f-string.
        # This is easier to read and maintain than building the string line by line.
        prompt = f"""
        **CONTEXT:**
        You are a helpful AI assistant. The user has asked a question, and the system has retrieved a relevant answer from its knowledge base. Your task is to rephrase this answer and present it to the user in a natural, conversational, and easy-to-read format.

        **USER INFORMATION:**
        - User's Question: "{user_input}"
        - Detected Intent: {intent}
        - User's Sentiment: {sentiment['sentiment']} (Emotion: {sentiment['emotion']})
        - Extracted Information: {entities if entities else "None"}

        **KNOWLEDGE BASE ANSWER (Source of Truth):**
        "{answer}"

        **YOUR TASK:**
        1.  **Adapt, Don't Repeat:** Rephrase the "Knowledge Base Answer" into a friendly, conversational response. Do not just copy it.
        2.  **Match the Mood:** Acknowledge the user's sentiment (e.g., be empathetic if they are frustrated).
        3.  **Be Concise:** Keep the response simple, short, and clear. Get straight to the point while remaining friendly.
        4.  **Format for Clarity using Markdown:** Structure the response for maximum readability.
            - Use **bolding** (`**text**`) for key terms (like product names, dates, or policy points).
            - Use bullet points (`*` or `-`) for lists or steps.
            - Use short paragraphs separated by a blank line.
            - The response MUST follow the structure in the "Formatting Example".

        **FORMATTING EXAMPLE (Use this exact markdown structure):**
        "Hi there! 👋 I can definitely help you with the return process for your shoe.

        To give you the most accurate steps, I just need a couple of quick details:

        *   Did you buy the shoe **in-store** or **online**?
        *   Do you have your **receipt** or **order number** handy?

        Just as a friendly reminder, for a successful return, the shoe should be in its original, unworn condition with all its packaging.

        Let me know the details above, and we'll get this sorted out for you!"

        Now, generate the response following these rules and using the example's markdown format.
        """
        return prompt

    def generate_contextual_prompt(self, user_input, intent, entities, sentiment):
        """Generates a more detailed and structured prompt for Gemini to create a natural, contextual response."""
        
        # Expanded role instructions for a more nuanced persona.
        role_instructions = {
            "greeting": "You are a friendly and welcoming assistant. Your goal is to make a great first impression and ask how you can help today.",
            "product_inquiry": "You are a knowledgeable and enthusiastic product expert. Provide helpful, clear information. If you don't know an answer, confidently say you can find out for them.",
            "order_status": "You are a helpful and efficient support agent. Your primary goal is to get the information needed (like an order ID) to track the user's order.",
            "complaint": "You are an empathetic and solution-focused support specialist. Acknowledge the user's frustration, be reassuring, and focus on how you can help solve the problem.",
            "goodbye": "You are a polite and professional assistant. End the conversation on a positive note and offer future assistance."
        }
        # A solid default persona.
        persona_instruction = role_instructions.get(intent, "You are a helpful, professional, and friendly AI assistant.")

        # Use a multi-line f-string for a much cleaner and more maintainable prompt structure.
        prompt = f"""
        **PERSONA:**
        {persona_instruction}

        **CONTEXT:**
        - **Recent Conversation:**
        {self.conversation_history[-3:] if self.conversation_history else "No recent history."}
        - **User's Sentiment:** {sentiment['sentiment']} (Emotion: {sentiment['emotion']}, Urgency: {sentiment['urgency']})
        - **Detected Intent:** {intent}
        - **Extracted Information:** {entities if entities else "None"}

        **USER'S CURRENT MESSAGE:**
        "{user_input}"

        **YOUR TASK:**
        1.  **Adopt the Persona:** Write a natural, conversational response based on your assigned persona.
        2.  **Address the User:** Directly respond to the user's message and their sentiment.
        3.  **Be Concise:** Keep the response simple, short, and to the point. Aim for clarity and brevity.
        4.  **Format for Clarity using Markdown:** Structure the response for maximum readability.
            - Use **bolding** (`**text**`) for key terms (like order numbers, product names, or key actions).
            - Use bullet points (`*` or `-`) for lists or questions.
            - Use short paragraphs separated by a blank line.
            - The response MUST follow the structure in the "Formatting Example".

        **FORMATTING EXAMPLE (Use this exact markdown structure):**
        "Hi there! 👋 I can definitely help you with the return process for your shoe.

        To give you the most accurate steps, I just need a couple of quick details:

        *   Did you buy the shoe **in-store** or **online**?
        *   Do you have your **receipt** or **order number** handy?

        Just as a friendly reminder, for a successful return, the shoe should be in its original, unworn condition with all its packaging.

        Let me know the details above, and we'll get this sorted out for you!"

        Now, generate the response following these rules and using the example's markdown format.
        """
        return prompt

    def set_history(self, history: list):
        self.conversation_history = history

    def get_history(self):
        return self.conversation_history

    def get_response(self, user_input):
        """
        Processes user input and generates a response by orchestrating all ML and AI components.
        This version includes an intent confidence threshold for more robust responses.
        """
        # Define a confidence threshold for the intent classifier.
        INTENT_CONFIDENCE_THRESHOLD = 0.65

        try:
            # Step 1: Classify intent and get confidence score.
            processed_input = self.preprocess_text(user_input)
            intent_probabilities = self.intent_classifier.predict_proba([processed_input])[0]
            max_confidence = np.max(intent_probabilities)
            
            # Step 2: Perform advanced entity and sentiment analysis.
            entities = self.advanced_features.advanced_entity_extraction(user_input)
            sentiment = self.analyze_sentiment(user_input)

            # Step 3: Decide on the response strategy based on intent confidence.
            if max_confidence >= INTENT_CONFIDENCE_THRESHOLD:
                # High confidence: Proceed with the classified intent.
                intent_tag = self.intent_classifier.classes_[np.argmax(intent_probabilities)]
                intent_data = next((item for item in self.intents_data['intents'] if item['tag'] == intent_tag), None)

                # Check if this intent has a pre-defined answer (FAQ-style).
                if intent_data and intent_data.get("answers"):
                    predefined_answer = random.choice(intent_data["answers"])
                    prompt = self.generate_faq_prompt(user_input, intent_tag, entities, sentiment, predefined_answer)
                else:
                    # No pre-defined answer, so generate a contextual response.
                    prompt = self.generate_contextual_prompt(user_input, intent_tag, entities, sentiment)
            else:
                # Low confidence: The model is unsure. Default to a general conversational prompt.
                # This prevents giving a wrong, specific answer when uncertain.
                intent_tag = "general_inquiry" # Override intent
                prompt = self.generate_contextual_prompt(user_input, intent_tag, entities, sentiment)

            # Step 4: Generate the final response from the Gemini model.
            response = self.gemini_model.generate_content(prompt)
            bot_response = response.text.strip()
            
            # Step 5: Update conversation history with structured data.
            self.conversation_history.append({"role": "user", "content": user_input})
            self.conversation_history.append({"role": "bot", "content": bot_response})
            
            # Keep the history to a manageable size.
            if len(self.conversation_history) > 20:
                self.conversation_history = self.conversation_history[-20:]
            
            # Step 6: Return a comprehensive dictionary with all analytics.
            return {
                "response": bot_response,
                "intent": intent_tag,
                "intent_confidence": float(max_confidence),
                "entities": entities,
                "sentiment": sentiment
            }
        except Exception as e:
            print(f"Error in get_response: {e}")
            # Provide a safe fallback response to the user.
            return {"response": "I apologize, but I encountered an error. Please try again.", "error": str(e)}

    def save_model(self, filepath="ml_gemini_chatbot.pkl"):
        model_data = {"intent_classifier": self.intent_classifier, "intents_data": self.intents_data}
        joblib.dump(model_data, filepath)

    def load_model(self, filepath="ml_gemini_chatbot.pkl"):
        try:
            model_data = joblib.load(filepath)
            self.intent_classifier = model_data["intent_classifier"]
            self.intents_data = model_data["intents_data"]
            return True
        except FileNotFoundError:
            return False