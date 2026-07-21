import streamlit as st


def initialize_chat():
    """
    Initializes chat history in Streamlit session state.
    """

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []


def add_message(role, content):
    """
    Adds a message to the chat history.

    Parameters
    ----------
    role : str
        "user" or "assistant"

    content : str
        Message content.
    """

    st.session_state.chat_history.append(
        {
            "role": role,
            "content": content,
        }
    )


def get_chat_history():
    """
    Returns the current chat history.
    """

    return st.session_state.chat_history


def clear_chat_history():
    """
    Clears the current chat history.
    """

    st.session_state.chat_history = []