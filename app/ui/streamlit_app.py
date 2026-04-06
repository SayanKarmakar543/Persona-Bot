import streamlit as st
from app.agents.chat_agent import ChatAgent
from app.agents.prompt_builder import PromptBuilder
from app.services.resume_service import ResumeService
from app.config import settings

@st.cache_resource
def get_agent():
    resume_service = ResumeService()
    resume = resume_service.load_resume()
    summary = resume_service.load_summary()
    system_prompt = PromptBuilder.build(
        name=settings.OWNER_NAME,
        summary=summary,
        resume=resume,
    )
    return ChatAgent(system_prompt)

agent = get_agent()

st.title(f"Chat with {settings.OWNER_NAME}")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})

    response = agent.reply(prompt, st.session_state.messages[:-1])

    st.session_state.messages.append({"role": "assistant", "content": response})

    st.rerun()
