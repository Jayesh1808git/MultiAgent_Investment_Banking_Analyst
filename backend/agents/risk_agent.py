from backend.services.llm_services import llm


def risk_agent(state):

    docs = state["retrieved_docs"][:3]

    context = "\n\n".join([
        doc["text"]
        for doc in docs
    ])

    prompt = f"""
You are a financial risk analyst.

Detect risks including:
- declining margins
- debt risks
- revenue decline
- fraud indicators
- concentration risks

Documents:
{context}

Provide concise risk assessment.
"""

    response = llm.invoke(prompt)

    return {
        "risk_report": response.content
    }