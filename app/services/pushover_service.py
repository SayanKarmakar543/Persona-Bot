import logging
import requests
from app.config import settings

logger = logging.getLogger(__name__)

class PushoverService:
    def send(self, message: str):
        payload = {
            "user": settings.PUSHOVER_USER,
            "token": settings.PUSHOVER_TOKEN,
            "message": message
        }
        try:
            response = requests.post(settings.PUSHOVER_URL, data=payload, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            logger.error("Pushover notification failed: %s", e)
