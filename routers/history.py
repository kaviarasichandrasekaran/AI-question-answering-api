from fastapi import APIRouter, HTTPException
from schemas import QuestionRequest, ChatUpdateRequest
from db_connection import (
    get_chat_history,
    get_chat_by_id,
    delete_chat,
    update_chat,
    get_total_chats,
    search_chats,
    get_chats_by_date
)
from datetime import date
router = APIRouter()


@router.get("/history")
def retrieve_chat_history(
    limit: int = 10,
    page: int = 1,
    sort: str = "newest"
):
    if limit < 1 or page < 1:
        raise HTTPException(
            status_code=400,
            detail="Limit and page must be greater than 0"
        )

    if limit > 100:
        raise HTTPException(
            status_code=400,
            detail="Maximum limit allowed is 100"
        )
    if sort not in ["newest", "oldest"]:
        raise HTTPException(
            status_code=400,
            detail="Sort must be either 'newest' or 'oldest'"
        )

    offset = (page - 1) * limit
    sort_order = "DESC" if sort == "newest" else "ASC"
    records = get_chat_history(limit, offset,sort_order)
    total_records = get_total_chats()
    total_pages = (total_records + limit - 1) // limit

    history = []

    for record in records:
        chat = {
            "id": record[0],
            "question": record[1],
            "answer": record[2],
            "created_at": record[3]
        }

        history.append(chat)

    return {
    "total_records": total_records,
    "page": page,
    "limit": limit,
    "total_pages": total_pages,
    "data": history
}
@router.get("/history/search")
def search_chat_history(keyword: str):
    keyword = keyword.strip()

    if not keyword:
        raise HTTPException(
            status_code=400,
            detail="Search keyword cannot be empty"
        )

    records = search_chats(keyword)

    history = []

    for record in records:
        chat = {
            "id": record[0],
            "question": record[1],
            "answer": record[2],
            "created_at": record[3]
        }
        history.append(chat)

    return {
        "keyword": keyword,
        "total_results": len(history),
        "data": history
    }
@router.get("/history/by-date")
def filter_chats_by_date(search_date: date):

    records = get_chats_by_date(search_date)

    history = []

    for record in records:
        chat = {
            "id": record[0],
            "question": record[1],
            "answer": record[2],
            "created_at": record[3]
        }
        history.append(chat)

    return {
        "search_date": search_date,
        "total_results": len(history),
        "data": history
    }
@router.get("/history/{chat_id}")
def retrieve_single_chat(chat_id: int):
    record = get_chat_by_id(chat_id)

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Chat not found"
        )

    return {
        "id": record[0],
        "question": record[1],
        "answer": record[2],
        "created_at": record[3]
    }
@router.delete("/history/{chat_id}")
def remove_chat(chat_id: int):
    deleted_record = delete_chat(chat_id)

    if deleted_record is None:
        raise HTTPException(
            status_code=404,
            detail="Chat not found"
        )

    return {
        "message": "Chat deleted successfully",
        "deleted_id": deleted_record[0]
    }
@router.patch("/history/{chat_id}")
def edit_chat(chat_id: int, request: ChatUpdateRequest):

    if request.question is None and request.answer is None:
        raise HTTPException(
            status_code=400,
            detail="At least one field must be provided"
        )

    updated_record = update_chat(
        chat_id,
        request.question,
        request.answer
    )

    if updated_record is None:
        raise HTTPException(
            status_code=404,
            detail="Chat not found"
        )

    return {
        "message": "Chat updated successfully",
        "chat": {
            "id": updated_record[0],
            "question": updated_record[1],
            "answer": updated_record[2],
            "created_at": updated_record[3]
        }
    }
