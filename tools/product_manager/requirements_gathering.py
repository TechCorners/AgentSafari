from agent_types import ToolSpec, ToolInput, ToolOutput


def _run_requirements_gathering(input_data: ToolInput) -> ToolOutput:
    requirements = input_data.get("requirements", [
        "Understand user jobs-to-be-done",
        "Capture business metrics and constraints",
        "Define success criteria for each feature"
    ])
    return {
        "requirements": requirements,
        "structure": "User stories, acceptance criteria, and non-functional constraints are all mapped to product outcomes.",
        "next_step": "Review with stakeholders to confirm scope and dependencies."
    }

RequirementsGatheringTool = ToolSpec(
    id="requirements-gathering",
    name="Requirements Gathering",
    description="Captures user needs, acceptance criteria, and product requirements in a structured way.",
    run=_run_requirements_gathering
)
