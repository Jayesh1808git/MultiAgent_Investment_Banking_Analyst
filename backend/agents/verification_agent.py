from backend.services.llm_services import llm
import time


def verification_agent(state):
    start = time.time()

    analyst_report = state.get(
        "analyst_report",
        ""
    )

    risk_report = state.get(
        "risk_report",
        ""
    )

    docs = state["retrieved_docs"]

    context = "\n\n".join(
        doc["text"]
        for doc in docs
    )

    claims = []

    if analyst_report:
        claims.append(analyst_report)

    if risk_report:
        claims.append(risk_report)

    claims_text = "\n\n".join(claims)

    prompt = f"""
You are a verification agent.

Verify whether the following claims
are supported by the retrieved documents.

Claims:
{claims_text}

Documents:
{context}

Return:
1. Verified claims
2. Unsupported claims
3. Confidence level
"""

    response = llm.invoke(prompt)
    print(
        f"Verification Agent execution time: {time.time()-start:.2f}s"
    )

    return {
        "verification_report": response.content
    }