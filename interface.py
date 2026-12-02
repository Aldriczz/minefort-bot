from dataclasses import dataclass, field
from typing import Any

@dataclass
class RequestResult:
    message: str
    status: int
    body: Any  # str | list[str] | list[dict]

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Workload:
    id: str
    name: str
    hostname: str
    state: str
    players: list = field(default_factory=list)
    # extra fields you might want to display
    plan: str = ""
    memory_mb: int = 0
    cpu_millicores: int = 0
    storage_mb: int = 0
    support_bedrock: bool = False
    auto_start_on_wake: bool = False

    @classmethod
    def from_dict(cls, d: dict) -> "Workload":
        return cls(
            id=d.get("id", ""),
            name=d.get("name", ""),
            hostname=d.get("hostname", ""),
            state=d.get("state", ""),
            players=d.get("players", []),
            plan=d.get("plan", ""),
            memory_mb=d.get("memoryMb", 0),
            cpu_millicores=d.get("cpuMillicores", 0),
            storage_mb=d.get("storageMb", 0),
            support_bedrock=d.get("supportBedrock", False),
            auto_start_on_wake=d.get("autoStartOnWake", False),
        )   