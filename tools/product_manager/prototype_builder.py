from agent_types import ToolSpec, ToolInput, ToolOutput


def _run_prototype_builder(input_data: ToolInput) -> ToolOutput:
    return {
        "prototype_outline": {
            "goal": input_data.get("goal", "validate the core product hypothesis"),
            "scope": ["landing page", "signup flow", "core interaction"],
            "testing_plan": ["run 5 user sessions", "capture usability feedback", "measure key tasks"]
        },
        "advice": "Build low-fidelity interactions first, then iterate based on the earliest user responses."
    }

PrototypeBuilderTool = ToolSpec(
    id="prototype-builder",
    name="Prototype Builder",
    description="Designs MVP prototypes and clarifies core product assumptions for fast validation.",
    run=_run_prototype_builder
)
