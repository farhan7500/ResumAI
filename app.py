from dotenv import load_dotenv
from openai import OpenAI

from prompt import get_system_prompt
from styles import CSS, JS, EXAMPLES
from tools import Tools
import gradio as gr

load_dotenv(override=True)

MODEL_NAME = "gpt-5.4-nano"

openai = OpenAI()

history = [
    {
        'role': 'system', 'content': get_system_prompt()
    }
]

system = [{"role": "system", "content": get_system_prompt()}]

def chat(message, history):
    messages = system + history + [{"role": "user", "content": message}]

    tools_obj = Tools()
    tools = tools_obj.tools

    client = OpenAI(
        # base_url='http://localhost:11434/v1',
        # api_key='dummy'
    )

    response = openai.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)


    while response.choices[0].finish_reason == "tool_calls":
        message = response.choices[0].message
        tool_calls = message.tool_calls
        results = tools_obj.handle_tool_calls(tool_calls)
        messages.append(message)
        messages.extend(results)
        response = openai.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
    return response.choices[0].message.content

if __name__ == "__main__":
    gr.ChatInterface(
        chat,
        examples=EXAMPLES,
        title="ResumAI - Farhan Nomani's digital self",
        description="Talk to my AI about my career",
        chatbot=gr.Chatbot(show_label=False),
    ).launch(css=CSS, js=JS, theme=gr.themes.Base())
