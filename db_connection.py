import psycopg
from config import DATABASE_URL

def get_db_connection():
    connection = psycopg.connect(DATABASE_URL)
    return connection


def save_chat(question, answer, generation_time):
    connection = get_db_connection()
    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO chat_history
            (question, answer, generation_time)
            VALUES (%s, %s, %s)
            RETURNING id
            """,
            (question, answer, generation_time)
        )

        chat_id = cursor.fetchone()[0]
        connection.commit()

        return chat_id

    finally:
        cursor.close()
        connection.close()
def get_questions_today():
    connection = get_db_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            SELECT COUNT(*)
            FROM chat_history
            WHERE created_at::date = CURRENT_DATE
            """
        )
        total = cursor.fetchone()[0]
        return total
    finally:
        cursor.close()
        connection.close()
def get_chat_history(limit, offset,sort):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        query = f"""
              SELECT *
              FROM chat_history
              ORDER BY id {sort}
              LIMIT %s OFFSET %s
              """

        cursor.execute(query, (limit, offset))
        records = cursor.fetchall()

        return records

    finally:
        cursor.close()
        connection.close()
def get_average_answer_length():
    connection = get_db_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            SELECT AVG(LENGTH(answer))
            FROM chat_history
            """
        )
        average = cursor.fetchone()[0]
        return average
    finally:
        cursor.close()
        connection.close()
def get_chats_by_date(search_date):
    connection = get_db_connection()
    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM chat_history
            WHERE created_at::date = %s
            ORDER BY id DESC
            """,
            (search_date,)
        )

        records = cursor.fetchall()
        return records

    finally:
        cursor.close()
        connection.close()
def get_chat_by_id(chat_id):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM chat_history WHERE id = %s",
            (chat_id,)
        )

        record = cursor.fetchone()

        return record

    finally:
        cursor.close()
        connection.close()
def get_longest_answer_length():
    connection = get_db_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            SELECT MAX(LENGTH(answer))
            FROM chat_history
            """
        )
        longest = cursor.fetchone()[0]
        return longest
    finally:
        cursor.close()
        connection.close()
def delete_chat(chat_id):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM chat_history WHERE id = %s RETURNING id",
            (chat_id,)
        )

        deleted_record = cursor.fetchone()

        connection.commit()

        return deleted_record

    finally:
        cursor.close()
        connection.close()
def get_most_frequent_questions():
    connection = get_db_connection()
    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT question, COUNT(*) AS times_asked
            FROM chat_history
            GROUP BY question
            ORDER BY times_asked DESC
            """
        )

        records = cursor.fetchall()
        return records

    finally:
        cursor.close()
        connection.close()
def update_chat(chat_id, question=None, answer=None):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE chat_history
            SET question = COALESCE(%s, question),
                answer = COALESCE(%s, answer)
            WHERE id = %s
            RETURNING id, question, answer, created_at
            """,
            (question, answer, chat_id)
        )

        updated_record = cursor.fetchone()

        connection.commit()

        return updated_record

    finally:
        cursor.close()
        connection.close()

def get_total_chats():
    connection = get_db_connection()
    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM chat_history"
        )

        total = cursor.fetchone()[0]
        return total

    finally:
        cursor.close()
        connection.close()
def get_daily_question_trends():
    connection = get_db_connection()
    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT
                created_at::date AS question_date,
                COUNT(*) AS total_questions
            FROM chat_history
            GROUP BY created_at::date
            ORDER BY question_date DESC
            """
        )

        records = cursor.fetchall()
        return records

    finally:
        cursor.close()
        connection.close()
def get_answer_length_distribution():
    connection = get_db_connection()
    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT
                CASE
                    WHEN LENGTH(answer) <= 50 THEN 'Short'
                    WHEN LENGTH(answer) <= 200 THEN 'Medium'
                    ELSE 'Long'
                END AS answer_category,
                COUNT(*) AS total_answers
            FROM chat_history
            GROUP BY answer_category
            ORDER BY total_answers DESC
            """
        )

        records = cursor.fetchall()
        return records

    finally:
        cursor.close()
        connection.close()
def update_response_time(chat_id, response_time):
    connection = get_db_connection()
    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE chat_history
            SET response_time = %s
            WHERE id = %s
            """,
            (response_time, chat_id)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()
def get_average_response_times():
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT
                AVG(generation_time),
                AVG(response_time)
            FROM chat_history
            WHERE response_time IS NOT NULL
            """
        )

        record = cursor.fetchone()

        return record

    finally:
        cursor.close()
        connection.close()

def search_chats(keyword):
    connection = get_db_connection()
    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT *
            FROM chat_history
            WHERE question ILIKE %s
               OR answer ILIKE %s
            ORDER BY id DESC
            """,
            (f"%{keyword}%", f"%{keyword}%")
        )

        records = cursor.fetchall()
        return records

    finally:
        cursor.close()
        connection.close()
