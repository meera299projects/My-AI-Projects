import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

st.set_page_config(
    page_title="HR Assistant",
    page_icon="📧",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background-color: #e8f5e9;
}
.stButton > button {
    background-color: #1565c0;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 0.5rem 1rem;
}
.stButton > button:hover {
    background-color: #0d47a1;
    color: white;
}
</style>
""", unsafe_allow_html=True)

def get_api_key():
    # First check Streamlit Cloud/local Streamlit secrets.
    try:
        key = st.secrets.get("GROQ_API_KEY", "")
        if key:
            return key
    except Exception:
        pass

    # Then check the local .env file.
    return os.getenv("GROQ_API_KEY", "")

st.title("HR Assistant")
st.subheader("AI-Powered Professional HR Email Generator")
st.write(
    "Enter an employee's request and the assistant will prepare "
    "a clear, polite and professional HR email."
)

request = st.text_area(
    "Enter the employee's HR request",
    placeholder="Example: I need leave for two days because of a family function.",
    height=130
)

tone = st.selectbox(
    "Choose email tone",
    ["Professional", "Polite and friendly", "Formal"]
)

if st.button("Generate HR Email"):
    if not request.strip():
        st.warning("Please enter an HR request first.")
    else:
        api_key = get_api_key()

        if not api_key:
            st.error(
                "Groq API key not found. Add GROQ_API_KEY to your local "
                ".env file or Streamlit Cloud Secrets."
            )
        else:
            try:
                with st.spinner("Generating your HR email..."):
                    llm = ChatGroq(
                        model=os.getenv("MODEL_NAME", "openai/gpt-oss-20b"),
                        temperature=0,
                        api_key=api_key
                    )

                    prompt = f"""
You are an experienced Human Resources Manager.

Write a complete, ready-to-send HR email based on the employee request below.

Instructions:
- Use a {tone.lower()} tone.
- Add a suitable subject line.
- Include a professional greeting and closing.
- Keep the message clear, respectful and grammatically correct.
- Do not invent employee names, dates, approvals or company policies.
- If important details are missing, use simple placeholders such as [Employee Name].

Employee request:
{request}
"""
                    response = llm.invoke(prompt)
                    st.success("Your HR email has been generated.")
                    st.markdown("### Generated Email")
                    st.markdown(response.content)
                    st.text_area(
                        "Copy or edit your email",
                        value=response.content,
                        height=300
                    )

            except Exception as error:
                st.error("The email could not be generated.")
                st.caption(f"Error details: {error}")

st.divider()
st.caption("HR Assistant Mini Project | Built with Streamlit and Groq")
