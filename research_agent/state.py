from typing import TypedDict, Annotated
from pydantic import BaseModel, Field
import operator


class Source(BaseModel):
    url: str
    title: str
    content: str
    sub_question: str = ""


class SubQuestion(BaseModel):
    question: str = Field(description="A focused sub-question")
    rationale: str = Field(description="Why this question matters")


class ResearchPlan(BaseModel):
    sub_questions: list[SubQuestion] = Field(description="List of sub-questions to research")


class Critique(BaseModel):
    is_complete: bool = Field(description="Is the research complete and high quality?")
    gaps: list[str] = Field(description="Specific gaps or missing information")
    follow_up_questions: list[str] = Field(description="New questions to research to fill gaps")


class ResearchState(TypedDict):
    query: str
    sub_questions: list[str]
    sources: Annotated[list[Source], operator.add]
    synthesis: str
    critique: dict
    iteration: int
    final_report: str
