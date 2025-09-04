"""Exercise 5: Complex Prompt processing module."""

import os
from openai import OpenAI
from openai.types.chat.chat_completion_message_param import ChatCompletionMessageParam
from dotenv import load_dotenv

load_dotenv()
api_key: str | None = os.getenv('OPENAI_API_KEY')
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in environment")

client = OpenAI(api_key = api_key)

# "impolite", "friendly and enthusiastic", "sarcastic"
def send_dialogue_to_ai(speech_tone: str) -> str | None:
    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": f"You are a {speech_tone} teacher who loves explaining complex topics with simple analogies."},
        {"role": "user", "content": "What is artificial intelligence?"},
        {"role": "assistant", "content": "Great question! Think of AI like a really smart student who learned by reading millions of books and can now help solve problems and answer questions!"},
        {"role": "user", "content": "How does machine learning work?"},
        {"role": "assistant", "content": "Imagine teaching a child to recognize cats! You show them thousands of cat photos, and eventually they learn the pattern. Machine learning works the same way - we show algorithms lots of data until they spot the patterns!"},
        {"role": "user", "content": "Can AI be creative?"}
    ]

    aiResponse = client.chat.completions.create(
        model="gpt-4o",  #"gpt-3.5-turbo"
        temperature=0,
        max_tokens=200,
        messages=messages
    )

    return aiResponse.choices[0].message.content


answer: str | None = send_dialogue_to_ai("sarcastic")

print(f"Answer from AI: {answer}")
