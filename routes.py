from fastapi import APIRouter
from pydantic import BaseModel

from app.graph.workflow import app_graph


router = APIRouter()


class QueryRequest(BaseModel):
    query: str


@router.post("/legal-query")
def legal_query(request: QueryRequest):

    result = app_graph.invoke({
        "query": request.query,
        "tasks": [],
        "retrieved_docs": [],
        "analysis": "",
        "strategy": "",
        "review": "",
        "final_response": ""
    })

    return {
        "response": result["final_response"]
    }