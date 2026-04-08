#!/usr/bin/env python3
import argparse
import re
import sys
from pathlib import Path


REQUIRED_SECTIONS = [
    "Research Hypothesis",
    "Scope",
    "Linked Issue",
    "Experiment Evidence",
    "Expected Metric Movement",
    "Scientific Meaning",
    "Checklist",
]

SECTION_PATTERN = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
PLACEHOLDER_PATTERN = re.compile(
    r"^(tbd|todo|pending|will add later|same as above|to be added)$",
    re.IGNORECASE,
)
ISSUE_PATTERN = re.compile(r"#\d+|\bN/?A\b", re.IGNORECASE)


def normalize_content(content: str) -> str:
    content = re.sub(r"<!--.*?-->", "", content, flags=re.DOTALL)
    content = content.replace("_No response_", "")
    return content.strip()


def parse_sections(body: str) -> dict[str, str]:
    matches = list(SECTION_PATTERN.finditer(body))
    sections = {}
    for index, match in enumerate(matches):
        name = match.group(1).strip()
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(body)
        sections[name] = body[start:end]
    return sections


def validate_body(body: str) -> list[str]:
    issues = []
    sections = parse_sections(body)

    for section in REQUIRED_SECTIONS:
        if section not in sections:
            issues.append(f"Missing section: {section}")
            continue

        normalized = normalize_content(sections[section])
        if not normalized:
            issues.append(f"Section is empty: {section}")
            continue

        if PLACEHOLDER_PATTERN.fullmatch(normalized):
            issues.append(f"Section contains placeholder text: {section}")

    linked_issue = normalize_content(sections.get("Linked Issue", ""))
    if linked_issue and not ISSUE_PATTERN.search(linked_issue):
        issues.append("Linked Issue must contain a GitHub issue reference like #123 or N/A")

    return issues


def read_body(path_arg: str) -> str:
    if path_arg == "-":
        return sys.stdin.read()
    return Path(path_arg).read_text(encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate PR body sections for research evidence.")
    parser.add_argument("body_path", help="Path to a markdown file containing the PR body, or - for stdin.")
    args = parser.parse_args()

    issues = validate_body(read_body(args.body_path))
    if issues:
        for issue in issues:
            print(issue)
        return 1

    print("PR evidence check passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
