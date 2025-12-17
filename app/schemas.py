from pydantic import BaseModel, Field
from typing import Literal


class JiraStoryInput(BaseModel):
    title: str = Field(
        ...,
        min_length=5,
        description="Concise Jira story title"
    )
    description: str = Field(
        ...,
        min_length=10,
        description="Detailed Jira story description"
    )
    story_points: Literal[1, 2, 3, 5, 8] = Field(
        ...,
        description="Story points (Fibonacci scale)"
    )


class Requirement(BaseModel):
    feature: str
    text: str
