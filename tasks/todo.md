# Council Synthesis Task

- [x] Inspect workspace context and applicable instructions/skills.
- [x] Define the council-synthesis task and required artifacts.
- [x] Generate the chairman verdict, transcript, and HTML briefing report.
- [x] Verify the generated artifacts exist and are readable.

## Review

- Decision: recommend a GitHub-style workflow as the collaboration backbone, but not as the entire research operating system.
- Required complement: enforce a separate experiment protocol covering dataset/version pinning, seeds, configs, checkpoints, metrics, environments, and hypothesis/ablation history.
- Deliverables: `council-transcript-20260408T173407.md` and `council-report-20260408T173407.html`.

# GitHub Hybrid Collaboration Setup

- [x] Review the current workspace and note local/GitHub blockers.
- [x] Add repository collaboration skeleton files and directory conventions.
- [x] Add GitHub issue/PR templates and policy docs.
- [x] Add a local PR-evidence validation script plus tests.
- [x] Initialize a local git repository on `main`.
- [x] Run verification checks and capture the review summary.

## Review

- Status: completed locally.
- Known blocker: `gh` is not installed in this environment, so GitHub remote creation and branch protection cannot be applied directly from the terminal.
- Execution rule: repo-local setup is complete; GitHub-side enforcement is documented in `docs/github-setup.md` for manual application after the private remote is created.
- Verification:
  - `python3 -m unittest discover -s tests -p 'test_*.py'` -> `4 tests`, `OK`
  - `python3 scripts/check_pr_evidence.py -` with a valid sample PR body -> `PR evidence check passed`
  - `experiments/ledger.csv` header check -> `header_ok=True`, `rows=2`
  - `git init -b main` completed; repository is now on local branch `main`
- Residual risk: until the remote GitHub repository exists and branch protection enables the `PR Evidence Check` status check, PR discipline still depends on manual enforcement.

# Collaboration Scaffolding Review

- [x] Inspect the repo-local collaboration scaffold against the target workflow.
- [x] Verify README, decision log, experiment ledger, GitHub templates, and GitHub setup documentation.
- [x] Run the local PR-evidence validator tests and inspect enforcement gaps.
- [x] Record review findings with concrete file references.

## Review

- Status: complete.
- Scope: repo-local collaboration scaffolding only, with GitHub-side setup reviewed through documentation because `gh` authentication is unavailable in this environment.
- Verification:
  - `python3 -m unittest discover -s tests -p 'test_*.py'` -> `7 tests`, `OK`
  - Placeholder PR text such as `TBD` is now rejected by `scripts/check_pr_evidence.py`
  - Non-issue text such as `narrative pending` no longer false-positives as `N/A`
- Resolved findings:
  - `scripts/check_pr_evidence.py` now rejects common placeholder content in required sections.
  - The linked-issue regex now accepts `#123` or word-bounded `N/A`, avoiding substring false positives.
  - All issue templates now require explicit deliverables plus ledger/decision-log update planning.

# Research Roadmap And GitHub Backlog

- [x] Create a working branch for the roadmap/backlog batch.
- [x] Distill `Quality Gain 3DGS Proposal.docx` into roadmap and hypothesis docs.
- [x] Link the new docs from repository documentation.
- [x] Configure GitHub labels, milestones, and `main` branch protection.
- [x] Create the first batch of executable GitHub issues aligned with M0-M3.
- [x] Verify the local branch state and remote GitHub configuration.

## Review

- Status: completed.
- Goal: convert the proposal from申请书叙事 into a research execution system that students can pick up immediately.
- Remote state at start:
  - repository visibility: `PUBLIC`
  - default branch: `main`
  - branch protection: not enabled
- Local state at start:
  - branch: `codex/research-roadmap-backlog`
  - existing uncommitted change preserved: `.gitignore` ignores proposal and council artifacts
- Remote state after execution:
  - `main` protection enabled with `1` required review, conversation resolution, and required check `pr-evidence-check`
  - milestones created: `M0 Baseline & Benchmark`, `M1 Defect Diagnosis`, `M2 Quality-Gain View Planning`, `M3 Incremental Update & Prototype`
  - issues created: `#1` to `#5`
- Verification:
  - `python3 -m unittest discover -s tests -p 'test_*.py'` -> `7 tests`, `OK`
  - `gh api repos/aboutyy/Quality-Gain-3DGS/branches/main/protection` confirms required review + conversation resolution + `pr-evidence-check`
  - `gh issue list --state open` confirms issues `#1` to `#5` are attached to the intended milestones
