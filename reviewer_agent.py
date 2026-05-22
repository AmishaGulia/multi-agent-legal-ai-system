# from langchain_google_genai import ChatGoogleGenerativeAI
# from app.graph.state import LegalState
# from app.config.settings import GOOGLE_API_KEY


# llm = ChatGoogleGenerativeAI(
#     model="gemini-1.5-pro",
#     google_api_key=GOOGLE_API_KEY,
#     temperature=0
# )


# def reviewer_agent(state: LegalState):
#     strategy = state["strategy"]

#     prompt = f"""
#     Review the following legal response.

#     Check:
#     - hallucinations
#     - unsupported claims
#     - missing risks
#     - inconsistencies

#     Response:
#     {strategy}
#     """

#     response = llm.invoke(prompt)

#     return {
#         "review": response.content,
#         "final_response": strategy + "\n\nReviewer Notes:\n" + response.content
#     }
from langchain_google_genai import ChatGoogleGenerativeAI
from app.graph.state import LegalState
from app.config.settings import GOOGLE_API_KEY


llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-pro",
    google_api_key=GOOGLE_API_KEY,
    temperature=0,
    max_retries=3
)


def reviewer_agent(state: LegalState):

    query = state.get("query", "")
    strategy = state.get("strategy", "").strip()

    if not strategy:
        return {
            "review": "No strategy generated.",
            "final_response": "Error: Empty strategy."
        }

    prompt = f"""
    You are a senior legal reviewer.

    USER QUERY:
    {query}

    GENERATED LEGAL RESPONSE:
    {strategy}

    Review the response carefully.

    Check:
    - Does the response answer the user's query?
    - Is the advice legally relevant?
    - Any hallucinations?
    - Unsupported legal claims?
    - Missing risks or warnings?
    - Inconsistencies?
    - Wrong assumptions?
    - Incorrect jurisdiction handling?

    Return:

    RELEVANCE: HIGH / MEDIUM / LOW
    APPROVED: YES / NO

    ISSUES:
    - ...

    IMPROVEMENTS:
    - ...

    CONFIDENCE SCORE:
    - X/10
    """

    response = llm.invoke(prompt)

    review_text = response.content

    final_response = f"""
LEGAL RESPONSE
--------------
{strategy}

REVIEWER ANALYSIS
-----------------
{review_text}
"""

    return {
        "review": review_text,
        "final_response": final_response
    }