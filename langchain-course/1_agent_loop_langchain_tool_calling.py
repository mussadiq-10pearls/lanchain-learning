from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langchain.messages import HumanMessage, AIMessage, SystemMessage, ToolMessage
from langsmith import traceable

MAX_ITERATION = 10
MODEL = "qwen3:1.7b"

# tools (langchain @tool decorator)


@tool
def get_product_price(product: str) -> float:
    """Lookup the price of the given product"""
    print(f"   >> Executing the get_product_price('{product}')")
    prices = {"laptop": 10000, "headphones": 950, "keyboard": 400}
    return prices.get(product, 0)


@tool
def apply_discount(price: float, discount_tier: str) -> float:
    """Apply discount tier to the price and return the final price.
    Available tiers: bronze, silver, gold.
    """
    print(f"  >> Executing apply_discount({price}, {discount_tier})")
    discount_percentages = {"bronze": 5, "silver": 10, "gold": 12}
    discount = discount_percentages.get(discount_tier, 0)
    return round(price * (1 - discount / 100), 2)


# --- Agent loop ---


@traceable
def run_agent(question: str):
    tools = [get_product_price, apply_discount]
    tools_dict = {t.name: t for t in tools}

    llm = init_chat_model(f"ollama:{MODEL}", temperature=0)
    llm_with_tools = llm.bind_tools(tools)

    print(f"Question: {question}")
    print("=" * 60)

    messages = [
        SystemMessage(
            content=(
                "You are a helpful shopping assistant. "
                "You have access to a product catalog tool "
                "and a discount tool.\n\n"
                "STRICT RULES — you must follow these exactly:\n"
                "1. NEVER guess or assume any product price. "
                "You MUST call get_product_price first to get the real price.\n"
                "2. Only call apply_discount AFTER you have received "
                "a price from get_product_price. Pass the exact price "
                "returned by get_product_price — do NOT pass a made-up number.\n"
                "3. NEVER calculate discounts yourself using math. "
                "Always use the apply_discount tool.\n"
                "4. If the user does not specify a discount tier, "
                "ask them which tier to use — do NOT assume one."
            )
        ),
        HumanMessage(content=question),
    ]

    for interation in range(1, MAX_ITERATION + 1):
        print(f"\n---iteration {interation} ---")
        ai_message = llm_with_tools.invoke(messages)
        tool_calls = ai_message.tool_calls

        # if no tools calls, then final is the answer
        if not tool_calls:
            print(f"\n final answer: {ai_message.content}")
            return ai_message.content

        # process only the first tool call, force one tool per iteration

        tool_call = tool_calls[0]
        tool_name = tool_call.get("name")
        tool_args = tool_call.get("args")
        tool_call_id = tool_call.get("id")

        print(f"tool selected: {tool_name}, with args: {tool_args}")

        tool_to_use = tools_dict.get(tool_name)

        if tool_to_use is None:
            raise ValueError(f"No tool found named as {tool_name}")

        observation = tool_to_use.invoke(tool_args)

        print(f"[Tool result]: {observation}")

        messages.append(ai_message)

        messages.append(
            ToolMessage(content=str(observation), tool_call_id=tool_call_id)
        )

    print(f"Max iterations reach before getting the answer")
    return None


if __name__ == "__main__":
    result = run_agent(
        "what is the price of a headphones after applying a bronze discount"
    )
