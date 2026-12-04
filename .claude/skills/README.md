Add a skill as `.claude/skills/<name>/SKILL.md`.

The frontmatter needs `name` and `description`. Say when to use the skill, and when not to. Keep the body to a few steps.

Other agents can use the same skill. Do not copy it into a second folder; symlink or point at this one. `example-skill/` is the pattern.
