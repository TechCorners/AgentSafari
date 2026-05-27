# Product Octopus 🐙

Product Octopus is the eight-armed Product Manager agent at the heart of Agent Safari. This README is a concise, practical guide to what it does, how to use it, and how to extend it.

TL;DR
- Product Octopus helps you run product workflows (discovery → launch → growth) by orchestrating small tools and skills.
- Use it interactively via `python main.py` and pick a workflow and goal.

## ✨ How Product Octopus works

`Product Octopus` uses a lightweight Python ADK orchestration flow with eight product tentacles:

1. Build a structured prompt from agent metadata.
2. Decide whether the task should surface a tool via the simulated LLM.
3. Reach out with the appropriate tentacle to execute a tool through `ToolRegistry`.
4. Weave together tool output and LLM guidance into a clear product recommendation.

## 🚀 What Product Octopus does
Product Octopus swims through the product lifecycle with a tentacle in each stage:

- 🧭 **Product discovery** — surface customer problems and market context
- 🗺️ **Opportunity mapping** — convert insights into opportunity areas
- 📋 **Requirements gathering** — turn ideas into buildable stories
- 🧪 **Prioritization** — pick high-impact, low-effort bets
- 🧩 **Prototyping** — design quick MVPs and validate assumptions
- 🚀 **Launch planning** — coordinate readiness and communications
- 📈 **Growth strategy** — design experiments for acquisition & retention

## How it thinks
- Reads its metadata from `agents/product_manager/agent.py`.
- Chooses a workflow from `workflows/` based on your goal.
- Asks the (simulated) LLM whether a tool call is helpful.
- Executes a tool via `ToolRegistry` and folds results into advice.

## Quickstart
1. Install the package in editable mode:

```bash
python3 -m pip install -e .
```

2. Run the interactive demo:

```bash
python main.py
```

3. Follow prompts: pick a workflow, state your goal, and explain the why.

## Example interaction
- You: "Run Product Discovery for a chat feature focused on creators — why: increase retention"
- Product Octopus: selects the discovery workflow, calls `market-research` tool, returns prioritized insights and next steps.

## Files to know
- `agents/product_manager/agent.py` — agent definition and capability map
- `agents/product_manager/README.md` — this agent-specific documentation
- `tools/` — small tool implementations used by workflows
- `skills/` — decision-shaping skill definitions
- `workflows/` — ordered WorkflowStep lists used by the agent

## Extend Product Octopus
- Add new tools in `tools/` and register them in the tool registry.
- Add new skills in `skills/` to influence decision heuristics.
- Add workflows in `workflows/` and reference them from the orchestrator or UI.
- Update `agents/product_manager_agent.py` to expose new capabilities.

## Octopus tips (developer notes)
- Keep tools small and focused — each tentacle should do one thing well.
- Use descriptive `skill_id` and `tool_id` strings to make workflows readable.
- Write deterministic tools for reproducible demos; keep the LLM simulation simple.

Product Octopus — eight arms, one sharp product mind.

Happy swimming — tell Product Octopus your goal and it will reach the right tentacles.
