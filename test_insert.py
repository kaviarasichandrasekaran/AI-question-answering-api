from db_connection import save_chat
question = "What is an API?"
answer = "An API allows different software applications to communicate."

save_chat(question, answer)

print("Chat saved successfully!")