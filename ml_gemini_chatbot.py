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
import spacy
from advanced_features import AdvancedMLFeatures
from intent_data import INTENTS_DATA

class ResponseFormatter:
    """Handles response formatting for better readability"""
    
    @staticmethod
    def format_response(text: str, response_type: str = "general") -> str:
        """Format response based on type for better readability"""
        
        # Clean up the text first
        text = text.strip()
        
        # Apply formatting based on response type
        if response_type == "instructions" or response_type == "return_policy":
            return ResponseFormatter._format_instructions(text)
        elif response_type == "product_info":
            return ResponseFormatter._format_product_info(text)
        elif response_type == "order_status":
            return ResponseFormatter._format_order_status(text)
        else:
            return ResponseFormatter._format_general(text)
    
    @staticmethod
    def _format_instructions(text: str) -> str:
        """Formats instruction-type responses by adding line breaks for lists and headings."""
        # Add a double newline before any numbered list item (e.g., "1. ", "2) ")
        # that doesn't already have a newline before it. This separates list items.
        text = re.sub(r'(?<!\n)\s+(\d+[\.\)]\s)', r'\n\n\1', text)

        # Add a double newline before any bulleted list item (* or -)
        text = re.sub(r'(?<!\n)\s+([\*\-]\s)', r'\n\n\1', text)

        # Add a double newline before a bolded heading (e.g., "**Contact:**")
        text = re.sub(r'(?<!\n)\s+(\*\*.+?\*\*:\s*)', r'\n\n\1', text)

        # Standardize paragraph spacing for overall readability
        paragraphs = text.split('\n')
        cleaned_paragraphs = [p.strip() for p in paragraphs if p.strip()]

        return '\n\n'.join(cleaned_paragraphs)
    
    @staticmethod
    def _format_product_info(text: str) -> str:
        """Format product information responses"""
        # Add spacing around key information
        text = re.sub(r'(\$\d+(?:\.\d{2})?)', r'\n💰 **\1**\n', text)
        text = re.sub(r'(Available|In stock|Out of stock)', r'📦 **\1**', text)
        return text.strip()
    
    @staticmethod
    def _format_order_status(text: str) -> str:
        """Format order status responses"""
        # Format tracking numbers and order IDs
        text = re.sub(r'(Order #?\w+)', r'📋 **\1**', text)
        text = re.sub(r'(Tracking:?\s*\w+)', r'📦 **\1**', text)
        return text.strip()
    
    @staticmethod
    def _format_general(text: str) -> str:
        """General formatting with better paragraph spacing"""
        # Split long paragraphs
        paragraphs = text.split('\n')
        formatted_paragraphs = []
        
        for para in paragraphs:
            if len(para) > 300:  # Long paragraph
                # Try to split at natural breaks
                sentences = re.split(r'(?<=[.!?])\s+', para)
                if len(sentences) > 3:
                    mid_point = len(sentences) // 2
                    part1 = ' '.join(sentences[:mid_point])
                    part2 = ' '.join(sentences[mid_point:])
                    formatted_paragraphs.extend([part1, part2])
                else:
                    formatted_paragraphs.append(para)
            else:
                formatted_paragraphs.append(para)
        
        return '\n\n'.join(para for para in formatted_paragraphs if para.strip())

class MLGeminiChatbot:
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        
        # Use the most stable and widely available model
        try:
            self.gemini_model = genai.GenerativeModel('gemini-2.5-pro')
        except Exception:
            # Fallback to other available models
            try:
                self.gemini_model = genai.GenerativeModel('gemini-2.5-pro')
            except Exception:
                self.gemini_model = genai.GenerativeModel('gemini-2.5-pro')
        
        self.intent_classifier = None
        self.formatter = ResponseFormatter()
        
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
        """Enhanced text preprocessing with better error handling"""
        try:
            doc = self.nlp(text.lower())
            tokens = [token.lemma_ for token in doc 
                     if not token.is_stop and not token.is_punct and token.is_alpha]
            return " ".join(tokens) if tokens else text.lower()
        except Exception as e:
            print(f"Error in text preprocessing: {e}")
            return text.lower()

    def train_intent_classifier(self):
        """Train intent classifier with better error handling"""
        try:
            patterns = []
            labels = []
            
            for intent in self.intents_data["intents"]:
                for pattern in intent["patterns"]:
                    processed = self.preprocess_text(pattern)
                    if processed:  # Only add non-empty processed text
                        patterns.append(processed)
                        labels.append(intent["tag"])
            
            if not patterns:
                raise ValueError("No valid training patterns found")
            
            self.intent_classifier = Pipeline([
                ('tfidf', TfidfVectorizer(max_features=1000, ngram_range=(1, 2))),
                ('classifier', MultinomialNB(alpha=0.1))
            ])
            
            # Only split if we have enough data
            if len(patterns) > 10:
                X_train, X_test, y_train, y_test = train_test_split(
                    patterns, labels, test_size=0.2, random_state=42, stratify=labels
                )
                self.intent_classifier.fit(X_train, y_train)
                y_pred = self.intent_classifier.predict(X_test)
                print("Intent Classification Report:")
                print(classification_report(y_test, y_pred, zero_division=0))
            else:
                # Too little data for splitting
                self.intent_classifier.fit(patterns, labels)
                print("Trained with limited data - no test split performed")
            
            return self.intent_classifier
            
        except Exception as e:
            print(f"Error training intent classifier: {e}")
            return None

    def analyze_sentiment(self, text):
        """Enhanced sentiment analysis with better error handling and formatting"""
        prompt = f"""
        Analyze the sentiment and emotion in this user message. Be concise and accurate.

        User Message: "{text}"

        Respond with a JSON object containing:
        - sentiment: "positive", "negative", or "neutral"
        - emotion: "joy", "anger", "sadness", "fear", "surprise", "disgust", "frustration", "gratitude", "confusion", "curiosity", or "neutral"
        - urgency: "high", "medium", or "low"
        - confidence: number between 0.0 and 1.0

        Example: {{"sentiment": "negative", "emotion": "frustration", "urgency": "high", "confidence": 0.9}}

        Return only the JSON object:
        """
        
        try:
            response = self.gemini_model.generate_content(prompt)
            # Clean and parse response
            cleaned_text = response.text.strip()
            
            # Remove any markdown formatting
            cleaned_text = re.sub(r'```json\s*', '', cleaned_text)
            cleaned_text = re.sub(r'```\s*$', '', cleaned_text)
            cleaned_text = cleaned_text.strip()
            
            result = json.loads(cleaned_text)
            
            # Validate the result
            valid_sentiments = ["positive", "negative", "neutral"]
            valid_emotions = ["joy", "anger", "sadness", "fear", "surprise", "disgust", 
                            "frustration", "gratitude", "confusion", "curiosity", "neutral"]
            valid_urgency = ["high", "medium", "low"]
            
            if result.get("sentiment") not in valid_sentiments:
                result["sentiment"] = "neutral"
            if result.get("emotion") not in valid_emotions:
                result["emotion"] = "neutral"
            if result.get("urgency") not in valid_urgency:
                result["urgency"] = "medium"
            if not isinstance(result.get("confidence"), (int, float)):
                result["confidence"] = 0.5
                
            return result
            
        except (json.JSONDecodeError, Exception) as e:
            print(f"Error during sentiment analysis: {e}")
            return {
                "sentiment": "neutral", 
                "emotion": "neutral", 
                "urgency": "medium", 
                "confidence": 0.5
            }

    def generate_enhanced_prompt(self, user_input, intent, entities, sentiment, predefined_answer=None):
        """Generate an enhanced prompt with better formatting instructions"""
        
        # Determine response type for formatting
        response_type = self._determine_response_type(intent)
        
        base_prompt = f"""You are a helpful AI assistant. Provide clear, well-formatted responses.

FORMATTING GUIDELINES:
- Use proper spacing between sections
- Break up long paragraphs
- Use bullet points or numbered lists for multi-step processes
- Add line breaks for readability
- Keep paragraphs under 3-4 sentences
- Use bold text for important information (**text**)

USER CONTEXT:
- Message: "{user_input}"
- Intent: {intent}
- Sentiment: {sentiment['sentiment']} (Emotion: {sentiment['emotion']})
- Urgency: {sentiment['urgency']}
- Entities: {entities if entities else 'None detected'}
"""

        if predefined_answer:
            prompt = base_prompt + f"""
KNOWLEDGE BASE ANSWER:
"{predefined_answer}"

Rephrase this answer in a natural, conversational way with proper formatting. Make it easy to read and scan quickly.
"""
        else:
            # Add specific instructions based on intent
            intent_instructions = {
                "return_policy": "Provide step-by-step instructions with clear formatting. Use numbered steps or bullet points.",
                "product_inquiry": "Present product information clearly with proper spacing and highlights for key details.",
                "order_status": "Format order information clearly with proper emphasis on tracking numbers and status.",
                "complaint": "Acknowledge the issue empathetically and provide clear next steps.",
                "greeting": "Provide a warm, welcoming response and ask how you can help."
            }
            
            specific_instruction = intent_instructions.get(intent, "Provide a helpful, well-formatted response.")
            prompt = base_prompt + f"""
INSTRUCTION:
{specific_instruction}

Provide a natural, helpful response that addresses the user's needs with proper formatting for easy reading.
"""

        return prompt

    def _determine_response_type(self, intent):
        """Determine response type for formatting purposes"""
        type_mapping = {
            # Use startswith matching for broader categories
            "return_policy": "instructions", # Catches return_policy_general, etc.
            "faq_returns": "instructions",   # Catches all faq_returns_policy_*
            "faq_click_and_collect": "instructions",
            "faq_delivery_appliance_preparation": "instructions",
            "product_inquiry": "product_info",
            "order_status": "order_status",
            "faq_delivery_tracking": "order_status"
        }
        # Find the most specific match by checking if the intent tag starts with a key
        for key, value in type_mapping.items():
            if intent.startswith(key):
                return value
        return "general"

    def set_history(self, history: list):
        self.conversation_history = history

    def get_history(self):
        return self.conversation_history

    def get_response(self, user_input):
        """Enhanced response generation with better formatting and error handling"""
        
        INTENT_CONFIDENCE_THRESHOLD = 0.60  # Slightly lower threshold
        
        try:
            # Step 1: Classify intent
            processed_input = self.preprocess_text(user_input)
            
            if self.intent_classifier is None:
                # Try to train if not already done
                self.train_intent_classifier()
                if self.intent_classifier is None:
                    raise Exception("Intent classifier not available")
            
            intent_probabilities = self.intent_classifier.predict_proba([processed_input])[0]
            max_confidence = np.max(intent_probabilities)
            
            # Step 2: Advanced analysis
            entities = self.advanced_features.advanced_entity_extraction(user_input)
            sentiment = self.analyze_sentiment(user_input)
            
            # Step 3: Generate response
            if max_confidence >= INTENT_CONFIDENCE_THRESHOLD:
                intent_tag = self.intent_classifier.classes_[np.argmax(intent_probabilities)]
                intent_data = next((item for item in self.intents_data['intents'] 
                                  if item['tag'] == intent_tag), None)
                
                # Check for predefined answer
                predefined_answer = None
                if intent_data and intent_data.get("answers"):
                    predefined_answer = random.choice(intent_data["answers"])
                
                prompt = self.generate_enhanced_prompt(
                    user_input, intent_tag, entities, sentiment, predefined_answer
                )
            else:
                # Low confidence - use general approach
                intent_tag = "general_inquiry"
                prompt = self.generate_enhanced_prompt(
                    user_input, intent_tag, entities, sentiment
                )
            
            # Step 4: Generate and format response
            response = self.gemini_model.generate_content(prompt)
            raw_response = response.text.strip()
            
            # Apply formatting based on response type
            response_type = self._determine_response_type(intent_tag)
            formatted_response = self.formatter.format_response(raw_response, response_type)
            
            # Step 5: Update conversation history
            self.conversation_history.append({"role": "user", "content": user_input})
            self.conversation_history.append({"role": "bot", "content": formatted_response})
            
            # Keep history manageable
            if len(self.conversation_history) > 20:
                self.conversation_history = self.conversation_history[-20:]
            
            # Step 6: Return comprehensive response
            return {
                "response": formatted_response,
                "intent": intent_tag,
                "intent_confidence": float(max_confidence),
                "entities": entities,
                "sentiment": sentiment,
                "response_type": response_type
            }
            
        except Exception as e:
            print(f"Error in get_response: {e}")
            fallback_response = """I apologize, but I encountered an error processing your request. 

Please try rephrasing your question, or contact support if the issue persists.

Is there anything specific I can help you with?"""
            
            return {
                "response": fallback_response,
                "intent": "error",
                "error": str(e),
                "intent_confidence": 0.0,
                "entities": {},
                "sentiment": {"sentiment": "neutral", "emotion": "neutral", "urgency": "medium", "confidence": 0.5}
            }

    def save_model(self, filepath="ml_gemini_chatbot.pkl"):
        """Save model with error handling"""
        try:
            model_data = {
                "intent_classifier": self.intent_classifier, 
                "intents_data": self.intents_data
            }
            joblib.dump(model_data, filepath)
            return True
        except Exception as e:
            print(f"Error saving model: {e}")
            return False

    def load_model(self, filepath="ml_gemini_chatbot.pkl"):
        """Load model with error handling"""
        try:
            if not os.path.exists(filepath):
                print(f"Model file {filepath} not found")
                return False
                
            model_data = joblib.load(filepath)
            self.intent_classifier = model_data.get("intent_classifier")
            self.intents_data = model_data.get("intents_data", self.intents_data)
            return True
        except Exception as e:
            print(f"Error loading model: {e}")
            return False