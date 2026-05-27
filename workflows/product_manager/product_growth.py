from agent_types import WorkflowStep

ProductGrowthWorkflow: list[WorkflowStep] = [
    WorkflowStep(
        id="growth-experiments",
        description="Design growth experiments and target metrics for user acquisition.",
        skill_id="growth-strategy",
        tool_id="growth-simulator"
    ),
    WorkflowStep(
        id="growth-iteration",
        description="Improve growth loops by iterating on retention and activation levers.",
        skill_id="growth-strategy",
        tool_id="growth-simulator"
    )
]
