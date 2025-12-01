def chatbot_reply(user_input):
    user_input = user_input.lower()   # we wnat the input to be case insensitive no matter what

    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand."

# This is the main loop of the code
print("Chatbot: Type 'bye' to exit.")

while True:
    user = input("You: ")
    response = chatbot_reply(user)
    print("Chatbot:", response)

    if user.lower() == "bye":
        break
