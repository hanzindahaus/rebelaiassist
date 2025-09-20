from ml_gemini_chatbot import MLGeminiChatbot
from dotenv import load_dotenv
import os

def main():
    """
    This script trains the intent classifier model and saves it to a file.
    Run this script locally whenever you update your intent_data.py.
    """
    print("Starting model training...")
    
    # We don't need a real API key for training the intent classifier,
    # but the class constructor requires it. We can pass a dummy key.
    load_dotenv()
    api_key = os.getenv('GEMINI_API_KEY', 'dummy-key-for-training')

    try:
        chatbot = MLGeminiChatbot(api_key=api_key)
        model_path = "ml_gemini_chatbot.pkl"
        
        print("Training a new intent classification model...")
        chatbot.train_intent_classifier()
        chatbot.save_model(model_path)
        print(f"✅ Model trained and saved successfully to '{model_path}'!")
        print("\nMake sure to include this file when you deploy your application.")

    except Exception as e:
        print(f"❌ An error occurred during training: {e}")

if __name__ == "__main__":
    main()