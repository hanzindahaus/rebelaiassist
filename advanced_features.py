import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.metrics.pairwise import cosine_similarity
from collections import defaultdict, Counter
from datetime import datetime, timedelta
import re
import pandas as pd

class AdvancedMLFeatures:
    def __init__(self, nlp_model):
        # Use the spaCy model passed from the main chatbot class for efficiency.
        self.nlp = nlp_model
        self.conversation_clusters = None
        self.user_embeddings = {}
        self.topic_model = None
        # NOTE: Most methods in this class beyond entity extraction (e.g.,
        # conversation flow, clustering, intent prediction) are placeholders
        # for potential future features and are not currently integrated into
        # the main chatbot response loop.
        
    def advanced_entity_extraction(self, text):
        """Extract entities using spaCy NER"""
        if not self.nlp:
            return {}
        
        doc = self.nlp(text)
        entities = {}
        
        for ent in doc.ents:
            entity_type = ent.label_
            entity_text = ent.text
            
            # Map spaCy labels to our categories
            entity_mapping = {
                'PERSON': 'person_name',
                'ORG': 'organization',
                'GPE': 'location',
                'DATE': 'date',
                'TIME': 'time',
                'MONEY': 'price',
                'PRODUCT': 'product_name',
                'EVENT': 'event',
                'CARDINAL': 'number',
                'ORDINAL': 'order'
            }
            
            mapped_type = entity_mapping.get(entity_type, entity_type.lower())
            
            if mapped_type not in entities:
                entities[mapped_type] = []
            entities[mapped_type].append(entity_text)
        
        # Extract custom patterns
        custom_entities = self._extract_custom_patterns(text)
        entities.update(custom_entities)
        
        return entities
    
    def _extract_custom_patterns(self, text):
        """Extract domain-specific entities using regex patterns"""
        import re
        entities = {}
        
        # Email pattern
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        if emails:
            entities['email'] = emails
        
        # Australian Phone Number Pattern (landline, mobile, 13/1300/1800 numbers)
        phone_pattern = r'\b(?:\(?0[23478]\)?[- ]?)?\d{4}[- ]?\d{4}\b|\b1[38]00[- ]?\d{3}[- ]?\d{3}\b|\b04\d{2}[- ]?\d{3}[- ]?\d{3}\b'
        phones = re.findall(phone_pattern, text)
        if phones:
            entities['phone'] = phones
        
        # Order ID pattern
        order_pattern = r'\b(?:order|ticket|ref|id)[\s#:]*([A-Z0-9]{6,})\b'
        orders = re.findall(order_pattern, text, re.IGNORECASE)
        if orders:
            entities['order_id'] = orders
        
        # Price pattern
        price_pattern = r'\$\d+(?:\.\d{2})?|\d+\s*dollars?|\d+\s*USD'
        prices = re.findall(price_pattern, text, re.IGNORECASE)
        if prices:
            entities['price'] = prices
        
        return entities
    
    def analyze_conversation_flow(self, conversation_history):
        """Analyze conversation patterns and flow"""
        if len(conversation_history) < 3:
            return {"flow_type": "short", "coherence": 0.5}
        
        # Extract intents sequence
        intents = []
        for msg in conversation_history:
            if isinstance(msg, dict) and 'intent' in msg:
                intents.append(msg['intent'])
        
        # Analyze flow patterns
        flow_patterns = {
            "greeting -> inquiry -> support": ["greeting", "product_inquiry", "technical_support"],
            "greeting -> booking -> confirmation": ["greeting", "booking", "goodbye"],
            "complaint -> support -> resolution": ["complaint", "technical_support", "thanks"],
        }
        
        # Check for known patterns
        flow_type = "custom"
        for pattern_name, pattern in flow_patterns.items():
            if self._matches_pattern(intents, pattern):
                flow_type = pattern_name
                break
        
        # Calculate coherence score
        coherence = self._calculate_coherence(intents)
        
        return {
            "flow_type": flow_type,
            "coherence": coherence,
            "intent_sequence": intents,
            "conversation_length": len(conversation_history)
        }
    
    def _matches_pattern(self, intents, pattern):
        """Check if intent sequence matches a pattern"""
        if len(intents) < len(pattern):
            return False
        
        # Simple substring matching
        for i in range(len(intents) - len(pattern) + 1):
            if intents[i:i+len(pattern)] == pattern:
                return True
        return False
    
    def _calculate_coherence(self, intents):
        """Calculate conversation coherence score"""
        if len(intents) <= 1:
            return 1.0
        
        # Define intent similarity matrix
        intent_similarity = {
            ("greeting", "product_inquiry"): 0.8,
            ("product_inquiry", "booking"): 0.7,
            ("technical_support", "complaint"): 0.9,
            ("booking", "goodbye"): 0.8,
            ("thanks", "goodbye"): 0.9,
        }
        
        coherence_scores = []
        for i in range(len(intents) - 1):
            current = intents[i]
            next_intent = intents[i + 1]
            
            # Check direct similarity
            similarity = intent_similarity.get((current, next_intent), 
                                             intent_similarity.get((next_intent, current), 0.3))
            coherence_scores.append(similarity)
        
        return np.mean(coherence_scores) if coherence_scores else 0.5
    
    def cluster_user_conversations(self, all_conversations):
        """Cluster users based on conversation patterns"""
        if len(all_conversations) < 5:
            return {"message": "Not enough data for clustering"}
        
        # Extract features for clustering
        features = []
        user_ids = []
        
        for user_id, conversations in all_conversations.items():
            user_features = self._extract_user_features(conversations)
            features.append(user_features)
            user_ids.append(user_id)
        
        features = np.array(features)
        
        # Perform clustering
        n_clusters = min(5, len(features))
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        clusters = kmeans.fit_predict(features)
        
        # Analyze clusters
        cluster_analysis = {}
        for i in range(n_clusters):
            cluster_users = [user_ids[j] for j in range(len(user_ids)) if clusters[j] == i]
            cluster_analysis[f"cluster_{i}"] = {
                "users": cluster_users,
                "characteristics": self._analyze_cluster_characteristics(
                    [all_conversations[user] for user in cluster_users]
                )
            }
        
        return cluster_analysis
    
    def _extract_user_features(self, conversations):
        """Extract numerical features from user conversations"""
        features = []
        
        # Conversation frequency
        features.append(len(conversations))
        
        # Average conversation length
        avg_length = np.mean([len(conv.get('conversation_history', [])) for conv in conversations])
        features.append(avg_length)
        
        # Intent distribution
        all_intents = []
        for conv in conversations:
            for msg in conv.get('conversation_history', []):
                if 'intent' in msg:
                    all_intents.append(msg['intent'])
        
        intent_counter = Counter(all_intents)
        common_intents = ['greeting', 'product_inquiry', 'technical_support', 'booking', 'complaint', 'goodbye']
        
        for intent in common_intents:
            features.append(intent_counter.get(intent, 0))
        
        # Sentiment distribution
        sentiments = []
        for conv in conversations:
            for msg in conv.get('conversation_history', []):
                sentiment = msg.get('sentiment', {}).get('sentiment', 'neutral')
                sentiments.append(sentiment)
        
        sentiment_counter = Counter(sentiments)
        for sentiment in ['positive', 'negative', 'neutral']:
            features.append(sentiment_counter.get(sentiment, 0))
        
        return features
    
    def _analyze_cluster_characteristics(self, cluster_conversations):
        """Analyze characteristics of a user cluster"""
        all_intents = []
        all_sentiments = []
        conversation_lengths = []
        
        for conversations in cluster_conversations:
            for conv in conversations:
                conversation_lengths.append(len(conv.get('conversation_history', [])))
                for msg in conv.get('conversation_history', []):
                    if 'intent' in msg:
                        all_intents.append(msg['intent'])
                    sentiment = msg.get('sentiment', {}).get('sentiment', 'neutral')
                    all_sentiments.append(sentiment)
        
        return {
            "most_common_intents": Counter(all_intents).most_common(3),
            "sentiment_distribution": dict(Counter(all_sentiments)),
            "avg_conversation_length": np.mean(conversation_lengths) if conversation_lengths else 0,
            "total_conversations": len(cluster_conversations)
        }
    
    def generate_response_templates(self, intent, entities, sentiment, context):
        """Generate dynamic response templates based on ML analysis"""
        templates = {
            "greeting": {
                "positive": [
                    "Hello! I'm excited to help you today. What can I do for you?",
                    "Hi there! Great to see you. How can I assist you?"
                ],
                "neutral": [
                    "Hello! How can I help you today?",
                    "Hi! What can I do for you?"
                ],
                "negative": [
                    "Hello. I understand you might be having some concerns. I'm here to help.",
                    "Hi. I can see you might need some assistance. Let me help you."
                ]
            },
            "technical_support": {
                "positive": [
                    "I'd be happy to help you resolve this technical issue. Let's work through it together.",
                    "Great! I love solving technical problems. Let me help you fix this."
                ],
                "neutral": [
                    "I can help you with this technical issue. Let me guide you through the solution.",
                    "Let's troubleshoot this step by step."
                ],
                "negative": [
                    "I understand how frustrating technical issues can be. Let me help you resolve this quickly.",
                    "I'm sorry you're experiencing this problem. Let me help you fix it right away."
                ]
            },
            "complaint": {
                "negative": [
                    "I sincerely apologize for the inconvenience you've experienced. Let me help resolve this immediately.",
                    "I understand your frustration, and I take your concerns very seriously. Let me make this right."
                ],
                "neutral": [
                    "Thank you for bringing this to my attention. Let me help address your concerns.",
                    "I appreciate your feedback. Let me see how I can help resolve this."
                ]
            }
        }
        
        # Get appropriate templates
        intent_templates = templates.get(intent, {})
        sentiment_templates = intent_templates.get(sentiment['sentiment'], intent_templates.get('neutral', []))
        
        if not sentiment_templates:
            return "I understand. How can I best help you with this?"
        
        # Select template based on urgency
        if sentiment.get('urgency') == 'high' and len(sentiment_templates) > 1:
            return sentiment_templates[0]  # Use more direct template
        
        return np.random.choice(sentiment_templates)
    
    def predict_next_intent(self, conversation_history):
        """Predict likely next intent based on conversation history"""
        if not conversation_history:
            return {"predicted_intent": "greeting", "confidence": 0.8}
        
        # Extract recent intents
        recent_intents = []
        for msg in conversation_history[-5:]:  # Last 5 messages
            if isinstance(msg, dict) and 'intent' in msg:
                recent_intents.append(msg['intent'])
        
        # Define transition probabilities (simplified)
        transitions = {
            "greeting": {"product_inquiry": 0.4, "technical_support": 0.3, "booking": 0.2, "help": 0.1},
            "product_inquiry": {"booking": 0.5, "technical_support": 0.3, "thanks": 0.2},
            "technical_support": {"thanks": 0.6, "complaint": 0.2, "goodbye": 0.2},
            "booking": {"thanks": 0.7, "goodbye": 0.3},
            "complaint": {"technical_support": 0.6, "goodbye": 0.4},
            "thanks": {"goodbye": 0.8, "product_inquiry": 0.2}
        }
        
        if recent_intents:
            last_intent = recent_intents[-1]
            possible_next = transitions.get(last_intent, {"help": 1.0})
            
            # Select most likely next intent
            predicted_intent = max(possible_next, key=possible_next.get)
            confidence = possible_next[predicted_intent]
            
            return {
                "predicted_intent": predicted_intent,
                "confidence": confidence,
                "possible_intents": possible_next
            }
        
        return {"predicted_intent": "greeting", "confidence": 0.5}
    
    def generate_conversation_insights(self, conversation_data):
        """Generate insights from conversation analytics"""
        insights = {
            "conversation_quality": self._assess_conversation_quality(conversation_data),
            "user_satisfaction": self._estimate_user_satisfaction(conversation_data),
            "efficiency_score": self._calculate_efficiency_score(conversation_data),
            "improvement_suggestions": self._suggest_improvements(conversation_data)
        }
        
        return insights
    
    def _assess_conversation_quality(self, conversation_data):
        """Assess overall conversation quality"""
        if not conversation_data:
            return {"score": 0, "factors": []}
        
        factors = []
        scores = []
        
        # Response relevance (based on intent confidence)
        avg_intent_confidence = np.mean([
            msg.get('intent_confidence', 0) 
            for msg in conversation_data 
            if 'intent_confidence' in msg
        ])
        factors.append("Intent Recognition Accuracy")
        scores.append(avg_intent_confidence)
        
        # Conversation flow coherence
        flow_analysis = self.analyze_conversation_flow(conversation_data)
        coherence_score = flow_analysis.get('coherence', 0.5)
        factors.append("Conversation Coherence")
        scores.append(coherence_score)
        
        # Sentiment progression (positive trend is good)
        sentiments = [
            msg.get('sentiment', {}).get('sentiment', 'neutral')
            for msg in conversation_data
            if 'sentiment' in msg
        ]
        
        if sentiments:
            sentiment_scores = {'positive': 1, 'neutral': 0.5, 'negative': 0}
            sentiment_trend = np.mean([sentiment_scores.get(s, 0.5) for s in sentiments])
            factors.append("User Sentiment")
            scores.append(sentiment_trend)
        
        overall_score = np.mean(scores) if scores else 0
        
        return {
            "score": round(overall_score, 2),
            "factors": list(zip(factors, [round(s, 2) for s in scores]))
        }
    
    def _estimate_user_satisfaction(self, conversation_data):
        """Estimate user satisfaction based on conversation patterns"""
        if not conversation_data:
            return {"satisfaction": "unknown", "confidence": 0}
        
        satisfaction_indicators = {
            "positive": ["thanks", "great", "helpful", "perfect", "excellent"],
            "negative": ["frustrated", "annoying", "useless", "terrible", "awful"]
        }
        
        positive_count = 0
        negative_count = 0
        
        for msg in conversation_data:
            if 'user_message' in msg:
                message = msg['user_message'].lower()
                for word in satisfaction_indicators["positive"]:
                    if word in message:
                        positive_count += 1
                for word in satisfaction_indicators["negative"]:
                    if word in message:
                        negative_count += 1
        
        # Check final intents
        final_intents = [msg.get('intent') for msg in conversation_data[-3:]]
        if 'thanks' in final_intents:
            positive_count += 2
        if 'complaint' in final_intents:
            negative_count += 2
        
        total_indicators = positive_count + negative_count
        if total_indicators == 0:
            return {"satisfaction": "neutral", "confidence": 0.3}
        
        if positive_count > negative_count:
            satisfaction = "satisfied"
            confidence = positive_count / (positive_count + negative_count)
        elif negative_count > positive_count:
            satisfaction = "dissatisfied"
            confidence = negative_count / (positive_count + negative_count)
        else:
            satisfaction = "neutral"
            confidence = 0.5
        
        return {"satisfaction": satisfaction, "confidence": round(confidence, 2)}
    
    def _calculate_efficiency_score(self, conversation_data):
        """Calculate how efficiently the conversation resolved user needs"""
        if len(conversation_data) < 2:
            return {"score": 0, "reasoning": "Conversation too short to assess"}
        
        # Check if conversation had clear resolution
        final_intents = [msg.get('intent') for msg in conversation_data[-3:]]
        resolution_intents = ['thanks', 'goodbye', 'booking']
        
        has_resolution = any(intent in resolution_intents for intent in final_intents)
        conversation_length = len(conversation_data)
        
        # Efficiency decreases with length, increases with resolution
        base_score = 1.0 if has_resolution else 0.5
        length_penalty = max(0, (conversation_length - 5) * 0.05)  # Penalty for long conversations
        
        efficiency_score = max(0, base_score - length_penalty)
        
        reasoning = []
        if has_resolution:
            reasoning.append("Conversation reached clear resolution")
        if conversation_length > 10:
            reasoning.append("Conversation was lengthy")
        if conversation_length < 5:
            reasoning.append("Conversation was concise")
        
        return {
            "score": round(efficiency_score, 2),
            "reasoning": "; ".join(reasoning) if reasoning else "Standard conversation flow"
        }
    
    def _suggest_improvements(self, conversation_data):
        """Suggest improvements based on conversation analysis"""
        suggestions = []
        
        if not conversation_data:
            return ["No conversation data available for analysis"]
        
        # Check intent confidence
        low_confidence_count = sum(1 for msg in conversation_data 
                                 if msg.get('intent_confidence', 1) < 0.7)
        if low_confidence_count > len(conversation_data) * 0.3:
            suggestions.append("Consider improving intent recognition training with more diverse examples")
        
        # Check conversation length
        if len(conversation_data) > 15:
            suggestions.append("Conversations are lengthy - consider more direct response strategies")
        
        # Check sentiment trends
        sentiments = [msg.get('sentiment', {}).get('sentiment') for msg in conversation_data]
        negative_count = sentiments.count('negative')
        if negative_count > len(sentiments) * 0.5:
            suggestions.append("High negative sentiment - review response templates for empathy")
        
        # Check for unresolved conversations
        final_intents = [msg.get('intent') for msg in conversation_data[-2:]]
        if not any(intent in ['thanks', 'goodbye', 'booking'] for intent in final_intents):
            suggestions.append("Conversation may lack clear resolution - improve closing strategies")
        
        return suggestions if suggestions else ["Conversation quality appears good - no major improvements needed"]