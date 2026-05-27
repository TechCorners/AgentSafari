from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Optional

ToolInput = Dict[str, Any]
ToolOutput = Dict[str, Any]

ToolRunner = Callable[[ToolInput], ToolOutput]

@dataclass(frozen=True)
class ToolSpec:
    id: str
    name: str
    description: str
    run: ToolRunner

@dataclass(frozen=True)
class SkillSpec:
    id: str
    name: str
    description: str
    focus: str

@dataclass(frozen=True)
class AgentSpec:
    id: str
    name: str
    mascot: str
    role: str
    description: str
    tools: List[str]
    skills: List[str]
    workflows: List[str]

@dataclass(frozen=True)
class WorkflowStep:
    id: str
    description: str
    skill_id: str
    tool_id: Optional[str] = None

@dataclass(frozen=True)
class ExecutionContext:
    prompt: str
    metadata: Optional[Dict[str, Any]] = None

@dataclass(frozen=True)
class LLMResponse:
    text: str
    tool_calls: Optional[List[Dict[str, Any]]] = None
