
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

st.write("Test your mathematics knowledge!")

with st.form("practice_quiz"):

    q1 = st.radio(
        "1. What is 5 + 3?",
        ["6", "8", "9", "10"],
        index=None
    )

    q2 = st.radio(
        "2. What is 4 × 6?",
        ["20", "22", "24", "26"],
        index=None
    )

    q3 = st.radio(
        "3. Solve: x + 5 = 12",
        ["5", "7", "8", "9"],
        index=None
    )

    submitted = st.form_submit_button("Submit Quiz")

if submitted:

    if None in [q1, q2, q3]:
        st.warning("Please answer all three questions!")

    else:
        score = 0

        if q1 == "8":
            score += 1

        if q2 == "24":
            score += 1

        if q3 == "7":
            score += 1

        st.success(f"Your score: {score}/3")

        if score == 3:
            st.balloons()
            st.write("Excellent! Perfect score! 🌟")
        elif score >= 1:
            st.write("Good effort! Keep practising! 👍")
        else:
            st.write("Don't give up! Try again! 💪")
