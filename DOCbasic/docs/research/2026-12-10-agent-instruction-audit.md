# Agent instruction audit and migration

> **Status:** Informative validation record  
> **Scope:** All agent instructions in SABOS Lib  
> **Date:** 2026-12-10

## Baseline

Commit: `da4c81ed467ee5c3f5e6b78ec9565bb29b8ab355`. The tree contains 383 Markdown files and 79 AGENTS.md files. This pass covers all 79 agent instruction files; it does not claim a semantic review of every Markdown document.

| System | Agent files checked |
| --- | ---: |
| Root | 1 |
| DBbasic | 2 |
| DOCbasic | 2 |
| DevOpsbasic | 2 |
| READMEbasic | 11 |
| SCAFbasic | 2 |
| SEObasic | 26 |
| TCbasic | 13 |
| Wdbasic | 18 |
| Governance | 2 |

All 79 files were retrieved through the GitHub connector and checked for missing local inline Markdown link targets. The check does not validate fragment anchors, unlinked textual references, external URLs, or every requirement's meaning.

## Findings and corrections

- Root AGENTS.md contained 13964 characters. Detailed subsystem instructions now live in [scoped routing](../../../governance/subsystem-routing.md). The root retains its authority, invariants, mutation gate, required workflow, validation rules and direct subsystem routes. The revised root contains 8558 characters. Existing detailed routing was preserved verbatim except for relative link destinations.
- One stale parent-authority link in SEObasic's measurement contracts now points to the current invariants router.
- Fourteen stale local-link occurrences across eight Wdbasic agent files were corrected. Targets include the current core contract, standards registry, and owning changelog.
- Obsolete Wdbasic scope labels in the affected files now identify their actual directories.
- Changelogs record the corrections. No workflow, source code, technical requirement, or historical quotation was rewritten.

## Semantic review boundaries

The routing extraction preserves its original content, requirement strength, conditions and authority. The nested corrections resolve moved references rather than introduce new policy. Remaining legacy documents require targeted semantic review; do not rewrite historical wording or change domain-defined requirement semantics solely to meet an editorial preference.

Local Git access is blocked by DNS resolution. Python and Vale were not run against a complete checkout. Link inspection uses the committed GitHub tree and fetched Markdown files.

## Contract and governance review

A second targeted structural review inspected 27 Markdown files: the contract directories, SEObasic cross-domain invariants, the WDBASIC core contract, and the named repository governance documents, including the routing document. This selection includes a template and contract indexes. All 27 files were fetched and no missing local inline link targets were found.

The review also compared DOC-WRITE-001 with WDBASIC's declared requirement-language convention and BCP 14. DOCbasic now clarifies that capitalization defines BCP 14 keyword interpretation; it does not invalidate an existing ordinary-language obligation or a domain-specific convention. No existing requirement was weakened. DBbasic and SCAFbasic proposals remain non-binding.

This was a focused requirement-language and routing review, not a complete semantic certification of all contracts or all 383 baseline Markdown files.

## Continuation

Prioritize binding contracts and active knowledge indexes, then profiles and current guidance. Preserve research, historical references, and canonical practitioner wording. Record baseline and newly introduced findings separately.
