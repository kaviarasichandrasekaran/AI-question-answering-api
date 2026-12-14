from fastapi import APIRouter, HTTPException
from schemas import QuestionRequest
import logging
from db_connection import save_chat, update_response_time
from services.gemini_service import generate_answer
import time
router = APIRouter()

logger = logging.getLogger(__name__)




@router.post("/ask")
def ask_question(request: QuestionRequest):
    start_time = time.perf_counter()

    question = request.question.strip()

    if question == "":
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:
        answer, generation_time = generate_answer(question)

        if not answer:
            raise HTTPException(
                status_code=502,
                detail="AI service returned an empty response"
            )

        chat_id = save_chat(question, answer, generation_time)

        end_time = time.perf_counter()
        response_time = end_time - start_time

        update_response_time(chat_id, response_time)

        return {
            "chat_id": chat_id,
            "question": question,
            "answer": answer,
            "generation_time": round(generation_time, 3),
            "response_time": round(response_time, 3)
        }

    except HTTPException:
        raise

    except Exception:
        logger.exception("AI question processing failed")
        raise HTTPException(
            status_code=502,
            detail="AI service is temporarily unavailable. Please try again later."
        )