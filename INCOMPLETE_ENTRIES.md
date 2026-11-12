# Entries with missing or incomplete information

Audit of 838 entry manifests, including historical revisions. This checks content placeholders and local pinout structure; electrical values and external URLs still require manufacturer verification.

- **0 draft templates** have empty specifications, sources, and body sections.
- **0 published or deprecated manifests** have numbered placeholder pin names and descriptions.
- **0 published or deprecated manifests** have descriptions such as `Pin SW`.
- **0 published or deprecated manifests** have missing or malformed pinout structure.
- **0 published or deprecated manifests** have unsupported pin types or directions.

**Unique entries flagged: 0.**

## Empty draft templates

## Audit criteria

- Draft templates require empty `fields` and `assets` plus an empty body bullet.
- Pinout checks read each published or deprecated manifest's declared JSON files and apply the repository's PINOUT.md value sets.
- Historical revisions under `revisions/` are included so their reader-facing pinouts are checked too.
