import json
import logging
from app.services.contact_service import ContactService

logger = logging.getLogger(__name__)
contact_service = ContactService()

TOOL_REGISTRY = {
    "record_user_details": contact_service.record_user_details,
    "record_unknown_question": contact_service.record_unknown_question,
}


def handle_tool_calls(tool_calls):
    results = []

    for tool_call in tool_calls:
        tool_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)

        handler = TOOL_REGISTRY.get(tool_name)

        if not handler:
            logger.warning("Unknown tool called: %s", tool_name)
            continue

        try:
            result = handler(**arguments)
            results.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result.model_dump_json()
            })
        except Exception as e:
            logger.error("Tool '%s' failed: %s", tool_name, e)

    return results
