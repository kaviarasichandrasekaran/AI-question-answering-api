from db_connection import search_chats

results = search_chats("api")

for record in results:
    print(record)