# Optional Vale starting configuration

This configuration checks a small set of review-worthy filler words in Markdown. It does not implement the ASD-STE100 dictionary or verify semantic quality.

From the repository root, with Vale installed, run:

```sh
vale --config=DOCbasic/validation/vale/.vale.ini DOCbasic/docs
```

Warnings require human review. Adapt scope and vocabulary before adoption. This configuration does not run in CI automatically.
