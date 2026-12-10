# Documentation standards evidence review

> **Status:** Informative research synthesis  
> **Scope:** SABOS documentation and agent instructions  
> **Owner:** DOCbasic

**Review date:** 2026-12-10

## Question

Which existing standards provide useful practices without introducing aerospace publication overhead or redundant agent context?

## Findings

- ASD-STE100 Issue 9 provides a controlled language model for technical writing; software-specific terminology requires adaptation.
- S1000D provides a modular publication model. Its reuse and provenance concepts fit canonical Markdown, but its XML and CSDB machinery are unnecessary for current scope.
- BCP 14 provides established requirement-level terminology. SABOS already uses uppercase normative language.
- ISO 24495-1 provides plain-language principles; the public catalog supports applicability, not a complete compliance assessment.
- Diátaxis distinguishes four reader needs; it complements rather than replaces SABOS authority and knowledge-type folders.
- Developer style guides and tooling support selective mechanical review. Lint findings are not evidence of factual or semantic correctness.

## Limits and counterevidence

The primary sources establish intent and conventions, not measured improvement in SABOS agent outcomes. No controlled experiment or repository-wide readability benchmark was performed. The full ISO standards were not inspected. The earlier [machine-readable research](../../../MACHINE-READABLE-AGENT-SPECS-RESEARCH.md) warns against duplicating prose or overloading persistent context. Apply targeted rules and test on representative tasks before broad rollout.

## Adoption

The user authorized the documentation roadmap. The [contracts](../README.md#contracts) adopt a limited internal policy; source records remain informative. The [source registry](../references/primary-sources.md) records provenance.
