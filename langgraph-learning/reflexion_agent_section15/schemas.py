from pydantic import BaseModel, Field


class AnswerQuestion(BaseModel):
    answer: str = Field(description="The answer's to the user's question")
    reflection: str = Field(
        description="Critiuqe of the answer, indentify missing or weak information"
    )
    search_queries: list[str] = Field(
        description="Search queries to find the information to improve the answer"
    )


class ReviseAnswer(BaseModel):
    reflection: str = Field(
        description="Analyze what is wrong or missing in the previous answer"
    )

    answer: str = Field(description="The improved answer")
