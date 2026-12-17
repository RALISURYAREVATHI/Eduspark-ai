
import streamlit as st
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

if level == "Easy":
    questions = [
        ("What is 5 + 3?", ["6", "8", "9", "10"], "8"),
        ("What is 10 - 4?", ["4", "5", "6", "7"], "6"),
        ("What is 3 × 4?", ["7", "12", "14", "16"], "12")
    ]

elif level == "Medium":
    questions = [
        ("Solve: x + 5 = 12", ["5", "6", "7", "8"], "7"),
        ("What is 15 × 4?", ["45", "50", "60", "65"], "60"),
        ("Solve: 2*x = 18", ["7", "8", "9", "10"], "9")
    ]

else:
    questions = [
        ("Solve: 3*x + 5 = 20", ["4", "5", "6", "7"], "5"),
        ("What is 12 squared?", ["124", "132", "144", "156"], "144"),
        ("Solve: 5*x - 10 = 30", ["6", "7", "8", "9"], "8")
    ]

with st.form("level_quiz"):
    answers = []

    for i, (question, options, correct) in enumerate(questions):
        answer = st.radio(
            f"{i+1}. {question}",
            options,
            index=None,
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


