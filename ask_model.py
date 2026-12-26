from ollama import chat

question = input("Your question: ")

response = chat(
    model="qwen3:8b",
    messages=[{"role": "user", "content": question}],
)

print(response.message.content)