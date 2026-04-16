import streamlit as st


def initialize_session() -> None:
    """Initialize the Streamlit session state.
    
    Creates an empty messages list in session state if it doesn't exist.
    This list stores the conversation history.
    """
    if "messages" not in st.session_state:
        st.session_state.messages = []
