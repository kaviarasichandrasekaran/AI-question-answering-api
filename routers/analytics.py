from fastapi import APIRouter
from db_connection import (
    get_total_chats,
    get_questions_today,
    get_average_answer_length,
    get_longest_answer_length,
    get_most_frequent_questions,
    get_daily_question_trends,
    get_answer_length_distribution,
    get_average_response_times
)
router = APIRouter()

@router.get("/analytics/total-questions")
def total_questions():
    total = get_total_chats()

    return {
        "total_questions": total
    }
@router.get("/analytics/questions-today")
def questions_today():
    total = get_questions_today()

    return {
        "questions_today": total
    }
@router.get("/analytics/average-answer-length")
def average_answer_length():
    average = get_average_answer_length()

    return {
        "average_answer_length": average
    }
@router.get("/analytics/longest-answer-length")
def longest_answer_length():
    longest = get_longest_answer_length()

    return {
        "longest_answer_length": longest
    }
@router.get("/analytics/summary")
def analytics_summary():

    total = get_total_chats()
    today = get_questions_today()
    average = get_average_answer_length()
    longest = get_longest_answer_length()

    return {
        "total_questions": total,
        "questions_today": today,
        "average_answer_length": average,
        "longest_answer_length": longest
    }
@router.get("/analytics/most-frequent-questions")
def most_frequent_questions():
    records = get_most_frequent_questions()

    return [
        {
            "question": record[0],
            "times_asked": record[1]
        }
        for record in records
    ]
@router.get("/analytics/daily-trends")
def daily_question_trends():
    records = get_daily_question_trends()

    return [
        {
            "question_date": record[0],
            "total_questions": record[1]
        }
        for record in records
    ]
@router.get("/analytics/answer-length-distribution")
def answer_length_distribution():
    records = get_answer_length_distribution()

    return [
        {
            "answer_category": record[0],
            "total_answers": record[1]
        }
        for record in records
    ]
@router.get("/analytics/average-response-times")
def average_response_times():

    record = get_average_response_times()

    return {
        "average_generation_time": record[0],
        "average_response_time": record[1]
    }