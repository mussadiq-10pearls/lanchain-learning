from pathlib import Path

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader
from langchain_core.documents import Document

load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)


def load_documents(directory: str):
    documents = []

    for file_path in Path(directory).glob("*.pdf"):
        reader = PdfReader(file_path)

        for page_number, page in enumerate(reader.pages):
            content = page.extract_text() or ""

            if content.strip():
                documents.append(
                    Document(
                        page_content=content,
                        metadata={"source": str(file_path), "page": page_number + 1},
                    )
                )
    return documents


def ingest_documents(directory: str):
    documents = load_documents(directory)

    if not documents:
        raise ValueError(f"No pdfs found at directory: {directory}")

    chunks = text_splitter.split_documents(documents)

    vector_store = Chroma(
        collection_name="agentic_rag",
        embedding_function=embeddings,
        persist_directory="./chroma_db",
    )

    vector_store.add_documents(chunks)

    print(f"Loaded {len(documents)} pages")
    print(f"Created {len(chunks)} chunks")
    print("Documents stored in ChromaDB")

    return vector_store


if __name__ == "__main__":
    # data_directory = Path(__file__).parent / "data"
    # vector = ingest_documents(str(data_directory))

    vector_store = Chroma(
        collection_name="agentic_rag",
        embedding_function=embeddings,
        persist_directory="./chroma_db",
    )

    retreiver = vector_store.as_retriever(search_kwargs={"k": 3})

    results = retreiver.invoke("What is the main topic of this document?")

    for index, document in enumerate(results, start=1):
        print(f"---result index {index}---")
        print(document.page_content)
        print(document.metadata)
