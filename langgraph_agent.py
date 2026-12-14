import os
from typing import TypedDict

from langgraph.graph import StateGraph, END
from litellm import completion

from guardrails.input_guard import check_input
from guardrails.output_guard import check_output


class AgentState(TypedDict):
    input: str
    intent: str
    output: str


def classify(state: AgentState):
    user_input = state["input"].lower()

    if "order" in user_input and ("status" in user_input or "track" in user_input):
        intent = "order_status"
    else:
        intent = "general"

    return {"intent": intent}


def tool_call(state: AgentState):
    # Mock order-status tool for this onboarding exercise
    return {"output": "Your order is currently being processed."}


def respond(state: AgentState):
    response = completion(
        model="training-assistant",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful training assistant."
            },
            {
                "role": "user",
                "content": state["input"]
            }
        ],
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

    workflow.add_conditional_edges(
        "classify",
        lambda state: (
            "tool_call"
            if state["intent"] == "order_status"
            else "respond"
        ),
    )

    workflow.add_edge("tool_call", END)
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
        "output": "",
    })


if __name__ == "__main__":
    question = input("Ask the training assistant: ")
    result = run_agent(question)
    print(result["output"])