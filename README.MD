# Local LLM Chat Interface (Streamlit + Ollama)

Simple Streamlit UI that talks to a locally running Ollama LLM.

## Setup

1. Install Ollama: https://ollama.com/download
1. Pull a model:
   
   ```
   ollama pull mistral
   ```
1. Start Ollama server (usually auto-starts, or run manually):
   
   ```
   ollama serve
   ```
1. Install Python deps:
   
   ```
   pip install -r requirements.txt
   ```
1. Run the app:
   
   ```
   streamlit run app.py
   ```

## Features

- Chat-style text input + response area
- Talks to Ollama’s local REST API (`http://localhost:11434/api/generate`)
- Conversation history shown in sidebar + main chat window
- Reset button to clear conversation
- Model name is configurable in sidebar (e.g. llama3, mistral, phi3)
- Handles connection errors gracefully (if Ollama isn’t running)

## Notes

- No external/cloud API calls — everything runs on localhost.
- Change `DEFAULT_MODEL` in `app.py` if you use a different model.