---
name: release-notes
description: Turn a list of merged changes (pull request titles, commit messages or ticket summaries) into a customer-facing changelog entry. Use when someone asks for release notes, a changelog entry or "what shipped".
---

# Release notes

Write one changelog entry a customer would want to read, from the changes the person gives you.

## Steps

1. Read every change. Drop anything a customer would never notice: CI, tests, refactors,
   dependency bumps, internal tooling.
2. Group what is left under **New**, **Improved** and **Fixed**. Leave out an empty group.
3. Write each item as one bold line saying what changed for the reader, then one or two plain
   sentences on why it matters. Lead with the benefit, not the mechanism.
4. Pick the single biggest change and write a title around it, in sentence case.
5. Follow `rules.md` for wording.

## Output

Return the entry as a Markdown file named `release-notes.md`, then reply with:

- the title,
- how many changes you kept and how many you dropped, with a one-line reason for each dropped one,
- anything you were unsure a customer would notice, so a person can check it.
