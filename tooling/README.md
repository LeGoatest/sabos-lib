# Knowledge tooling

Generate the portable skill pilot from the repository root:

```sh
python tooling/skills/generate.py
python tooling/skills/generate.py --check
```

The generator uses JSON-formatted YAML manifests (a YAML subset) and Python 3.10 or later. It copies selected canonical passages verbatim, checks source status, and records Git blob identifiers. The catalog points to canonical sources; it is not an offline copy of every supporting document. Do not edit generated output. See [governance](../governance/skill-distribution.md).
