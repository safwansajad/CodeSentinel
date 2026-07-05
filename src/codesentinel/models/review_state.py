from typing import TypedDict

from app.models.finding import Finding


class ReviewState(TypedDict):
    files: dict[str, str]

    security_findings: list[Finding]

    performance_findings: list[Finding]

    style_findings: list[Finding]

    final_review: str