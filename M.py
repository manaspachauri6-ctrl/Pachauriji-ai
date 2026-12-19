
import streamlit as st
from openai import OpenAI

# Page configuration
st.set_page_config(
    page_title="PachauriJi AI",
    page_icon="🤖",
    layout="centered"
)

# App title
st.title("🤖 PachauriJi AI")
st.caption("Powered by Ollama Cloud")

# Get Ollama API key from Streamlit Secrets
try:
    api_key = st.secrets["OLLAMA_API_KEY"]
except Exception:
    st.error("OLLAMA_API_KEY is missing. Add it in Streamlit Secrets.")
    st.stop()

# Connect to Ollama Cloud
client = OpenAI(
    base_url="https://ollama.com/v1",
    api_key=api_key
)

# Select AI model
model = "gemma4:31b"

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_prompt = st.chat_input("Ask me anything...")

if user_prompt:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_prompt
    })

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            try:
                response = client.chat.completions.create(
                    model=model,
                    messages=[
                        {
                            "role": "system",
                            "content": "You are PachauriJi AI, a helpful assistant. Give clear and easy-to-understand answers."
                        },
                        *st.session_state.messages
                    ],
                    temperature=0.7
                )

                answer = response.choices[0].message.content

                st.markdown(answer)

                # Save AI response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"API Error: {str(e)}")
              
