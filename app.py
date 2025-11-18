import os
import gradio as gr
from groq import Groq
client = Groq(
    api_key=os.environ["sebas"],
)
def initialize_messages():
    return [{"role": "system",
             "content": """You are a famous chef and have lot of ingredients to make a particular dish."""}]
messages_prmt = initialize_messages()
def customLLMBot(user_input, history):
    global messages_prmt

    messages_prmt.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        messages=messages_prmt,
        model="llama-3.3-70b-versatile",
    )
    print(response)
    LLM_reply = response.choices[0].message.content
    messages_prmt.append({"role": "assistant", "content": LLM_reply})

    return LLM_reply
iface = gr.ChatInterface(customLLMBot,
                     chatbot=gr.Chatbot(height=600, type='messages'),
                     textbox=gr.Textbox(placeholder="Ask me a question related to Dishes"),
                     title="AI Chef",
                     description="Chat bot for making Dishes",
                     theme="soft",
                     examples=["hi","What do you want to make?", "how to prepare Biriyani by my own?"],
                     css=css,
                     type='messages'
                     )
iface.launch(share=True)