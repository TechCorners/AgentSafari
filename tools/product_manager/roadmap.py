from agent_types import ToolSpec, ToolInput, ToolOutput


def _run_roadmap(input_data: ToolInput) -> ToolOutput:
    return {
        "horizon": input_data.get("horizon", "quarter"),
        "focus": input_data.get("focus", "strategy"),
        "milestones": [
            {"phase": "Discovery", "target": "validate product-market fit"},
            {"phase": "Build", "target": "complete MVP and pilot launch"},
            {"phase": "Launch", "target": "prepare marketing and sales readiness"}
        ],
        "note": "Use this roadmap as a living plan that adapts with user feedback and execution velocity."
    }

RoadmapTool = ToolSpec(
    id="roadmap-generator",
    name="Roadmap Generator",
    description="Creates product milestone outlines and sprint-ready launch plans.",
    run=_run_roadmap
)
