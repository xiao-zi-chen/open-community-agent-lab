"""Load and validate dependency-free JSON experiment manifests."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .model import Experiment


class ManifestError(ValueError):
    """Raised when a manifest is missing required safe fields."""


def _text(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ManifestError(f"{field} must be a non-empty string")
    return value.strip()


def _list_of_text(value: Any, field: str) -> tuple[str, ...]:
    if not isinstance(value, list) or not value:
        raise ManifestError(f"{field} must be a non-empty list")
    values = tuple(_text(item, f"{field}[]") for item in value)
    return values


def _safe_relative_path(value: Any, field: str) -> str:
    text = _text(value, field)
    path = Path(text)
    if path.is_absolute() or ".." in path.parts:
        raise ManifestError(f"{field} must stay inside the repository")
    return text.replace("\\", "/")


def load_manifest(path: str | Path) -> Experiment:
    manifest_path = Path(path)
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ManifestError(f"manifest not found: {manifest_path}") from exc
    except json.JSONDecodeError as exc:
        raise ManifestError(f"invalid JSON in {manifest_path}: {exc.msg}") from exc

    if not isinstance(data, dict):
        raise ManifestError("manifest root must be an object")
    try:
        floor = float(data.get("memory_floor_gb", 1.0))
    except (TypeError, ValueError) as exc:
        raise ManifestError("memory_floor_gb must be a number") from exc
    if floor <= 0:
        raise ManifestError("memory_floor_gb must be greater than zero")

    commands = data.get("commands", [])
    if not isinstance(commands, list):
        raise ManifestError("commands must be a list")
    command_values = tuple(_text(item, "commands[]") for item in commands)

    return Experiment(
        name=_text(data.get("name"), "name"),
        target=_text(data.get("target"), "target"),
        objective=_text(data.get("objective"), "objective"),
        steps=_list_of_text(data.get("steps"), "steps"),
        roles=_list_of_text(data.get("roles"), "roles"),
        commands=command_values,
        memory_floor_gb=floor,
        output_dir=_safe_relative_path(data.get("output_dir", "artifacts"), "output_dir"),
    )

