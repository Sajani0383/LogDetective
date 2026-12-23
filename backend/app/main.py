
from llm_client import generate_response

messages = [
    {
        "role": "system",
        "content": "You are a helpful technical assistant."
    }
]

print("Welcome to LogDetective AI Assistant!")
print("Type 'exit' to stop.\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        print("Assistant: Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": question
    })

    answer = generate_response(messages)

    messages.append({
        "role": "assistant",
        "content": answer
    })

    print("\nAssistant:", answer)
    print()
