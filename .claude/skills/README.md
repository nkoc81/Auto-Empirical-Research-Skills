# Vendored skills

The skills in this folder are copied unchanged from the sources below. Each source's
license is kept in `licenses/`.

## From claesbackman/AI-research-feedback

13 skills from the `Skills/` folder of https://github.com/claesbackman/AI-research-feedback
(commit `429e9f2`). MIT License, copyright (c) 2026 claesbackman:
`licenses/AI-research-feedback-LICENSE`.

`explain-diff`, `explorable-beamer`, `explorable-deck`, `paper-version`, `paper-website`,
`pdf-to-markdown`, `review-grant`, `review-pap`, `review-paper`, `review-paper-checks`,
`review-paper-code`, `review-paper-light`, `voice-builder`

## From jimmc414/kosmos (skills by K-Dense Inc.)

14 skills from https://github.com/jimmc414/kosmos (commit `73f4d2a`). MIT License,
copyright (c) 2025 K-Dense Inc.

From `kosmos-reference/kosmos-claude-scientific-writer/.claude/skills/`
(`licenses/kosmos-claude-scientific-writer-LICENSE`):
`research-grants`, `hypothesis-generation`, `scientific-critical-thinking`, `peer-review`,
`literature-review`, `scholar-evaluation`, `scientific-writing`, `citation-management`,
`venue-templates`

From `kosmos-claude-scientific-skills/scientific-skills/`
(`licenses/kosmos-claude-scientific-skills-LICENSE.md`):
`scientific-brainstorming`, `statistical-analysis`, `exploratory-data-analysis`,
`statsmodels`, `pymc`

`scientific-writing` mentions a `research-lookup` skill for its outlining step. That skill is
not included, because it calls Perplexity through OpenRouter and needs a paid API key;
`scientific-writing` works without it.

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
