import gradio
from groq import Groq
client = Groq(
    api_key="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",
)
def initialize_messages():
    return [{"role": "system",
             "content": """You are a Mechanic and a clients car get breakdown.You have to provide some help and support a driver"""}]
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
iface = gradio.ChatInterface(customLLMBot,
                     chatbot=gradio.Chatbot(height=300),
                     textbox=gradio.Textbox(placeholder="Ask me a question related to Cars"),
                     title="Mechanic Chatbot",
                     description="Chat bot for mechanical assistance",
                     theme="soft",
                     examples=["hi","What is your Complaint", "how to repair them by our own"]
                     )
iface.launch(share=True)