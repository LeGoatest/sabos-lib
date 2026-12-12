# Portable skill distribution

> **Status:** Binding for generated skill packs
> **Scope:** SABOS Lib skill definitions, generation and validation
> **Owner:** Repository governance

The keywords MUST, MUST NOT, SHOULD and MAY follow [BCP 14](../DOCbasic/docs/standards/rfc-2119-8174.md).

- Skill definitions MUST select canonical sources and preserve source authority, scope, conditions and exceptions.
- Generated files MUST NOT become independent sources of truth. Proposed contracts and practitioner positions MUST NOT acquire binding force through export.
- A source status change MUST trigger review before regeneration. The generator MUST fail when an expected source or selected passage cannot be found.
- Generated output MUST be deterministic for identical inputs and MUST pass the freshness check.
- The distribution format SHOULD follow the [Agent Skills specification](https://agentskills.io/specification). Client-specific behavior requires separate verification.
- Pack versions MUST be separate from source contract revisions. Do not invent contract versions. Record source revisions in the generated manifest.
- The canonical source catalog MUST remain resolvable. Offline copies and client adapters MAY be added when needed and independently validated.

DBbasic is the pilot. Its proposed schema integrity contract remains non-binding. The other systems require source selection and independent authority review before export. Tooling and distribution output do not turn SABOS Lib into an application or deployment repository.
