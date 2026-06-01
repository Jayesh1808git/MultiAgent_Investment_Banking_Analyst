from backend.services.llm_services import llm


def verification_agent(state):

    analyst_report = state["analyst_report"]

    docs = state["retrieved_docs"]

    context = "\n\n".join([
        doc["text"]
        for doc in docs
    ])

    prompt = f"""
You are a verification agent.

Verify whether the following claims
are supported by the retrieved documents.

Claims:
{analyst_report}

Documents:
{context}

Return:
- verified claims
- unsupported claims
- confidence assessment
"""

    response = llm.invoke(prompt)

    return {
        "verification_report": response.content
    }