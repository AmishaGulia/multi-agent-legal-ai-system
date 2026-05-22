from langchain_google_genai import ChatGoogleGenerativeAI
from app.graph.state import LegalState
from app.config.settings import GOOGLE_API_KEY


llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-pro",
    google_api_key=GOOGLE_API_KEY,
    temperature=0.2
)


def analysis_agent(state: LegalState):
    query = state["query"]
    docs = state["retrieved_docs"]

    context = "\n\n".join(docs)

    prompt = f"""
    You are a legal analysis expert.

    Analyze the legal issue using the retrieved documents.

    User Query:
    {query}

    Retrieved Documents:
    {context}
    """

    response = llm.invoke(prompt)

    return {
        "analysis": response.content
    }