"""Typed experiment data used by the validator and planner."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Experiment:
    name: str
    target: str
    objective: str
    steps: tuple[str, ...]
    roles: tuple[str, ...]
    commands: tuple[str, ...]
    memory_floor_gb: float
    output_dir: str

