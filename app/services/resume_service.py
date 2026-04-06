from pypdf import PdfReader
from app.config import settings

class ResumeService:
    def load_resume(self):
        try:
            reader = PdfReader(settings.RESUME_PATH)
            text = ""
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text
            return text
        except FileNotFoundError:
            raise FileNotFoundError(f"Resume PDF not found at: {settings.RESUME_PATH}")

    def load_summary(self):
        try:
            with open(settings.SUMMARY_PATH, "r", encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            raise FileNotFoundError(f"Summary file not found at: {settings.SUMMARY_PATH}")
