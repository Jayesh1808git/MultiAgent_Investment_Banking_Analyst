def final_agent(state):


    sections = []

    if "analyst_report" in state:

        sections.append(
                    f"""
        FINANCIAL ANALYSIS
        ------------------
        {state['analyst_report']}
        """
                )

    if "risk_report" in state:

        sections.append(
            f"""
RISK ANALYSIS
-------------
{state['risk_report']}
"""
        )

    if "verification_report" in state:

        sections.append(
            f"""
VERIFICATION
------------
{state['verification_report']}
"""
        )

    return {
        "final_response": "\n".join(sections)
    }
