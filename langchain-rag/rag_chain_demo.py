from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from dotenv import load_dotenv
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

load_dotenv()


def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


# read document
file_path = Path("Documents/company-policy.txt")
content = file_path.read_text(encoding="utf-8")

# create document
document = Document(
    page_content=content,
    metadata={
        "source": str(file_path),
        "file_type": file_path.suffix,
        "department": "HR",
    },
)

# splitting documents into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
chunks = text_splitter.split_documents([document])

# initiate embeddings
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

# vector store
vector_store = InMemoryVectorStore(embedding=embeddings)
vector_store.add_documents(chunks)

# create a retreiver
retriever = vector_store.as_retriever(
    search_kwargs={"k": 2, "filter": lambda doc: doc.metadata.get("department") == "HR"}
)

# generate prompt template
prompt = ChatPromptTemplate.from_template("""
You are a helpful company HR assistant.

Answer the question using only the provided context.
If the answer is not available in the context,
say that you don't have enough information.

Context:
{context}

Question:
{question}

Answer:
""")

# initialize model
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# build chain
rag_chain = (
    {
        "context": retriever | RunnableLambda(format_docs),
        "question": RunnablePassthrough(),
    }
    | prompt
    | llm
    | StrOutputParser()
)

question = "What is the company's remote working policy"
answer = rag_chain.invoke(question)

print(answer)
