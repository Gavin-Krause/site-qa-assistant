import ollama

MODEL = "llama3.2"   # change to the exact name from ollama list

response = ollama.chat(
    model=MODEL,
    messages=[{"role": "user", "content": "In one sentence, what is a Python list?"}],
)

print(response["message"]["content"])