from agent_types import WorkflowStep

ProductRequirementsGatheringWorkflow: list[WorkflowStep] = [
    WorkflowStep(
        id="requirements-capture",
        description="Collect user needs, acceptance criteria, and product constraints.",
        skill_id="requirements-gathering",
        tool_id="requirements-gathering"
    ),
    WorkflowStep(
        id="requirements-structure",
        description="Organize requirements into buildable stories and success metrics.",
        skill_id="requirements-gathering",
        tool_id="requirements-gathering"
    )
]
