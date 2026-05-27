from agent_types import WorkflowStep

ProductOpportunityMappingWorkflow: list[WorkflowStep] = [
    WorkflowStep(
        id="opportunity-program",
        description="Translate market and user signals into mapped opportunity areas.",
        skill_id="opportunity-mapping",
        tool_id="opportunity-mapping"
    ),
    WorkflowStep(
        id="landscape-review",
        description="Compare opportunities against competitors and market gaps.",
        skill_id="product-discovery",
        tool_id="market-research"
    )
]
