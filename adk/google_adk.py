from agent_types import LLMResponse


class GoogleADKClient:
    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key

    def generate(self, prompt: str) -> LLMResponse:
        normalized = prompt.lower()
        if "market research" in normalized or "competitor" in normalized:
            return LLMResponse(
                text="I recommend using the market research tool first to validate product direction.",
                tool_calls=[
                    {
                        "tool_id": "market-research",
                        "input": {
                            "product_area": "digital product management",
                            "priorities": ["competitor landscape", "user needs", "pricing signals"]
                        }
                    }
                ]
            )

        if "roadmap" in normalized or "plan" in normalized:
            return LLMResponse(
                text="I recommend generating a roadmap to organize launch milestones.",
                tool_calls=[
                    {
                        "tool_id": "roadmap-generator",
                        "input": {"horizon": "quarter", "focus": "launch readiness"}
                    }
                ]
            )

        return LLMResponse(
            text="I recommend using the market research tool first to validate product direction.",
            tool_calls=[]
        )
