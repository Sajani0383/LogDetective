from llm_client import generate_response

messages = [
    {"role": "system", "content": "You are a helpful technical assistant."}
]

print("Welcome to LogDetective AI Assistant!")
print("Type 'exit' to stop.\n")

while True:
    question = input("You: ").strip()

    if question.lower() == "exit":
        print("Assistant: Goodbye!")
        break

    if not question:
        continue

    messages.append({"role": "user", "content": question})

    answer = generate_response(messages)

    if answer is None:
        messages.pop()
        print("Assistant: Sorry, something went wrong. Please try again.\n")
        continue

    messages.append({"role": "assistant", "content": answer})
    print("\nAssistant:", answer, "\n")