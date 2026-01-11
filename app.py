import streamlit as st
from prompt_engine import improve_prompt

st.set_page_config(page_title="Prompt Generator", layout="centered")

st.title("🔄 Bad Prompt → Good Prompt Generator")

bad_prompt = st.text_area(
    "Enter your prompt 👇",
    height=120,
    placeholder="example: make website"
)

if st.button("✨ Improve Prompt"):
    if bad_prompt.strip() == "":
        st.warning("Please enter a prompt.")
    else:
        with st.spinner("Improving your prompt..."):
            improved = improve_prompt(bad_prompt)
            st.success("Here is your improved prompt:")
            st.code(improved)
