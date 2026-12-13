import unittest, hashlib, json
from research.datasets.linguabase_definition_duplicate_logic import analyze_definition_rows, normalize_word, normalize_definition, select_full_fallback_rows, definition_row_decision

class LinguabaseDefinitionDuplicateLogicTests(unittest.TestCase):
    def test_word_normalization_matches_normalizer(self):
        self.assertEqual(normalize_word("  Bank  OF  AMERICA "),"bank of america")

    def test_exact_duplicate_definition_rows_are_classified_separately(self):
        summary,queue=analyze_definition_rows([
            (1,"bank","A financial institution."),
            (2,"Bank","A financial institution."),
            (3,"river","The land beside a river."),
        ],"core","definitions.core.parquet")
        self.assertEqual(summary["duplicate_word_key_count"],1)
        self.assertEqual(summary["same_definition_repeated_group_count"],1)
        self.assertEqual(queue[0]["reason"],"same_definition_repeated")
        self.assertEqual(queue[0]["distinct_normalized_definition_count"],1)

    def test_whitespace_and_case_variants_are_normalization_equivalent(self):
        summary,queue=analyze_definition_rows([
            (1,"bank","A financial institution."),
            (2,"BANK","  a FINANCIAL   institution.  "),
        ],"core","definitions.core.parquet")
        self.assertEqual(summary["normalization_equivalent_variant_group_count"],1)
        self.assertEqual(queue[0]["reason"],"normalization_equivalent_variants")

    def test_multiple_distinct_definitions_are_not_called_conflicts(self):
        summary,queue=analyze_definition_rows([
            (1,"bank","A financial institution."),
            (2,"bank","The land beside a river."),
        ],"core","definitions.core.parquet")
        self.assertEqual(summary["multiple_distinct_definition_group_count"],1)
        self.assertEqual(queue[0]["reason"],"multiple_distinct_definitions")
        self.assertEqual(queue[0]["distinct_normalized_definition_count"],2)

    def test_review_queue_contains_no_plaintext_words_or_definitions(self):
        _,queue=analyze_definition_rows([
            (1,"privateword","Private definition one."),
            (2,"privateword","Private definition two."),
        ],"core","definitions.core.parquet")
        text=str(queue)
        self.assertNotIn("privateword",text)
        self.assertNotIn("Private definition",text)
        self.assertIn("word_key_sha256",text)
        self.assertIn("normalized_definition_hash",text)

    def test_word_key_hash_matches_duplicate_payload_audit_key_contract(self):
        _,queue=analyze_definition_rows([
            (1,"Bank","first definition"),
            (2,"BANK","second definition"),
        ],"core","definitions.core.parquet")
        normalized_key="bank"
        expected=hashlib.sha256(json.dumps({"key_columns":["word"],"key":(normalized_key,)},ensure_ascii=False,
            sort_keys=True,default=str,separators=(",",":")).encode("utf-8")).hexdigest()
        self.assertEqual(queue[0]["word_key_sha256"],expected)

    def test_source_record_hash_matches_general_normalizer_contract(self):
        word="bank"; definition="A financial institution."
        _,queue=analyze_definition_rows([(17,word,definition),(18,word,definition)],"core","definitions.core.parquet")
        expected=hashlib.sha256(json.dumps([word,definition],ensure_ascii=False).encode("utf-8")).hexdigest()
        self.assertEqual(queue[0]["rows"][0]["source_record_hash"],expected)

    def test_multiple_distinct_definition_rows_are_preserved_as_candidates(self):
        decision=definition_row_decision("bank","A financial institution.",2)
        self.assertTrue(decision["emit"])
        self.assertEqual(decision["review_reasons"],["multiple_rows_for_word_key"])

    def test_exact_duplicate_definition_rows_are_also_preserved_with_review_flag(self):
        decision=definition_row_decision("bank","A financial institution.",2)
        self.assertTrue(decision["emit"])
        self.assertIn("multiple_rows_for_word_key",decision["review_reasons"])

    def test_empty_definition_is_withheld_even_when_word_key_is_repeated(self):
        decision=definition_row_decision("bank","   ",2)
        self.assertFalse(decision["emit"])
        self.assertIn("multiple_rows_for_word_key",decision["review_reasons"])
        self.assertIn("empty_definition",decision["review_reasons"])

    def test_full_fallback_excludes_every_word_seen_in_core(self):
        rows=[(1,"coreword","a"),(2,"fallbackword","b"),(3,"fallbackword","c")]
        selected=list(select_full_fallback_rows(rows,{"coreword"}))
        self.assertEqual([x[1] for x in selected],["fallbackword","fallbackword"])

if __name__=="__main__":
    unittest.main()
