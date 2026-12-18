from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from graph.chains.schemas import GradeDocuments

llm = ChatOpenAI(model="gpt-5.5", temperature=0)

structured_llm = llm.with_structured_output(GradeDocuments)

system_prompt = """
You are a grader assessing the relevance of a retrieved document
to a user's question.

If the document contains information relevant to the question,
return 'yes'.

Otherwise, return 'no'.

Do not consider whether the document is well-written.
Focus only on relevance.
"""

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        ("human", "User's question:\n{question}\n\n retreived document:\n{document}"),
    ]
)

retrieval_grader = prompt | structured_llm
