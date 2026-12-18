from dotenv import load_dotenv

load_dotenv()
from langchain_openai import ChatOpenAI

from schemas import AnswerQuestion, ReviseAnswer
from prompts import responder_prompt, revisor_prompt

llm = ChatOpenAI(model="gpt-4.1", temperature=0)

responder_chain = responder_prompt | llm.with_structured_output(AnswerQuestion)

revisor_chain = revisor_prompt | llm.with_structured_output(ReviseAnswer)
