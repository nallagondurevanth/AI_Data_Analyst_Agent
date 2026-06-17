
from agent import ask_agent


print("=" * 50)
print("AI Data Analyst Agent Started")
print("Type 'exit' to quit")
print("=" * 50)


while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    response = ask_agent(question)

    print("\nAI Agent:")
    print(response)