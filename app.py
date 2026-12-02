import streamlit as st
from groq import Groq
st.set_page_config(page_title="AI_Interview_Assistent")
st.title("AI INTERVIEW ASSISTANT")
st.caption("created by krithik A")
role=st.selectbox("Job role",
["python developer","java developer","data analyst","full stack developer"])
key=st.secrets("GROQ_API_KEY")
client=Groq(api_key=key)
prompt="Generate 5 interview questions for the role of "+role
if st.button("Generate resoponse"):
  response=client.chat.completions.create(
   model="openai-gpt-oss-120b",
   message=[{"role":"system","content":"You are a 10 years experienced Technical interviewer"},
             {"role":"user","content":prompt}],
   temperature=0.7)
  output=response.choices[0].message.content
  st.write(output)
