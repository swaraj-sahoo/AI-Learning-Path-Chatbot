import streamlit as st

from validator import validate_topic
from ai_helper import generate_questions
from ai_helper import generate_roadmap


# Page Config
st.set_page_config(
    page_title="AI Learning Path Chatbot",
    page_icon="🤖",
    layout="centered"
)


# Title
st.title("🤖 AI Learning Path Chatbot")

st.markdown("### Personalized Learning Assistant")

st.write("Enter a topic and subtopic to test your knowledge.")


# User Input

topic = st.text_input(
    "📘 Enter Topic",
    placeholder="Example: Python"
)

subtopic = st.text_input(
    "📗 Enter Subtopic",
    placeholder="Example: loops"
)


# Session State
if "questions" not in st.session_state:
    st.session_state.questions = None

if "submitted" not in st.session_state:
    st.session_state.submitted = False


# Generate Quiz
if st.button("🚀 Generate Quiz"):

    if not topic or not subtopic:

        st.warning("Please enter both topic and subtopic")

    else:

        valid = validate_topic(topic, subtopic)

        if not valid:

            st.error("❌ Subtopic does not match the selected topic")

        else:

            with st.spinner("Generating AI Quiz..."):

                try:

                    questions = generate_questions(topic, subtopic)

                    st.session_state.questions = questions
                    st.session_state.submitted = False

                    st.success("✅ Quiz Generated Successfully")

                except Exception as e:

                    st.error(f"Error: {e}")


# Display Quiz

if st.session_state.questions:

    st.markdown("---")

    st.header("📝 Quiz")

    user_answers = []

    for i, q in enumerate(st.session_state.questions):

        st.subheader(f"Question {i+1}")

        answer = st.radio(
            q["question"],
            q["options"],
            key=f"question_{i}"
        )

        user_answers.append(answer)


    # Submit Quiz

    if st.button("✅ Submit Quiz"):

        score = 0
        weak_areas = []

        for i, q in enumerate(st.session_state.questions):

            if user_answers[i] == q["answer"]:
                score += 1
            else:
                weak_areas.append(q["question"])


        # Predict Level

        if score == 3:
            level = "Advanced"

        elif score == 2:
            level = "Intermediate"

        else:
            level = "Beginner"


        # Show Results

        st.markdown("---")

        st.header("📊 Performance Analysis")

        st.success(f"Your Score: {score}/3")

        st.info(f"Your Level: {level}")


        # Weak Areas

        st.subheader("⚠ Weak Areas")

        if weak_areas:

            for weak in weak_areas:
                st.write(f"• {weak}")

        else:
            st.write("Excellent performance")


        # Generate Roadmap

        with st.spinner("Generating Personalized Roadmap..."):

            roadmap = generate_roadmap(
                topic,
                subtopic,
                level,
                weak_areas
            )


        # Show Roadmap

        st.markdown("---")

        st.header("🛣 Personalized Learning Roadmap")

        st.write(roadmap)