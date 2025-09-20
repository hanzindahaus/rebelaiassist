# rebelaiassist
# AI-Powered Chatbot with Intelligent Retraining

This project is a sophisticated, Flask-based chatbot application that leverages Google's Gemini Pro for conversational AI and a local Scikit-learn model for intent classification. It features a complete CI/CD pipeline for automated deployment to Google Cloud Run and an intelligent retraining mechanism using Firestore and Gemini to continuously improve from user interactions.

## ✨ Features

- **Hybrid AI Model:** Uses a fast, local ML model for intent classification and the powerful Gemini Pro for generating dynamic, context-aware responses.
- **Persistent Conversations:** User sessions and conversation history are managed using Flask-Session.
- **Database Logging:** All conversation turns are logged to Google Firestore for analytics and retraining.
- **Automated Retraining:** A script (`retrain_from_unanswered.py`) fetches unanswered questions from Firestore, uses Gemini to classify them, and automatically retrains and improves the intent model.
- **Analytics Dashboard:** A simple API endpoint (`/analytics`) provides a summary of chatbot interactions.
- **Containerized:** Fully containerized with Docker for consistent and portable deployments.
- **CI/CD Automation:** Includes a GitHub Actions workflow (`deploy.yml`) for automatic builds and deployments to Google Cloud Run on every push to `main`.

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **AI & Machine Learning:** Google Generative AI (Gemini Pro), Scikit-learn, spaCy, Pandas
- **Database:** Google Cloud Firestore
- **Deployment:** Docker, Google Cloud Run, Google Cloud Build
- **CI/CD:** GitHub Actions

## 🚀 Running Locally

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd aichatbot
    ```
2.  **Set up environment:** Create a `.env` file and add your `GEMINI_API_KEY`. Set up your `rebel-service-account.json` for Firestore access.
3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    python -m spacy download en_core_web_sm
    ```
4.  **Train the initial model:**
    ```bash
    python train_model.py
    ```
5.  **Run the web app:**
    ```bash
    python web_app.py
    ```
