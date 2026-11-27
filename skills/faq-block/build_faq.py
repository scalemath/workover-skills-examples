#!/usr/bin/env python3
"""Build an FAQ block from questions.json: [{"q": "...", "a": "..."}, ...].

Usage: python3 build_faq.py questions.json > faq-block.html
"""
import html
import json
import sys
from pathlib import Path

TEMPLATE = Path(__file__).parent / "templates" / "faq.html"


def item(q: str, a: str) -> str:
    return (
        '  <details class="faq-item">\n'
        f"    <summary>{html.escape(q)}</summary>\n"
        f"    <p>{html.escape(a)}</p>\n"
        "  </details>"
    )


def schema(pairs: list[dict]) -> str:
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": p["q"],
                "acceptedAnswer": {"@type": "Answer", "text": p["a"]},
            }
            for p in pairs
        ],
    }
    return json.dumps(data, indent=2, ensure_ascii=False)


def main() -> None:
    pairs = json.loads(Path(sys.argv[1]).read_text())
    out = TEMPLATE.read_text()
    out = out.replace("{{ITEMS}}", "\n".join(item(p["q"], p["a"]) for p in pairs))
    out = out.replace("{{SCHEMA}}", schema(pairs))
    sys.stdout.write(out)


if __name__ == "__main__":
    main()
