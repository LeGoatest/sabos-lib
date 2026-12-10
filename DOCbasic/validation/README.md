# Documentation validation

Run the dependency-free structural check with Python 3.10 or later from the repository root:

```sh
python3 DOCbasic/validation/check.py
```

The check verifies rule IDs, canonical heading mappings, keyword strength, registry fields and relative Markdown link targets in DOCbasic. It does not validate link anchors, external URL availability, prose quality, technical facts or formal JSON Schema conformance. Validate the JSON instance with a Draft 2020-12 validator when available.

## Review levels

| Check | Tool or method | Applicability |
| --- | --- | --- |
| Structural rule mapping and local file links | check.py | DOCbasic |
| Full schema validation | JSON Schema Draft 2020-12 | Rule projection |
| Prose and terminology | [Vale](https://vale.sh/) | Optional adopter configuration |
| Markdown formatting | [markdownlint](https://github.com/DavidAnson/markdownlint) | Optional |
| External links | [Lychee](https://lychee.cli.rs/) | Optional |
| API specifications | [Spectral](https://stoplight.io/open-source/spectral) | Applicable API ruleset |
| Source reference | [Doxygen](https://www.doxygen.nl/) | Existing project configuration |
| Meaning, status, evidence and exceptions | Human or independent semantic review | Material changes |

Use the optional [Vale configuration](vale/README.md) as a starting point. Do not turn warnings into blocking failures without a reviewed baseline. Do not modify existing deployment workflows.

Report pass, fail, blocked, not run, or requires review separately. A structural pass does not establish external compliance.
