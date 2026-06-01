import streamlit as st

st.set_page_config(
    page_title="Hack2Hire AI Interviewer",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 Hack2Hire AI Interviewer")

st.write("AI Powered Mock Interview Platform")

# Resume Upload
resume = st.file_uploader(
    "📄 Upload Resume",
    type=["pdf", "docx", "txt"]
)

# Job Description
jd = st.text_area(
    "💼 Paste Job Description",
    height=150
)

# Generate Questions
if st.button("Generate Questions"):

    questions = [
        "Tell me about yourself",
        "Explain your main project",
        "What is Python?",
        "What are REST APIs?",
        "Why should we hire you?"
    ]

    st.session_state.questions = questions

# Display Questions
if "questions" in st.session_state:

    st.subheader("📝 Interview Questions")

    for i, q in enumerate(st.session_state.questions):

        st.write(f"### Q{i+1}: {q}")

        st.text_area(
            f"Answer {i+1}",
            key=f"ans{i}",
            height=100
        )

    if st.button("Evaluate"):

        score = 0

        answered = 0

        for i in range(len(st.session_state.questions)):

            ans = st.session_state.get(f"ans{i}", "")

            if ans.strip():

                answered += 1

                if len(ans) > 100:
                    score += 20

                elif len(ans) > 50:
                    score += 15

                elif len(ans) > 20:
                    score += 10

                else:
                    score += 5

        score = min(score, 100)

        st.divider()

        st.subheader("📊 Interview Evaluation")

        st.success(
            f"Interview Readiness Score: {score}/100"
        )

        st.write(f"Questions Answered: {answered}/5")

        # Candidate Status

        if score >= 80:

            st.success(
                "✅ Candidate Status: Strong Candidate"
            )

        elif score >= 50:

            st.warning(
                "⚠️ Candidate Status: Average Candidate"
            )

        else:

            st.error(
                "❌ Candidate Status: Needs Improvement"
            )

        st.subheader("💪 Strengths")

        if score >= 80:

            st.write("• Strong Communication")
            st.write("• Detailed Responses")
            st.write("• High Interview Readiness")

        elif score >= 50:

            st.write("• Good Participation")
            st.write("• Basic Understanding")
            st.write("• Moderate Readiness")

        else:

            st.write("• Attempted Interview")
            st.write("• Willingness To Participate")

        st.subheader("📉 Areas For Improvement")

        if score >= 80:

            st.write("• Advanced Technical Depth")
            st.write("• System Design Knowledge")

        elif score >= 50:

            st.write("• Technical Concepts")
            st.write("• Answer Depth")
            st.write("• Confidence")

        else:

            st.write("• Communication Skills")
            st.write("• Technical Fundamentals")
            st.write("• Problem Solving")

        st.subheader("🎯 Final Recommendation")

        if score >= 80:

            st.success(
                "Ready For Interviews"
            )

        elif score >= 50:

            st.warning(
                "Needs More Practice Before Interviews"
            )

        else:

            st.error(
                "Significant Preparation Required"
            )