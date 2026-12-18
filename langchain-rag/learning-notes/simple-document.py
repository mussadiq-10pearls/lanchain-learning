from langchain_core.documents import Document

document = Document(
    page_content="Employees recieve 20 annual leave days per year.",
    metadata={"source": "company-policy.txt", "category": "annual-leave"},
)

print(document.page_content)
print(document.metadata)
