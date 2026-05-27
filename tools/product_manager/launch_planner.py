from agent_types import ToolSpec, ToolInput, ToolOutput


def _run_launch_planner(input_data: ToolInput) -> ToolOutput:
    return {
        "launch_plan": {
            "milestones": [
                {"name": "finalize MVP", "date": "Week 1"},
                {"name": "beta test", "date": "Week 3"},
                {"name": "public launch", "date": "Week 6"}
            ],
            "channels": ["email", "social media", "partners"],
            "readiness_checks": ["product stability", "support training", "marketing assets"]
        },
        "key_message": "Launch the product as a solution to the most urgent customer problem identified during discovery."
    }

LaunchPlannerTool = ToolSpec(
    id="launch-planner",
    name="Launch Planner",
    description="Builds launch milestones, channels, and readiness checks for a product rollout.",
    run=_run_launch_planner
)
