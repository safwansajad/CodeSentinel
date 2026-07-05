from pydantic import BaseModel, Field

from app.models.severity import Severity


class Finding(BaseModel):
    title: str = Field(
        ...,
        description="Short summary of the issue"
    )

    description: str = Field(
        ...,
        description="Detailed explanation of the issue"
    )

    file_path: str = Field(
        ...,
        description="File containing the issue"
    )

    line_number: int = Field(
        ...,
        ge=1,
        description="Line number where the issue occurs"
    )

    severity: Severity

    recommendation: str = Field(
        ...,
        description="Suggested fix"
    )

    confidence: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description="Confidence score between 0 and 1"
    )