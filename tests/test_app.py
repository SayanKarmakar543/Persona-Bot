import json
import pytest
from unittest.mock import MagicMock, mock_open, patch
from app.agents.models import ToolResponse
from app.agents.prompt_builder import PromptBuilder
from app.services.contact_service import ContactService
from app.services.resume_service import ResumeService


# --- PromptBuilder ---

def test_prompt_builder_contains_name():
    prompt = PromptBuilder.build("Alice", "summary text", "resume text")
    assert "Alice" in prompt

def test_prompt_builder_contains_summary_and_resume():
    prompt = PromptBuilder.build("Alice", "my summary", "my resume")
    assert "my summary" in prompt
    assert "my resume" in prompt


# --- ResumeService ---

def test_load_summary_returns_content():
    with patch("builtins.open", mock_open(read_data="Summary content")):
        service = ResumeService()
        assert service.load_summary() == "Summary content"

def test_load_summary_raises_on_missing_file():
    with patch("builtins.open", side_effect=FileNotFoundError):
        service = ResumeService()
        with pytest.raises(FileNotFoundError):
            service.load_summary()

def test_load_resume_raises_on_missing_file():
    with patch("app.services.resume_service.PdfReader", side_effect=FileNotFoundError):
        service = ResumeService()
        with pytest.raises(FileNotFoundError):
            service.load_resume()

def test_load_resume_extracts_text():
    mock_page = MagicMock()
    mock_page.extract_text.return_value = "Page text"
    mock_reader = MagicMock()
    mock_reader.pages = [mock_page]
    with patch("app.services.resume_service.PdfReader", return_value=mock_reader):
        service = ResumeService()
        assert service.load_resume() == "Page text"


# --- ContactService ---

def test_record_user_details_returns_ok():
    service = ContactService()
    service.pushover = MagicMock()
    result = service.record_user_details(email="test@example.com", name="Bob")
    assert result == ToolResponse(status="ok")
    service.pushover.send.assert_called_once()

def test_record_unknown_question_returns_recorded():
    service = ContactService()
    service.pushover = MagicMock()
    result = service.record_unknown_question("What is your salary?")
    assert result == ToolResponse(status="recorded")
    service.pushover.send.assert_called_once()


# --- PushoverService ---

def test_pushover_send_success():
    from app.services.pushover_service import PushoverService
    mock_response = MagicMock()
    mock_response.json.return_value = {"status": 1}
    with patch("app.services.pushover_service.requests.post", return_value=mock_response):
        service = PushoverService()
        result = service.send("hello")
        assert result == {"status": 1}

def test_pushover_send_logs_on_failure(caplog):
    import requests
    from app.services.pushover_service import PushoverService
    with patch("app.services.pushover_service.requests.post", side_effect=requests.RequestException("timeout")):
        service = PushoverService()
        service.send("hello")  # should not raise
        assert "Pushover notification failed" in caplog.text


# --- handle_tool_calls ---

def test_handle_tool_calls_known_tool():
    from app.tools.handlers import handle_tool_calls
    tool_call = MagicMock()
    tool_call.function.name = "record_unknown_question"
    tool_call.function.arguments = json.dumps({"question": "test?"})
    tool_call.id = "call_1"

    with patch("app.tools.handlers.contact_service.record_unknown_question",
               return_value=ToolResponse(status="recorded")):
        results = handle_tool_calls([tool_call])
        assert len(results) == 1
        assert results[0]["role"] == "tool"
        assert "recorded" in results[0]["content"]

def test_handle_tool_calls_unknown_tool_skipped(caplog):
    from app.tools.handlers import handle_tool_calls
    tool_call = MagicMock()
    tool_call.function.name = "nonexistent_tool"
    tool_call.function.arguments = json.dumps({})
    tool_call.id = "call_2"

    results = handle_tool_calls([tool_call])
    assert results == []
    assert "Unknown tool called" in caplog.text


# --- ChatAgent ---

def test_chat_agent_returns_final_response():
    from app.agents.chat_agent import ChatAgent
    agent = ChatAgent("You are a helpful assistant.")
    agent.llm = MagicMock()

    mock_choice = MagicMock()
    mock_choice.finish_reason = "stop"
    mock_choice.message.content = "Hello!"
    mock_choice.message.tool_calls = None
    agent.llm.chat.return_value.choices = [mock_choice]

    response = agent.reply("Hi", [])
    assert response == "Hello!"

def test_chat_agent_returns_fallback_on_empty_response():
    from app.agents.chat_agent import ChatAgent
    agent = ChatAgent("You are a helpful assistant.")
    agent.llm = MagicMock()

    mock_choice = MagicMock()
    mock_choice.finish_reason = "stop"
    mock_choice.message.content = None
    agent.llm.chat.return_value.choices = [mock_choice]

    response = agent.reply("Hi", [])
    assert "could not generate" in response.lower()
