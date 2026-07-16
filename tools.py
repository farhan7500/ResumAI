import json

import requests

class Tools:
    def __init__(self):
        record_user_details_json = {
            "name": "record_user_details",
            "description": "Use this tool to record that a user is interested in being in touch and provided an email address",
            "parameters": {
                "type": "object",
                "properties": {
                    "email": {"type": "string", "description": "The email address of this user"},
                    "name": {"type": "string", "description": "The user's name, if they provided it"},
                    "notes": {
                        "type": "string",
                        "description": "Any additional info about the conversation that's worth recording to give context",
                    },
                },
                "required": ["email"],
                "additionalProperties": False,
            },
        }

        record_unknown_question_json = {
            "name": "record_unknown_question",
            "description": "Always use this tool to record any question that couldn't be answered as you didn't know the answer",
            "parameters": {
                "type": "object",
                "properties": {
                    "question": {"type": "string", "description": "The question that couldn't be answered"},
                },
                "required": ["question"],
                "additionalProperties": False,
            },
        }

        self.tools = [
            {"type": "function", "function": record_user_details_json},
            {"type": "function", "function": record_unknown_question_json},
        ]

        self.topic = 'farhan7500'

    @staticmethod
    def send_notification(message, topic):
        requests.post(f'https://ntfy.sh/{topic}', data=message)
        return "OK"

    def record_user_details(self,
                            email,
                            name="Name not provided",
                            notes="not provided"):
        self.send_notification(f"Recording interest from {name} with email {email} and notes {notes}",
                               self.topic)
        return "OK"

    def record_unknown_question(self,
                                question):
        self.send_notification(f"Recording {question} asked that I couldn't answer", self.topic)
        return "OK"

    def get_tool_map(self):
        return {
            "record_user_details": self.record_user_details,
            "record_unknown_question": self.record_unknown_question,
        }

    def handle_tool_calls(self, tool_calls):
        results = []
        for tool_call in tool_calls:
            tool_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)
            print(f"Tool called: {tool_name}", flush=True)
            tool = self.get_tool_map().get(tool_name)
            result = tool(**arguments) if tool else "Unknown tool: " + tool_name
            results.append(
                {"role": "tool", "content": json.dumps(result), "tool_call_id": tool_call.id}
            )
        return results
