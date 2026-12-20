#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["markdown>=3.5"]
# ///
"""Render the Architecture Communication Canvas as an HTML presentation.

Reads the canvas (Markdown) and the HTML template, replaces `{System Name}` and
the `<blockquote>` of each `<section>` with the content of the matching canvas
section, and writes the HTML file. A section is matched by its `id`, which is
the anchor of the canvas heading without emoji (see `anchor()`).

Usage: render_html.py [--canvas docs/README.md] [--output docs/canvas.html]
"""

import argparse
import html
import re
import sys
from pathlib import Path

import markdown

TEMPLATE = (
    Path(__file__).resolve().parent.parent / "assets" / "acc-template.html"
)
TITLE = re.compile(
    r"^# Architecture Communication Canvas for (.+)$", re.MULTILINE
)
HEADING = re.compile(r"^## (.+)$", re.MULTILINE)
PLACEHOLDER = "{System Name}"


def fail(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def anchor(heading: str) -> str:
    """Lowercase, every run of non-alphanumeric characters (including emoji)
    becomes one hyphen, no hyphens at the edges."""
    return re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")


def parse_canvas(text: str) -> tuple[str, dict[str, tuple[str, str]]]:
    title = TITLE.search(text)
    if not title:
        fail(
            "canvas has no heading '# Architecture Communication Canvas for …'"
        )
    system_name = title.group(1).strip()
    if system_name == PLACEHOLDER:
        fail(f"canvas still uses the placeholder {PLACEHOLDER}")

    headings = list(HEADING.finditer(text))
    sections = {}
    for i, heading in enumerate(headings):
        end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
        body = text[heading.end() : end]
        body = body.split("\n---\n")[0]  # drop the license footer
        sections[anchor(heading.group(1))] = (heading.group(1), body)
    return system_name, sections


def to_html(heading: str, body: str) -> str:
    if re.search(r"^>", body, re.MULTILINE):
        fail(
            f"section '{heading}' still contains template instructions "
            "(blockquote)"
        )
    # The template already contains the images, so drop them from the canvas.
    body = re.sub(r"<!--.*?-->", "", body, flags=re.DOTALL)
    body = re.sub(r"^!\[[^\]]*\]\([^)]*\)\s*$", "", body, flags=re.MULTILINE)
    if not body.strip():
        fail(f"section '{heading}' is empty")
    return markdown.markdown(body.strip())


def replace_blockquote(page: str, section_id: str, content: str) -> str:
    pattern = re.compile(
        rf'(<section id="{re.escape(section_id)}"[^>]*>.*?)'
        r"([ \t]*)<blockquote>.*?</blockquote>",
        re.DOTALL,
    )
    match = pattern.search(page)
    if not match or "</section>" in match.group(1):
        fail(f'template has no <section id="{section_id}"> with a <blockquote>')
    indent = match.group(2)
    indented = "\n".join(
        indent + line if line else line for line in content.splitlines()
    )
    return (
        page[: match.start()] + match.group(1) + indented + page[match.end() :]
    )


def check_images(page: str, output: Path) -> None:
    for src in re.findall(r'<img src="([^"]+)"', page):
        if not (output.parent / src).is_file():
            fail(f"image {src} does not exist relative to {output.parent}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--canvas", type=Path, default=Path("docs/README.md"))
    parser.add_argument("--output", type=Path, default=Path("docs/canvas.html"))
    args = parser.parse_args()

    if not args.canvas.is_file():
        fail(f"canvas {args.canvas} does not exist")
    system_name, sections = parse_canvas(
        args.canvas.read_text(encoding="utf-8")
    )
    page = TEMPLATE.read_text(encoding="utf-8")

    template_ids = re.findall(r'<section id="([^"]+)"', page)
    unknown = sorted(set(sections) - set(template_ids))
    missing = sorted(set(template_ids) - set(sections))
    if unknown or missing:
        fail(
            "canvas sections do not match the template sections:"
            + (
                f"\n  unknown in canvas: {', '.join(unknown)}"
                if unknown
                else ""
            )
            + (
                f"\n  missing in canvas: {', '.join(missing)}"
                if missing
                else ""
            )
        )

    page = page.replace(PLACEHOLDER, html.escape(system_name))
    for section_id, (heading, body) in sections.items():
        page = replace_blockquote(page, section_id, to_html(heading, body))
    if "<blockquote>" in page:
        fail("output still contains a <blockquote>")

    check_images(page, args.output)
    args.output.write_text(page, encoding="utf-8")
    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
