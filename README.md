# AI Personal Assistant – Multi-Tool AI Assistant

This is a personal AI assistant project built with Python, Streamlit, LangChain, and Groq. I created this project to explore how AI agents work and how they can use different tools to handle everyday tasks.

The assistant provides a simple chat interface where users can ask questions, get help with code, search for information, and prepare email drafts.

## Features

- **Code Assistant:** Helps understand code, find errors, debug issues, and improve code.
- **Web Search:** Helps find information online using the DuckDuckGo Instant Answer API.
- **Email Assistant:** Creates email drafts based on the recipient, purpose, key points, and tone.
- **AI Agent:** Uses LangChain to understand user requests and choose the right tool.
- **Chat History:** Keeps track of the conversation during a session.
- **Download Chat History:** Lets users download their conversations as a text file.
- **New Chat:** Allows users to clear the current conversation and start again.

## Technologies Used

- Python
- Streamlit
- LangChain
- Groq API
- DuckDuckGo Instant Answer API
- Requests
- Python-dotenv

## Project Structure

```text
AI-Personal-Assistant-Multi-Tool/
│
├── app.py
├── requirements.txt
├── .gitignore
└── .env
```

The `.env` file contains the API key and is kept locally. It is not uploaded to GitHub.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/AyushTripathi327/AI-Personal-Assistant-Multi-Tool.git
```

### 2. Open the project folder

```bash
cd AI-Personal-Assistant-Multi-Tool
```

### 3. Install the required packages

```bash
pip install -r requirements.txt
```

### 4. Add your Groq API key

Create a `.env` file in the project folder and add:

```env
GROQ_API_KEY=your_groq_api_key
```

### 5. Run the application

```bash
streamlit run app.py
```

## How It Works

The user enters a request through the chat interface. The LangChain agent processes the request and decides which tool can handle it. The selected tool performs the task, and the result is displayed in the chat.

## A Note About Email

The Email Assistant only prepares email drafts. It does not send emails automatically.

## Future Improvements

- Add more options for email writing styles.
- Improve web search functionality.
- Explore and integrate more useful tools.

## About Me

**Ayush Tripathi**

GitHub: [AyushTripathi327](https://github.com/AyushTripathi327)

---

This project is part of my learning journey with Python, LangChain, AI agents, and Generative AI.
