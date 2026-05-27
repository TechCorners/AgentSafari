from __future__ import annotations

from adk.agent_orchestrator import AgentOrchestrator
from adk.google_adk import GoogleADKClient
from adk.tool_registry import ToolRegistry
from agents import AGENTS
from tools import TOOLS
from workflows import WORKFLOWS
from agent_types import ExecutionContext


def choose_agent(workflow: str, user_goal: str, user_reason: str) -> str:
    agents = [agent for agent in AGENTS]
    if not agents:
        raise RuntimeError("No agents are registered.")

    candidates = []
    for agent in agents:
        score = 0
        if workflow in agent.workflows:
            score += 2
        if workflow.replace("-workflow", "") in agent.role.lower():
            score += 1
        if any(keyword in user_goal.lower() or keyword in user_reason.lower() for keyword in ["discover", "research", "opportunity", "launch", "growth", "prototype", "requirements", "prioritiz"]):
            score += 1
        candidates.append((score, agent))

    candidates.sort(key=lambda item: item[0], reverse=True)
    best_score = candidates[0][0]
    best_agents = [agent for score, agent in candidates if score == best_score and score > 0]

    if len(best_agents) == 1:
        selected = best_agents[0]
        print(f"Auto-selected {selected.name} based on workflow and user intent.")
        return selected.id

    if len(agents) == 1:
        return agents[0].id

    print("Choose an agent:")
    for index, agent in enumerate(agents, start=1):
        print(f"  {index}. {agent.name} — {agent.role}")

    choice = input("Enter the agent number: ").strip()
    if not choice.isdigit() or int(choice) < 1 or int(choice) > len(agents):
        raise SystemExit("Invalid selection. Exiting.")
    return agents[int(choice) - 1].id


def choose_workflow() -> str:
    print("\nWhat do you want Product Octopus to help you with today?")
    for index, workflow in enumerate(WORKFLOWS.keys(), start=1):
        friendly_name = workflow.replace("-", " ").replace("workflow", "").strip().title()
        print(f"  {index}. {friendly_name}")

    choice = input("Enter the workflow number: ").strip()
    if not choice.isdigit() or int(choice) < 1 or int(choice) > len(WORKFLOWS):
        raise SystemExit("Invalid workflow selection. Exiting.")
    return list(WORKFLOWS.keys())[int(choice) - 1]


def main() -> None:
    registry = ToolRegistry()
    for tool in TOOLS:
        registry.register(tool)

    llm_client = GoogleADKClient()
    orchestrator = AgentOrchestrator(llm_client, registry)

    selected_workflow = choose_workflow()
    user_goal = input("\nTell me what you want to do: ").strip()
    user_reason = input("Why do you want to do this? ").strip()

    selected_agent_id = choose_agent(selected_workflow, user_goal, user_reason)
    product_manager = next((agent for agent in AGENTS if agent.id == selected_agent_id), None)
    if product_manager is None:
        raise RuntimeError("Selected agent not found.")

    print(f"\nStarting conversation with {product_manager.name}...\n")

    prompt = (
        f"Workflow: {selected_workflow}\n"
        f"Goal: {user_goal}\n"
        f"Reason: {user_reason}\n"
    )

    context = ExecutionContext(
        prompt=prompt,
        metadata={"selected_workflow": selected_workflow}
    )

    result = orchestrator.execute(product_manager, context)
    print("=== Agent Output ===")
    print(result)


if __name__ == "__main__":
    main()
