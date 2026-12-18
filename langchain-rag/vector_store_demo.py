from pathlib import Path
from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_text_splitters import (
    CharacterTextSplitter,
    RecursiveCharacterTextSplitter,
)
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

file_path = Path("Documents/company-policy.txt")

content = file_path.read_text(encoding="utf-8")

document = Document(
    page_content=content,
    metadata={"source": str(file_path), "file_type": file_path.suffix},
)

# splitter = CharacterTextSplitter(separator="\n", chunk_size=100, chunk_overlap=20)
splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
chunks = splitter.split_documents([document])

# embedding
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

vector_store = InMemoryVectorStore(embeddings)

ids = vector_store.add_documents(chunks)

# semantic search
query = "Can unused annual leave be transferred to next year?"

results = vector_store.similarity_search(query=query, k=2)

print("Question: ", query)
for index, result in enumerate(results, start=1):
    print(f"Result {index}:")
    print(result.page_content)
