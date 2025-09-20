import firebase_admin
from firebase_admin import credentials, firestore
import pandas as pd
from collections import Counter
from datetime import datetime, timedelta, timezone
# Global variable to hold the Firestore client
db = None

def init_db():
    """
    Initializes the connection to the Firestore database.

    It automatically handles credentials for both local development (via an
    environment variable) and Google Cloud environments.
    """
    global db
    if firebase_admin._apps:
        return

    try:
        # For local development, set the GOOGLE_APPLICATION_CREDENTIALS env var.
        # In a Google Cloud environment, credentials are automatically discovered.
        firebase_admin.initialize_app()
        db = firestore.client()
        print("Firestore database initialized successfully.")
    except Exception as e:
        print(f"ERROR: Could not initialize Firestore: {e}")
        print("Please ensure your Firebase credentials are set up correctly.")
        print("For local development, set the 'GOOGLE_APPLICATION_CREDENTIALS' environment variable to point to your service account key file.")
        db = None

def log_conversation_turn(session_id, user_message, bot_response_data):
    """Logs a full user/bot turn to the Firestore database in a single operation."""
    if not db:
        return

    sentiment_data = bot_response_data.get('sentiment', {})
    doc_data = {
        'session_id': session_id,
        'timestamp': firestore.SERVER_TIMESTAMP,
        'user_message': user_message,
        'bot_response': bot_response_data.get('response'),
        'intent': bot_response_data.get('intent'),
        'intent_confidence': bot_response_data.get('intent_confidence'),
        'sentiment': sentiment_data.get('sentiment'),
        'emotion': sentiment_data.get('emotion'),
        'urgency': sentiment_data.get('urgency'),
        'entities': bot_response_data.get('entities', {})
    }

    # If the intent was a general inquiry, flag it for potential retraining.
    # This creates a direct feedback loop for improving the model.
    if bot_response_data.get('intent') == 'general_inquiry':
        doc_data['retraining_processed'] = False

    # Add a new document with a generated ID to the 'conversation_turns' collection
    db.collection('conversation_turns').add(doc_data)

def get_analytics_summary(period='7d'):
    """
    Efficiently queries Firestore for a summary of analytics for a given time period.
    :param period: A string representing the time period (e.g., '24h', '7d', '30d', 'all').
    """
    if not db:
        return {"error": "Firestore is not initialized."}

    try:
        # --- Time Period Filter ---
        end_time = datetime.now(timezone.utc)
        if period == '24h':
            start_time = end_time - timedelta(hours=24)
        elif period == '30d':
            start_time = end_time - timedelta(days=30)
        elif period == 'all':
            start_time = None # No time filter
        else: # Default to 7 days
            start_time = end_time - timedelta(days=7)

        # Base query, filtered by timestamp if a period is specified
        turns_collection = db.collection('conversation_turns')
        query = turns_collection.where('timestamp', '>=', start_time) if start_time else turns_collection

        # 1. Use server-side aggregation for efficient counting on the filtered query.
        total_turns_agg = query.count()
        total_turns = total_turns_agg.get()[0][0].value

        # 2. Stream documents for distributions to conserve memory.
        # Order by descending to easily get the most recent unanswered questions
        docs_stream = query.order_by('timestamp', direction=firestore.Query.DESCENDING).stream()

        intent_counts = Counter()
        sentiment_counts = Counter()
        emotion_counts = Counter()
        urgency_counts = Counter()
        unanswered_questions = []
        session_ids = set()
        escalation_sessions = set()
        total_confidence = 0
        confidence_points = 0

        for doc in docs_stream:
            data = doc.to_dict()
            intent = data.get('intent')
            session_id = data.get('session_id')

            intent_counts[data.get('intent')] += 1
            sentiment_counts[data.get('sentiment')] += 1
            emotion_counts[data.get('emotion')] += 1
            urgency_counts[data.get('urgency')] += 1
            session_ids.add(session_id)

            confidence = data.get('intent_confidence')
            if confidence is not None:
                total_confidence += confidence
                confidence_points += 1

            if intent == 'escalation':
                escalation_sessions.add(session_id)
            
            # New KPI: Track the most recent 20 questions the bot was not confident about
            if intent == 'general_inquiry' and len(unanswered_questions) < 20:
                timestamp = data.get('timestamp')
                unanswered_questions.append({
                    "message": data.get('user_message'),
                    "timestamp": timestamp.isoformat() if timestamp else None
                })

    except Exception as e:
        return {"error": f"Could not query Firestore: {e}"}

    if total_turns == 0:
        return {"message": f"No conversation data available for the selected period ('{period}')."}

    total_conversations = len(session_ids)
    avg_intent_confidence = (total_confidence / confidence_points) if confidence_points > 0 else 0
    escalation_rate = (len(escalation_sessions) / total_conversations) * 100 if total_conversations > 0 else 0

    return {
        "query_period": period,
        "total_conversations": int(total_conversations),
        "total_turns": int(total_turns),
        "avg_turns_per_conversation": round(total_turns / total_conversations, 2) if total_conversations > 0 else 0,
        "avg_intent_confidence": round(avg_intent_confidence, 2),
        "escalation_rate_percent": round(escalation_rate, 2),
        "intent_distribution": dict(intent_counts),
        "sentiment_distribution": dict(sentiment_counts),
        "emotion_distribution": dict(emotion_counts),
        "urgency_distribution": dict(urgency_counts),
        "unanswered_questions": unanswered_questions,
    }

def get_unanswered_for_training(limit=100):
    """
    Fetches user messages from 'general_inquiry' intents that haven't been
    processed for retraining, which can be used to improve the model.

    :param limit: The maximum number of questions to fetch.
    :return: A list of dictionaries, each containing a document 'id' and 'message'.
    """
    if not db:
        return []

    try:
        # This query requires a composite index in Firestore on:
        # `intent` (Ascending) and `retraining_processed` (Ascending).
        # Firestore will provide a link to create this index if it's missing.
        query = db.collection('conversation_turns').where(
            'intent', '==', 'general_inquiry'
        ).where(
            'retraining_processed', '==', False
        ).limit(limit)

        docs = query.stream()
        
        unanswered = []
        for doc in docs:
            data = doc.to_dict()
            # Ensure the message exists before adding
            if data.get('user_message'):
                unanswered.append({
                    "id": doc.id,
                    "message": data.get('user_message')
                })
        return unanswered
    except Exception as e:
        if "requires an index" in str(e):
            print("\n--- FIRESTORE INDEX REQUIRED ---")
            print("Your query requires a composite index. Please create it in your Firestore database.")
            print("The required index is on the 'conversation_turns' collection with fields:")
            print("1. `intent` (Ascending)")
            print("2. `retraining_processed` (Ascending)")
            print(f"Original error: {e}")
            print("--------------------------------\n")
        else:
            print(f"ERROR: Could not fetch unanswered questions for training: {e}")
        return []

def mark_as_retrained(doc_ids):
    """
    Marks a list of conversation turn documents as processed for retraining
    by updating them in a batch operation.

    :param doc_ids: A list of Firestore document IDs to update.
    """
    if not db or not doc_ids:
        return

    try:
        batch = db.batch()
        for doc_id in doc_ids:
            doc_ref = db.collection('conversation_turns').document(doc_id)
            batch.update(doc_ref, {'retraining_processed': True, 'retraining_timestamp': firestore.SERVER_TIMESTAMP})
        batch.commit()
    except Exception as e:
        print(f"ERROR: Failed to mark documents as retrained: {e}")