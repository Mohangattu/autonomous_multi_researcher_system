from config import llm

from prompt import (
    SUPERVISOR_PROMPT,
    RESEARCH_PROMPT,
    WRITER_PROMPT,
    REVIEWER_PROMPT
)

from registry import get_agent_descriptions

from models import (
    SupervisorDecision,
    ReviewResult
)

supervisor_llm = llm.with_structured_output(
    SupervisorDecision
)

reviewer_llm = llm.with_structured_output(
    ReviewResult
)

def supervisor_agent(state):

    messages = SUPERVISOR_PROMPT.invoke(
        {
            "agent_descriptions": get_agent_descriptions(),

            "question": state["question"],

            "research": state["research"],

            "draft": state["draft"],

            "review": state["review"],

            "quality_score": state["quality_score"],

            "approved": state["approved"],

            "iterations": state["iterations"],

            "history": state["history"]
        }
    )

    decision = supervisor_llm.invoke(messages)

    print("\n========== SUPERVISOR ==========")
    print("Reasoning:")
    print(decision.reasoning)
    print()
    print("Next Agent:", decision.next_agent)

    history = state["history"].copy()

    history.append(
        {
            "agent": "supervisor",
            "action": f"Selected {decision.next_agent}"
        }
    )

    return {
        "next_agent": decision.next_agent,

        "iterations": state["iterations"] + 1,

        "history": history
    }

def researcher_agent(state):

    messages = RESEARCH_PROMPT.invoke(
        {
            "question": state["question"],

            "research": state["research"],

            "review": state["review"],

            "history": state["history"]
        }
    )

    response = llm.invoke(messages)

    print("\n========== RESEARCHER ==========")
    print(response.content)

    history = state["history"].copy()

    history.append(
        {
            "agent": "researcher",
            "action": "Research updated"
        }
    )

    return {
        "research": response.content,

        "history": history
    }
    
def writer_agent(state):

    messages = WRITER_PROMPT.invoke(
        {
            "question": state["question"],

            "research": state["research"],

            "draft": state["draft"],

            "review": state["review"],

            "history": state["history"]
        }
    )

    response = llm.invoke(messages)

    print("\n========== WRITER ==========")
    print(response.content)

    history = state["history"].copy()

    history.append(
        {
            "agent": "writer",
            "action": "Draft updated"
        }
    )

    return {
        "draft": response.content,

        "history": history
    }
    
def reviewer_agent(state):

    messages = REVIEWER_PROMPT.invoke(
        {
            "question": state["question"],

            "research": state["research"],

            "draft": state["draft"],

            "history": state["history"]
        }
    )

    result = reviewer_llm.invoke(messages)

    print("\n========== REVIEWER ==========")
    print("Score:", result.score)
    print("Approved:", result.approved)
    print("Feedback:", result.feedback)

    history = state["history"].copy()

    history.append(
        {
            "agent": "reviewer",
            "action": f"Score {result.score}, approved={result.approved}"
        }
    )

    return {
        "review": result.feedback,

        "quality_score": result.score,

        "approved": result.approved,

        "history": history
    }

def supervisor_router(state):
    return state["next_agent"]
