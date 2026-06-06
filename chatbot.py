from datetime import datetime

responses = {
    "hello": "Hi there!",
    "how are you": "I am fine. Thanks for asking!",
    "your name": "My name is RuleBot.",
    "college": "I am a chatbot made by a CSE student.",
    "bye": "Goodbye!"
}

print("🤖 RuleBot Started!")
print("Type 'exit' to quit.")

while True:
    user_input = input("You: ").lower().strip()

    if user_input == "exit":
        print("Bot: Chat ended.")
        break

    elif user_input == "time":
        print("Bot:", datetime.now().strftime("%H:%M:%S"))

    elif user_input == "date":
        print("Bot:", datetime.now().strftime("%d-%m-%Y"))

    else:
        response = responses.get(
            user_input,
            "Sorry, I don't understand that."
        )
        print("Bot:", response)