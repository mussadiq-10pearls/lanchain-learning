from pydantic import BaseModel, Field
from typing import Literal


class GradeDocuments(BaseModel):
    """Determine whether the document is revelant to a question"""

    binary_score: Literal["yes", "no"] = Field(
        description="Whether the document is revelant to the question."
    )
