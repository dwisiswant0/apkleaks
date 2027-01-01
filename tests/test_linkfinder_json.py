import json
import os
import tempfile
import unittest
from types import SimpleNamespace

from apkleaks.apkleaks import APKLeaks


class LinkFinderJSONTest(unittest.TestCase):
    def test_json_contains_only_filtered_and_unquoted_matches(self):
        with tempfile.TemporaryDirectory() as directory:
            output = os.path.join(directory, "results.json")
            args = SimpleNamespace(file="dummy.apk", json=True, args=None, output=output, pattern=None)
            scanner = APKLeaks(args)
            scanner.out_json["results"] = []
            scanner.extract(
                "LinkFinder",
                ["'Landroidx/appcompat/Widget'", "'https://example.com/api/v1'"],
            )
            scanner.cleanup()
            with open(output) as handle:
                report = json.load(handle)
        self.assertEqual(
            report["results"],
            [{"name": "LinkFinder", "matches": ["https://example.com/api/v1"]}],
        )


if __name__ == "__main__":
    unittest.main()
