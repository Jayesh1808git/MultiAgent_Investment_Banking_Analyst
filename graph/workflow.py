from langgraph.graph import StateGraph

from graph.state import GraphState

from backend.agents.retrieval_agent import (
    retrieval_agent
)

from backend.agents.analyst_agent import (
    financial_analyst_agent
)

from backend.agents.risk_agent import (
    risk_agent
)

from backend.agents.verification_agent import (
    verification_agent
)

from backend.agents.final_agent import (
    final_agent
)

workflow = StateGraph(GraphState)

workflow.add_node(
    "retrieval",
    retrieval_agent
)

workflow.add_node(
    "analysis",
    financial_analyst_agent
)

workflow.add_node(
    "risk",
    risk_agent
)

workflow.add_node(
    "verification",
    verification_agent
)

workflow.add_node(
    "final",
    final_agent
)

workflow.set_entry_point("retrieval")

workflow.add_edge(
    "retrieval",
    "analysis"
)

workflow.add_edge(
    "analysis",
    "risk"
)

workflow.add_edge(
    "risk",
    "verification"
)

workflow.add_edge(
    "verification",
    "final"
)

graph = workflow.compile()