# Open Community Agent Lab

Open Community Agent Lab is a small, reproducible workspace for community-run agent and open-source experiments.

The project keeps experiment plans, memory guards, validation, evidence conventions, and review roles in one place. It does not submit upstream changes automatically. Contributors can reproduce an experiment locally, attach evidence, and decide with the upstream maintainers whether a patch or issue is appropriate.

## First tracks

- OpenTelemetry Collector schema-migration and receiver/exporter regression experiments
- OpenHands agent-evaluation and workspace-regression experiments
- Additional tracks can be added as JSON manifests without adding a runtime dependency

## Quick start

```powershell
python -m openlab.cli validate experiments/otel-schema-migration.json
python -m openlab.cli plan experiments/otel-schema-migration.json
python -m openlab.cli memory --min-gb 1.0
```

The commands are read-only. `plan` prints suggested roles and commands. Execution stays an explicit human-controlled step.

To start one reviewable Codex scout in a visible PowerShell window, use the guarded launcher after reviewing the prompt file.

```powershell
./scripts/run-visible-codex.ps1 -PromptFile prompts/scout.md
```

The launcher refuses to start below the memory floor, uses `gpt-6.3-astra` with `max` reasoning and the `fast` service tier, uses a read-only sandbox, and closes the window after a short result hold.

## Design goals

1. Keep experiments small enough for a community member to reproduce.
2. Preserve upstream contribution rules and AI-use policies.
3. Keep at least 1 GB of available memory before a new task starts.
4. Produce evidence that can be reviewed without copying model weights, `node_modules`, Docker layers, or build caches.
5. Make every result useful even when an upstream pull request is not appropriate.

## Repository map

| Path | Purpose |
| --- | --- |
| `experiments/` | Versioned experiment manifests |
| `src/openlab/` | Zero-dependency validation and resource checks |
| `tests/` | Fast local tests |
| `docs/` | Architecture and community workflow |
| `artifacts/` | Local evidence only, ignored by Git |

## Status

This repository is an initial community scaffold. The first milestone is a pair of reproducible experiments with human-reviewed upstream issue drafts.

