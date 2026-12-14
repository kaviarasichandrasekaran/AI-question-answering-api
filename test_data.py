from datetime import date
from db_connection import get_chats_by_date

search_date = date(2026, 12, 13)

records = get_chats_by_date(search_date)

for record in records:
    print(record)