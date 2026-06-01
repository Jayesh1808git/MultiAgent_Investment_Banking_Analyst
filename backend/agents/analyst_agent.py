from backend.services.llm_services import llm


def financial_analyst_agent(state):

    query = state["query"]

    docs = state["retrieved_docs"]

    context = "\n\n".join([
        doc["text"]
        for doc in docs
    ])

    prompt = f"""
You are a senior financial analyst.

Analyze the company's financial condition.

Question:
{query}

Financial Documents:
{context}

Provide:
1. Key financial metrics
2. Growth trends
3. Business performance
4. Financial interpretation
"""

    response = llm.invoke(prompt)

    return {
        "analyst_report": response.content
    }