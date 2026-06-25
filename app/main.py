from fastapi import FastAPI
from app.databese import init_db
from app.router.router import router as transactions_router


app = FastAPI()

init_db()

app.include_router(transactions_router)