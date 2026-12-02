import streamlit as st
from groq import Groq
st.set_page_config(page_title="AI_Interview_Assistent")
st.title("AI INTERVIEW ASSISTANT")
st.caption("created by Krithik A")

role = st.selectbox("Job role",["Python developer","Java developer","Data Analyst","Full stack developer"])

key = st.secrets["GROQ_API_KEY"]
Client = Groq(api_key = key)

prompt = "Generate 5 interview questions for the role of " + role

if st.button("Generate Responce"):
  response = Client.chat.completions.create(
    model = "openai/gpt-oss-120b",
    messages = [{"role" : "system",
                 "content" : "You are a 10 year experianced technical interviewer"},
                {"role" : "user","content" : prompt}],
    temperature=0.7)
  output = response.choices[0].message.content
  st.write(output)
