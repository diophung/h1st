"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def pins(path, package):
    text = (ROOT / path).read_text(encoding="utf-8")
    pattern = rf"^\s*{re.escape(package)}\s*==\s*([^\s#;]+)"
    return re.findall(pattern, text, re.MULTILINE | re.IGNORECASE)


class DependencySecurity(unittest.TestCase):
    def test_tensorflow_h1st_h1st_req_dev_txt(self):
        values = pins("h1st/h1st/requirements.dev.txt", "tensorflow")
        self.assertTrue(values, "Missing tensorflow h1st/h1st/req.dev.txt")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.11.1"))


if __name__ == "__main__":
    unittest.main()
