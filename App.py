
import streamlit as st

st.set_page_config(
    page_title="Python Quiz",
    page_icon="📝"
)

st.title("Python Quiz Application")
st.write("Test your Python knowledge!")

questions = [
    {
        "question": "Which language are we learning?",
        "options": ["Java", "Python", "C++"],
        "answer": "Python"
    },
    {
        "question": "Which function displays output?",
        "options": ["input()", "print()", "type()"],
        "answer": "print()"
    },
    {
        "question": "Which keyword is used for conditions?",
        "options": ["if", "for", "def"],
        "answer": "if"
    },
    {
        "question": "Which symbol is used for comments?",
        "options": ["//", "#", "/*"],
        "answer": "#"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["int", "str", "bool"],
        "answer": "bool"
    }
]

with st.form("quiz_form"):
    answers = []

    for q in questions:
        choice = st.radio(
            q["question"],
            q["options"]
        )
        answers.append(choice)

    submitted = st.form_submit_button("Submit Quiz")

if submitted:
    score = 0

    for i, q in enumerate(questions):
        if answers[i] == q["answer"]:
            score += 1

    st.subheader("Your Quiz Result")
    st.success(
        f"Your Score: {score}/{len(questions)}"
    )

    percentage = score / len(questions) * 100
    st.write(f"Percentage: {percentage:.0f}%")

    if score == 5:
        st.balloons()
        st.write("Excellent! All answers are correct!")
    elif score >= 3:
        st.write("Good job! Keep practising.")
    else:
        st.write("Keep learning. You can improve!")
      
