from fastapi import FastAPI
from routers.ask import router as ask_router
from routers.history import router as history_router
from routers.analytics import router as analytics_router


app = FastAPI()

app.include_router(ask_router)
app.include_router(history_router)
app.include_router(analytics_router)