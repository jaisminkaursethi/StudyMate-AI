StudyMate AI 📚

An AI-powered study assistant designed to help students learn more efficiently using Google Gemini.

Features

1. Notes Summarizer

- Converts lengthy study notes into concise summaries.
- Organizes information using headings and bullet points.
- Highlights important concepts.

2. MCQ Quiz Generator

- Generates multiple-choice questions from study notes.
- Provides four answer options.
- Evaluates answers automatically.
- Displays scores and explanations.

3. AI Concept Explainer

- Explains difficult topics in simple language.
- Provides definitions, examples and key points.

Technologies Used

- Python
- Streamlit
- Google Gemini API
- Google Gen AI SDK

Project Structure

StudyMate/
│
├── app.py
├── requirements.txt
├── .gitignore
└── .streamlit/
    └── secrets.toml

Installation and Setup

1. Clone this repository:
   
   "git clone https://github.com/jaisminkaursethi/StudyMate-AI.git"

2. Open the project folder:
   
   "cd StudyMate"

3. Create a virtual environment:
   
   "python -m venv venv"

4. Activate the environment:
   
   "venv\Scripts\activate"

5. Install dependencies:
   
   "pip install -r requirements.txt"

6. Create ".streamlit/secrets.toml" and add your Gemini API key:
   
   "GEMINI_API_KEY = "YOUR_API_KEY""

7. Run the application:
   
   "streamlit run app.py"

API Configuration

This project uses the Google Gemini API to generate summaries, quizzes and explanations.

You must provide your own API key. Never upload your API key to GitHub.

Author

Developed as a personal learning project to explore Python, generative AI and API integration.