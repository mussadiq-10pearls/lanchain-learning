from dotenv import load_dotenv
from openai import OpenAI
from langchain_openai import ChatOpenAI

load_dotenv()

client = OpenAI()

ticket = """
Our development payment API is returning HTTP 500 errors.
Customers cannot complete payments.
"""

response = client.decisions.create(
    model="gpt-6-luna",
    input=ticket,
    questions=[
        {
            "type": "predicate",
            "name": "urgent",
            "instructions": "Is this a critical production issue?",
        },
        {
            "type": "choice",
            "name": "department",
            "instructions": "Which department should handle this ticket?",
            "choices": [
                {
                    "value": "engineering",
                    "description": "Technical issues and production failures.",
                },
                {
                    "value": "finance",
                    "description": "Billing and payment reconciliation.",
                },
                {"value": "support", "description": "General customer support."},
            ],
        },
        {
            "type": "score",
            "name": "severity",
            "instructions": "Evaluate the severity of this issue.",
            "levels": [
                {"label": "Low", "description": "Minor inconvenience."},
                {"label": "Medium", "description": "Some users affected."},
                {"label": "High", "description": "Major functionality affected."},
                {
                    "label": "Critical",
                    "description": "Production functionality unavailable.",
                },
            ],
        },
    ],
)

answers = {answer.name: answer for answer in response.answers}

urgent = answers["urgent"]
department = answers["department"]
severity = answers["severity"]

print("Urgency:", urgent.probability)
print("Department:", department.choice)
print("Severity:", severity.score)


answers = {answer.name: answer for answer in response.answers}

urgency = answers["urgent"].probability

if urgency >= 0.7:
    model_name = "gpt-4.1"
else:
    model_name = "gpt-4.1-mini"

print("Selected model:", model_name)

llm = ChatOpenAI(model=model_name, temperature=0)

result = llm.invoke(
    f"Analyze this support ticket and suggest troubleshooting steps:\n{ticket}"
)

print("\nModel response:")
print(result.content)

# print(response.model_dump_json(indent=2))
# for answer in response.answers:
#     print(f"\n{answer.name}:- {answer}")

# print("\nUsage:", response.usage)
