# Knowledge tooling

Generate the portable skill pilot from the repository root:

```sh
python tooling/skills/generate.py
python tooling/skills/generate.py --check
```

The generator uses JSON-formatted YAML manifests (a YAML subset) and Python 3.10 or later. It copies selected canonical passages verbatim, checks source status, and records Git blob identifiers. The catalog points to canonical sources; it is not an offline copy of every supporting document. Do not edit generated output. See [governance](../governance/skill-distribution.md).

## Structural validation

Install the validation dependencies from the repository root:

```sh
python -m pip install -r tooling/requirements.txt
python tooling/validate.py
python DOCbasic/validation/check.py
python tooling/skills/generate.py --check
```

Use `python tooling/validate.py --strict-links` to block on Markdown link findings. The default reports repository-wide link findings without blocking historical defects. Machine-schema, duplicate YAML keys and explicit source-path errors are blocking. The validator checks manifest, standard and rule-set structures; other machine records are parsed but their full schema mappings require further work. Anchor extraction is approximate, not an exact GitHub renderer. Case-sensitive CI is authoritative for path casing. External URLs, semantic ID relationships and semantic equivalence are not fully checked. No deployment workflow is involved.
