from agent_types import ToolSpec, ToolInput, ToolOutput


def _run_opportunity_mapping(input_data: ToolInput) -> ToolOutput:
    return {
        "opportunity_map": [
            {"area": "team productivity", "customer_need": "simpler planning", "potential": "high"},
            {"area": "remote collaboration", "customer_need": "clear communication", "potential": "medium"}
        ],
        "recommendation": "Focus on the highest-value problem that can be tested with a simple prototype."
    }

OpportunityMappingTool = ToolSpec(
    id="opportunity-mapping",
    name="Opportunity Mapping",
    description="Turns market insight into product opportunity canvases and value hypotheses.",
    run=_run_opportunity_mapping
)
