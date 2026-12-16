
import streamlit as st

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

