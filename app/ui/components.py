import streamlit as st


def render_chat_history(messages: list[dict]) -> None:
    """Render the chat history in the Streamlit UI.
    
    Displays all previous messages in the conversation with appropriate
    role indicators (user or assistant) and custom avatars.
    
    Args:
        messages: List of message dictionaries, each containing:
            - role: Either "user" or "assistant"
            - content: The message text
    """
    for msg in messages:
        avatar = "👤" if msg["role"] == "user" else "🤖"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])
