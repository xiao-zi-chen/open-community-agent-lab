# Design and review boundary

The lab is an evidence coordinator. It keeps a repeatable experiment description and a review trail. It does not pretend that a local agent run is an upstream acceptance decision.

## Safety boundary

- Manifest validation never runs a command.
- Planning prints suggested commands for a human to inspect.
- A task must pass the memory floor before a new process is started by an external launcher.
- Secrets, model weights, dependency caches, and user data stay outside the evidence bundle.
- Upstream issue comments and pull requests require a human decision after review.

## Fleet mapping

The roles map cleanly to a Codex fleet. `scout` reads the contribution policy, `reproducer` records a minimal baseline, `implementer` works in an isolated branch, `tester` checks the smallest regression set, and `reviewer` checks the result against upstream policy. `community-packager` produces a concise issue or draft PR for a maintainer to inspect.

## Evidence bundle

Keep the bundle small. Include a manifest copy, commit identifiers, commands, pass/fail counts, a patch, a license list, and short logs. Exclude model weights, `node_modules`, Docker layers, and compilation caches.

