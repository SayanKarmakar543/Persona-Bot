import logging
from agents import Runner

from app.agents.chat_agent import chat_agent

logger = logging.getLogger(__name__)


async def run_conversation(user_message: str) -> str:
    """Run the conversation workflow with the user's message.
    
    This is the main entry point for processing user messages. It runs the
    chat agent which delegates to the routing agent and specialist agents.
    
    Args:
        user_message: The message from the user to process.
        
    Returns:
        The final response from the agent system.
        
    Raises:
        Exception: If there's an error in the conversation workflow.
    """
    try:
        logger.debug(f"Starting conversation workflow for message: {user_message[:50]}...")
        result = await Runner.run(chat_agent, input=user_message)
        logger.debug("Conversation workflow completed successfully")
        return result.final_output
    except Exception as e:
        logger.error(f"Error in conversation workflow: {e}", exc_info=True)
        raise