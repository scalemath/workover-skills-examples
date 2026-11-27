---
name: faq-block
description: Build a ready-to-paste FAQ block (HTML with FAQPage structured data) from a list of questions and answers, styled with the brand colors in the template. Use when someone asks for an FAQ section, FAQ schema or an accordion of questions.
---

# FAQ block

`build_faq.py` is the source of truth for the markup. Read it and `templates/faq.html` before
writing anything, and produce exactly what the script would produce for the person's questions.
If you cannot run the script, follow it by hand and say so.

## Steps

1. Collect the questions and answers from the person. Tighten each answer to at most three
   sentences without changing what it says.
2. Build the block the way `build_faq.py` does: fill `templates/faq.html`, one `<details>` per
   question, and the JSON-LD `FAQPage` script with the same text.
3. Use the colors and font from the template's `:root` variables. Never pick your own.

## Output

Return `faq-block.html` as a file. In your reply, say how many questions it holds, and list any
answer you shortened so a person can check it still says the same thing. To build it with the
script instead, run `python3 build_faq.py questions.json > faq-block.html`.
