import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

text = "Empoloyees receive 20 annual leave days per year."

vector = embeddings.embed_query(text)

print("Vector Dimensions:", len(vector))
print("First 10 values:", vector[:10])
