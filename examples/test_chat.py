from services.llm_service import create_chat_session


chat = create_chat_session()

response1 = chat.send_message(
    "Explain KNN in two sentences."
)

print("Question 1:")
print(response1.text)

response2 = chat.send_message(
    "Give me a practical example of that algorithm."
)

print("\nQuestion 2:")
print(response2.text)