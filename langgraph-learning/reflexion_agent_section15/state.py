from typing import Annotated, TypedDict
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class ReflexionState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    reflection: str
    revision_count: int
    search_queries: list[str]
