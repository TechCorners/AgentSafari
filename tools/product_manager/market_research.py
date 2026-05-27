from agent_types import ToolSpec, ToolInput, ToolOutput


def _run_market_research(input_data: ToolInput) -> ToolOutput:
    return {
        "summary": f"Market research focused on {input_data.get('product_area', 'product management')} and priorities {input_data.get('priorities', [])}.",
        "competitors": [
            {"name": "SprintStream", "strength": "roadmap clarity"},
            {"name": "NimbleNest", "strength": "team collaboration"}
        ],
        "insight": "Focus on a launch narrative that connects customer jobs-to-be-done with your product vision."
    }

MarketResearchTool = ToolSpec(
    id="market-research",
    name="Market Research",
    description="Summarizes competitor signals, target users, and strategic product opportunities.",
    run=_run_market_research
)
