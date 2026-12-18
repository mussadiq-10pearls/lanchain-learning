from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOpenAI(
    model="gpt-4.1",
    temperature=0,
)


system_prompt = """
You are an assistant answering questions based on the provided context.

Use the context to answer the question.
If the context does not contain enough information, say so.
Do not make up information.

Context:
{context}
"""

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        ("human", "{question}"),
    ]
)

generation_chain = prompt | llm | StrOutputParser()
