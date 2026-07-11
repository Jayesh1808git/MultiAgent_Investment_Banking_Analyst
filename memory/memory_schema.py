from typing import TypedDict


class CompanyMemory(TypedDict):

    company: str

    fiscal_year: str

    summary: str

    risks: list[str]

    strengths: list[str]

    recommendation: str