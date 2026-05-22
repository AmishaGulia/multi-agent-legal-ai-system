from langchain_google_genai import ChatGoogleGenerativeAI
from app.graph.state import LegalState
from app.config.settings import GOOGLE_API_KEY


llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-pro",
    google_api_key=GOOGLE_API_KEY,
    temperature=0.3
)


def strategy_agent(state: LegalState):
    analysis = state["analysis"]

    prompt = f"""
    You are a legal strategy advisor.

    Based on this legal analysis:

    {analysis}

    Suggest:
    - legal actions
    - risks
    - precautions
    - recommended next steps
    """

    response = llm.invoke(prompt)

    return {
        "strategy": response.content
    }