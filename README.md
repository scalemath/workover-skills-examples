# Workover skills examples

Four example Agent skills you can connect to Workover AI. Each folder under `skills/` holds a
`SKILL.md` and the files it uses, the same format coding agents such as Claude Code read.

| Skill | What it does |
| --- | --- |
| `release-notes` | Turns a list of merged changes into a customer-facing changelog entry. |
| `support-to-article` | Turns a solved support conversation into a help article draft. |
| `brand-voice` | Rewrites a passage in the house voice described in `voice.md`. |
| `faq-block` | Builds a ready-to-paste FAQ block from questions and answers, using its template and script. |

## Use them in Workover

1. In Workover, open **Settings → Skills** and choose **Connect a skills repository**.
2. Pick this repository, the `main` branch and the `skills` folder.
3. Choose which skills to bring in and who can use each one.
4. In Workover AI, type `/` and pick a skill.

Fork the repository to change the skills for your team. Workover keeps a connected repository in
sync, so a change merged here reaches everyone who uses the skill.

MIT licensed.
