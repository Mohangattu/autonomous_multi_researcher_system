from graph import graph

question = input("Enter your question: ")

initial_state = {
    "question": question,
    "research": "",
    "draft": "",
    "review": "",
    "quality_score": 0,
    "approved": False,
    "next_agent": "",
    "iterations": 0,
    "history": []
}

print("\n========== EXECUTING GRAPH ==========\n")

final_state = None

for state in graph.stream(
    initial_state,
    stream_mode="values"
):

    final_state = state

    print("\n--------------------------------")
    print("Iteration :", state["iterations"])
    print("Next Agent:", state["next_agent"])
    print("Approved  :", state["approved"])
    print("Score     :", state["quality_score"])
    print("--------------------------------")

print("\n========== FINAL ANSWER ==========\n")

print(final_state["draft"])

print("\n========== REVIEW ==========\n")

print(final_state["review"])

print("\n========== HISTORY ==========\n")

for step in final_state["history"]:
    print(step)