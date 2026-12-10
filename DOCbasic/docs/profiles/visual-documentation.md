# Visual documentation

> **Status:** Optional adoption guidance  
> **Scope:** Technical diagrams and explanatory visual artifacts  
> **Owner:** DOCbasic

Apply the [writing](../contracts/technical-writing.md) and [integrity](../contracts/documentation-integrity.md) contracts. Subject owners retain authority over technical facts.

## Select the representation

Use prose or a table if a diagram adds no information. Choose a view by the reader's question:

| Question | View |
| --- | --- |
| What connects to what? | Architecture or dependency diagram |
| How do actors interact? | Sequence or swimlane |
| Which decisions or states control behavior? | Flowchart or state diagram |
| What data exists and how is it related? | Entity-relationship diagram |
| What changed? | Before/after architecture or comparison |

Prefer a versioned textual source such as Mermaid for frequently revised diagrams. Use static HTML with inline SVG, standalone SVG or PNG for presentation and publication when visual control matters. Retain an editable canonical source and document the relationship between source and exports. No renderer is mandatory.

## Design and verification

- Identify scope, audience, source revision, and current or proposed state.
- Verify nodes, directions, boundaries and labels against authoritative evidence.
- Use consistent alignment, spacing, typography and semantic color roles. A 4px grid and limited focal accents are optional techniques.
- Keep labels readable at the intended output size. Avoid decorative elements that obscure meaning.
- Provide a concise accessible text equivalent. Do not encode meaning through color alone.
- Check rendered output for clipping, overlaps, missing labels and incorrect connectors.
- Prefer local assets and system fonts for offline or private diagrams. Disclose external resource requests and obtain applicable permission before enabling them.
- Preserve exact identifiers and do not expose secrets, private data or unapproved infrastructure details.

Record which semantic, structural, accessibility and render checks ran. Do not claim a visual pass without rendering.

## Evidence and limitations

[Diagram Design skill](https://github.com/cathrynlavery/diagram-design/blob/b24d8b1db9202cd0603350b0da429053bf9e7310/skills/diagram-design/SKILL.md), [style guide](https://github.com/cathrynlavery/diagram-design/blob/b24d8b1db9202cd0603350b0da429053bf9e7310/skills/diagram-design/references/style-guide.md), and [privacy policy](https://github.com/cathrynlavery/diagram-design/blob/b24d8b1db9202cd0603350b0da429053bf9e7310/PRIVACY.md), reviewed 2026-12-10, provide practitioner guidance on type selection, editorial SVG design and brand tokens. The upstream templates use remote fonts by default. The project is MIT-licensed; its recommendations are not a formal standard or proof of accessibility, and its rendering tools have not been independently executed for this review.

This profile neither installs the skill nor adopts its design rules as universal requirements. See [architecture documentation](architecture-documentation.md) and [validation](../../validation/README.md).
