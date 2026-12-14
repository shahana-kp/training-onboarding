
from typing import TypedDict

from openai import OpenAI
from langgraph.graph import StateGraph, END

from guardrails.input_guard import check_input
from guardrails.output_guard import check_output


# Connect to the local LiteLLM proxy.
# LiteLLM will route requests to the approved company GenAI model.
client = OpenAI(
    base_url="http://localhost:4000",
    api_key="sk-local"
)

MODEL_NAME = "training-assistant"


class AgentState(TypedDict):
    input: str
    intent: str
    output: str


def classify(state: AgentState):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "Classify the user's input as exactly one of these: "
                    "order_status or general. Return only the category."
                )
            },
            {
                "role": "user",
                "content": state["input"]
            }
        ]
    )

    intent = response.choices[0].message.content.strip().lower()

    if "order_status" not in intent:
        intent = "general"
    else:
        intent = "order_status"

    return {"intent": intent}


def tool_call(state: AgentState):
    if "order_status" in state["intent"]:
        return {
            "output": "Mock tool result: Order #1234 is out for delivery."
        }

    return {"output": ""}


def respond(state: AgentState):
    if state["output"]:
        return {}

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful training assistant."
            },
            {
                "role": "user",
                "content": state["input"]
            }
        ]
    )

    answer = response.choices[0].message.content or ""

    is_safe, message = check_output(answer)

    if not is_safe:
        answer = "I cannot provide that response because it did not pass safety checks."

    return {"output": answer}


def build_agent():
    workflow = StateGraph(AgentState)

    workflow.add_node("classify", classify)
    workflow.add_node("tool_call", tool_call)
    workflow.add_node("respond", respond)

    workflow.set_entry_point("classify")

    workflow.add_edge("classify", "tool_call")
    workflow.add_edge("tool_call", "respond")
    workflow.add_edge("respond", END)

    return workflow.compile()


def run_agent(user_input: str):
    is_safe, message = check_input(user_input)

    if not is_safe:
        return {"output": message}

    agent = build_agent()

    return agent.invoke({
        "input": user_input,
        "intent": "",
        "output": ""
    })


if __name__ == "__main__":
    question = input("Ask the training assistant: ")
    result = run_agent(question)
    print(result["output"])
