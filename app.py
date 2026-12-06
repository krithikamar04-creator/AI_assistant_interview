import streamlit as st
from groq import Groq

# Page Configuration
st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🤖",
    layout="wide"
)
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #071426, #102B46);
    color: white;
}

h1, h2, h3, p, label {
    color: #FFFFFF !important;
}

.stButton > button {
    background-color: #00D4FF;
    color: #071426;
    border-radius: 10px;
    border: none;
    font-weight: bold;
    padding: 10px 25px;
}

.stButton > button:hover {
    background-color: #00A8CC;
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #0B1F35;
}

div[data-baseweb="select"] > div {
    background-color: #163653;
    color: white;
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)
# Sidebar - My Profile
with st.sidebar:
    st.title("My Portfolio")

    with st.expander("Tab 1 - My Profile", expanded=True):
        st.write("*Name:* Krithik A")
        st.write("*Year:* 3rd Year")
        st.write("*College:* Sethu Institute of Technology")

        st.markdown("### Self Introduction:")
        st.write(
            "I am a second-year B.Tech Artificial Intelligence "
            "and Data Science student interested in Python, "
            "Artificial Intelligence and Machine Learning. "
            "I enjoy developing innovative projects and "
            "improving my technical skills."
        )

    with st.expander("Tab 2 - Project Description", expanded=True):
        st.markdown("### AI Interview Assistant")
        st.write(
            "This project is an AI-powered interview assistant "
            "developed using Python, Streamlit and Groq API. "
            "It generates technical interview questions based "
            "on the selected job role and difficulty level."
        )

# Main Page
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by Krithik A")

st.divider()

# Job Role
role = st.selectbox(
    "Job role",
    [
        "Python developer",
        "Java developer",
        "Data Analyst",
        "Full stack developer"
    ]
)

# Difficulty
difficulty = st.selectbox(
    "Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)

# AI Model Selection
model_option = st.radio(
    "Select AI Model",
    [
        "OpenAI GPT-OSS 120B",
        "OpenAI GPT-OSS 20B",
        "Qwen 3.8 27B"
    ]
)

models = {
    "OpenAI GPT-OSS 120B": "openai/gpt-oss-120b",
    "OpenAI GPT-OSS 20B": "openai/gpt-oss-20b",
    "Qwen 3.8 27B": "qwen/qwen3.8-27b"
}

selected_model = models[model_option]

# Groq API
key = st.secrets["GROQ_API_KEY"]
client = Groq(api_key=key)

# Generate Button
if st.button("Generate Response"):
    prompt = f"""
    Generate exactly 5 technical interview questions
    for the job role: {role}.
    Difficulty level: {difficulty}.
    For each question provide:
    1. Interview question
    2. What the interviewer is looking for
    Present the questions in a professional format.
    """
    try:
        with st.spinner("Generating interview questions..."):
            response = client.chat.completions.create(
                model=selected_model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a technical interviewer with 10 years of experience."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7
            )
            output = response.choices[0].message.content
        st.success("Interview Questions Generated Successfully!")
        st.subheader(f"{role} - Interview Questions (5)")
        st.markdown(output)
    except Exception as e:
        st.error(f"Error: {e}")
