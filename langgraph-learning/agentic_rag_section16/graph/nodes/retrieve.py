from pathlib import Path
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from graph.state import GraphState

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

vector_store = Chroma(
    collection_name="agentic_rag",
    embedding_function=embeddings,
    persist_directory=str(Path(__file__).parents[3] / "chroma_db"),
)

retriever = vector_store.as_retriever(search_kwargs={"k": 4})


def retrieve(state: GraphState):
    documents = retriever.invoke(state["question"])

    print(f"Retrieved {len(documents)} documents")

    return {"documents": documents}
