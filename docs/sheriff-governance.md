# Sheriff Governance Baseline / Policy del bravo sceriffo

Inventory snapshot: 13 December 2026. Classify by what the default branch can affect, not by popularity. This is the target policy, not a statement that all existing repositories are already compliant.

| Tier | Scope | Pull requests and checks | Force-push and deletion | Bypass |
|---|---|---|---|---|
| A | Authoritative releases, deployments, privileged automation, or inherited account policy | Require a pull request. Require the repository's stable, relevant PR checks after validating that every PR triggers the selected check. | Block both on the default branch. | None by default, including administrators. Document and review any exceptional bypass. |
| B | Maintained tools, shared libraries, and operational documentation without Tier A authority | Add PR/CI gates where the test path and ongoing maintenance justify them. | Block history rewrites and default-branch deletion where supported. | Avoid by default; document any operational need. |
| C | Experiments, studies, archives, and personal work without a publishing dependency | No extra PR/CI gate by default. Escalate before giving a repository release, deployment, or privileged authority. | Preserve archive status; add protection only where there is a concrete risk. | No standing exception is needed. |

## Public governance matrix

| Repository | Tier | Default branch | Status in inventory |
|---|---|---|---|
| `.github` | A | `main` | Active; tier baseline applies |
| `agnostic-shapes-core` | B | `main` | Active; tier baseline applies |
| `atelier-kit` | A | `main` | Active; tier baseline applies |
| `boardlab` | A | `main` | Active; tier baseline applies |
| `cashflow-studio` | A | `main` | Active; tier baseline applies |
| `digit-probe` | B | `main` | Active; tier baseline applies |
| `gcomneno` | A | `main` | Active; tier baseline applies |
| `giadaware-ai` | B | `main` | Active; tier baseline applies |
| `giadaware-ui-components` | A | `main` | Active; tier baseline applies |
| `godzilla-gdz1` | C | `main` | Active; tier baseline applies |
| `gyte` | A | `main` | Active; tier baseline applies |
| `gyte-ai-learning-pipeline` | C | `main` | Active; tier baseline applies |
| `js-lab-didattico` | C | `main` | Active; tier baseline applies |
| `kleis-corso-sviluppo-software` | C | `main` | Active; tier baseline applies |
| `laravel-postgres-docker-baseline` | C | `main` | Active; tier baseline applies |
| `lasagna-v2` | C | `main` | Archived; no settings rollout |
| `lele-manager` | A | `main` | Active; tier baseline applies |
| `lotto-digit-coverage-dynamics` | C | `main` | Active; tier baseline applies |
| `midas` | B | `main` | Active; tier baseline applies |
| `oeis-probe` | B | `main` | Active; tier baseline applies |
| `oop-in-c-lab` | C | `main` | Active; tier baseline applies |
| `python-service-foundation` | B | `main` | Active; tier baseline applies |
| `smart-file-organizer` | A | `main` | Active; tier baseline applies |
| `turbo-bucketizer` | C | `main` | Active; tier baseline applies |
| `ubuntu-system-tools` | A | `main` | Active; tier baseline applies |
| `web` | C | `main` | Active; tier baseline applies |
| `yocto-qemu-mini-lab` | C | `main` | Active; tier baseline applies |

The snapshot contains 39 original repositories: 27 public and 12 private. Private classifications are maintained separately and are not published here. The five forks are excluded from baseline enforcement; review them separately if their authority changes.

## Safe rollout and verification

1. Recheck the default branch, existing rules and bypasses, and all release, deploy, and scheduled writers. Apply small batches beginning with Tier A; do not overwrite existing stronger rules.
2. On each Tier A repository, prove that the selected CI job runs for every PR and has passed recently on GitHub. Do not require a job with path, tag, or manual filters that can leave a PR waiting indefinitely. For a conditional workflow, first provide one stable, always-created entry check. Do not enable a placeholder gate or mark the repo compliant while required CI is missing.
3. Apply only the targeted default-branch rule. Read back the PR, check, force-push, deletion, and bypass settings; verify an ordinary PR can pass and no direct publishing workflow has been broken. Do not add a credential or bypass just to keep a direct push working.
4. Public repositories support branch protection on GitHub Free. Private eligibility depends on the repository owner's GitHub plan and current settings. Record inaccessible or unsupported protections as exceptions pending verification, not as passing. Do not change visibility or buy a plan to satisfy this baseline without a separate decision.
5. Update the inventory when a repository is added, archived, promoted, or begins publishing/deploying. Reassess the required checks when workflow job names, paths, or events change.

Reference: [GitHub branch protection](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) and [required status check troubleshooting](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks).
