from __future__ import annotations

from agent_types import AgentSpec, ExecutionContext, LLMResponse
from adk.google_adk import GoogleADKClient
from adk.tool_registry import ToolRegistry


class AgentOrchestrator:
    def __init__(self, llm: GoogleADKClient, tools: ToolRegistry) -> None:
        self.llm = llm
        self.tools = tools

    def execute(self, agent: AgentSpec, context: ExecutionContext) -> str:
        prompt = self._build_prompt(agent, context)
        llm_response = self.llm.generate(prompt)

        if llm_response.tool_calls:
            tool_outputs = []
            for tool_call in llm_response.tool_calls:
                output = self.tools.execute(tool_call["tool_id"], tool_call["input"])
                tool_outputs.append({"tool_id": tool_call["tool_id"], "output": output})

            return self._build_follow_up(agent, llm_response, tool_outputs)

        return llm_response.text

    def _build_prompt(self, agent: AgentSpec, context: ExecutionContext) -> str:
        parts = [
            f"Agent: {agent.name} ({agent.mascot})",
            f"Role: {agent.role}",
            f"Description: {agent.description}",
            f"Tools available: {', '.join(agent.tools)}",
            f"Skills available: {', '.join(agent.skills)}",
            f"Workflow: {agent.workflow}",
            f"Context: {context.prompt}",
        ]
        if context.metadata:
            parts.append(f"Metadata: {context.metadata}")
        return "\n\n".join(parts)

    def _build_follow_up(self, agent: AgentSpec, llm_response: LLMResponse, tool_outputs: list[dict[str, object]]) -> str:
        outputs_text = "\n\n".join(
            f"Tool {result['tool_id']} output:\n{result['output']}" for result in tool_outputs
        )
        return "\n\n".join([
            llm_response.text,
            outputs_text,
            f"Next step: ask the {agent.name} to summarize findings and decide the product's next milestone."
        ])
