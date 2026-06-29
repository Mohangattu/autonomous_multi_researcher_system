from langgraph.graph import (
    StateGraph,
    END
)

from state import TeamState

from agents import (
    supervisor_agent,
    researcher_agent,
    writer_agent,
    reviewer_agent,
    supervisor_router
)
builder =StateGraph(TeamState)

builder.add_node("supervisor",supervisor_agent)
builder.add_node("researcher",researcher_agent)
builder.add_node("writer",writer_agent)
builder.add_node("reviewer",reviewer_agent)

builder.set_entry_point("supervisor")
builder.add_conditional_edges(
    "supervisor",
    supervisor_router,
    {
        "researcher":"researcher",
        "writer":"writer",
        "reviewer":"reviewer",
        "finish":END
    }
)
builder.add_edge("researcher","supervisor")
builder.add_edge("writer","supervisor")
builder.add_edge("reviewer","supervisor")

graph = builder.compile()
