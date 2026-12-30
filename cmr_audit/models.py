"""Shared, deterministic audit result contracts."""
from dataclasses import asdict, dataclass, field
from typing import Any

@dataclass(frozen=True)
class Finding:
    code: str
    severity: str
    message: str
    location: str | None = None
    finding_id: str | None = None

@dataclass
class AuditResult:
    toolkit: str
    command: str
    scope: dict[str, Any]
    findings: list[Finding] = field(default_factory=list)
    summary: dict[str, Any] = field(default_factory=dict)
    outputs: list[str] = field(default_factory=list)
    version: str = "0.1.0"

    @property
    def errors(self):
        return [item for item in self.findings if item.severity == "error"]

    @property
    def warnings(self):
        return [item for item in self.findings if item.severity == "warning"]

    def to_dict(self):
        return {
            "schema_version": 1,
            "toolkit": self.toolkit,
            "command": self.command,
            "tool_version": self.version,
            "scope": self.scope,
            "summary": self.summary,
            "findings": [asdict(item) for item in self.findings],
            "outputs": self.outputs,
        }
