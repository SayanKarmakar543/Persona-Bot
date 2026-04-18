import pytest
from unittest.mock import MagicMock, patch, mock_open
from pathlib import Path


# --- FileService Tests ---

def test_read_text_success():
    from app.services.file_service import FileService
    
    with patch("pathlib.Path.exists", return_value=True):
        with patch("pathlib.Path.read_text", return_value="Test content"):
            result = FileService.read_text("test.txt")
            assert result == "Test content"


def test_read_text_file_not_found():
    from app.services.file_service import FileService
    
    with patch("pathlib.Path.exists", return_value=False):
        with pytest.raises(FileNotFoundError, match="Text file not found"):
            FileService.read_text("missing.txt")


def test_read_pdf_success():
    from app.services.file_service import FileService
    
    mock_page = MagicMock()
    mock_page.extract_text.return_value = "PDF content"
    mock_pdf = MagicMock()
    mock_pdf.pages = [mock_page]
    mock_pdf.__enter__ = MagicMock(return_value=mock_pdf)
    mock_pdf.__exit__ = MagicMock(return_value=False)
    
    with patch("pathlib.Path.exists", return_value=True):
        with patch("pdfplumber.open", return_value=mock_pdf):
            result = FileService.read_pdf("test.pdf")
            assert "PDF content" in result


def test_read_pdf_file_not_found():
    from app.services.file_service import FileService
    
    with patch("pathlib.Path.exists", return_value=False):
        with pytest.raises(FileNotFoundError, match="PDF file not found"):
            FileService.read_pdf("missing.pdf")


# --- ResumeService Tests ---

def test_get_resume_text():
    from app.services.resume_service import ResumeService
    
    with patch("app.services.file_service.FileService.read_pdf", return_value="Resume text"):
        result = ResumeService.get_resume_text()
        assert result == "Resume text"


def test_get_resume_summary_truncates():
    from app.services.resume_service import ResumeService
    from app.core.constants import RESUME_SUMMARY_MAX_LENGTH
    
    long_text = "A" * 5000
    with patch("app.services.file_service.FileService.read_pdf", return_value=long_text):
        result = ResumeService.get_resume_summary()
        assert len(result) == RESUME_SUMMARY_MAX_LENGTH


# --- ContactService Tests ---

def test_get_contact_info_returns_dict():
    from app.services.contact_service import ContactService
    
    result = ContactService.get_contact_info()
    assert isinstance(result, dict)
    assert "email" in result
    assert "linkedin" in result
    assert "github" in result


# --- PushoverService Tests ---

def test_pushover_send_success():
    from app.services.pushover_service import PushoverService
    
    # Clear cache before test
    PushoverService._sent_cache.clear()
    
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.raise_for_status = MagicMock()
    
    with patch("requests.post", return_value=mock_response):
        with patch("app.services.pushover_service.settings") as mock_settings:
            mock_settings.PUSHOVER_TOKEN = "test_token"
            mock_settings.PUSHOVER_USER = "test_user"
            
            result = PushoverService.send("Test message")
            assert "success" in result.lower()


def test_pushover_send_not_configured():
    from app.services.pushover_service import PushoverService
    
    with patch("app.services.pushover_service.settings") as mock_settings:
        mock_settings.PUSHOVER_TOKEN = None
        mock_settings.PUSHOVER_USER = None
        
        result = PushoverService.send("Test message")
        assert "not configured" in result.lower()


def test_pushover_send_timeout():
    from app.services.pushover_service import PushoverService
    import requests
    
    # Clear cache before test
    PushoverService._sent_cache.clear()
    
    with patch("requests.post", side_effect=requests.exceptions.Timeout):
        with patch("app.services.pushover_service.settings") as mock_settings:
            mock_settings.PUSHOVER_TOKEN = "test_token"
            mock_settings.PUSHOVER_USER = "test_user"
            
            result = PushoverService.send("Timeout test message")
            assert "timed out" in result.lower()


def test_pushover_send_connection_error():
    from app.services.pushover_service import PushoverService
    import requests
    
    # Clear cache before test
    PushoverService._sent_cache.clear()
    
    with patch("requests.post", side_effect=requests.exceptions.ConnectionError):
        with patch("app.services.pushover_service.settings") as mock_settings:
            mock_settings.PUSHOVER_TOKEN = "test_token"
            mock_settings.PUSHOVER_USER = "test_user"
            
            result = PushoverService.send("Connection error test message")
            assert "connection error" in result.lower()


# --- Config Tests ---

def test_settings_validates_llm_api_key():
    from pydantic import ValidationError
    
    with patch.dict("os.environ", {"LLM_API_KEY": "", "LLM_PROVIDER": "openai", "MODEL_NAME": "gpt-4o-mini"}):
        with pytest.raises(ValidationError, match="LLM_API_KEY is required"):
            from app.core.config import Settings
            Settings()


def test_settings_validates_llm_provider():
    from pydantic import ValidationError
    
    with patch.dict("os.environ", {"LLM_API_KEY": "test-key", "LLM_PROVIDER": "invalid-provider", "MODEL_NAME": "gpt-4o-mini"}):
        with pytest.raises(ValidationError, match="Invalid LLM_PROVIDER"):
            from app.core.config import Settings
            Settings()


def test_settings_validates_model_name():
    from pydantic import ValidationError
    
    with patch.dict("os.environ", {"LLM_API_KEY": "test-key", "LLM_PROVIDER": "openai", "MODEL_NAME": "invalid-model"}):
        with pytest.raises(ValidationError, match="Invalid MODEL_NAME"):
            from app.core.config import Settings
            Settings()


def test_settings_validates_log_level():
    from pydantic import ValidationError
    
    with patch.dict("os.environ", {"LLM_API_KEY": "test-key", "LLM_PROVIDER": "openai", "MODEL_NAME": "gpt-4o-mini", "LOG_LEVEL": "INVALID"}):
        with pytest.raises(ValidationError, match="Invalid LOG_LEVEL"):
            from app.core.config import Settings
            Settings()


# --- Constants Tests ---

def test_resume_summary_max_length_constant():
    from app.core.constants import RESUME_SUMMARY_MAX_LENGTH
    assert RESUME_SUMMARY_MAX_LENGTH == 2500


# --- Logging Tests ---

def test_setup_logging_creates_log_dir():
    from app.core.logging import setup_logging
    
    with patch("pathlib.Path.mkdir") as mock_mkdir:
        with patch("logging.basicConfig"):
            setup_logging()
            mock_mkdir.assert_called_once()


def test_get_logger_returns_logger():
    from app.core.logging import get_logger
    import logging
    
    logger = get_logger("test_module")
    assert isinstance(logger, logging.Logger)
    assert logger.name == "test_module"


# --- PromptBuilder Tests (if still used) ---

def test_prompt_builder_contains_name():
    from app.agents.prompt_builder import PromptBuilder
    
    prompt = PromptBuilder.build("Alice", "summary text", "resume text")
    assert "Alice" in prompt


def test_prompt_builder_contains_summary_and_resume():
    from app.agents.prompt_builder import PromptBuilder
    
    prompt = PromptBuilder.build("Alice", "my summary", "my resume")
    assert "my summary" in prompt
    assert "my resume" in prompt
