from pathlib import Path
from langchain_core.documents import Document
from langchain_text_splitters import (
    CharacterTextSplitter,
    RecursiveCharacterTextSplitter,
)

file_path = Path("Documents/company-policy.txt")

content = file_path.read_text(encoding="utf-8")

document = Document(
    page_content=content,
    metadata={"source": str(file_path), "file_type": file_path.suffix},
)

# splitter = CharacterTextSplitter(separator="\n", chunk_size=100, chunk_overlap=20)
splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
chunks = splitter.split_documents([document])

print("original documents: 1")
print(f"total chunks: {len(chunks)}")

for index, chunk in enumerate(chunks):
    print(f"\nchunk {index+1}")
    print(f"{chunk.page_content}")
    print(f"Metadata: {chunk.metadata}")
