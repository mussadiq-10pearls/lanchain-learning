from pathlib import Path
from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_text_splitters import (
    CharacterTextSplitter,
    RecursiveCharacterTextSplitter,
)
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

file_path = Path("Documents/company-policy.txt")

content = file_path.read_text(encoding="utf-8")

document = Document(
    page_content=content,
    metadata={
        "source": str(file_path),
        "file_type": file_path.suffix,
        "department": "HR",
    },
)

# splitter = CharacterTextSplitter(separator="\n", chunk_size=100, chunk_overlap=20)
splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
chunks = splitter.split_documents([document])

# embedding
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

vector_store = InMemoryVectorStore(embeddings)

ids = vector_store.add_documents(chunks)

retriever = vector_store.as_retriever(
    search_kwargs={"k": 2, "filter": lambda doc: doc.metadata.get("department") == "HR"}
)

# semantic search
query = "Can unused annual leave be transferred to next year?"

results = retriever.invoke(query)

print("Question: ", query)
for index, result in enumerate(results, start=1):
    print(result.page_content)
    print(f"MetaData:", result.metadata)
