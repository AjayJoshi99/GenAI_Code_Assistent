from fastapi import FastAPI

from api.rag_apis import router as rag_router

app = FastAPI()

@app.get("/")
async def home():
    return {"message": "Hello World"}

app.include_router(rag_router, prefix="/rag")


