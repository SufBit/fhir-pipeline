from ollama import chat

response = chat(
    model="qwen3:0.6b",
    messages=[{"role": "user", "content": "In one sentence, what is FHIR?"}],
)
print(response.message.content)