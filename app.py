
import streamlit as st
import random
import re
import PyPDF2
from google import genai
client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)
from sympy import symbols, Eq, solve, sympify
st.set_page_config(
    page_title="EduSpark AI",
    page_icon="✨",
    layout="wide"
)

# Main heading
st.title("✨ EduSpark AI")

st.subheader("Your Future Starts With Learning!")

# Welcome message
st.write(
    "Welcome to your personal AI learning companion!"
)

st.info(
    "Explore mathematics, practice questions "
    "and improve your learning every day."
)

# Learning sections
st.header("What would you like to learn today?")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📐 Mathematics")
    st.write("Learn mathematics step by step.")

with col2:
    st.subheader("📝 Practice Quiz")
    st.write("Test your knowledge.")

with col3:
    st.subheader("🌟 Smart Learning")
    st.write("Discover a better way to learn.")

# Footer
st.divider()

st.caption(
    "EduSpark AI | Your Learning Companion"
)
st.caption(
    "EduSpark AI | Your Learning Companion"
)

# Mathematics Tutor
st.divider()

st.header("📐 Mathematics Tutor")
st.write("Enter a mathematical equation and get its solution.")

equation = st.text_input(
    "Enter your equation:",
    placeholder="Example: 2*x + 6 = 16"
)

if st.button("Solve Equation"):
    try:
        x = symbols('x')

        left, right = equation.split("=")

        equation_obj = Eq(
            sympify(left),
            sympify(right)
        )

        answer = solve(equation_obj, x)

        st.success(f"Solution: x = {answer[0]}")

    except Exception:
        st.error("Please enter a valid equation.")

# Practice Quiz
st.divider()
st.header("📝 Practice Quiz")
st.write("Choose your difficulty level!")

level = st.selectbox(
    "Select Difficulty",
    ["Easy", "Medium", "Hard"]
)
question_bank = {
    "Easy": [
        ("What is 5 + 3?", ["6", "8", "9", "10"], "8"),
        ("What is 10 - 4?", ["4", "5", "6", "7"], "6"),
        ("What is 3 × 4?", ["7", "12", "14", "16"], "12"),
        ("What is 20 ÷ 4?", ["4", "5", "6", "8"], "5"),
        ("What is 15 + 9?", ["22", "23", "24", "25"], "24")
    ],
    "Medium": [
        ("Solve: x + 5 = 12", ["5", "6", "7", "8"], "7"),
        ("What is 15 × 4?", ["45", "50", "60", "65"], "60"),
        ("Solve: 2*x = 18", ["7", "8", "9", "10"], "9"),
        ("What is 25% of 200?", ["25", "40", "50", "75"], "50"),
        ("What is 12 × 8?", ["86", "92", "96", "108"], "96")
    ],
    "Hard": [
        ("Solve: 3*x + 5 = 20", ["4", "5", "6", "7"], "5"),
        ("What is 12 squared?", ["124", "132", "144", "156"], "144"),
        ("Solve: 5*x - 10 = 30", ["6", "7", "8", "9"], "8"),
        ("What is 15 squared?", ["200", "215", "225", "250"], "225"),
        ("What is 13 × 13?", ["156", "159", "169", "179"], "169")
    ]
}


if (
    "quiz_questions" not in st.session_state
    or st.session_state.get("quiz_level") != level
):
    st.session_state.quiz_questions = random.sample(
        question_bank[level], 3
    )
    st.session_state.quiz_level = level

questions = st.session_state.quiz_questions

with st.form("level_quiz"):
    answers = []

    for i, (question, options, correct) in enumerate(questions):
        answer = st.radio(
            f"{i+1}. {question}",
            options,
            index=0,
            key=f"{level}_{i}"
        )
        answers.append(answer)

    submitted = st.form_submit_button("Submit Quiz")

if submitted:
    if None in answers:
        st.warning("Please answer all questions!")

    else:
        score = sum(
            answers[i] == questions[i][2]
            for i in range(len(questions))
        )

        st.success(f"Your {level} score: {score}/3")

        if score == 3:
            st.balloons()
            st.write("Outstanding! 🌟")
        elif score >= 2:
            st.write("Great work! Keep going! 👏")
        else:
            st.write("Keep practising. You can do it! 💪")




def extract_mcqs(text):
    # Remove common PDF headers and website decorations
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"Edit PDF Files On\s*DoxMate", " ", text, flags=re.I)
    text = re.sub(r"Show\s*Answer\s*&\s*Explanation", " ", text, flags=re.I)
    text = re.sub(r"Show\s*Answ\s*er\s*&\s*Explanation", " ", text, flags=re.I)
    text = re.sub(
        r"\d{1,2}/\d{1,2}/\d{2,4},\s*\d{1,2}:\d{2}\s*(?:AM|PM)",
        " ",
        text,
        flags=re.I
    )
    text = re.sub(
        r"MCQs with Answers for CBSE Class 4 Mathematics",
        " ",
        text,
        flags=re.I
    )

    # Keep only the section containing the 10 questions
    start = re.search(r"Question\s+1\s*:", text, re.I)
    end = re.search(r"Quick revision:", text, re.I)

    if start:
        text = text[start.start():end.start() if end else len(text)]

    # Split the text at each question heading
    matches = re.findall(
        r"Question\s+\d+\s*:\s*(.*?)(?=Question\s+\d+\s*:|$)",
        text,
        re.I | re.S
    )

    extracted_questions = []


    for item in matches:
        # Remove page numbers and advertisement text
        item = re.sub(r"\b\d+\s*/\s*\d+\b", " ", item)

        item = re.sub(
            r"Chrome is fast.*?(?=\([a-d]\)|Question\s+\d+\s*:|$)",
            " ",
            item,
            flags=re.I | re.S
        )

        options = re.findall(
            r"\(([a-d])\)\s*(.*?)(?=\([a-d]\)|$)",
            item,
            re.I | re.S
        )

        if len(options) >= 4:
            question_text = re.split(
                r"\([a-d]\)",
                item,
                maxsplit=1
            )[0].strip()

            choices = [
                re.sub(r"\s+", " ", option[1]).strip()
                for option in options[:4]
            ]

            extracted_questions.append((question_text, choices))


    return extracted_questions

# PDF Question Bank
st.divider()

st.header("📚 Smart Question Bank")

st.write("Upload a PDF to extract its questions.")

uploaded_file = st.file_uploader(
    "Upload your question bank PDF",
    type=["pdf"]
)

if uploaded_file is not None:
    pdf_reader = PyPDF2.PdfReader(uploaded_file)

    pdf_text = ""

    for page in pdf_reader.pages:
        pdf_text += page.extract_text() or ""
    st.success("PDF uploaded successfully!")

    st.text_area(
        "Extracted PDF Text",
        pdf_text,
        height=300
    )

    extracted_questions = extract_mcqs(pdf_text)

    st.divider()
st.subheader("🤖 Ask Gemini AI")

user_question = st.text_input("Ask me anything", key="gemini_question")

if st.button("Ask Gemini", key="gemini_button"):
    if user_question:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=user_question
        )
        st.write(response.text)

# Smart Learning
st.divider()

st.header("🧠 Smart Learning")
st.subheader("🤖 Ask Gemini AI")
user_question = st.text_input("Ask me anything")

if st.button("Ask Gemini"):
    if user_question:
        response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=user_question
)
        st.write(response.text)

   

    st.subheader("🤖 Automatically Extracted Questions")

    st.write(f"Questions found: {len(extracted_questions)}")
   
    correct_answers = [
        "10,234",
        "98,765",
        "2",
        "none of these",
        "5,005",
        "79,999",
        "1,00,000",
        "9771",
        "707007",
        "one lakh"
    ]

    with st.form("pdf_quiz_form"):
        answers = []

        for i, (question, options) in enumerate(extracted_questions):
            answer = st.radio(
                f"{i+1}. {question}",
                options,
                index=None,
                key=f"pdf_{i}"
            )
            answers.append(answer)

        submitted = st.form_submit_button("Submit Quiz")

    if submitted:
        if any(answer is None for answer in answers):
            st.warning("Please answer all questions!")
        else:
            score = 0

            for i, answer in enumerate(answers):
                if answer.strip().lower() == correct_answers[i].strip().lower():
                    score += 1

            st.success(f"Your Score: {score} / {len(extracted_questions)}")

            st.subheader("📋 Answer Review")

            for i, answer in enumerate(answers):
                st.write(f"**Question {i+1}**")
                st.write(f"Your answer: {answer}")
                st.write(f"Correct answer: {correct_answers[i]}")
    if any(answer is None for answer in answers):
        st.warning("Please answer all questions!")
    else:
        score = sum(
            answer.strip().lower() == questions[i][2].strip().lower()
            for i, answer in enumerate(answers)
        )

        st.success(f"Your {level} score: {score}/3")

        if score == 3:
            st.balloons()
            st.write("Outstanding! 🌟")
        elif score >= 2:
            st.write("Great work! Keep going! 👏")
        else:
            st.write("Keep practising. You can do it! 💪")
        score = 0

        for i, answer in enumerate(answers):
            if answer is not None and answer.strip().lower() == correct_answers[i].lower():
                score += 1

        st.success(f"Your Score: {score} / {len(extracted_questions)}")

        st.subheader("📋 Answer Review")

        for i, answer in enumerate(answers):
            st.write(f"**Question {i+1}**")
            st.write(f"Your answer: {answer if answer else 'Not answered'}")
            st.write(f"Correct answer: {correct_answers[i]}")

# Smart Learning
st.divider()

st.header("🧠 Smart Learning")

st.write("Learn any topic with simple explanations and examples.")
student_class = st.selectbox(
    "Choose your class",
    [f"Class {i}" for i in range(1, 11)],
    key="smart_learning_class"
)
subject = st.selectbox(
    "Choose a subject",
    ["Mathematics", "Science", "English", "Computer Science"],
    key="smart_learning_subject"
)
topic = st.text_input(
    "Enter a topic you want to learn",
    key="smart_learning_topic"
)
curriculum = st.selectbox(
    "Choose your curriculum",
    ["AP State Board", "CBSE"],
    key="smart_learning_curriculum"
)
if st.button("Start Learning", key="smart_learning_button"):
    if topic:
        st.info("Preparing your AI lesson...")

        try:
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=f"""
                Teach {topic} to {student_class} students
                following the {curriculum} curriculum in {subject}.

                Include:
                1. Simple explanation
                2. Important points
                3. Two easy examples
                4. Three practice questions with answers

                Follow the official {curriculum} syllabus for {student_class}.
                Use age-appropriate language and board-specific terminology.
                Explain concepts according to the selected curriculum.
                Do not invent textbook chapters or syllabus details.
                If exact textbook content is unavailable, clearly say so.
                """
            )
            st.subheader("📚 Your AI Lesson")
            st.markdown(response.text)

        except Exception as e:
            if "429" in str(e):
                st.warning(
                    "Our AI tutor has reached today's free usage limit. "
                    "Please try again later."
                )
            else:
                st.error(f"Something went wrong: {e}")

    else:
        st.warning("Please enter a topic first!")
