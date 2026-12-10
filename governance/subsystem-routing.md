# Subsystem routing

> **Status:** Binding operational routing  
> **Scope:** Repository subsystem work  
> **Parent authority:** [Repository agent instructions](../AGENTS.md)

Read only the applicable section and its referenced sources. Inherit repository governance. The detailed routes below preserve the original root instructions; moving them does not change authority or obligations.

### WDBASIC

Read:

1. [`Wdbasic/README.md`](../Wdbasic/README.md)
2. [`Wdbasic/AGENTS.md`](../Wdbasic/AGENTS.md)
3. [`Wdbasic/docs/README.md`](../Wdbasic/docs/README.md)
4. [`Wdbasic/docs/core-invariants/README.md`](../Wdbasic/docs/core-invariants/README.md)
5. [`Wdbasic/docs/core-invariants/contract.md`](../Wdbasic/docs/core-invariants/contract.md)
6. nearest local `AGENTS.md` and applicable contracts

Implementation/review validation guidance: [`Wdbasic/docs/core-invariants/measurable-evidence/engineering-validation.md`](../Wdbasic/docs/core-invariants/measurable-evidence/engineering-validation.md).

### TCBasic

Read:

1. [`TCbasic/README.md`](../TCbasic/README.md)
2. [`TCbasic/AGENTS.md`](../TCbasic/AGENTS.md)
3. [`TCbasic/docs/README.md`](../TCbasic/docs/README.md)
4. [`TCbasic/docs/architecture/rules.md`](../TCbasic/docs/architecture/rules.md)
5. nearest local `AGENTS.md` and applicable contracts/positions
6. [`TCbasic/src/`](../TCbasic/src/) only as canonical reference CSS when implementation detail matters
7. [`TCbasic/examples/`](../TCbasic/examples/) only as illustrative adoption evidence

SABOS Lib does **not** build, package, publish, or release TCBasic. Do not recreate `package.json`, `dist/`, repository build pipelines, or npm-release machinery without explicit governed scope.

### SEObasic

Read:

1. [`SEObasic/README.md`](../SEObasic/README.md)
2. [`SEObasic/AGENTS.md`](../SEObasic/AGENTS.md)
3. [`SEObasic/docs/README.md`](../SEObasic/docs/README.md)
4. nearest domain `AGENTS.md` / README and applicable contracts
5. positions, research, standards, references, glossaries, measurement definitions, or examples only as relevant

Canonical T.E.S.T.I.N.G. location: [`SEObasic/docs/strategies/content/testing-philosophy.md`](../SEObasic/docs/strategies/content/testing-philosophy.md). Do not redefine its letters or normalize its canonical wording.

Measurement work follows [`SEObasic/docs/measurement/contracts/metric-semantics.md`](../SEObasic/docs/measurement/contracts/metric-semantics.md).

[`SEObasic/examples/`](../SEObasic/examples/) is illustrative. A future `playbooks/` artifact root should be created only when real reusable operational playbooks exist.

### READMEbasic

For README creation/material restructuring or READMEbasic changes, read:

1. [`READMEbasic/README.md`](../READMEbasic/README.md)
2. [`READMEbasic/AGENTS.md`](../READMEbasic/AGENTS.md)
3. [`READMEbasic/docs/README.md`](../READMEbasic/docs/README.md)
4. [`READMEbasic/docs/contracts/readme-integrity.md`](../READMEbasic/docs/contracts/readme-integrity.md)
5. applicable profile/position/local `AGENTS.md`
6. research, standards, references, resources, templates, or examples only as relevant

[`READMEbasic/templates/README-template.md`](../READMEbasic/templates/README-template.md) is a reusable starting artifact, not a mandatory checklist. README claims must be verified against project evidence.

### DevOpsbasic

For branch strategy, GitHub Actions, CI/CD, cPanel deployment, environment separation, or framework-specific operational pipelines, read:

1. [`DevOpsbasic/README.md`](../DevOpsbasic/README.md)
2. [`DevOpsbasic/AGENTS.md`](../DevOpsbasic/AGENTS.md)
3. [`DevOpsbasic/docs/README.md`](../DevOpsbasic/docs/README.md)
4. [`DevOpsbasic/docs/branching/branch-model.md`](../DevOpsbasic/docs/branching/branch-model.md) when `main` / `dev` / `prod` semantics or promotion are in scope
5. [`DevOpsbasic/docs/deployment/cpanel-api.md`](../DevOpsbasic/docs/deployment/cpanel-api.md) for cPanel API/deployment work
6. [`DevOpsbasic/docs/frameworks/laravel-ci.md`](../DevOpsbasic/docs/frameworks/laravel-ci.md) for Laravel CI/shared-hosting pipelines
7. [`DevOpsbasic/templates/`](../DevOpsbasic/templates/README.md) only as reusable starting artifacts; inspect the adopting project's actual manifests, scripts, paths, versions, and secrets before adoption

Do not infer production from the default branch. Under the standard DevOpsbasic model, `main` is the governance/control plane, `dev` is active development, and `prod` is the production line. Production deployment must resolve from `prod` unless the adopting project explicitly defines another contract.

### DBbasic

For relational schema design, SQL integrity, keys/junction tables, tenant isolation, triggers, transaction concurrency, indexing, engine selection, or database migration/recovery, read:

1. [`DBbasic/README.md`](../DBbasic/README.md)
2. [`DBbasic/AGENTS.md`](../DBbasic/AGENTS.md)
3. [`DBbasic/docs/README.md`](../DBbasic/docs/README.md)
4. [`DBbasic/docs/positions/relational-design.md`](../DBbasic/docs/positions/relational-design.md)
5. applicable DBbasic engine profile and primary sources
6. [`DBbasic/examples/sqlite/`](../DBbasic/examples/sqlite/README.md) only when illustrative SQLite behavior is relevant

DBbasic's research is evidence, not an automatic binding standard. Its schema-integrity contract remains **proposed** until deliberately adopted. Do not infer or change an application's actual schema, permissions, secrets or deployment solely from the DBbasic example.

### SCAFbasic

For site or application architecture selection, MVC/HMVC/DDD, module and package boundaries, folder conventions, naming, source/generated output or reference repository trees, read:

1. [`SCAFbasic/README.md`](../SCAFbasic/README.md)
2. [`SCAFbasic/AGENTS.md`](../SCAFbasic/AGENTS.md)
3. [`SCAFbasic/docs/README.md`](../SCAFbasic/docs/README.md)
4. [`SCAFbasic/docs/models/README.md`](../SCAFbasic/docs/models/README.md) and applicable model family
5. [`SCAFbasic/docs/selection/decision-guide.md`](../SCAFbasic/docs/selection/decision-guide.md) when selecting or comparing layouts
6. Applicable user-established/project architecture and governing neighboring subsystem contracts

Model definitions and examples are guidance, not automatic authorization to restructure existing projects. SCAFbasic's structure-review contract is **proposed**, not binding.

### DOCbasic

For documentation standards, agent instructions, technical prose, terminology, inline/API/architecture documentation or validation, read [`DOCbasic/README.md`](../DOCbasic/README.md), [`DOCbasic/AGENTS.md`](../DOCbasic/AGENTS.md) and the applicable profile and contracts. DOCbasic does not authorize implementation changes or override subject-specific requirements.
