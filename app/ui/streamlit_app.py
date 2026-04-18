import asyncio
import logging
import streamlit as st

from app.core.config import settings
from app.ui.session_state import initialize_session
from app.ui.components import render_chat_history
from app.workflows.conversation_workflow import run_conversation

logger = logging.getLogger(__name__)


def apply_custom_css():
    """Apply custom CSS for better UI styling."""
    st.markdown("""
        <style>
        /* Main container styling */
        .main {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
        
        /* Chat message styling - Dark theme */
        .stChatMessage {
            background-color: rgba(30, 30, 45, 0.95) !important;
            border-radius: 15px;
            padding: 15px;
            margin: 10px 0;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        /* Chat message text color */
        .stChatMessage p, 
        .stChatMessage div,
        .stChatMessage span {
            color: #e0e0e0 !important;
        }
        
        /* User message - slightly different shade */
        [data-testid="stChatMessageContent"] {
            color: #f0f0f0 !important;
        }
        
        /* Title styling */
        h1 {
            color: white;
            text-align: center;
            font-weight: 700;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
            padding: 20px 0;
        }
        
        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
        }
        
        [data-testid="stSidebar"] h1, 
        [data-testid="stSidebar"] h2, 
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] li {
            color: white !important;
        }
        
        /* Input box styling */
        .stChatInputContainer {
            border-top: 2px solid rgba(255, 255, 255, 0.2);
            padding-top: 20px;
            background: rgba(30, 30, 45, 0.5);
        }
        
        /* Button styling */
        .stButton button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 10px;
            padding: 10px 20px;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        
        .stButton button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
        }
        
        /* Metrics styling */
        [data-testid="stMetricValue"] {
            color: white;
            font-size: 24px;
            font-weight: 700;
        }
        
        [data-testid="stMetricLabel"] {
            color: rgba(255, 255, 255, 0.9);
            font-size: 14px;
        }
        
        /* Info box styling */
        .info-box {
            background: rgba(255, 255, 255, 0.1);
            border-radius: 10px;
            padding: 15px;
            margin: 10px 0;
            border-left: 4px solid white;
        }
        
        /* Avatar styling */
        .stChatMessage [data-testid="chatAvatarIcon-user"] {
            background-color: #667eea;
        }
        
        .stChatMessage [data-testid="chatAvatarIcon-assistant"] {
            background-color: #764ba2;
        }
        
        /* Code blocks in messages */
        .stChatMessage code {
            background-color: rgba(0, 0, 0, 0.3);
            color: #ffa07a;
            padding: 2px 6px;
            border-radius: 4px;
        }
        
        /* Links in messages */
        .stChatMessage a {
            color: #64b5f6 !important;
            text-decoration: underline;
        }
        
        .stChatMessage a:hover {
            color: #90caf9 !important;
        }
        </style>
    """, unsafe_allow_html=True)


def render_sidebar():
    """Render an informative sidebar with bot information."""
    with st.sidebar:
        st.markdown("### 🤖 About This Bot")
        
        st.markdown(f"""
        <div class="info-box">
            <p>👋 Hi! I'm an AI assistant representing <strong>{settings.OWNER_NAME}</strong>.</p>
            <p>I can help you learn about their:</p>
            <ul>
                <li>💼 Work Experience</li>
                <li>🎓 Education</li>
                <li>🛠️ Skills & Technologies</li>
                <li>📂 Projects</li>
                <li>📧 Contact Information</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Statistics - Calculate from current session state
        user_messages = len([m for m in st.session_state.messages if m["role"] == "user"])
        bot_messages = len([m for m in st.session_state.messages if m["role"] == "assistant"])
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Your Messages", user_messages)
        with col2:
            st.metric("Bot Replies", bot_messages)
        
        st.markdown("---")
        
        # Quick tips
        st.markdown("### 💡 Quick Tips")
        st.markdown("""
        <div class="info-box">
            <p><strong>Try asking:</strong></p>
            <ul>
                <li>"What's your experience?"</li>
                <li>"What skills do you have?"</li>
                <li>"Tell me about your projects"</li>
                <li>"How can I contact you?"</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Clear chat button
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
        
        st.markdown("---")
        st.markdown(f"""
        <div style="text-align: center; color: rgba(255, 255, 255, 0.7); font-size: 12px;">
            <p>Powered by AI • Built with Streamlit</p>
            <p style="margin-top: 8px;">© {settings.OWNER_NAME} • All rights reserved</p>
        </div>
        """, unsafe_allow_html=True)


def render_welcome_message():
    """Render a welcome message when chat is empty."""
    if not st.session_state.messages:
        st.markdown(f"""
        <div style="text-align: center; padding: 50px 20px; color: white;">
            <h2>👋 Welcome!</h2>
            <p style="font-size: 18px; margin-top: 20px;">
                I'm here to answer your questions about <strong>{settings.OWNER_NAME}</strong>.
            </p>
            <p style="font-size: 16px; margin-top: 10px; opacity: 0.9;">
                Feel free to ask about work experience, skills, projects, or how to get in touch!
            </p>
        </div>
        """, unsafe_allow_html=True)


def run_app():
    """Run the Streamlit chat application.
    
    This is the main entry point for the Streamlit UI. It sets up the page,
    renders the chat interface, and handles user interactions.
    """
    st.set_page_config(
        page_title=f"Chat with {settings.OWNER_NAME}",
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Apply custom styling
    apply_custom_css()
    
    # Initialize session
    initialize_session()
    
    # Main title
    st.markdown(f"# 🤖 Chat with {settings.OWNER_NAME}")
    
    # Show welcome message if no messages
    render_welcome_message()
    
    # Render chat history
    render_chat_history(st.session_state.messages)

    # Chat input
    prompt = st.chat_input(f"💬 Ask me anything about {settings.OWNER_NAME}...")

    if prompt:
        logger.info(f"User message received: {prompt[:100]}...")
        
        st.session_state.messages.append({
            "role": "user",
            "content": prompt,
        })

        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)

        with st.chat_message("assistant", avatar="🤖"):
            placeholder = st.empty()
            placeholder.markdown("🤔 Thinking...")

            try:
                response = asyncio.run(run_conversation(prompt))
                placeholder.markdown(response)
                logger.info(f"Assistant response generated: {response[:100]}...")

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })
            except Exception as e:
                logger.error(f"Error generating response: {e}", exc_info=True)
                error_message = "❌ Sorry, I encountered an error. Please try again."
                placeholder.markdown(error_message)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })
    
    # Render sidebar AFTER processing messages so counts are updated
    render_sidebar()
