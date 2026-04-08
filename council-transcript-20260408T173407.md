# LLM Council Transcript

Timestamp: `20260408T173407`
Subject: `质量驱动的3D高斯泼溅重建优化研究`

## Original Question

Should the PI manage collaboration with several students using a GitHub-style workflow for a new code-and-experiment-heavy research project called “质量驱动的3D高斯泼溅重建优化研究”?

## Framed Question

Core decision: For a new research project called “质量驱动的3D高斯泼溅重建优化研究” (quality-driven 3D Gaussian splatting reconstruction optimization research), should the PI manage collaboration with several students using a GitHub-style workflow?

User context: The PI plans to organize several students to work together on the project. The collaboration will be code-and-experiment heavy rather than document-only.

Workspace context: The current project directory is effectively empty and has no established management artifacts, prior council transcripts, README, task system, or documented process yet.

Why this matters: The management choice will shape reproducibility, division of labor, supervision overhead, onboarding, traceability of experiments, and the project’s ability to turn engineering work into publishable research output.

## Advisor Responses

### The Contrarian

No. A GitHub-style workflow should not be the PI’s primary management system for this project.

This project is research-heavy, not software-product-heavy. GitHub is good at tracking code deltas; it is bad at tracking the real unit of work here: hypotheses, ablations, experimental conditions, dataset revisions, evaluation protocols, and paper claims. If you force several students into a PR-centric process, you get a false sense of control while the actual scientific state fragments across local notebooks, ad hoc scripts, renamed checkpoints, and undocumented parameter changes.

The failure mode is predictable: students optimize for “closing issues” instead of learning what changed scientifically. Branches become experiment buckets. Pull requests become status theater. The PI ends up reviewing code style while missing the more dangerous problems: inconsistent seeds, silent data leakage, incomparable metrics, and results that cannot be reproduced a week later. In a project on quality-driven 3D Gaussian splatting optimization, those are fatal.

A GitHub workflow also imposes coordination overhead that is disproportionate for a small research team. Every experiment does not deserve a PR. Every idea does not belong in a ticket. The team will spend time manufacturing process instead of producing evidence.

If the goal is publishable output, the management system must center on experiment traceability and research decisions, not software collaboration conventions. GitHub can exist as a code dump and change log, but not as the operating system of the project.

### The First Principles Thinker

Yes. The PI should run this project with a GitHub-style workflow, and I would make it the default operating system for the lab team.

From first principles, the project’s hard problem is not just doing the science; it is converting many small, parallel, reversible research actions into a coherent, auditable pipeline that can survive student turnover. A GitHub-style workflow does exactly that. Branches isolate risky ideas. Pull requests force explanation before merge. Issues turn vague intent into trackable work. Commit history preserves the causal chain between code, experiments, and results. That is what you need in code-and-experiment-heavy research: traceability, reproducibility, and division of labor without chaos.

For this kind of project, the PI should not manage collaboration through chat, shared folders, or informal oral assignment. Those systems leak context and destroy provenance. A GitHub-style workflow makes every contribution legible: who changed what, why it changed, what experiment it supports, and whether it was validated. That lowers supervision overhead because the PI reviews artifacts instead of reconstructing intent from memory.

The right move is a private repo with enforced branches, issues, PR reviews, experiment notes in markdown, and tagged releases for paper figures/results. That structure turns a student team from a collection of individuals into a research machine.

### The Expansionist

Yes. The PI should absolutely run this project with a GitHub-style workflow, and in this specific case it is the highest-leverage choice.

This project is code-and-experiment heavy, which means the real asset is not prose, it is a stream of reproducible artifacts: configs, scripts, experiment runs, ablation results, model checkpoints, and implementation decisions. GitHub-style collaboration turns all of that into trackable research capital. Every student can work in parallel on isolated branches, submit PRs with experiment evidence, and leave a durable trail of what changed, why it changed, and what result it produced. That is exactly how you convert student labor into publishable output instead of scattered local progress.

The hidden upside is supervision compression. A PI cannot continuously inspect everyone’s terminal, but can review diffs, metrics, and PR descriptions. That makes oversight scalable without becoming shallow. It also forces clean modularization early: dataset handling, rendering pipeline, loss functions, evaluation, visualization, and paper figures become separate workstreams with clear ownership. That reduces collisions and makes onboarding new students much faster.

Since the workspace is empty, this is the moment to impose the operating system, not later when chaos has already accumulated. Start with issues, branches, PR review, experiment templates, and a minimal experiment log standard. If the team does this from day one, the repository becomes the lab notebook, the coordination layer, and the publication engine all at once.

### The Outsider

Yes. The PI should run this project with a GitHub-style workflow, and should do it from day one.

This project is code-heavy, experiment-heavy, and starts from an empty workspace. That is exactly the situation where informal coordination fails: students duplicate work, overwrite each other’s progress, lose experiment lineage, and create results that cannot be defended later. A GitHub-style workflow is not just “nice engineering discipline”; it is the project’s memory system.

The PI should use issues to assign concrete tasks, branches per student or per experiment, and pull requests as the mandatory review gate before anything reaches `main`. Direct pushes to the shared branch should be prohibited. Every experiment should be tied to a commit hash, config file, dataset version, seed, and metric output. If a result cannot be traced back to code, it is not research-grade evidence.

Most important: the PI should not manage by chat and ad hoc file sharing. That scales badly with several students and produces invisible chaos. GitHub-style workflow makes contributions visible, merges conflicts explicit, and progress auditable. It also turns student work into publishable output instead of disposable fragments.

For this project, I would treat this as non-optional infrastructure, not a preference.

### The Executor

Yes. The PI should run this project with a GitHub-style workflow from day one, and treat that as the operating system for the collaboration.

This project is code-and-experiment heavy, so the main failure mode is not lack of ideas, it is invisible drift: students overwrite each other’s work, experiment provenance gets lost, results become impossible to reproduce, and the PI becomes the bottleneck for every merge of knowledge. A GitHub-style flow fixes the actual coordination problem. Each student gets an isolated branch or task, every change is reviewed, every experiment is tied to a commit, and every result can be traced back to code, config, and data state. That is exactly what you want if the end goal is publishable research rather than informal prototyping.

The current empty workspace makes this even more obvious: there is no legacy process to preserve, so the PI should install the right process immediately instead of trying to retrofit discipline later. The right move is a lightweight but strict structure: repo, issues, branches, pull requests, experiment logs, and a small convention for naming runs and checkpoints. The PI stays in control through review and milestone assignment, not by informally collecting updates in chat.

If the lab wants to produce reliable results and survive student turnover, GitHub-style collaboration is the correct default, not an optional convenience.

## Anonymization Mapping

- Response A -> The Contrarian
- Response B -> The First Principles Thinker
- Response C -> The Expansionist
- Response D -> The Outsider
- Response E -> The Executor

## Peer Reviews

1. Strongest: D. It’s the most balanced and actionable: it argues from first principles, ties the workflow to traceability/reproducibility, and gives a concrete operating model without sounding doctrinaire.
   Biggest blind spot: B. It treats GitHub as if it were only a software-product tool and ignores that the workflow can be adapted to research work. It misses that PRs can govern code, configs, and experiment-protocol changes, not just “software deltas.”
   What all five missed: GitHub-style workflow should be only one layer. The real stack for this project should also include a research-specific experiment system: enforced recording of dataset version, seed, config, checkpoint, metrics, and a decision log for hypotheses/ablations. Without that, GitHub alone won’t fully solve research traceability.

2. Strongest: D. It’s the most balanced and operationally useful: it states why GitHub-style workflow helps, names the concrete mechanisms, and avoids the overconfident “GitHub solves everything” tone in A/C/E and the false either/or in B.
   Biggest blind spot: B. It correctly warns that PRs do not capture scientific state, but it never replaces GitHub with a workable management model for a multi-student, code-heavy lab. It misses that GitHub can be the coordination spine if paired with explicit experiment tracking.
   What all five missed: the real answer is not “GitHub or not GitHub,” but a two-layer system. Use GitHub for code review and task coordination, and separately require experiment logs, dataset/version tracking, fixed seed/metric conventions, and a decision/history log for hypotheses and ablations.

3. Strongest: D. It is the most balanced and operationally useful. It explains what GitHub should solve in this project, not just that it is “good,” and ties the workflow to traceability, division of labor, and PI oversight.
   Biggest blind spot: B. It correctly warns that PRs can become theater, but it overcorrects into “GitHub is bad for research.” What it misses is that the problem is not GitHub itself, but using GitHub alone without experiment logging and research-claim tracking.
   What all five missed: this should probably be a hybrid system, not a pure GitHub workflow. GitHub should handle code, branches, reviews, and shared infrastructure; a separate experiment ledger should track seeds, configs, datasets, checkpoints, ablations, and paper claims. The council also did not discuss team size, student maturity, or whether the PI has the bandwidth to enforce the process consistently.

4. Strongest: E. It is the most operationally useful: it gives enforceable rules, not just a pro/con opinion, and it correctly ties research evidence to commit hash, config, dataset version, seed, and metrics. That makes it the best fit for a multi-student, experiment-heavy project.
   Biggest blind spot: B. It treats GitHub as if it were only a software workflow and misses that the question is about collaboration infrastructure. It ignores the fact that GitHub can be the coordination backbone while the scientific state lives in experiment logs, configs, and versioned data.
   What all five missed: the project should be a hybrid system, not “GitHub only.” GitHub should manage code review, task assignment, and traceable merges, but the team also needs a separate experiment-tracking discipline: run registry, dataset/version control, checkpoint naming, ablation records, and a PI review cadence for claims and results.

5. Strongest: D. It has the best balance of principle and operations: it explains why GitHub-style workflow helps with traceability, division of labor, and PI review burden, and it gives a concrete setup without overselling it.
   Biggest blind spot: B. It treats GitHub as basically the wrong tool, but misses that for this team it can be the coordination spine if paired with proper experiment discipline. It correctly warns about scientific drift, but throws away the main mechanism that can control it.
   What all five missed: GitHub-style workflow is necessary but not sufficient. The council should also require a real experiment protocol: dataset/version pinning, seed logging, environment capture, standardized result tables, and a single source of truth for hypotheses and ablations. Without that, PRs become code review theater and the science still fragments.

## Chairman’s Verdict

## Where the Council Agrees

The council converges on the core risk: this project will fail through invisible drift, not lack of ideas. Multiple students doing code-and-experiment-heavy work without hard process will create duplicated effort, untraceable changes, weak supervision, and results that cannot survive paper scrutiny.

It also agrees that the project should impose structure immediately. The workspace is empty, so this is the cheapest moment to define how work is assigned, reviewed, merged, and traced back to evidence.

## Where the Council Clashes

The real disagreement is not about whether discipline is needed. It is about whether GitHub-style workflow should be the primary operating system or only a supporting tool.

The Contrarian argues that PRs and issues can become theater and fail to capture scientific state. The rest argue that, for a multi-student codebase, GitHub-style workflow is the only scalable coordination spine. That clash is real, but it resolves once you separate collaboration control from experiment control: GitHub is strong at the first and weak at the second.

## Blind Spots the Council Caught

The peer review surfaced the missing layer: GitHub alone is not enough. The project also needs a research-specific experiment system that records dataset version, seed, config, environment, checkpoint lineage, metrics, ablation purpose, and claim history.

The peer review also exposed an enforcement question the advisors underplayed: this only works if the PI has a lightweight but strict review cadence. Process written down but not enforced will degrade into cosmetic PRs and fragmented science.

## The Recommendation

Yes. The PI should manage collaboration with a GitHub-style workflow, but not as a GitHub-only system. Make GitHub the coordination backbone: private repo, protected `main`, issues for scoped tasks, short-lived branches, mandatory PR review, and merge rules that require linked evidence. Then add a second mandatory layer for research traceability: an experiment ledger and decision log that captures hypothesis, dataset/version, seed, config, environment, checkpoint, metrics, ablation outcome, and the paper claim each run supports.

That hybrid model gets the upside the pro-GitHub advisors want without falling into the failure mode the Contrarian warned about. It is the right operating system for this project.

## The One Thing to Do First

Create a private repository and commit the collaboration skeleton on day one: branch protection, a PR template that requires hypothesis plus experiment evidence, an experiment ledger template, and a decision log. If that foundation exists before students start work, the project will accumulate research capital instead of engineering debris.
