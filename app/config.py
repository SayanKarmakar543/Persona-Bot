from dotenv import load_dotenv
import os

load_dotenv(override=True)

class Settings:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GROQ_MODEL = "llama-3.3-70b-versatile"

    PUSHOVER_USER = os.getenv("PUSHOVER_USER")
    PUSHOVER_TOKEN = os.getenv("PUSHOVER_TOKEN")
    PUSHOVER_URL = "https://api.pushover.net/1/messages.json"

    RESUME_PATH = "data/Sayan-Resume.pdf"
    SUMMARY_PATH = "data/summary.txt"
    OWNER_NAME = os.getenv("OWNER_NAME", "Sayan Karmakar")

settings = Settings()
