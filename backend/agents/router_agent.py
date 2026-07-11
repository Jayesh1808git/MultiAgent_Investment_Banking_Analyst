from backend.services.llm_services import llm
import time

def router_agent(state):
    start = time.time()
    query = state["query"]

    prompt = f"""
You are a query classification agent.
Analyze the user query and determine both the routing category and the retrieval strategy.

Routing Categories:
1. financial_analysis
2. risk_analysis
3. verification
4. general_financial_query

Retrieval Strategies:
- vector (for general queries, risks, or specific lookups)
- memory (for queries relying on historical conversations/context)
- hybrid (for complex queries requiring both documents and memory context)

Query:
{query}

Format your output exactly as:
ROUTE: <category>
STRATEGY: <strategy>
"""

    response = llm.invoke(prompt)
    content = response.content.strip()

    route = "general_financial_query"
    retrieval_type = "vector"

    # Parse output
    for line in content.split("\n"):
        if line.startswith("ROUTE:"):
            route = line.replace("ROUTE:", "").strip()
        elif line.startswith("STRATEGY:"):
            retrieval_type = line.replace("STRATEGY:", "").strip()

    # Normalize values
    route = route.lower()
    if "financial_analysis" in route:
        route = "financial_analysis"
    elif "risk_analysis" in route:
        route = "risk_analysis"
    elif "verification" in route:
        route = "verification"
    else:
        route = "general_financial_query"

    retrieval_type = retrieval_type.lower()
    if "hybrid" in retrieval_type:
        retrieval_type = "hybrid"
    elif "memory" in retrieval_type:
        retrieval_type = "memory"
    else:
        retrieval_type = "vector"

    print(f"Router Agent: route={route}, strategy={retrieval_type}")
    print(f"Router Agent execution time: {time.time()-start:.2f}s")

    return {
        "route": route,
        "retrieval_type": retrieval_type
    }