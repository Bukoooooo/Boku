import json
import unittest

from research.datasets.oewn_strict_json import strict_json_loads


class StrictOewnJsonTests(unittest.TestCase):
    def test_unique_nested_json_is_accepted(self):
        self.assertEqual(
            strict_json_loads('{"entries":[{"lemma":"sample","senses":[{"id":"1"}]}]}'),
            {"entries": [{"lemma": "sample", "senses": [{"id": "1"}]}]},
        )

    def test_duplicate_root_key_is_rejected_without_echoing_the_key(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key") as caught:
            strict_json_loads('{"private_lexical_form":"sampleword","private_lexical_form":"otherword"}')
        self.assertNotIn("sampleword", str(caught.exception))
        self.assertNotIn("otherword", str(caught.exception))

    def test_duplicate_nested_key_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            strict_json_loads('{"entries":[{"lemma":"first","lemma":"second"}]}')

    def test_duplicate_key_in_array_item_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            strict_json_loads('[{"relation":"exemplifies","relation":"antonym"}]')

    def test_invalid_json_still_raises_json_decode_error(self):
        with self.assertRaises(json.JSONDecodeError):
            strict_json_loads('{"entries":')


if __name__ == "__main__":
    unittest.main()
