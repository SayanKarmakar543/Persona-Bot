from app.services.llm_service import LLMService
from app.tools.definitions import TOOLS
from app.tools.handlers import handle_tool_calls


class ChatAgent:
    def __init__(self, system_prompt: str):
        self.system_prompt = system_prompt
        self.llm = LLMService()

    def reply(self, message: str, history: list):
        messages = [
            {"role": "system", "content": self.system_prompt},
            *history,
            {"role": "user", "content": message},
        ]

        while True:
            response = self.llm.chat(messages=messages, tools=TOOLS)
            choice = response.choices[0]
            assistant_message = choice.message

            # Debugging logs (remove later if desired)
            print("Finish reason:", choice.finish_reason)
            print("Assistant message:", assistant_message)

            # Model wants to call one or more tools
            if choice.finish_reason == "tool_calls":
                messages.append(
                    {
                        "role": "assistant",
                        "content": assistant_message.content or "",
                        "tool_calls": assistant_message.tool_calls,
                    }
                )

                tool_results = handle_tool_calls(assistant_message.tool_calls)
                messages.extend(tool_results)

                # IMPORTANT:
                # Continue loop so model can generate final natural-language response
                continue

            # Final assistant response
            final_response = assistant_message.content

            if not final_response:
                return "Sorry, I could not generate a response. Please try again."

            return final_response