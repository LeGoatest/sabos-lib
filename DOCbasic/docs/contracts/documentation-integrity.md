# Documentation integrity contract

> **Status:** Binding  
> **Scope:** New and materially revised SABOS technical documentation  
> **Owner:** DOCbasic

## Requirements

### DOC-INT-001 — Evidence and state

Authors MUST verify material implementation claims against the owning project's actual source, configuration, tests, or authoritative record. Distinguish implemented, proposed, deprecated, historical and unverified behavior. Do not invent commands, results, features, dates or citations.

### DOC-INT-002 — Knowledge authority

Authors MUST distinguish binding requirements, guidance, practitioner positions, research, examples, and external standards. Identify scope, owner and status for new binding contracts. External material does not become binding without deliberate adoption.

### DOC-INT-003 — Canonical references

Authors MUST maintain valid local references introduced or changed by the task. Link to the canonical source rather than duplicate an obligation. Update directly affected entrypoints and change records when paths or authority change. Record pre-existing broken links separately; do not silently expand scope.

### DOC-INT-004 — Validation honesty

Authors MUST report checks performed, outcomes, and material checks not run. Distinguish deterministic checks from human or semantic review. A passing structural check MUST NOT be presented as evidence of substantive correctness.

### DOC-INT-005 — Preserve semantics

Authors MUST preserve technical meaning, conditions, exceptions, authority and requirement strength in editorial changes. Compare the revision against the baseline. Escalate substantive changes through [change control](../../../governance/change-control.md).

## Boundaries

[READMEbasic](../../../READMEbasic/docs/contracts/readme-integrity.md) retains README-specific authority. Subject systems own their technical facts. [Repository validation](../../../governance/validation.md) controls the overall evidence process.

## Validation

Inspect source evidence and compare the diff. Check changed links, rule references and status. Record any unresolved claim or exception. See [validation](../../validation/README.md).
