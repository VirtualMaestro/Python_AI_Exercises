import os
from openai import OpenAI
from openai.types.chat.chat_completion_message_param import ChatCompletionMessageParam
from dotenv import load_dotenv

load_dotenv()
api_key: str | None = os.getenv('OPENAI_API_KEY')
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in environment")

client = OpenAI(api_key = api_key)


def completeSentence(promptToAI: str) -> str | None:
    messages: list[ChatCompletionMessageParam] = [
        {"role": "user", "content": prompt}]

    aiResponse = client.chat.completions.create(
        model="gpt-4o",
        temperature=0,
        max_tokens=800,
        messages=messages
    )

    return aiResponse.choices[0].message.content


prompt: str = " Не кажи гоп поки "
response = completeSentence(prompt)

print(f"User: {prompt} - AI: {response}")
