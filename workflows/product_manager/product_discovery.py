from agent_types import WorkflowStep

ProductDiscoveryWorkflow: list[WorkflowStep] = [
    WorkflowStep(
        id="discovery-research",
        description="Gather initial customer insights and market signals.",
        skill_id="product-discovery",
        tool_id="market-research"
    ),
    WorkflowStep(
        id="opportunity-scan",
        description="Map potential product opportunities from the discovery findings.",
        skill_id="opportunity-mapping",
        tool_id="opportunity-mapping"
    )
]
