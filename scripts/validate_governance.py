"""Check the community policy and public inventory without network access."""

import re
import sys
from pathlib import Path


REPORT_GUIDE = (
    "https://docs.github.com/en/code-security/how-tos/"
    "report-and-fix-vulnerabilities/report-privately"
)
CONTACT = "https://giadaware-portal.giancarlo-cicellyn.workers.dev/contatti/"
MATRIX_COLUMNS = ("Repository", "Tier", "Default branch", "Status in inventory")


def validate_security(document):
    errors = []
    if not document.startswith("# Security policy\n"):
        errors.append("missing Security policy title")
    reporting = re.search(
        r"^## Reporting a vulnerability\n(.*?)(?=^#{1,2} |\Z)",
        document,
        re.M | re.S,
    )
    if not reporting:
        return errors + ["missing vulnerability reporting section"]
    if not re.search(r"^## Supported versions and response\s*$", document, re.M):
        errors.append("missing supported versions and response section")
    links = set(re.findall(r"(?<!!)\[[^]\n]+\]\(([^)\s]+)\)", reporting[1]))
    for description, url in (("private reporting guide", REPORT_GUIDE), ("contact fallback", CONTACT)):
        if url not in links:
            errors.append(f"missing or incorrect {description} link")
    return errors


def table_cells(line):
    return tuple(cell.strip() for cell in line.strip().strip("|").split("|"))


def validate_inventory(document):
    errors = []
    matrix = re.search(
        r"^## Public governance matrix\n(.*?)(?=^#{1,2} |\Z)", document, re.M | re.S
    )
    if not matrix:
        return ["missing public governance matrix"]
    block = [line.strip() for line in matrix[1].strip().splitlines()]
    paragraphs = "\n".join(block).split("\n\n", 1)
    rows = paragraphs[0].splitlines()
    if (
        len(rows) < 3
        or table_cells(rows[0]) != MATRIX_COLUMNS
        or not re.fullmatch(r"\|(?:\s*:?-{3,}:?\s*\|){4}", rows[1])
    ):
        return ["invalid or empty public governance table"]
    names = set()
    for number, line in enumerate(rows[2:], start=1):
        cells = table_cells(line)
        if not (line.startswith("|") and line.endswith("|") and len(cells) == 4):
            errors.append(f"matrix row {number}: expected four columns")
            continue
        name, tier, branch, status = cells
        if not re.fullmatch(r"`[a-zA-Z0-9._-]+`", name):
            errors.append(f"matrix row {number}: invalid repository name")
        elif name.casefold() in names:
            errors.append(f"matrix row {number}: duplicate repository")
        names.add(name.casefold())
        if tier not in {"A", "B", "C"}:
            errors.append(f"matrix row {number}: expected tier A, B or C")
        if not re.fullmatch(r"`[^\s`]+`", branch):
            errors.append(f"matrix row {number}: missing or malformed default branch")
        if status not in {"Active; tier baseline applies", "Archived; no settings rollout"}:
            errors.append(f"matrix row {number}: invalid inventory status")
        if status == "Archived; no settings rollout" and tier != "C":
            errors.append(f"matrix row {number}: archived entries must be Tier C")
    counts = re.search(
        r"The snapshot contains (\d+) original repositories: (\d+) public and (\d+) private\.",
        paragraphs[1] if len(paragraphs) > 1 else "",
    )
    if not counts:
        errors.append("missing inventory summary counts")
    else:
        total, public, private = map(int, counts.groups())
        if public != len(names) or public != len(rows) - 2:
            errors.append("public inventory count does not match the table")
        if total != public + private:
            errors.append("public and private counts do not add up to the total")
    return errors


def main():
    root = Path(__file__).resolve().parents[1]
    failed = False
    for filename, validate in (
        ("SECURITY.md", validate_security),
        ("docs/sheriff-governance.md", validate_inventory),
    ):
        try:
            errors = validate((root / filename).read_text(encoding="utf-8"))
        except (OSError, UnicodeError):
            errors = ["could not read the file as UTF-8"]
        for error in errors:
            print(f"{filename}: {error}", file=sys.stderr)
        failed |= bool(errors)
    if not failed:
        print("Security policy and public governance inventory validated.")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
