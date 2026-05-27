from agent_types import ToolInput, ToolOutput, ToolSpec


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, ToolSpec] = {}

    def register(self, tool: ToolSpec) -> None:
        self._tools[tool.id] = tool

    def execute(self, tool_id: str, input_data: ToolInput) -> ToolOutput:
        tool = self._tools.get(tool_id)
        if tool is None:
            raise KeyError(f"Tool not found: {tool_id}")
        return tool.run(input_data)

    def list(self) -> list[ToolSpec]:
        return list(self._tools.values())
