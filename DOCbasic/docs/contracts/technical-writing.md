# Technical writing contract

> **Status:** Binding  
> **Scope:** New and materially revised SABOS technical documentation  
> **Owner:** DOCbasic

This contract applies to human and AI authoring. Subject contracts and repository governance retain precedence over editorial preferences.

## Requirements

### DOC-WRITE-001 — Explicit requirement language

Authors MUST use uppercase MUST, MUST NOT, SHOULD, SHOULD NOT, or MAY for requirements expressed with BCP 14 keywords in new normative contracts and specifications. Include an interpretation statement or link to [BCP 14](../standards/rfc-2119-8174.md). Under the BCP 14 convention, lowercase words do not acquire special BCP 14 meanings. Existing domain contracts may establish binding requirements in ordinary language or use a different declared convention. Preserve their requirement strength during edits.

### DOC-WRITE-002 — Terminology integrity

Authors MUST use the owning domain's canonical terms consistently. Preserve exact API names, code identifiers, paths, commands, units, acronyms and formal titles. Define unfamiliar terms once and link to their owner. Do not silently redefine terms or introduce competing synonyms.

### DOC-WRITE-003 — Procedural clarity

Authors SHOULD use active voice, a direct verb, and one principal action per procedural step. Identify the actor when necessary. Target at most 20 words per procedural sentence when this preserves meaning. State conditions before the dependent action when practical. Keep prerequisite, action, result and failure handling distinct.

### DOC-WRITE-004 — Scope and purpose

Authors SHOULD choose one primary reader need and document type. Keep operational instructions short; link deeper explanations, evidence and examples. Avoid filler, repetition, unsupported intensifiers, and vague references. Use meaningful link text and headings.

### DOC-WRITE-005 — Exceptions

Authors MUST preserve quoted material, historical wording where material, canonical terminology, exact code and domain semantics. An editorial exception MUST NOT weaken a binding obligation. Record material exceptions with scope and reason; seek governed approval if the exception changes a contract.

## Interpretation

The uppercase keywords are interpreted as in [BCP 14](../standards/rfc-2119-8174.md). SHOULD allows a justified exception. The sentence-length target is advisory, not a conformance score.

## Validation

Review edited prose for meaning, obligation strength, precision, and reader fit. Use deterministic checks for mechanically testable requirements; do not infer clarity or formal ASD-STE100 compliance from a linter. See [validation](../../validation/README.md).
