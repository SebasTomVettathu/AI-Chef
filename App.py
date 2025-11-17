import gradio
from groq import Groq
client = Groq(
    api_key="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",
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
iface = gradio.ChatInterface(customLLMBot,
                     chatbot=gradio.Chatbot(height=600, type='messages'),
                     textbox=gradio.Textbox(placeholder="Ask me a question related to Dishes"),
                     title="AI Chef",
                     description="Chat bot for making Dishes",
                     theme="soft",
                     examples=["hi","What do you want to make?", "how to prepare Biriyani by my own?"],
                     css=css,
                     type='messages'
                     )
css = """
.app, body {
    background-color: #087f23 !important;  /* Green background for overall page */
    color: white !important;               /* White text for overall page */
}

.gr-chatbot {
    background-color: red !important;    /* Main chat window background */
    border-radius: 12px !important;
}

.gr-textbox textarea {
    background-color: green !important;    /* Textbox background */
    color: black !important;               /* User typing text color */
}

.message.user {
    background-color: black !important;    /* User message bubble background */
}

.message.bot {
    background-color: black !important;    /* Bot message bubble background */
}
"""
iface.launch(share=True)