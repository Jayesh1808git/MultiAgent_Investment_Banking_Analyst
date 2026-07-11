import json

from backend.services.llm_services import (
    llm
)


def memory_extraction_agent(state):

    analyst_report = state.get(
        "analyst_report",
        ""
    )

    risk_report = state.get(
        "risk_report",
        ""
    )

    prompt = f"""
Extract structured memory.

Return JSON only.

Fields:

company
fiscal_year
summary
risks
strengths
recommendation

Analysis:
{analyst_report}

Risk:
{risk_report}
"""

    response = llm.invoke(prompt)

    try:

        memory = json.loads(
            response.content
        )

    except Exception:

        memory = {}

    return {
        "memory_record": memory
    }