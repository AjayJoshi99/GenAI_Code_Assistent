from fastapi import FastAPI

from api.rag_apis import router as rag_router
from database.db_connectin import base
from database.db_connectin import engine

base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
async def home():
    return {"message": "Hello World"}

app.include_router(rag_router, prefix="/rag")


