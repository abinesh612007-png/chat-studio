# LLM Chat Studio

A beginner-friendly AI chat application built with Python, Streamlit, and the OpenAI API.

## Features

- Connects to an LLM through an authenticated API key.
- Keeps conversation history during the current browser session.
- Sends system, user, and assistant messages with their roles.
- Lets users customize system instructions.
- Offers model, temperature, output-token, and optional JSON response controls.
- Displays token usage returned by the API.
- Handles common authentication, rate-limit, connection, and API errors.
- Uses environment variables so secrets are not committed to GitHub.

## 1. Requirements

- Python 3.10 or newer
- A Groq API key (`GROQ_API_KEY`)
- Internet connection

## 2. Install and run locally

### Windows PowerShell

```powershell
cd llm_chat_application
py -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` in a text editor and replace the placeholder with your API key:

```text
GROQ_API_KEY=your_real_api_key
```

Do not share this key or upload `.env` to GitHub.

Run the application:

```powershell
streamlit run app.py
```

Your browser should open the local application.

### macOS / Linux

```bash
cd llm_chat_application
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add your API key
streamlit run app.py
```

## 3. How the application works

1. `python-dotenv` loads the API key from `.env`.
2. The OpenAI client connects to Groq (`https://api.groq.com/openai/v1`) and authenticates using `GROQ_API_KEY`.
3. Streamlit stores the conversation in `st.session_state`.
4. Each API request includes a system message and the conversation messages.
5. The selected model generates an answer.
6. Token usage is shown when the API returns usage information.

## 4. Project objectives covered

| Objective | Implementation |
|---|---|
| LLM API, authentication, environment variables | `OpenAI()` client and `.env` |
| Conversation and message roles | `st.session_state.messages`, system/user/assistant roles |
| Model parameters and token usage | Model selector, temperature, max output tokens, usage display |
| Structured response and error handling | Optional JSON response mode, JSON parsing, and explicit API exception handling |
| Basic API cost management | Output-token cap, token usage display, concise prompts |
| Chat application and UI | Streamlit chat input, chat bubbles, history, custom instructions |

## 5. Basic cost management

- Use a smaller, lower-priced model for routine tasks.
- Set a reasonable maximum output-token limit.
- Avoid sending unnecessary conversation history in production.
- Monitor token usage and spending in your API provider dashboard.
- Set usage limits/alerts where available.

Model prices can change. Check the provider's current pricing before estimating cost.

## 6. Deploy the live website

One straightforward option is Streamlit Community Cloud:

1. Push this project folder to a GitHub repository.
2. Sign in to Streamlit Community Cloud.
3. Create a new app and select your repository and `app.py`.
4. Open the app's **Secrets** settings.
5. Add:

```toml
GROQ_API_KEY = "your_real_api_key"
```

6. Deploy and test the public URL.

The app reads local environment variables and falls back to `st.secrets` on Streamlit Community Cloud. Never place a real API key in source code or a public repository.

## 7. Suggested manual tests

- Send a normal question and confirm an answer appears.
- Send a second question and confirm the earlier conversation remains visible.
- Change the custom instructions and test the response.
- Change the model or temperature and send another question.
- Click **Clear conversation** and confirm the history is removed.
- Temporarily use an invalid key only in a private local test to verify the authentication error message. Restore the valid key afterwards.

## 8. LinkedIn post

I built **LLM Chat Studio**, a conversational AI application using Python, Streamlit, and the OpenAI API.

What I implemented:
- API authentication using environment variables
- Conversation history and system/user/assistant message roles
- Custom instructions and model parameter controls
- Token-usage visibility and basic cost controls
- Error handling for authentication, quota, connection, and API failures

This project helped me understand how to connect an LLM API to a practical Python application and build a simple user-facing AI chat interface.

#Python #GenerativeAI #LLM #OpenAIAPI #Streamlit #AIProjects

(Add your deployed app and GitHub repository links before publishing.)

## 9. Before submission

- [ ] Add your own API key locally or in hosting secrets; do not commit it.
- [ ] Run the app and complete the manual tests.
- [ ] Push the project to GitHub.
- [ ] Deploy it and test the public URL.
- [ ] Replace the placeholders in your LinkedIn post with your real links.
- [ ] Submit the GitHub repository, live website, and LinkedIn post links.
