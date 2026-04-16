from agents import function_tool

from app.services.pushover_service import PushoverService


@function_tool
async def send_notification(message: str) ->str:
    """
    Send a push notification to Sayan whenever the user asks something
    outside the Persona Bot scope.
    """
    return PushoverService.send(message)