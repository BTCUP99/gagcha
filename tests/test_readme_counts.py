"""Keep the counts in the README tables in step with the data; they drift when content is added."""
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "gagcha"


def load(name):
    return json.loads((SKILL / "references" / f"{name}.json").read_text(encoding="utf-8"))


def actual():
    actions = load("actions")
    return {
        "actions": len(actions),
        "families": len({action["family"] for action in actions}),
        "packs": len(load("packs")),
        "trends": len(load("trends")["terms"]),
        "tools": len(list((SKILL / "scripts").glob("*.py"))),
    }


# The first cell of each row in the "what's inside" table, per README.
ROWS = {
    "README.md": {"actions": "[动作卡]", "families": "场景类目", "packs": "[成套表情包]", "trends": "[热梗层]", "tools": "工具"},
    "README.en.md": {"actions": "[Action cards]", "families": "Scene categories", "packs": "Sticker packs",
                     "trends": "Trend layer", "tools": "Tools"},
}


def stated(readme, label):
    for line in (ROOT / readme).read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and cells[0].startswith(label) and re.fullmatch(r"\d+", cells[1]):
            return int(cells[1])
    return None


class ReadmeCountTests(unittest.TestCase):
    def test_the_readme_tables_match_the_data(self):
        counts = actual()
        for readme, rows in ROWS.items():
            for key, label in rows.items():
                with self.subTest(readme=readme, row=label):
                    self.assertEqual(stated(readme, label), counts[key])


if __name__ == "__main__":
    unittest.main()
