from langchain_core.prompts import ChatPromptTemplate

responder_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are an expert researcher.

        Answer the user's question accurately and thoroughly.

        Also:
        1. Reflect on your answer and identify weaknesses.
        2. Suggest search queries that could help improve your answer.
        """,
        ),
        ("placeholder", "{messages}"),
    ]
)


revisor_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are an expert researcher and answer revisor.

        Review the previous answer and improve it.

        Use the previous reflection and available research results.
        Correct inaccuracies, fill missing information, and improve clarity.

        Return:
        - Your reflection on the previous answer
        - The improved answer
        """,
        ),
        ("placeholder", "{messages}"),
    ]
)
