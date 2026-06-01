def final_agent(state):

    final_response = f"""
FINANCIAL ANALYSIS
------------------
{state['analyst_report']}

RISK ANALYSIS
-------------
{state['risk_report']}

VERIFICATION
------------
{state['verification_report']}
"""

    return {
        "final_response": final_response
    }