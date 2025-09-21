from flask import Flask, request, jsonify, render_template, session
from flask_session import Session
from dotenv import load_dotenv
import os
from ml_gemini_chatbot import MLGeminiChatbot
import sys
import database_utils

app = Flask(__name__)

# --- Session Configuration ---
# NOTE: 'filesystem' is suitable for development but not for multi-instance
# production environments (e.g., Cloud Run). For production, use a shared
# backend like Redis or a database-backed session store.
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)
# ------------------------------------

# Global chatbot instance
chatbot = None

@app.route('/')
def home():
    # Correctly render the HTML file from the 'templates' folder
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    # This is now the single, correct chat endpoint
    if not chatbot:
        return jsonify({"response": "Error: Chatbot is not initialized."}), 500

    data = request.json
    user_message = data.get('message', '')

    # Use the robust Flask-Session object, which is unique per user
    if 'conversation_history' not in session:
        session['conversation_history'] = []

    # Set the chatbot's history to the current user's session history
    chatbot.set_history(session['conversation_history'])
    result = chatbot.get_response(user_message)

    # Log the full conversation turn to the database
    try:
        # This single call logs the user's message and the bot's full response data
        # in one efficient operation, which is better for analytics.
        database_utils.log_conversation_turn(
            session.sid, user_message, result
        )
    except Exception as e:
        print(f"Database logging failed: {e}")

    # Save the updated history back to the user's session
    session['conversation_history'] = chatbot.get_history()

    return jsonify(result)

@app.route('/analytics', methods=['GET'])
def get_analytics():
    # Add a time period filter (e.g., '24h', '7d', '30d', 'all')
    period = request.args.get('period', '7d')
    summary = database_utils.get_analytics_summary(period=period)
    return jsonify(summary)

def initialize_chatbot():
    global chatbot
    # Load environment variables from .env file at the start
    load_dotenv()
    
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        print("\nERROR: GEMINI_API_KEY environment variable not set.")
        print("Please create a .env file or set this environment variable.\n")
        sys.exit(1) # Exit if the key is not found
    
    try:
        # Initialize the connection to the database. This is required for logging and analytics.
        database_utils.init_db()

        chatbot = MLGeminiChatbot(api_key=api_key)
        model_path = "ml_gemini_chatbot.pkl"

        # In production, the model must be pre-trained and included in the container.
        # The application should not train the model on startup.
        if not chatbot.load_model(model_path):
            print(f"FATAL: Could not load the model file '{model_path}'.")
            print("Please run the 'train_model.py' script to generate it before deploying.")
            sys.exit(1)
        
        print(f"Successfully loaded ML model from {model_path}!")
    except Exception as e:
        print(f"FATAL: Error initializing chatbot: {e}")
        sys.exit(1) # Exit on fatal error

# Initialize the chatbot and database when the application module is loaded.
# This is crucial for WSGI servers like Gunicorn used in production (e.g., Cloud Run).
initialize_chatbot()

if __name__ == '__main__':
    # This block is for local development only. In production, a WSGI server
    # like Gunicorn will run the 'app' object, which is why initialization is
    # now done at the module level.
    port = int(os.environ.get("PORT", 8081)) # Changed port to 8081
    print(f"Starting Flask server for local development on port {port}...")
    print(f"--> Access the web UI at http://127.0.0.1:{port}")
    app.run(debug=True, host='0.0.0.0', port=port)
