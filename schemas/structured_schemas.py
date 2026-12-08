from typing import Literal

from pydantic import BaseModel, Field


class Task(BaseModel):
    domain: Literal["HR", "FINANCE", "IT"] = Field(
        description="Domain responsible for answering the query"
    )
    query: str = Field(
        min_length=3,
        description="Domain specific subquery"
    )


class PlannerOutput(BaseModel):
    mode: Literal["DIRECT", "RAG", "OFF_TOPIC"] = Field(
        description="Routing decision for the user question"
    )
    tasks: list[Task] = Field(
        default_factory=list,
        description="Generated tasks when mode is RAG"
    )


class RetrievalVerdict(BaseModel):
    verdict: Literal["RELEVANT", "IRRELEVANT"] = Field(
        description="Document relevance decision"
    )
    confidence: float = Field(
        ge=0,
        le=1,
        description="Confidence score between 0 and 1"
    )
    reason: str = Field(
        description="Reason for grading decision"
    )


class EvaluationResult(BaseModel):
    grounded: bool = Field(
        description="Whether answer is supported by evidence"
    )
    complete: bool = Field(
        description="Whether answer satisfies the question"
    )
    confidence: float = Field(
        ge=0,
        le=1,
        description="Confidence score between 0 and 1"
    )
    feedback: str = Field(
        description="Evaluation feedback"
    )