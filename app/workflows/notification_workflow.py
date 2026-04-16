from app.services.pushover_service import PushoverService


async def trigger_notification(message: str) -> str:
    return PushoverService.send(message)
