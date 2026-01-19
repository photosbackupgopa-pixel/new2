from langchain_openai import ChatOpenAI
import os

key = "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"

print(f"Testing Key: {key[:10]}...")

try:
    llm = ChatOpenAI(
        model="openai/gpt-oss-120b",
        openai_api_key=key,
        openai_api_base="https://openrouter.ai/api/v1"
    )
    print("Invoking...")
    response = llm.invoke("Hello")
    print(f"Success: {response.content}")
except Exception as e:
    print(f"FAILED: {e}")
