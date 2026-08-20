import streamlit as st
import json

st.set_page_config(
    page_title="🧠 AI Quiz Generator",
    page_icon="🧠",
    layout="wide"
)

# -----------------------------
# Load Questions
# -----------------------------
with open("question.json", "r", encoding="utf-8") as file:
    questions = json.load(file)

# -----------------------------
# Header
# -----------------------------
st.title("🧠 AI Quiz Generator")
st.caption("Test your knowledge with interactive quizzes.")

st.divider()

# -----------------------------
# Top Section
# -----------------------------
col1, col2 = st.columns([3, 1])

with col1:
    topic = st.selectbox(
        "📚 Select Topic",
        ["AI", "Python", "Computer"]
    )

with col2:
    st.metric("Available Topics", "3")

st.info("Choose a topic and click **Generate Quiz**.")

# -----------------------------
# Generate Quiz
# -----------------------------
if st.button("🚀 Generate Quiz", use_container_width=True):

    filtered_questions = [
        q for q in questions
        if q["topic"].lower() == topic.lower()
    ]

    if not filtered_questions:
        st.warning("⚠ No questions found.")
    else:
        st.session_state["quiz"] = filtered_questions
        st.session_state["submitted"] = False

# -----------------------------
# Quiz Section
# -----------------------------
if "quiz" in st.session_state:

    st.divider()

    st.header("📝 Quiz")

    total = len(st.session_state["quiz"])

    for i, q in enumerate(st.session_state["quiz"]):

        progress = (i + 1) / total

        with st.container(border=True):

            st.progress(progress)

            st.subheader(f"Question {i+1}")

            st.write(q["question"])

            st.radio(
                "Choose your answer",
                q["options"],
                key=f"answer_{i}"
            )

    st.divider()

    if st.button("✅ Submit Quiz", use_container_width=True):

        score = 0

        st.session_state["submitted"] = True

        st.header("📊 Quiz Result")

        for i, q in enumerate(st.session_state["quiz"]):

            answer = st.session_state[f"answer_{i}"]

            with st.container(border=True):

                st.write(f"### Question {i+1}")

                st.write(q["question"])

                if answer == q["answer"]:
                    score += 1
                    st.success("✅ Correct")
                else:
                    st.error("❌ Wrong")
                    st.info(f"Correct Answer: **{q['answer']}**")
                    st.caption(q["explanation"])

        percentage = score / total * 100

        st.divider()

        c1, c2, c3 = st.columns(3)

        c1.metric("Score", f"{score}/{total}")
        c2.metric("Percentage", f"{percentage:.0f}%")

        if percentage >= 80:
            grade = "A+"
        elif percentage >= 60:
            grade = "A"
        elif percentage >= 40:
            grade = "B"
        else:
            grade = "Need Practice"

        c3.metric("Grade", grade)

        st.progress(percentage / 100)

        if percentage >= 80:
            st.balloons()
            st.success("🎉 Outstanding! Excellent work!")
        elif percentage >= 60:
            st.success("👏 Good Job!")
        elif percentage >= 40:
            st.warning("🙂 Keep Practicing!")
        else:
            st.error("📚 Practice More and Try Again!")