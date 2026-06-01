from typing import TypedDict, List, Dict


class GraphState(TypedDict):

    query: str

    retrieved_docs: List[Dict]

    analyst_report: str

    risk_report: str

    verification_report: str

    final_response: str