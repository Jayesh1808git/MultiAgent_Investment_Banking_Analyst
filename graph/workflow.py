from langgraph.graph import StateGraph

from graph.state import GraphState

from backend.agents.router_agent import (
    router_agent
)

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
from backend.agents.retrieval_strategy_agent import (
    retrieval_strategy_agent
)



from backend.agents.final_agent import (
    final_agent
)

workflow = StateGraph(GraphState)

# -----------------------------
# ADD NODES
# -----------------------------

workflow.add_node(
    "router",
    router_agent
)

workflow.add_node(
    "retrieval",
    retrieval_agent
)
workflow.add_node(
    "retrieval_strategy",
    retrieval_strategy_agent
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

# -----------------------------
# ENTRY POINT
# -----------------------------

workflow.set_entry_point("router")

# -----------------------------
# ROUTER → RETRIEVAL
# -----------------------------

workflow.add_edge(
    "router",
    "retrieval_strategy"
)

workflow.add_edge(
    "retrieval_strategy",
    "retrieval"
)
def post_retrieval_route(state):

    route = state["route"]

    if route == "financial_analysis":

        return "analysis"

    elif route == "risk_analysis":

        return "risk"

    elif route == "verification":

        return "verification"

    else:

        return "analysis"
workflow.add_conditional_edges(
    "retrieval",
    post_retrieval_route,
    {
        "analysis": "analysis",
        "risk": "risk",
        "verification": "verification"
    }
)

# -----------------------------
# DOWNSTREAM FLOWS
# -----------------------------

workflow.add_edge(
    "analysis",
    "verification"
)

workflow.add_edge(
    "risk",
    "verification"
)

workflow.add_edge(
    "verification",
    "final"
)

# -----------------------------
# COMPILE
# -----------------------------

graph = workflow.compile()