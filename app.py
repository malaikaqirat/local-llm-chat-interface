"""
Local LLM Chat Interface (Streamlit + Ollama)
Task 1 - Arch Technologies

Connects to a locally running Ollama server and lets the user
chat with the model through a simple Streamlit UI.

Run:
    1. Make sure Ollama is installed and running:  ollama serve
    2. Pull a model (once):                        ollama pull phi3
    3. Run this app:                                streamlit run app.py
"""

import requests
import streamlit as st

# ---------------------------------------------------------------
# CONFIG
# ---------------------------------------------------------------
OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "phi3"   # change to whatever model you've pulled, e.g. "llama3", "phi3"

st.set_page_config(page_title="Local LLM Chat", page_icon="🤖", layout="centered")

# ---------------------------------------------------------------
# SESSION STATE (conversation history)
# ---------------------------------------------------------------
if "history" not in st.session_state:
    st.session_state.history = []  # list of dicts: {"role": "user"/"assistant", "content": str}

# ---------------------------------------------------------------
# SIDEBAR - settings + reset
# ---------------------------------------------------------------
with st.sidebar:
    st.header("⚙️ Settings")
    model_name = st.text_input("Ollama model name", value=DEFAULT_MODEL)
    st.caption("Model must already be pulled via `ollama pull <model>`.")

    st.divider()
    st.header("🕘 Conversation History")
    if st.session_state.history:
        for i, msg in enumerate(st.session_state.history):
            role_icon = "🧑" if msg["role"] == "user" else "🤖"
            preview = msg["content"][:40] + ("..." if len(msg["content"]) > 40 else "")
            st.text(f"{role_icon} {preview}")
    else:
        st.caption("No messages yet.")

    st.divider()
    if st.button("🔄 Reset Conversation", use_container_width=True):
        st.session_state.history = []
        st.rerun()

# ---------------------------------------------------------------
# MAIN AREA
# ---------------------------------------------------------------
st.title("🤖 Local LLM Chat Interface")
st.caption("Powered by Ollama — running fully on your machine, no external API calls.")

# show full chat so far
for msg in st.session_state.history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------------------------------------------------------
# CALL OLLAMA API
# ---------------------------------------------------------------
def query_ollama(prompt: str, model: str) -> str:
    """Send prompt to local Ollama server and return the response text."""
    try:
        response = requests.post(
            OLLAMA_URL,
            json={"model": model, "prompt": prompt, "stream": False},
            timeout=120,
        )
        response.raise_for_status()
        data = response.json()
        return data.get("response", "⚠️ No response field in Ollama reply.")
    except requests.exceptions.ConnectionError:
        return ("⚠️ Could not connect to Ollama. Make sure it's running "
                "(`ollama serve`) on http://localhost:11434.")
    except requests.exceptions.Timeout:
        return "⚠️ Request timed out. The model may be taking too long to respond."
    except Exception as e:
        return f"⚠️ Error: {e}"

# ---------------------------------------------------------------
# CHAT INPUT
# ---------------------------------------------------------------
user_input = st.chat_input("Ask something...")

if user_input:
    # show + store user message
    st.session_state.history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # get + show assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply = query_ollama(user_input, model_name)
        st.markdown(reply)

    st.session_state.history.append({"role": "assistant", "content": reply})