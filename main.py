from app.ui.streamlit_app import run_app
from app.core.logging import setup_logging
from app.core.config import settings
from agents import set_tracing_disabled

set_tracing_disabled(True)

if __name__ == "__main__":
    setup_logging(log_level=settings.LOG_LEVEL)
    run_app()