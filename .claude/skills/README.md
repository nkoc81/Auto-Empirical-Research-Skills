# Vendored skills

These 13 skills are copied unchanged from the `Skills/` folder of
https://github.com/claesbackman/AI-research-feedback (commit `429e9f2`).
They are distributed under the MIT License in `LICENSE`, copyright (c) 2026 claesbackman.

## Recommended plugin, not vendored

The 5 skills of https://github.com/Imbad0202/academic-research-skills
(`academic-paper`, `academic-paper-reviewer`, `academic-pipeline`, `deep-research`,
`sr-screener`) are not copied here. They form a Claude Code plugin that depends on the
repository's shared `shared/`, `scripts/` and `agents/` folders and its hooks, and they
are licensed under CC BY-NC 4.0 (non-commercial use only). Install the plugin instead,
from inside Claude Code:

```
/plugin marketplace add Imbad0202/academic-research-skills
/plugin install academic-research-skills
```

Its SessionStart hook checks GitHub for plugin updates; set `ARS_UPDATE_CHECK=0` to turn that off.
