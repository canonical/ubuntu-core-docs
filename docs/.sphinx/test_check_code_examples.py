"""Regression tests for the documentation example syntax checker."""

import importlib.util
import unittest
from pathlib import Path


SPEC = importlib.util.spec_from_file_location(
    "check_code_examples", Path(__file__).with_name("check_code_examples.py")
)
checker = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checker)


class ExampleSyntaxTests(unittest.TestCase):
    def test_json_placeholders_in_value_member_and_string(self):
        source = '{"name": "...", "value": ..., ... , "items": [1, ...]}'
        self.assertEqual(checker.check_json(source)[0][0], "PASS")

    def test_missing_comma_next_to_placeholder_fails(self):
        source = '{"value": ... "other": 1}'
        self.assertEqual(checker.check_json(source)[0][0], "FAIL")

    def test_json_fragment_and_complete_broken_document(self):
        self.assertEqual(checker.check_json('"name": 1,')[0][0], "SKIP")
        self.assertEqual(checker.check_json('{"name": 1},')[0][0], "SKIP")
        self.assertEqual(checker.check_json('{"name": 1')[0][0], "FAIL")
        self.assertEqual(checker.check_json('{"name": 1,}')[0][0], "FAIL")

    def test_yaml_ellipsis_only_outside_strings(self):
        yaml_example = 'version: "..."\nmore:\n  ...\nlist:\n  - ...\n'
        self.assertEqual(checker.check_yaml(yaml_example)[0][0], "PASS")
        self.assertEqual(checker.check_yaml("a: [1, 2\n")[0][0], "FAIL")

    def test_embedded_json_in_assertion_is_checked(self):
        example = ('type: confdb-schema\nsign-key-sha3-384: key\n\n'
                   '{\n  "storage": {"type": "string" "pattern": "x"}\n}\n\n'
                   'signature\n')
        results = checker.check_yaml(example)
        self.assertEqual([status for status, _, _ in results], ["SKIP", "FAIL"])
        self.assertEqual(results[1][2], 4)


if __name__ == "__main__":
    unittest.main()
