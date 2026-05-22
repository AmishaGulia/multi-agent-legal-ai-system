# from langchain_google_genai import ChatGoogleGenerativeAI
# from app.graph.state import LegalState
# from app.config.settings import GOOGLE_API_KEY


# # llm = ChatGoogleGenerativeAI(
# #     model="gemini-1.5-pro",
# #     google_api_key=GOOGLE_API_KEY,
# #     temperature=0.3
# # )
# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.0-flash",
#     google_api_key=GOOGLE_API_KEY,
#     temperature=0.3
# )

# def planner_agent(state: LegalState):
#     query = state["query"]

#     prompt = f"""
#     You are a legal planner agent.

#     Break the following legal query into tasks.

#     Query:
#     {query}

#     Return short bullet tasks.
#     """
#     response = llm.invoke(prompt)

#     tasks = response.content.split("\n")

#     return {
#         "tasks": tasks
#     }
from langchain_google_genai import ChatGoogleGenerativeAI
from app.graph.state import LegalState
from app.config.settings import GOOGLE_API_KEY


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY,
    temperature=0.3
)


def planner_agent(state: LegalState):
    query = state["query"]

    # prompt = f"""
    # # You are a legal planner agent.

    # # Break the following legal query into tasks.

    # # Query:
    # # {query}

    # # Return short bullet tasks.
    # # """
    prompt = f"""
       You are an expert Indian legal planner agent.

       Break the legal query into clear research and action tasks relevant to Indian law.

        Query:
        {query}

          Return only concise bullet points.
        """

    response = llm.invoke(prompt)

    tasks = response.content.split("\n")

    return {
        "tasks": tasks
    }