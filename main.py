from fastapi import FastAPI
from app.api.routes import router


app = FastAPI(
    title="Multi-Agent Legal AI System"
)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Legal AI System Running"
    }