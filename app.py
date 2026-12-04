import json
import os
from typing import Any

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI, APIConnectionError, APIStatusError, RateLimitError, AuthenticationError

load_dotenv()

st.set_page_config(page_title="LLM Chat Studio", page_icon="💬", layout="centered")

DEFAULT_SYSTEM_PROMPT = (
    "You are a helpful, accurate, and friendly AI assistant. "
    "If you are unsure, say so. Keep answers clear and useful."
)

st.title("💬 LLM Chat Studio")
st.caption("A simple conversational AI application built with Python and the OpenAI API.")

with st.sidebar:
    st.header("⚙️ Settings")
    model = st.selectbox(
    "Model",
    ["openai/gpt-oss-20b"],
    index=0
   )
    temperature = st.slider("Creativity (temperature)", 0.0, 2.0, 0.7, 0.1)
    max_output_tokens = st.slider("Maximum output tokens", 100, 2000, 700, 100)
    system_prompt = st.text_area("Custom instructions", value=DEFAULT_SYSTEM_PROMPT, height=150)
    structured_json = st.checkbox("Request a JSON response", value=False)
    st.caption("Lower token limits can reduce latency and API cost.")
    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

api_key =  os.getenv("GROQ_API_KEY", "").strip()
# Streamlit Community Cloud stores deployment secrets in st.secrets.
if not api_key:
    try:
        api_key = str(st.secrets.get("GROQ_API_KEY", "")).strip()
    except Exception:
        api_key = ""

if not api_key:
    st.warning("Add your GROQ_API_KEY to a local .env file or your hosting provider's Secrets.")
    st.code("GROQ_API_KEY=your_api_key_here", language="bash")
    st.stop()

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous conversation.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Ask me anything...")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Send only the current conversation plus system instructions.
    api_messages = [{"role": "system", "content": system_prompt}]
    api_messages.extend(st.session_state.messages)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                request_options: dict[str, Any] = {}
                if structured_json:
                    request_options["response_format"] = {"type": "json_object"}
                    api_messages[0]["content"] += (
                        " Return a valid JSON object only. Do not wrap it in Markdown."
                    )

                response = client.chat.completions.create(
                    model=model,
                    messages=api_messages,
                    temperature=temperature,
                    max_tokens=max_output_tokens,
                    **request_options,
                )
                answer = response.choices[0].message.content or "(The model returned an empty response.)"
                if structured_json:
                    try:
                        parsed = json.loads(answer)
                        st.json(parsed)
                    except json.JSONDecodeError:
                        st.error("The model response was not valid JSON.")
                        st.code(answer)
                else:
                    st.markdown(answer)

                # Usage details help monitor token consumption and cost.
                usage = response.usage
                if usage:
                    st.caption(
                        f"Tokens — input: {usage.prompt_tokens} · "
                        f"output: {usage.completion_tokens} · total: {usage.total_tokens}"
                    )

                st.session_state.messages.append({"role": "assistant", "content": answer})

            except AuthenticationError:
                st.error("Authentication failed. Check that your API key is correct and active.")
            except RateLimitError as exc:
                st.error(f"OpenAI API error details: {exc}")
            except APIConnectionError:
                st.error("Could not connect to the API. Check your internet connection and try again.")
            except APIStatusError as exc:
                st.error(f"API returned an error (HTTP {exc.status_code}). Please try again.")
            except (ValueError, KeyError, IndexError, TypeError) as exc:
                st.error(f"Could not process the API response: {exc}")
            except Exception:
                st.error("An unexpected error occurred. Please try again.")
