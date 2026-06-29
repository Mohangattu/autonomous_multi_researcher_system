from dataclasses import dataclass

@dataclass
class AgentCard:
    name: str
    role: str
    goal: str
    capabilities: list[str]


researcher = AgentCard(
    name="researcher",
    role="Research Specialist",
    goal="Collect complete information.",
    capabilities=[
        "Research",
        "Find facts",
        "Expand knowledge"
    ]
)

writer = AgentCard(
    name="writer",
    role="Technical Writer",
    goal="Write high-quality answers.",
    capabilities=[
        "Write",
        "Rewrite",
        "Improve readability"
    ]
)

reviewer = AgentCard(
    name="reviewer",
    role="Quality Reviewer",
    goal="Evaluate the answer.",
    capabilities=[
        "Review",
        "Score quality",
        "Provide feedback"
    ]
)

AGENTS = [
    researcher,
    writer,
    reviewer
]

def get_agent_descriptions():

    description = ""

    for agent in AGENTS:

        description += f"""
Name: {agent.name}
Role: {agent.role}
Goal: {agent.goal}
Capabilities:
"""

        for capability in agent.capabilities:
            description += f"- {capability}\n"

        description += "\n"

    return description