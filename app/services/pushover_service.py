import requests
import logging
import time
from typing import Dict

from app.core.config import settings

logger = logging.getLogger(__name__)


class PushoverService:
    """Service for sending push notifications via Pushover.
    
    Sends notifications to the configured Pushover account when users ask
    questions outside the bot's scope.
    """
    
    # Cache to prevent duplicate notifications (message -> timestamp)
    _sent_cache: Dict[str, float] = {}
    _cache_ttl: int = 60  # seconds

    @classmethod
    def send(cls, message: str) -> str:
        """Send a push notification via Pushover.
        
        Args:
            message: The notification message to send.
            
        Returns:
            A status message indicating success or failure.
            Returns "Pushover is not configured" if credentials are missing.
            Returns "Notification sent successfully" on success.
            Returns error message on failure.
        """
        if not settings.PUSHOVER_TOKEN or not settings.PUSHOVER_USER:
            logger.warning("Pushover is not configured - notification not sent")
            return "Pushover is not configured"

        # Check if this message was recently sent (deduplication)
        current_time = time.time()
        if message in cls._sent_cache:
            last_sent = cls._sent_cache[message]
            if current_time - last_sent < cls._cache_ttl:
                logger.info(f"Duplicate notification prevented: {message[:50]}...")
                return "Notification already sent (duplicate prevented)"
        
        # Clean up old cache entries
        cls._sent_cache = {
            msg: ts for msg, ts in cls._sent_cache.items()
            if current_time - ts < cls._cache_ttl
        }

        try:
            response = requests.post(
                "https://api.pushover.net/1/messages.json",
                data={
                    "token": settings.PUSHOVER_TOKEN,
                    "user": settings.PUSHOVER_USER,
                    "message": message,
                },
                timeout=30,
            )
            response.raise_for_status()

            # Cache this message
            cls._sent_cache[message] = current_time
            
            logger.info(f"Pushover notification sent successfully: {message[:50]}...")
            return "Notification sent successfully"

        except requests.exceptions.Timeout:
            logger.error("Pushover API request timed out")
            return "Failed to send notification: Request timed out"
        except requests.exceptions.ConnectionError:
            logger.error("Failed to connect to Pushover API")
            return "Failed to send notification: Connection error"
        except requests.exceptions.HTTPError as e:
            logger.error(f"Pushover API returned error: {e.response.status_code} - {e.response.text}")
            return f"Failed to send notification: HTTP {e.response.status_code}"
        except Exception as e:
            logger.error(f"Unexpected error sending Pushover notification: {e}")
            return f"Failed to send notification: {str(e)}"
