"""
Example 1:Explore Tokenization using tiktoken
"""
import tiktoken
from tiktoken import Encoding

text: str = "Предложение на русском языке плюс in English + auf Deutsch"

encoding: Encoding = tiktoken.encoding_for_model("gpt-4")  # "gpt-3.5-turbo"

tokens: list[int] = encoding.encode(text)
print(f"Encoded Tokens: {tokens}")

for token in tokens:
    decodedSingleByte: bytes = encoding.decode_single_token_bytes(token)
    print(f"Token: {token} - Byte: {decodedSingleByte}")
