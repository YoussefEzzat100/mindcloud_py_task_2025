
#Simple Python Chat Bot
# Saves your name when you enter it for the first time
# Can do addition and subtraction without any libraries
# Responds to basic predefined questions
# Replies with a default message if it doesn't know the answer


# Dictionary for predefined responses
knowledge_base = {
    "hi": "Hello! What's your name?",
    "hello": "Hi there! What's your name?",
    "how are you": "I'm doing great, thanks!",
    "bye": "Goodbye! Have a nice day!"
}

# Variable to store the user's name
user_name = None

while True:
    user_input = input("You: ").strip().lower()  # Read user input

    # Save the name if not saved yet
    if user_name is None and ("my name is" in user_input or "i am" in user_input):
        name = user_input.split()[-1]  # Take the last word as the name
        user_name = name.capitalize()
        print(f"Bot: Nice to meet you, {user_name}!")
        continue

    # Handle addition
    if "+" in user_input:
        num1, num2 = user_input.split("+")
        print(f"Bot: The answer is {int(num1) + int(num2)}")
        continue

    # Handle subtraction
    if "-" in user_input:
        num1, num2 = user_input.split("-")
        print(f"Bot: The answer is {int(num1) - int(num2)}")
        continue

    # If input is in knowledge base
    if user_input in knowledge_base:
        if user_name:
            print(f"Bot: {knowledge_base[user_input]} {user_name}!")
        else:
            print(f"Bot: {knowledge_base[user_input]}")
        continue

    # Exit command
    if user_input == "exit":
        print("Bot: Goodbye!")
        break

    # Unknown input
    print("Bot: I don't know the answer to that.")
