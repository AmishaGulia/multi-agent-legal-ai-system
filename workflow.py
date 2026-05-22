from langgraph.graph import StateGraph
from app.graph.state import LegalState

from app.agents.planner_agent import planner_agent
from app.agents.retrieval_agent import retrieval_agent
from app.agents.analysis_agent import analysis_agent
from app.agents.strategy_agent import strategy_agent
from app.agents.reviewer_agent import reviewer_agent


workflow = StateGraph(LegalState)

workflow.add_node("planner", planner_agent)
workflow.add_node("retrieval", retrieval_agent)
workflow.add_node("analysis", analysis_agent)
workflow.add_node("strategy", strategy_agent)
workflow.add_node("reviewer", reviewer_agent)

workflow.set_entry_point("planner")
workflow.add_edge("planner", "retrieval")
workflow.add_edge("retrieval", "analysis")
workflow.add_edge("analysis", "strategy")
workflow.add_edge("strategy", "reviewer")

workflow.set_finish_point("reviewer")

app_graph = workflow.compile()

