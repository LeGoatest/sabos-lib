# Repository Agent Instructions

> **Status:** Binding  
> **Scope:** Entire repository  
> **Purpose:** Route agents into authoritative governance while keeping persistent instruction context small.

## Mission

> **Preserve known-good behavior. Make the smallest coherent change. Do not silently redefine established contracts.**

Agent preference is not authority.

## Read first

For any repository change:

1. Read [`governance/README.md`](governance/README.md).
2. Read [`governance/authority.md`](governance/authority.md).
3. Read [`governance/invariants.md`](governance/invariants.md).
4. For prior-state recovery, multi-phase/resumable work, approval/continuation semantics, material context uncertainty/freshness, or material agent execution/verification, read [`governance/agent-operations/README.md`](governance/agent-operations/README.md) and the applicable contracts, especially [`governance/agent-operations/contracts/execution-verification.md`](governance/agent-operations/contracts/execution-verification.md) for command/prerequisite/completion behavior.
5. For `*basic` work, read [`governance/knowledge-system-model.md`](governance/knowledge-system-model.md).
6. Read the affected subsystem `README.md` and `AGENTS.md`.
7. Read the subsystem's `docs/README.md` / `docs/AGENTS.md` when present.
8. Read the nearest local `AGENTS.md`, binding contracts, and applicable practitioner positions.
9. Use [`governance/change-control.md`](governance/change-control.md) when the task crosses a mutation gate.
10. Validate according to [`governance/validation.md`](governance/validation.md).

The research supporting this structure is recorded in [`governance/research-basis.md`](governance/research-basis.md) and [`governance/agent-operations/research/`](governance/agent-operations/research/); it is not ordinary required reading.

## Non-negotiable invariants

Agents MUST:

- preserve working behavior outside requested scope;
- make the smallest coherent change that fully satisfies the request;
- inspect actual repository state before asserting implementation facts;
- recover durable project state from repository sources before relying on incomplete conversational recollection when the repository can reasonably resolve it;
- distinguish current repository context from historical, stale, or superseded material when freshness affects the task;
- preserve established findings, constraints, decisions, and approved scope across analysis, implementation, validation, and documentation unless new evidence or the user changes them;
- preserve user-established architecture, naming, terminology, workflow, and knowledge authority unless explicitly changed;
- preserve the distinction between practitioner positions, contracts, standards, research, references, examples, glossaries, subject artifacts, and validation evidence;
- distinguish pre-existing failures from failures introduced by the current change;
- report validation honestly.

Agents MUST NOT:

- perform opportunistic refactors or cleanup;
- reorganize working architecture merely because another structure appears cleaner;
- add/remove dependencies or build systems without a concrete requirement;
- delete code/files/configuration merely because they look unused;
- weaken tests/contracts to accommodate a regression;
- overwrite unrelated user work or use destructive shortcuts for validation;
- silently reinterpret canonical terminology, acronyms, historical material, practitioner positions, or subsystem contracts;
- turn one research source, platform recommendation, example, or common industry practice into a binding contract without explicit adoption;
- solve context uncertainty by indiscriminately loading all available repository documentation.

Full invariant definitions: [`governance/invariants.md`](governance/invariants.md).

## Knowledge-system structure

Where applicable, a `*basic` system separates:

```text
root        identity / authority routing / changelog
docs/       accumulated governed knowledge
artifact    canonical source, templates, playbooks, schemas, etc. when real
examples/   illustrative usage/cases
```

Do not create artifact directories merely for symmetry. Use `dist/` only for actual generated/distribution output.

Moving a document does not change its substantive authority by itself.

## Mutation gate

A governed mutation changes architecture, tooling assumptions, public contracts, persistent semantics, established directory/naming conventions, subsystem authority, canonical definitions, or repository governance.

Before an **unrequested** governed mutation, provide:

```text
Proposed mutation:
Why it is necessary:
Affected files/contracts/behavior:
Regression risk:
Smaller alternative considered:
Validation plan:
```

Then obtain explicit approval.

If the user explicitly requested that exact mutation, additional permission is not required; keep affected governance, documentation, artifacts, and changelogs synchronized.

Concise approval/continuation semantics are governed by [`governance/agent-operations/contracts/approval-semantics.md`](governance/agent-operations/contracts/approval-semantics.md).

## Required workflow

```text
inspect
→ selectively recover relevant context
→ reconcile material freshness/supersession
→ resolve authority, outcome, scope, and acceptance criteria
→ discover authoritative commands and prerequisite order
→ establish baseline when material
→ preserve current task/approval state
→ checkpoint only when resumability/complexity warrants it
→ make smallest coherent change
→ run prerequisite-gated validation
→ compare against baseline/contract
→ reconcile scope/completion evidence
→ report evidence and gaps
```

Do not repeatedly re-inspect unchanged material without a concrete reason. Do not restart a completed task phase or discard approved scope merely because work moves into a later phase.

## Documentation routing

For new or materially revised technical documentation, read [`DOCbasic/README.md`](DOCbasic/README.md) and its applicable writing and integrity contracts. Preserve local subject authority and READMEbasic requirements. Retrieve profiles and evidence only when relevant.

## Subsystem routing

### WDBASIC

Read:

1. [`Wdbasic/README.md`](Wdbasic/README.md)
2. [`Wdbasic/AGENTS.md`](Wdbasic/AGENTS.md)
3. [`Wdbasic/docs/README.md`](Wdbasic/docs/README.md)
4. [`Wdbasic/docs/core-invariants/README.md`](Wdbasic/docs/core-invariants/README.md)
5. [`Wdbasic/docs/core-invariants/contract.md`](Wdbasic/docs/core-invariants/contract.md)
6. nearest local `AGENTS.md` and applicable contracts

Implementation/review validation guidance: [`Wdbasic/docs/core-invariants/measurable-evidence/engineering-validation.md`](Wdbasic/docs/core-invariants/measurable-evidence/engineering-validation.md).

### TCBasic

Read:

1. [`TCbasic/README.md`](TCbasic/README.md)
2. [`TCbasic/AGENTS.md`](TCbasic/AGENTS.md)
3. [`TCbasic/docs/README.md`](TCbasic/docs/README.md)
4. [`TCbasic/docs/architecture/rules.md`](TCbasic/docs/architecture/rules.md)
5. nearest local `AGENTS.md` and applicable contracts/positions
6. [`TCbasic/src/`](TCbasic/src/) only as canonical reference CSS when implementation detail matters
7. [`TCbasic/examples/`](TCbasic/examples/) only as illustrative adoption evidence

SABOS Lib does **not** build, package, publish, or release TCBasic. Do not recreate `package.json`, `dist/`, repository build pipelines, or npm-release machinery without explicit governed scope.

### SEObasic

Read:

1. [`SEObasic/README.md`](SEObasic/README.md)
2. [`SEObasic/AGENTS.md`](SEObasic/AGENTS.md)
3. [`SEObasic/docs/README.md`](SEObasic/docs/README.md)
4. nearest domain `AGENTS.md` / README and applicable contracts
5. positions, research, standards, references, glossaries, measurement definitions, or examples only as relevant

Canonical T.E.S.T.I.N.G. location: [`SEObasic/docs/strategies/content/testing-philosophy.md`](SEObasic/docs/strategies/content/testing-philosophy.md). Do not redefine its letters or normalize its canonical wording.

Measurement work follows [`SEObasic/docs/measurement/contracts/metric-semantics.md`](SEObasic/docs/measurement/contracts/metric-semantics.md).

[`SEObasic/examples/`](SEObasic/examples/) is illustrative. A future `playbooks/` artifact root should be created only when real reusable operational playbooks exist.

### READMEbasic

For README creation/material restructuring or READMEbasic changes, read:

1. [`READMEbasic/README.md`](READMEbasic/README.md)
2. [`READMEbasic/AGENTS.md`](READMEbasic/AGENTS.md)
3. [`READMEbasic/docs/README.md`](READMEbasic/docs/README.md)
4. [`READMEbasic/docs/contracts/readme-integrity.md`](READMEbasic/docs/contracts/readme-integrity.md)
5. applicable profile/position/local `AGENTS.md`
6. research, standards, references, resources, templates, or examples only as relevant

[`READMEbasic/templates/README-template.md`](READMEbasic/templates/README-template.md) is a reusable starting artifact, not a mandatory checklist. README claims must be verified against project evidence.

### DevOpsbasic

For branch strategy, GitHub Actions, CI/CD, cPanel deployment, environment separation, or framework-specific operational pipelines, read:

1. [`DevOpsbasic/README.md`](DevOpsbasic/README.md)
2. [`DevOpsbasic/AGENTS.md`](DevOpsbasic/AGENTS.md)
3. [`DevOpsbasic/docs/README.md`](DevOpsbasic/docs/README.md)
4. [`DevOpsbasic/docs/branching/branch-model.md`](DevOpsbasic/docs/branching/branch-model.md) when `main` / `dev` / `prod` semantics or promotion are in scope
5. [`DevOpsbasic/docs/deployment/cpanel-api.md`](DevOpsbasic/docs/deployment/cpanel-api.md) for cPanel API/deployment work
6. [`DevOpsbasic/docs/frameworks/laravel-ci.md`](DevOpsbasic/docs/frameworks/laravel-ci.md) for Laravel CI/shared-hosting pipelines
7. [`DevOpsbasic/templates/`](DevOpsbasic/templates/README.md) only as reusable starting artifacts; inspect the adopting project's actual manifests, scripts, paths, versions, and secrets before adoption

Do not infer production from the default branch. Under the standard DevOpsbasic model, `main` is the governance/control plane, `dev` is active development, and `prod` is the production line. Production deployment must resolve from `prod` unless the adopting project explicitly defines another contract.

### DBbasic

For relational schema design, SQL integrity, keys/junction tables, tenant isolation, triggers, transaction concurrency, indexing, engine selection, or database migration/recovery, read:

1. [`DBbasic/README.md`](DBbasic/README.md)
2. [`DBbasic/AGENTS.md`](DBbasic/AGENTS.md)
3. [`DBbasic/docs/README.md`](DBbasic/docs/README.md)
4. [`DBbasic/docs/positions/relational-design.md`](DBbasic/docs/positions/relational-design.md)
5. applicable DBbasic engine profile and primary sources
6. [`DBbasic/examples/sqlite/`](DBbasic/examples/sqlite/README.md) only when illustrative SQLite behavior is relevant

DBbasic's research is evidence, not an automatic binding standard. Its schema-integrity contract remains **proposed** until deliberately adopted. Do not infer or change an application's actual schema, permissions, secrets or deployment solely from the DBbasic example.

### SCAFbasic

For site or application architecture selection, MVC/HMVC/DDD, module and package boundaries, folder conventions, naming, source/generated output or reference repository trees, read:

1. [`SCAFbasic/README.md`](SCAFbasic/README.md)
2. [`SCAFbasic/AGENTS.md`](SCAFbasic/AGENTS.md)
3. [`SCAFbasic/docs/README.md`](SCAFbasic/docs/README.md)
4. [`SCAFbasic/docs/models/README.md`](SCAFbasic/docs/models/README.md) and applicable model family
5. [`SCAFbasic/docs/selection/decision-guide.md`](SCAFbasic/docs/selection/decision-guide.md) when selecting or comparing layouts
6. Applicable user-established/project architecture and governing neighboring subsystem contracts

Model definitions and examples are guidance, not automatic authorization to restructure existing projects. SCAFbasic's structure-review contract is **proposed**, not binding.

### DOCbasic

For documentation standards, agent instructions, technical prose, terminology, inline/API/architecture documentation or validation, read [`DOCbasic/README.md`](DOCbasic/README.md), [`DOCbasic/AGENTS.md`](DOCbasic/AGENTS.md) and the applicable profile and contracts. DOCbasic does not authorize implementation changes or override subject-specific requirements.

## Commands and evidence

Never invent build/test commands from convention. Read the owning project manifest/workflow/documentation when an adopting implementation actually has commands.

For material agent work, follow [`governance/agent-operations/contracts/execution-verification.md`](governance/agent-operations/contracts/execution-verification.md): identify observable acceptance criteria, respect prerequisite order, do not run dependent checks on invalid prerequisites, and distinguish prose guidance from mechanical enforcement.

SABOS Lib itself is primarily a knowledge repository; absence of repository build tooling is not a validation failure.

When a check cannot be run, state that it was not run and why. Do not convert documentation inspection into a build/browser/conformance pass.

## Definition of done

A material task is complete only when, as applicable:

- requested behavior/knowledge exists;
- intended files were actually changed;
- canonical paths and local authority links are correct;
- relevant available validation/evidence was reviewed;
- approved scope and actual changes were reconciled;
- active durable checkpoints/plans were updated or completed when the task used them;
- unrelated drift was checked;
- pre-existing and new failures were distinguished;
- unperformed validation was disclosed;
- no unapproved governed mutation was introduced;
- subsystem/root changelogs were updated for notable changes.

## Governing maxim

> **Preserve invariants. Minimize scope. Validate independently. Escalate mutations.**
