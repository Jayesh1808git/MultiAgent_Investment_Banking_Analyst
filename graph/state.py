from typing import TypedDict
from typing import List
from typing import Dict


class GraphState(TypedDict):

    query: str

    route: str

    retrieval_type: str

    retrieved_docs: List[Dict]

    memory_context: List[Dict]

    graph_context: List[Dict]

    analyst_report: str

    risk_report: str

    verification_report: str

    final_response: str