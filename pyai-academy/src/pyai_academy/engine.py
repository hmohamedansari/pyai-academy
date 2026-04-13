from dataclasses import dataclass


@dataclass(frozen=True)
class EngineConfig:
    """Minimal engine configuration used by platform services."""

    curriculum_root: str = "curriculum"
    max_execution_seconds: int = 20
