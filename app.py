import streamlit as st
import requests
import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_groq import ChatGroq


# ---------------- LOAD ENVIRONMENT ----------------

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="AI Personal Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Personal Assistant")
st.write("Your AI assistant powered by Groq, LangChain and AI tools.")


# ---------------- TOOL 1: CODE ASSISTANT ----------------

@tool
def code_assistant(code: str, task: str) -> str:
    """Explain code, identify bugs, debug errors and suggest improvements."""

    try:
        llm = ChatGroq(
            # model="llama-3.3-70b-versatile",
            model="openai/gpt-oss-20b",
            temperature=0,
            api_key=GROQ_API_KEY
        )

        prompt = f"""
        You are a helpful programming assistant.

        Task: {task}

        Code:
        {code}

        Explain the code or identify errors according to the user's request.
        Suggest improvements when needed.
        Provide corrected code if requested.
        Do not claim that you executed or tested the code.
        """

        response = llm.invoke(prompt)
        return str(response.content)

    except Exception as e:
        return f"Code Assistant Error: {e}"


# ---------------- TOOL 2: WEB SEARCH ----------------

@tool
def web_search(query: str) -> str:
    """Search the internet for current information and programming topics."""

    try:
        search_url = "https://api.duckduckgo.com/"

        response = requests.get(
            search_url,
            params={
                "q": query,
                "format": "json",
                "no_html": 1,
                "skip_disambig": 1
            },
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        results = []

        if data.get("AbstractText"):
            results.append(data["AbstractText"])

        for item in data.get("RelatedTopics", []):
            if isinstance(item, dict):
                if item.get("Text"):
                    results.append(item["Text"])

                for sub_item in item.get("Topics", []):
                    if sub_item.get("Text"):
                        results.append(sub_item["Text"])

        if not results:
            return "No useful search results found. Try a different query."

        return "\n\n".join(results[:5])

    except Exception as e:
        return f"Web Search Error: {e}"


# ---------------- TOOL 3: EMAIL ASSISTANT ----------------

@tool
def email_assistant(
    purpose: str,
    recipient: str,
    key_points: str,
    tone: str
) -> str:
    """Create professional email drafts. Does not send emails."""

    try:
        llm = ChatGroq(
            # model="llama-3.3-70b-versatile",
            model="openai/gpt-oss-20b",
            temperature=0,
            api_key=GROQ_API_KEY
        )

        prompt = f"""
        You are a professional email writing assistant.

        Purpose: {purpose}
        Recipient: {recipient}
        Key Points: {key_points}
        Tone: {tone}

        Write a natural and professional email.

        Include:
        1. Subject
        2. Greeting
        3. Email Body
        4. Professional Closing

        Do not invent facts.
        Only prepare an email draft.
        Never send emails.
        """

        response = llm.invoke(prompt)
        return str(response.content)

    except Exception as e:
        return f"Email Assistant Error: {e}"


# ---------------- INITIALIZE AI AGENT ----------------

@st.cache_resource
def load_agent():

    llm = ChatGroq(
        # model="llama-3.3-70b-versatile",
        model="openai/gpt-oss-20b",
        temperature=0,
        api_key=GROQ_API_KEY
    )

    agent = create_agent(
        model=llm,
        tools=[code_assistant, web_search, email_assistant],
        system_prompt=(
            "You are a helpful AI personal assistant. "

            "Use the code_assistant tool for code explanation, "
            "debugging, error analysis and code review. "

            "Use the web_search tool whenever a user asks "
            "for online information or latest updates. "

            "Use the email_assistant tool whenever a user asks "
            "to write professional emails or email replies. "

            "Ask for missing information when necessary. "
            "Never invent tool results. "
            "Never claim that code was executed or emails were sent. "
            "After using a tool, explain its result clearly."
        )
    )

    return agent


# ---------------- SESSION STATE ----------------

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "agent_messages" not in st.session_state:
    st.session_state.agent_messages = []


# ---------------- SIDEBAR ----------------

st.sidebar.title("Settings")

if st.sidebar.button("New Chat"):
    st.session_state.chat_history = []
    st.session_state.agent_messages = []
    st.rerun()
    
st.sidebar.markdown("---")
st.sidebar.write("**Available Tools**")
st.sidebar.write("💻 Code Assistant")
st.sidebar.write("🌐 Web Search")
st.sidebar.write("📧 Email Assistant")
st.sidebar.write("🤖 Groq AI Model")

# ---------------- DOWNLOAD CHAT HISTORY ----------------

if st.session_state.chat_history:

    chat_text = ""

    for item in st.session_state.chat_history:
        role = item["role"].capitalize()
        content = item["content"]

        chat_text += f"{role}:\n{content}\n\n"

    st.sidebar.download_button(
        label="Download Chat History",
        data=chat_text,
        file_name="chat_history.txt",
        mime="text/plain"
    )


# ---------------- DISPLAY CHAT HISTORY ----------------

for item in st.session_state.chat_history:

    with st.chat_message(item["role"]):
        st.markdown(item["content"])

        if item.get("tools"):
            with st.expander("View Tool Execution Results"):
                for tool_result in item["tools"]:
                    st.markdown(tool_result)


# ---------------- USER INPUT ----------------

user_input = st.chat_input("Ask your AI assistant anything...")

if user_input:

    # Display user message
    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                if not GROQ_API_KEY:
                    raise ValueError(
                        "GROQ_API_KEY not found. Please check your .env file."
                    )

                agent = load_agent()

                               # Run AI agent with conversation history
                result = agent.invoke({
                    "messages": (
                        st.session_state.agent_messages
                        + [{"role": "user", "content": user_input}]
                    )
                })
                # # Run AI agent with limited conversation history
                # result = agent.invoke({
                #   "messages": (
                #    st.session_state.agent_messages[-20:]
                #  + [{"role": "user", "content": user_input}]
                # )
                # })

                # Save conversation for future context
                st.session_state.agent_messages = result["messages"]

                tool_logs = []

                # Collect tool execution information
                for message in result["messages"]:

                    if getattr(message, "tool_calls", None):
                        for call in message.tool_calls:
                            tool_logs.append(
                                f"**Tool requested:** {call['name']}\n\n"
                                f"**Arguments:** `{call['args']}`"
                            )

                    if getattr(message, "type", "") == "tool":
                        tool_logs.append(
                            f"**{message.name} result:**\n\n"
                            f"```text\n{message.content}\n```"
                        )

                # Get final assistant answer
                final_message = result["messages"][-1]
                answer = final_message.content

                if isinstance(answer, list):
                    answer = "\n".join(
                        str(part.get("text", part))
                        if isinstance(part, dict)
                        else str(part)
                        for part in answer
                    )

                st.markdown(answer)

                # Display tool execution results
                if tool_logs:
                    with st.expander("View Tool Execution Results"):
                        for log in tool_logs:
                            st.markdown(log)

                # Save assistant response
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": answer,
                    "tools": tool_logs
                })

            except Exception as e:
                st.error(f"Error: {e}")
