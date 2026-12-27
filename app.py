import streamlit as st
from google import genai

# -------------------------------
# 1. Page Configuration
# -------------------------------

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="📚",
    layout="wide"
)
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #e8ebf4, #dce2ef);
    }

    /* Headings */
    h1 {
        color: #202d50;
        font-weight: 750;
    }

    h2 {
        color: #394a78;
    }

    h3 {
        color: #52648e;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #d5dcef, #cbdde0);
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(90deg, #40558f, #5d70a8);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: 600;
        transition: 0.3s;
    }

    .stButton > button:hover {
        background: linear-gradient(90deg, #2c3f73, #465b94);
        color: white;
        border: none;
    }

    /* Input fields */
    .stTextInput input,
    .stTextArea textarea {
        border: 1px solid #aebbd5;
        border-radius: 9px;
        background-color: #f9faff;
    }

    /* Select boxes */
    div[data-baseweb="select"] {
        border-radius: 9px;
    }

    /* Alerts */
    div[data-testid="stAlert"] {
        border-radius: 10px;
    }

</style>
""", unsafe_allow_html=True)

# -------------------------------
# 2. Connect to Gemini API
# -------------------------------

client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

# -------------------------------
# 3. Homepage
# -------------------------------

st.title("StudyMate AI 📚")

st.subheader("Your Personal AI Study Assistant")
st.sidebar.title("StudyMate AI")

page = st.sidebar.radio(
    "Choose a feature:",
    [
        "Notes Summarizer",
        "MCQ Quiz Generator",
        "Concept Explainer"
    ]
)

st.write(
    "Learn smarter with AI-powered summaries, "
    "quizzes and concept explanations."
)

st.divider()

# -------------------------------
# 4. Notes Summarizer
# -------------------------------
if page == "Notes Summarizer":
    st.header("📝 Notes Summarizer")

    st.write("Paste your study notes below to generate a simple summary.")

    notes = st.text_area(
        "Enter your study notes:",
        placeholder="Paste your notes here...",
        height=200
    )

    # -------------------------------
    # 5. Generate Summary
    # -------------------------------

    if st.button("Generate Summary", type="primary"):

        if notes.strip():

            with st.spinner("Gemini is generating your summary..."):

                try:

                    interaction = client.interactions.create(
                        model="gemini-3.5-flash-lite",
                        input=f"""
                        You are an expert study assistant.

                        Summarize the following study notes.

                        Instructions:
                        1. Use simple and understandable language.
                        2. Include all important concepts.
                        3. Organize the summary using headings and bullet points.
                        4. Highlight important definitions.
                        5. Do not add information unrelated to the notes.

                        Study Notes:
                        {notes}
                        """
                    )

                    st.success("Summary generated successfully!")

                    st.subheader("📖 Your Summary")

                    st.markdown(interaction.output_text)

                except Exception as e:

                    st.error(f"Something went wrong: {e}")

        else:

            st.warning("Please enter your study notes first.")

elif page=="MCQ Quiz Generator":

    st.header("🧠 MCQ Quiz Generator")

    num_questions = st.selectbox(
        "Select number of questions:",
        [5, 10, 15]
    )

    if st.button("Generate MCQ Quiz"):

        if notes.strip():

            with st.spinner("Generating your quiz..."):

                try:
                    import json

                    quiz_response = client.interactions.create(
                        model="gemini-3.5-flash-lite",

                        input=f"""
                        Create exactly {num_questions} multiple-choice questions
                        based only on the following study notes.

                        Each question must contain:
                        1. One question
                        2. Four options: A, B, C, D
                        3. Exactly one correct answer
                        4. A short explanation

                        Study Notes:
                        {notes}
                        """,

                        response_format={
                            "type": "text",
                            "mime_type": "application/json",
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "questions": {
                                        "type": "array",
                                        "items": {
                                            "type": "object",
                                            "properties": {
                                                "question": {
                                                    "type": "string"
                                                },
                                                "options": {
                                                    "type": "object",
                                                    "properties": {
                                                        "A": {"type": "string"},
                                                        "B": {"type": "string"},
                                                        "C": {"type": "string"},
                                                        "D": {"type": "string"}
                                                    },
                                                    "required": ["A", "B", "C", "D"]
                                                },
                                                "answer": {
                                                    "type": "string",
                                                    "enum": ["A", "B", "C", "D"]
                                                },
                                                "explanation": {
                                                    "type": "string"
                                                }
                                            },
                                            "required": [
                                                "question",
                                                "options",
                                                "answer",
                                                "explanation"
                                            ]
                                        }
                                    }
                                },
                                "required": ["questions"]
                            }
                        }
                    )

                    quiz_data = json.loads(quiz_response.output_text)

                    if len(quiz_data["questions"]) != num_questions:
                        raise ValueError("Incorrect number of questions generated.")

                    st.session_state.quiz = quiz_data["questions"]
                    st.session_state.submitted = False

                    st.success("Quiz generated successfully!")

                except Exception as e:
                    st.error(f"Quiz generation failed: {e}")

        else:
            st.warning("Please enter your study notes first.")


    # DISPLAY QUIZ

    if "quiz" in st.session_state:

        st.subheader("📚 Your MCQ Quiz")

        with st.form("quiz_form"):

            user_answers = {}

            for i, q in enumerate(st.session_state.quiz):

                st.write(f"**Q{i + 1}. {q['question']}**")

                options = q["options"]

                user_answers[i] = st.radio(
                    "Choose your answer:",
                    ["A", "B", "C", "D"],
                    index=None,
                    format_func=lambda x: f"{x}. {options[x]}",
                    key=f"question_{i}"
                )

            submitted = st.form_submit_button("Submit Quiz")
        if submitted:
            if any(answer is None for answer in user_answers.values()):
                st.warning("Please answer all questions before submitting.")

            else:
                score = 0

                for i, q in enumerate(st.session_state.quiz):
                    correct_answer = q["answer"]

                    if user_answers[i] == correct_answer:
                        score += 1
                        st.success(f"Question {i + 1}: Correct!")
                    else:
                        st.error(
                            f"Question {i + 1}: Incorrect. "
                            f"Correct answer: {correct_answer}"
                        )

                    st.write(f"Explanation: {q['explanation']}")

                st.subheader(
                    f"Your Score: {score}/{len(st.session_state.quiz)}"
                )
elif page == "Concept Explainer": 

    st.divider()

    st.header("💡 AI Concept Explainer")

    topic = st.text_input(
        "Enter a topic you want to understand:",
        placeholder="Example: Recursion in Java"
    )

    if st.button("Explain Concept"):

        if topic.strip():

            with st.spinner("Generating explanation..."):

                try:
                    interaction = client.interactions.create(
                        model="gemini-3.5-flash-lite",
                        input=f"""
                        Explain the following topic in simple language
                        for a college student.

                        Include:
                        1. Basic definition
                        2. How it works
                        3. A simple example
                        4. Important points to remember

                        Topic: {topic}
                        """
                    )

                    st.subheader("Your Explanation")
                    st.markdown(interaction.output_text)

                except Exception as e:
                    st.error(f"Something went wrong: {e}")

        else:
            st.warning("Please enter a topic first.")   

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#52648e; padding:15px;">
        <h4>StudyMate AI 📚</h4>
        <p>Your personal AI-powered learning companion.</p>
        <p>Built with Python, Streamlit and Google Gemini API.</p>
    </div>
    """,
    unsafe_allow_html=True
)         