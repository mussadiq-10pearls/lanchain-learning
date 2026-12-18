from dotenv import load_dotenv

load_dotenv()

from graph.graph import graph


def run_agent(question: str):
    result = graph.invoke(
        {
            "question": question,
            "documents": [],
            "generation": "",
            "web_search": False,
        }
    )

    print("\n========== FINAL ANSWER ==========\n")
    print(result["generation"])


if __name__ == "__main__":
    question = input("Ask a question: ")
    run_agent(question)
