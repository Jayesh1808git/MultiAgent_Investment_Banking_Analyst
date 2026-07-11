from backend.services.llm_services import llm


def retrieval_strategy_agent(state):

    if "retrieval_type" in state and state["retrieval_type"]:
        return {
            "retrieval_type": state["retrieval_type"]
        }

    query = state["query"]

    prompt = f"""
Determine retrieval strategy.

Options:

vector
memory
hybrid

Query:
{query}

Return ONLY strategy.
"""

    response = llm.invoke(
        prompt
    )

    return {

        "retrieval_type":
        response.content.strip()

    }