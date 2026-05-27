from agent_types import ToolSpec, ToolInput, ToolOutput


def _run_prioritization(input_data: ToolInput) -> ToolOutput:
    features = input_data.get("features", [
        {"name": "core workflow", "impact": 9, "effort": 5},
        {"name": "analytics dashboard", "impact": 7, "effort": 8},
        {"name": "collaboration chat", "impact": 6, "effort": 4}
    ])
    prioritization = [
        {"name": feature["name"], "score": feature["impact"] * 2 - feature["effort"]}
        for feature in features
    ]
    prioritization.sort(key=lambda item: item["score"], reverse=True)
    return {
        "prioritization": prioritization,
        "mvp_scope": prioritization[0:2],
        "note": "Use impact and effort to select the smallest set of features that delivers customer value quickly."
    }

PrioritizationTool = ToolSpec(
    id="prioritization-matrix",
    name="Prioritization Matrix",
    description="Scores and ranks features to identify the highest-priority product initiatives.",
    run=_run_prioritization
)
