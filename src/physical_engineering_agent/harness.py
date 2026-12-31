from dataclasses import dataclass
from typing import Any


@dataclass
class AgentResult:
    answer: str
    assumptions: list[str]
    checks: list[str]
    tool_trace: list[dict[str, Any]]


class EngineeringAgent:
    """Minimal orchestration boundary awaiting a validated task adapter."""

    def solve(self, problem: str) -> AgentResult:
        if not problem.strip():
            raise ValueError("problem must not be empty")
        return AgentResult(
            answer="",
            assumptions=[],
            checks=["No solver is connected; do not treat this as a solution."],
            tool_trace=[],
        )
