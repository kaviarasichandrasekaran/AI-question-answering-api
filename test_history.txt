from db_connection import get_chat_history

records = get_chat_history()

for record in records:
    print(record)