from agent_types import WorkflowStep

ProductPrioritizationWorkflow: list[WorkflowStep] = [
    WorkflowStep(
        id="feature-ranking",
        description="Score product initiatives using impact, effort, and strategic fit.",
        skill_id="prioritization",
        tool_id="prioritization-matrix"
    ),
    WorkflowStep(
        id="mvp-selection",
        description="Select the smallest viable feature set for the MVP.",
        skill_id="prioritization",
        tool_id="prioritization-matrix"
    )
]
