import unittest

from validate_governance import CONTACT, REPORT_GUIDE, validate_inventory, validate_security


SECURITY = f"""# Security policy

## Reporting a vulnerability

[Private guide]({REPORT_GUIDE})
[Contact]({CONTACT})

## Supported versions and response
"""

MATRIX = """## Public governance matrix

| Repository | Tier | Default branch | Status in inventory |
|---|---|---|---|
| `sample-tool` | A | `main` | Active; tier baseline applies |
| `sample-archive` | C | `stable` | Archived; no settings rollout |

The snapshot contains 3 original repositories: 2 public and 1 private.
"""


class GovernanceTests(unittest.TestCase):
    def test_valid_documents(self):
        self.assertEqual(validate_security(SECURITY), [])
        self.assertEqual(validate_inventory(MATRIX), [])

    def test_reporting_links_must_be_in_the_reporting_section(self):
        wrong_section = SECURITY.replace(f"[Contact]({CONTACT})", "")
        wrong_section += f"[Contact]({CONTACT})\n"
        self.assertIn("missing or incorrect contact fallback link", validate_security(wrong_section))

    def test_link_must_point_to_private_reporting_guide(self):
        replaced = SECURITY.replace(REPORT_GUIDE, "https://example.com/public-issues")
        self.assertIn("missing or incorrect private reporting guide link", validate_security(replaced))

    def test_duplicate_repositories_are_case_insensitive(self):
        duplicate = MATRIX.replace("sample-archive", "SAMPLE-TOOL")
        self.assertIn("matrix row 2: duplicate repository", validate_inventory(duplicate))

    def test_archive_cannot_get_an_active_tier(self):
        mismatch = MATRIX.replace("| C |", "| B |")
        self.assertIn("matrix row 2: archived entries must be Tier C", validate_inventory(mismatch))

    def test_counts_agree_with_public_rows_and_total(self):
        mismatch = MATRIX.replace("2 public", "1 public")
        errors = validate_inventory(mismatch)
        self.assertIn("public inventory count does not match the table", errors)
        self.assertIn("public and private counts do not add up to the total", errors)

    def test_row_with_missing_column_is_rejected(self):
        missing = MATRIX.replace("| `main` ", "")
        self.assertIn("matrix row 1: expected four columns", validate_inventory(missing))

    def test_tier_branch_and_status_are_validated(self):
        invalid = MATRIX.replace("| A | `main` | Active; tier baseline applies", "| D | | Unknown")
        errors = validate_inventory(invalid)
        self.assertIn("matrix row 1: expected tier A, B or C", errors)
        self.assertIn("matrix row 1: missing or malformed default branch", errors)
        self.assertIn("matrix row 1: invalid inventory status", errors)
