"""Command line interface for safe experiment planning."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .manifest import ManifestError, load_manifest
from .memory import check_memory


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="labctl")
    sub = parser.add_subparsers(dest="command", required=True)

    validate = sub.add_parser("validate", help="validate one experiment manifest")
    validate.add_argument("manifest")

    plan = sub.add_parser("plan", help="print a human-reviewable experiment plan")
    plan.add_argument("manifest")

    memory = sub.add_parser("memory", help="check the available-memory floor")
    memory.add_argument("--min-gb", type=float, default=1.0)
    return parser


def _load(path: str):
    try:
        return load_manifest(path)
    except ManifestError as exc:
        print(f"ERROR {exc}", file=sys.stderr)
        raise SystemExit(2) from exc


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.command == "validate":
        experiment = _load(args.manifest)
        print(f"OK {experiment.name} -> {experiment.target}")
        return 0
    if args.command == "plan":
        experiment = _load(args.manifest)
        print(f"Experiment: {experiment.name}")
        print(f"Target: {experiment.target}")
        print(f"Objective: {experiment.objective}")
        print(f"Memory floor: {experiment.memory_floor_gb:.2f} GB")
        print("Roles:")
        for role in experiment.roles:
            print(f"  - {role}")
        print("Steps:")
        for index, step in enumerate(experiment.steps, 1):
            print(f"  {index}. {step}")
        if experiment.commands:
            print("Suggested commands:")
            for command in experiment.commands:
                print(f"  $ {command}")
        return 0
    if args.command == "memory":
        result = check_memory(args.min_gb)
        state = "PASS" if result.allowed else "STOP"
        print(f"{state} available={result.available_gb:.2f}GB floor={result.floor_gb:.2f}GB")
        return 0 if result.allowed else 1
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

