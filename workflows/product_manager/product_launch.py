from agent_types import WorkflowStep

ProductLaunchWorkflow: list[WorkflowStep] = [
    WorkflowStep(
        id="launch-plan",
        description="Build a launch plan, milestones, and communications strategy.",
        skill_id="launch-execution",
        tool_id="launch-planner"
    ),
    WorkflowStep(
        id="launch-alignment",
        description="Align cross-functional teams on launch readiness and success metrics.",
        skill_id="launch-execution",
        tool_id="meeting-prep"
    )
]
