import os
import streamlit as st
import google.generativeai as genai
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model=genai.GenerativeModel("gemini-2.5-flash")
st.header("AI code explainer(Explain like I'm 5)")
prompt=st.text_input("Enter your code:")
if st.button('explain code'):
    code_prompt = f"Explain the following code in simple terms: {prompt}"
    response = model.generate_content(code_prompt)
    st.write(response.text)