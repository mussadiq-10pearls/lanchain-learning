import os
from pathlib import Path
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_pinecone import PineconeVectorStore
from dotenv import load_dotenv
from pinecone import Pinecone

load_dotenv()

os.environ["REQUESTS_CA_BUNDLE"] = r"C:\certs\zscaler-root.pem"
os.environ["SSL_CERT_FILE"] = r"C:\certs\zscaler-root.pem"

# vector store (pinecone)
# connect to pinecone
pc = Pinecone(
    api_key=os.environ["PINECONE_API_KEY"],
    ssl_ca_certs=r"C:\certs\zscaler-root.pem",
)

# connect to exisitng index
index = pc.Index(os.environ["PINECONE_INDEX"])

# embedding
embedding = OpenAIEmbeddings(model="text-embedding-3-small")

# initialize pinecone vector store
vector_store = PineconeVectorStore(index=index, embedding=embedding)
print("connected!")

# read file
file_path = Path("Documents/company-policy.txt")
content = file_path.read_text(encoding="utf-8")

# creating Documents
document = Document(
    page_content=content,
    metadata={
        "file-type": file_path.suffix,
        "source": str(file_path),
        "department": "HR",
    },
)

# splitting
splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
chunks = splitter.split_documents([document])
# generate predictable IDs
ids = [f"company-policy-{i}" for i in range(1, len(chunks))]

print(chunks, ids)

# Store documents in pinecone
vector_store.add_documents(documents=chunks, ids=ids)

print("Documents successfully stored!")

# results = vector_store.similarity_search(
#     query="How much maternity leave can an eligible employee take?",
#     k=2,
#     filter={"department": "HR"},
# )

# for result in results:
#     print(result.page_content)
#     print(result.metadata)
