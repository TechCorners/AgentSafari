from agent_types import WorkflowStep

ProductPrototypingWorkflow: list[WorkflowStep] = [
    WorkflowStep(
        id="prototype-design",
        description="Design an MVP prototype focused on the most important user flow.",
        skill_id="prototyping",
        tool_id="prototype-builder"
    ),
    WorkflowStep(
        id="prototype-validation",
        description="Validate assumptions and test the prototype with early users.",
        skill_id="prototyping",
        tool_id="prototype-builder"
    )
]
