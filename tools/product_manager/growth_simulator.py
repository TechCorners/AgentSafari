from agent_types import ToolSpec, ToolInput, ToolOutput


def _run_growth_simulator(input_data: ToolInput) -> ToolOutput:
    return {
        "growth_experiments": [
            {"name": "referral program", "target_metric": "acquisition", "expected_gain": "15%"},
            {"name": "onboarding flow improvement", "target_metric": "activation", "expected_gain": "10%"}
        ],
        "retention_suggestions": [
            "build a strong first-week experience",
            "introduce targeted follow-up messaging"
        ],
        "insight": "Growth is driven by both acquisition experiments and onboarding retention levers."
    }

GrowthSimulatorTool = ToolSpec(
    id="growth-simulator",
    name="Growth Simulator",
    description="Designs growth experiments and retention strategies for scaling product adoption.",
    run=_run_growth_simulator
)
