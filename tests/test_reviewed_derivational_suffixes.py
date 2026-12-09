import json
import unittest
from pathlib import Path


class ReviewedDerivationalSuffixesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path("data/research/derivational_suffixes_reviewed.json")
        cls.data = json.loads(path.read_text(encoding="utf-8"))

    def test_expected_high_frequency_suffix_inventory_is_present(self):
        records = self.data["records"]
        self.assertEqual(len(records), 235)
        ids = {record["affix_id"] for record in records}
        for suffix in (
            "ly", "ness", "er", "able", "less", "like", "ing", "y",
            "ist", "ism", "eth", "ity", "est", "ed", "al", "ize",
            "ic", "ally", "ish", "ation", "ful", "ability", "ization",
            "ship", "ment", "ion", "ian", "or", "ive", "ee", "hood",
            "ate", "ward", "proof", "istic", "ify", "ery", "ification",
            "oid", "ary", "head", "ware", "isation", "ry", "cy", "ial",
            "ese", "ette", "scape", "worthy", "esque", "ance", "ine",
            "ant", "wards", "ence", "ible", "ory", "ster", "ase", "th",
            "itis", "ome", "ess", "some", "ise", "wise", "en", "ite",
            "dom", "ling", "ical", "let", "man", "ous", "age", "an", "ie", "s", "wide", "free", "wear", "gate", "most", "in", "le", "o", "son", "woman", "ville", "work", "land", "side", "fest", "fy", "tion", "eer", "ics", "ative", "arian", "iform", "osis", "kin", "ium", "iferous", "ferous", "phile", "ure", "athon", "core", "ual", "ably", "fold", "craft", "omics", "aholic", "t", "n", "ar", "on", "et", "ton", "speak", "kind", "ia", "ide", "ridden", "burger", "atory", "genic", "phobic", "holic", "ent", "atic", "itude", "fication", "metry", "scope", "genesis", "mania", "pathy", "ocracy", "ose", "ule", "bound", "ologist", "bot", "centric", "emia", "oma", "ious", "icity", "phobe", "ana", "ty", "yl", "aceous", "person", "off", "ass", "tard", "ane", "eme", "iana", "ista", "n't", "sies",
        ):
            self.assertIn("suffix:" + suffix, ids)

    def test_second_batch_distinguishes_bound_suffixes_from_compound_elements(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["suffix:ase"]["classification"], "technical_enzyme_suffix")
        self.assertEqual(by_id["suffix:ome"]["classification"], "technical_complete_set_suffix")
        self.assertEqual(by_id["suffix:itis"]["classification"], "medical_suffix")
        self.assertEqual(by_id["suffix:proof"]["classification"], "protective_suffix")
        self.assertEqual(by_id["suffix:head"]["classification"], "historical_derivational_suffix")
        self.assertEqual(by_id["suffix:ware"]["classification"], "multisense_suffix_or_compound_element")
        self.assertEqual(by_id["suffix:ification"]["classification"], "layered_nominal_suffix")
        self.assertEqual(by_id["suffix:ward"]["classification"], "directional_suffix")
        self.assertEqual(by_id["suffix:man"]["classification"], "free_compound_element")
        self.assertEqual(by_id["suffix:wise"]["classification"], "adverb_forming_multisense_suffix")
        self.assertEqual(by_id["suffix:en"]["classification"], "multisense_derivational_and_inflectional_suffix")


    def test_third_batch_keeps_multisense_and_compound_elements_distinct(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["suffix:ess"]["classification"], "gendered_person_noun_suffix")
        self.assertEqual(by_id["suffix:some"]["classification"], "multisense_derivational_suffix")
        self.assertEqual(by_id["suffix:ise"]["classification"], "multisense_suffix_and_spelling_variant")
        self.assertEqual(by_id["suffix:en"]["classification"], "multisense_derivational_and_inflectional_suffix")
        self.assertEqual(by_id["suffix:ite"]["classification"], "highly_multisense_noun_and_adjective_suffix")
        self.assertEqual(by_id["suffix:ical"]["classification"], "variant_and_layered_adjective_suffix")
        self.assertEqual(by_id["suffix:man"]["classification"], "free_compound_element")
        self.assertIn("not a bound derivational suffix", by_id["suffix:man"]["rationale"])
        self.assertIn("chromosome", by_id["suffix:some"]["rationale"])
        self.assertIn("past-participle", by_id["suffix:en"]["rationale"])


    def test_fourth_batch_keeps_ous_and_age_multisense(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["suffix:ous"]["classification"], "multisense_adjective_forming_suffix")
        self.assertIn("lower of two possible valence states", by_id["suffix:ous"]["rationale"])
        self.assertEqual(by_id["suffix:age"]["classification"], "multisense_nominal_suffix")
        self.assertIn("place or location", by_id["suffix:age"]["rationale"])
        self.assertFalse(by_id["suffix:ous"]["edge_approved"])
        self.assertFalse(by_id["suffix:age"]["edge_approved"])


    def test_fifth_batch_keeps_an_ie_and_s_morphology_distinct(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["suffix:an"]["classification"], "multisense_noun_and_adjective_suffix")
        self.assertIn("origin, association", by_id["suffix:an"]["rationale"])
        self.assertEqual(by_id["suffix:ie"]["classification"], "multisense_hypocoristic_and_diminutive_suffix")
        self.assertIn("shortening or clipping", by_id["suffix:ie"]["rationale"])
        self.assertEqual(by_id["suffix:s"]["classification"], "mixed_inflectional_and_lexicalized_s_ending")
        self.assertIn("third-person singular", by_id["suffix:s"]["rationale"])
        for key in ("suffix:an", "suffix:ie", "suffix:s"):
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])


    def test_sixth_batch_distinguishes_suffixes_and_suffixoids(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["suffix:wide"]["classification"], "adjectival_and_adverbial_suffix")
        self.assertIn("throughout the whole", by_id["suffix:wide"]["rationale"])
        self.assertEqual(by_id["suffix:free"]["classification"], "adjectival_suffix_or_free_compound_element")
        self.assertIn("no-charge sense", by_id["suffix:free"]["rationale"])
        self.assertEqual(by_id["suffix:wear"]["classification"], "productive_compound_forming_suffixoid")
        self.assertIn("affixoid/semi-affix", by_id["suffix:wear"]["rationale"])
        self.assertEqual(by_id["suffix:gate"]["classification"], "productive_scandal_naming_suffix")
        self.assertIn("Watergate", by_id["suffix:gate"]["rationale"])
        self.assertEqual(by_id["suffix:most"]["classification"], "spatial_superlative_suffix")
        self.assertIn("Old English -mest", by_id["suffix:most"]["rationale"])


    def test_seventh_batch_preserves_technical_historical_and_compound_forms(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["suffix:in"]["classification"], "technical_chemical_noun_forming_suffix")
        self.assertIn("proteins, enzymes", by_id["suffix:in"]["rationale"])
        self.assertEqual(by_id["suffix:le"]["classification"], "historical_homonymous_multisense_suffixes")
        self.assertIn("several historical suffixes", by_id["suffix:le"]["rationale"])
        self.assertEqual(by_id["suffix:o"]["classification"], "colloquial_and_clipping_suffix")
        self.assertIn("clipping or shortening", by_id["suffix:o"]["rationale"])
        self.assertEqual(by_id["suffix:son"]["classification"], "patronymic_matronymic_surname_suffix")
        self.assertIn("hereditary surnames", by_id["suffix:son"]["rationale"])
        self.assertEqual(by_id["suffix:woman"]["classification"], "gendered_free_compound_and_combining_element")
        self.assertIn("gender-neutral", by_id["suffix:woman"]["rationale"])
        self.assertEqual(by_id["suffix:ville"]["classification"], "toponymic_and_informal_locative_suffixoid")
        self.assertEqual(by_id["suffix:work"]["classification"], "free_compound_element")
        self.assertEqual(by_id["suffix:land"]["classification"], "free_geographic_compound_element")
        self.assertEqual(by_id["suffix:side"]["classification"], "locative_compound_forming_suffixoid")
        self.assertEqual(by_id["suffix:fest"]["classification"], "event_forming_combining_form")
        for key in ("suffix:in", "suffix:le", "suffix:o", "suffix:son", "suffix:woman", "suffix:ville", "suffix:work", "suffix:land", "suffix:side", "suffix:fest"):
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])


    def test_eighth_batch_classifies_common_and_technical_suffixes(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:fy": "verb_forming_causative_and_inchoative_suffix",
            "suffix:tion": "multisense_abstract_noun_forming_suffix",
            "suffix:eer": "agent_and_association_noun_suffix",
            "suffix:ics": "field_activity_and_quality_noun_suffix",
            "suffix:ative": "multisense_tendency_and_relation_adjective_suffix",
            "suffix:arian": "person_and_adherent_noun_adjective_suffix",
            "suffix:iform": "adjectival_shape_combining_form",
            "suffix:osis": "medical_and_general_process_condition_noun_suffix",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["classification"], classification)
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])


    def test_ninth_batch_preserves_historical_and_layered_suffix_analyses(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:kin": "historical_diminutive_suffix_with_homonymous_free_element",
            "suffix:ium": "technical_latinized_noun_suffix",
            "suffix:iferous": "adjectival_bearing_combining_form_with_linking_i",
            "suffix:ferous": "adjectival_bearing_combining_form",
            "suffix:phile": "person_or_thing_affinity_combining_form",
            "suffix:ure": "multisense_abstract_noun_suffix",
            "suffix:athon": "event_forming_libfix_or_suffix",
            "suffix:core": "modern_style_and_genre_combining_form",
            "suffix:ual": "historical_or_allomorphic_adjective_ending",
            "suffix:ably": "layered_adverb_forming_sequence_able_plus_ly",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["classification"], classification)
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("otherkin", by_id["suffix:kin"]["rationale"])


    def test_eleventh_batch_distinguishes_inflectional_endings_and_place_compounds(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:t": "heterogeneous_surface_ending_with_inflectional_t_allomorphs",
            "suffix:n": "heterogeneous_surface_ending_with_inflectional_n_allomorphs",
            "suffix:ar": "multisense_agent_and_relation_suffix",
            "suffix:on": "technical_particle_and_minimal_unit_suffix",
            "suffix:et": "historical_diminutive_noun_suffix",
            "suffix:ton": "historical_toponymic_settlement_element",
            "suffix:speak": "modern_compound_forming_combining_element",
            "suffix:kind": "free_category_compound_element",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["classification"], classification)
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("not one coherent", by_id["suffix:t"]["rationale"])
        self.assertIn("not one general", by_id["suffix:n"]["rationale"])

    def test_every_classification_has_evidence_and_no_edge_approval(self):
        self.assertTrue(self.data["shared_sources"])
        for record in self.data["records"]:
            self.assertTrue(record["rationale"])
            self.assertTrue(record["source_ids"])
            self.assertTrue(all(0 <= source_id < len(self.data["shared_sources"]) for source_id in record["source_ids"]))
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])

    def test_inflectional_and_mixed_suffixes_are_not_silently_derivational(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["suffix:eth"]["classification"], "inflectional_suffix")
        self.assertEqual(by_id["suffix:est"]["classification"], "inflectional_suffix")
        self.assertEqual(
            by_id["suffix:ing"]["classification"],
            "mixed_derivational_inflectional_suffix",
        )
        self.assertEqual(
            by_id["suffix:ed"]["classification"],
            "mixed_inflectional_and_lexicalized_suffix",
        )
        self.assertEqual(
            by_id["suffix:er"]["classification"],
            "homonymous_or_multisense_suffix",
        )


    def test_tenth_batch_preserves_numeric_technical_and_compound_elements(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["suffix:fold"]["classification"], "numeric_multiplicative_adjective_and_adverb_suffix")
        self.assertIn("multiplicative sense", by_id["suffix:fold"]["rationale"])
        self.assertEqual(by_id["suffix:craft"]["classification"], "free_compound_forming_second_element")
        self.assertIn("free compound-forming element", by_id["suffix:craft"]["rationale"])
        self.assertEqual(by_id["suffix:omics"]["classification"], "technical_layered_field_forming_suffix")
        self.assertIn("-ome + -ics", by_id["suffix:omics"]["rationale"])
        self.assertEqual(by_id["suffix:aholic"]["classification"], "humorous_addiction_forming_libfix")
        self.assertIn("libfix", by_id["suffix:aholic"]["rationale"])
        for key in ("suffix:fold", "suffix:craft", "suffix:omics", "suffix:aholic"):
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")



    def test_twelfth_batch_preserves_classical_technical_and_compound_boundaries(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:ia": "multisense_classical_noun_forming_and_plural_ending",
            "suffix:ide": "technical_chemical_compound_noun_suffix",
            "suffix:ridden": "participial_compound_forming_second_element",
            "suffix:burger": "food_name_combining_form_extracted_from_hamburger",
            "suffix:atory": "historical_adjective_suffix_with_affix_replacement",
            "suffix:genic": "layered_generation_and_suitability_adjective_forming_element",
            "suffix:phobic": "phobe_plus_ic_adjective_forming_combining_element",
            "suffix:holic": "variant_addiction_forming_libfix",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["classification"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("plural", by_id["suffix:ia"]["rationale"])
        self.assertIn("not a bound suffix", by_id["suffix:ridden"]["rationale"])
        self.assertIn("affix replacement", by_id["suffix:atory"]["rationale"])
        self.assertIn("-gen + -ic", by_id["suffix:genic"]["rationale"])
        self.assertIn("variant of -aholic", by_id["suffix:holic"]["rationale"])



    def test_thirteenth_batch_preserves_free_compounds_and_technical_sequences(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:bound": "multisense_free_compound_forming_adjectival_element",
            "suffix:ologist": "layered_subject_expert_combining_form",
            "suffix:bot": "modern_secreted_automated_program_combining_form",
            "suffix:centric": "center_and_focus_adjective_forming_combining_form",
            "suffix:emia": "medical_blood_condition_noun_suffix",
            "suffix:oma": "medical_tumor_noun_suffix",
            "suffix:ious": "adjective_forming_allomorph_or_variant_of_ous",
            "suffix:icity": "layered_ic_plus_ity_abstract_noun_sequence",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["classification"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("not a bound suffix", by_id["suffix:bound"]["rationale"])
        self.assertIn("robot", by_id["suffix:bot"]["rationale"])
        self.assertIn("-gen", by_id["suffix:ologist"]["rationale"]) if "-gen" in by_id["suffix:ologist"]["rationale"] else self.assertIn("-ology", by_id["suffix:ologist"]["rationale"])
        self.assertIn("blood condition", by_id["suffix:emia"]["rationale"])
        self.assertIn("tumor", by_id["suffix:oma"]["rationale"])
        self.assertIn("-ic + -ity", by_id["suffix:icity"]["rationale"])



    def test_fourteenth_batch_preserves_specialized_and_sensitive_suffix_labels(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:phobe": "person_noun_combining_form_corresponding_to_phobia",
            "suffix:ana": "collection_and_memorabilia_noun_suffix",
            "suffix:ty": "homonymous_abstract_quality_and_tens_suffixes",
            "suffix:yl": "chemical_radical_naming_suffix",
            "suffix:aceous": "learned_adjective_forming_suffix",
            "suffix:person": "gender_neutral_role_and_number_compound_element",
            "suffix:off": "particle_derived_compound_noun_element",
            "suffix:ass": "vulgar_colloquial_intensifying_and_nominalizing_morpheme",
            "suffix:tard": "highly_derogatory_ableist_libfix",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["classification"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("two historically unrelated suffixes", by_id["suffix:ty"]["rationale"].lower())
        self.assertIn("monovalent radicals", by_id["suffix:yl"]["rationale"])
        self.assertIn("not a bound suffix", by_id["suffix:person"]["rationale"])
        self.assertIn("vulgar", by_id["suffix:ass"]["rationale"])
        self.assertIn("ableist", by_id["suffix:tard"]["rationale"])
        self.assertEqual(by_id["suffix:ass"]["illustrative_examples"], [])
        self.assertEqual(by_id["suffix:tard"]["illustrative_examples"], [])



    def test_fourteenth_batch_preserves_learned_suffixes_and_combining_forms(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:ent": "multisense_adjective_and_agent_noun_suffix",
            "suffix:atic": "learned_multisense_adjective_suffix",
            "suffix:itude": "abstract_quality_and_state_noun_suffix",
            "suffix:fication": "layered_fy_plus_ation_process_noun_sequence",
            "suffix:metry": "technical_measurement_noun_combining_form",
            "suffix:scope": "instrument_for_viewing_noun_combining_form",
            "suffix:genesis": "origin_or_formation_noun_combining_form",
            "suffix:mania": "obsessive_preoccupation_noun_forming_combining_element",
            "suffix:pathy": "multisense_feeling_disease_noun_combining_form",
            "suffix:ocracy": "government_or_rule_system_noun_combining_form",
            "suffix:ose": "multisense_adjective_and_chemical_nomenclature_suffix",
            "suffix:ule": "diminutive_or_part_noun_suffix",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["classification"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("two distinct", by_id["suffix:ent"]["rationale"])
        self.assertIn("layered", by_id["suffix:fication"]["rationale"])
        self.assertIn("combining form", by_id["suffix:scope"]["rationale"])
        self.assertIn("distinct uses", by_id["suffix:ose"]["rationale"])


    def test_fifteenth_batch_preserves_learned_and_technical_suffixes(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:ent": "multisense_adjective_and_agent_noun_suffix",
            "suffix:atic": "learned_multisense_adjective_suffix",
            "suffix:itude": "abstract_quality_and_state_noun_suffix",
            "suffix:fication": "layered_fy_plus_ation_process_noun_sequence",
            "suffix:metry": "technical_measurement_noun_combining_form",
            "suffix:scope": "instrument_for_viewing_noun_combining_form",
            "suffix:genesis": "origin_or_formation_noun_combining_form",
            "suffix:mania": "obsessive_preoccupation_noun_forming_combining_element",
            "suffix:pathy": "multisense_feeling_disease_noun_combining_form",
            "suffix:ocracy": "government_or_rule_system_noun_combining_form",
            "suffix:ose": "multisense_adjective_and_chemical_nomenclature_suffix",
            "suffix:ule": "diminutive_or_part_noun_suffix",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["classification"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("intermediate -fy verb", by_id["suffix:fication"]["rationale"])
        self.assertIn("clinical", by_id["suffix:mania"]["rationale"])
        self.assertIn("sugar", by_id["suffix:ose"]["rationale"])



    def test_sixteenth_batch_preserves_technical_and_compound_formations(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:ean": "orthographic_allomorph_of_an_ian_geographical_and_relational_suffix",
            "suffix:rix": "stem_replacement_residue_of_feminine_agent_suffix_trix",
            "suffix:uria": "medical_urine_presence_or_condition_suffix",
            "suffix:mobile": "automobile_extracted_vehicle_or_service_combining_form",
            "suffix:cast": "broadcast_extracted_media_transmission_splinter",
            "suffix:ene": "multisense_chemical_and_demonymic_ending",
            "suffix:ergic": "technical_activated_sensitive_releasing_combining_form",
            "suffix:tastic": "playful_evaluative_libfix_from_fantastic",
            "suffix:long": "duration_and_direction_free_compound_second_element",
            "suffix:ade": "multisense_action_result_agent_beverage_noun_suffix",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["classification"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("stem-replacement", by_id["suffix:rix"]["rationale"])
        self.assertIn("double bond", by_id["suffix:ene"]["rationale"])
        self.assertIn("broadcast", by_id["suffix:cast"]["rationale"])
        self.assertIn("not a bound suffix", by_id["suffix:long"]["rationale"])



    def test_sixteenth_batch_preserves_technical_and_non_derivational_endings(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:ane": "chemical_saturated_hydrocarbon_nomenclature_suffix",
            "suffix:eme": "linguistic_unit_noun_combining_form",
            "suffix:ista": "person_follower_or_enthusiast_noun_suffix",
            "suffix:iana": "collection_associated_with_person_place_or_period_noun_suffix",
            "suffix:n't": "negative_auxiliary_inflectional_suffix",
            "suffix:sies": "heterogeneous_playful_surface_ending_not_single_suffix",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["classification"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("not a general English noun suffix", by_id["suffix:ane"]["rationale"])
        self.assertIn("linguistic system", by_id["suffix:eme"]["rationale"])
        self.assertIn("disapproving", by_id["suffix:ista"]["rationale"])
        self.assertIn("collection", by_id["suffix:iana"]["rationale"])
        self.assertIn("not derivational", by_id["suffix:n't"]["rationale"])
        self.assertIn("not a productive suffix", by_id["suffix:sies"]["rationale"])


    def test_seventeenth_batch_distinguishes_chemical_linguistic_and_loan_suffixes(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:ane": "chemical_saturated_hydrocarbon_nomenclature_suffix",
            "suffix:eme": "linguistic_unit_noun_combining_form",
            "suffix:iana": "collection_associated_with_person_place_or_period_noun_suffix",
            "suffix:ista": "person_follower_or_enthusiast_noun_suffix",
            "suffix:n't": "negative_auxiliary_inflectional_suffix",
            "suffix:sies": "heterogeneous_playful_surface_ending_not_single_suffix",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["classification"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("saturated hydrocarbons", by_id["suffix:ane"]["rationale"])
        self.assertIn("linguistic", by_id["suffix:eme"]["rationale"])
        self.assertIn("alternative form", by_id["suffix:iana"]["rationale"])
        self.assertIn("Spanish/Italian", by_id["suffix:ista"]["rationale"])
        self.assertIn("contraction", by_id["suffix:n't"]["rationale"])
        self.assertIn("one stable suffix", by_id["suffix:sies"]["rationale"])



    def test_seventeenth_batch_separates_true_suffixes_from_compound_elements_and_allomorphs(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:cide": "multisense_killer_and_killing_noun_combining_form",
            "suffix:ator": "agent_or_instrument_noun_suffix",
            "suffix:ol": "chemical_alcohol_nomenclature_suffix",
            "suffix:phone": "multisense_sound_device_and_language_speaker_combining_form",
            "suffix:plex": "number_of_units_and_building_combining_form",
            "suffix:mate": "free_compound_second_element_fellow_or_partner",
            "suffix:burg": "toponymic_fortified_place_proper_noun_element",
            "suffix:ress": "rare_gendered_agent_noun_suffix_variant",
            "suffix:verse": "modern_universe_derived_totality_or_fictional_world_suffixoid",
            "suffix:ition": "allomorph_of_ion_action_result_noun_suffix",
            "suffix:ce": "residual_surface_fragment_of_ance_ence_nominal_suffix",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["classification"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("two distinct", by_id["suffix:cide"]["rationale"])
        self.assertIn("person or thing", by_id["suffix:ator"]["rationale"])
        self.assertIn("not a general English noun ending", by_id["suffix:ol"]["rationale"])
        self.assertIn("free phone", by_id["suffix:phone"]["rationale"])
        self.assertIn("complex", by_id["suffix:plex"]["rationale"])
        self.assertIn("not a bound", by_id["suffix:mate"]["rationale"])
        self.assertIn("proper-name", by_id["suffix:burg"]["rationale"])
        self.assertIn("gender-neutral", by_id["suffix:ress"]["rationale"])
        self.assertIn("universe", by_id["suffix:verse"]["rationale"])
        self.assertIn("allomorphic", by_id["suffix:ition"]["rationale"])
        self.assertIn("not an independent productive suffix", by_id["suffix:ce"]["rationale"])


    def test_eighteenth_batch_keeps_homonyms_and_allomorphs_separate(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:nik": "person_associated_with_state_belief_or_quality_noun_suffix",
            "suffix:tron": "multisense_instrument_and_electron_derived_combining_form",
            "suffix:one": "heterogeneous_chemical_suffix_and_free_compound_element",
            "suffix:ancy": "abstract_state_or_quality_noun_suffix",
            "suffix:ard": "person_characterized_by_action_or_quality_noun_suffix",
            "suffix:ier": "multisense_person_and_trade_noun_suffix_variant",
            "suffix:ey": "orthographic_variant_of_adjectival_y_and_heterogeneous_noun_ending",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["classification"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("derogatory", by_id["suffix:nik"]["rationale"])
        self.assertIn("two related histories", by_id["suffix:tron"]["rationale"])
        self.assertIn("free compound element", by_id["suffix:one"]["rationale"])
        self.assertIn("state or quality", by_id["suffix:ancy"]["rationale"])
        self.assertIn("pejorative", by_id["suffix:ard"]["rationale"])
        self.assertIn("not one uniformly productive suffix", by_id["suffix:ier"]["rationale"])
        self.assertIn("orthographic realization", by_id["suffix:ey"]["rationale"])


    def test_nineteenth_batch_separates_technical_suffixes_libfixes_and_compounds(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:lysis": "loosening_decomposition_and_breakdown_noun_combining_form",
            "suffix:ac": "limited_greek_adjective_suffix_variant_of_ic",
            "suffix:and": "technical_patient_or_operand_noun_ending",
            "suffix:gasm": "orgasm_derived_expressive_libfix",
            "suffix:sicle": "popsicle_or_icicle_derived_informal_cold_thing_suffix",
            "suffix:water": "free_compound_second_element_water_noun",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["classification"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("loosening", by_id["suffix:lysis"]["rationale"])
        self.assertIn("variant of -ic", by_id["suffix:ac"]["rationale"])
        self.assertIn("patient, operand", by_id["suffix:and"]["rationale"])
        self.assertIn("libfix", by_id["suffix:gasm"]["rationale"])
        self.assertIn("libfix", by_id["suffix:sicle"]["rationale"])
        self.assertIn("not a bound suffix", by_id["suffix:water"]["rationale"])


    def test_twentieth_batch_preserves_reanalysis_and_blend_splinter_cautions(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:icide": "reanalysed_or_allomorphic_variant_of_cide_with_linking_i",
            "suffix:sploitation": "exploitation_blend_splinter_and_libfix_candidate",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["classification"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("separate productive suffix", by_id["suffix:icide"]["rationale"])
        self.assertIn("reanalysis", by_id["suffix:icide"]["rationale"])
        self.assertIn("blends", by_id["suffix:sploitation"]["rationale"])
        self.assertIn("as a regular suffix", by_id["suffix:sploitation"]["rationale"])


    def test_twenty_first_batch_preserves_multisense_and_borrowed_suffixes(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:ino": "multisense_physics_and_diminutive_suffix",
            "suffix:ji": "South_Asian_honorific_suffix",
            "suffix:licious": "expressive_blend_splinter_and_emergent_suffix",
            "suffix:vore": "final_eater_consumption_combining_form",
        }
        for affix_id, classification in expected.items():
            self.assertEqual(by_id[affix_id]["classification"], classification)
            self.assertTrue(by_id[affix_id]["rationale"])
            self.assertTrue(by_id[affix_id]["source_ids"])
            self.assertEqual(by_id[affix_id]["edge_review_status"], "pending")
            self.assertFalse(by_id[affix_id]["edge_approved"])
            self.assertFalse(by_id[affix_id]["production_approved"])
        self.assertIn("supersymmetric", by_id["suffix:ino"]["rationale"])
        self.assertIn("honorific", by_id["suffix:ji"]["rationale"])
        self.assertIn("splinter", by_id["suffix:licious"]["rationale"])
        self.assertIn("consumes", by_id["suffix:vore"]["rationale"])


    def test_twenty_second_batch_preserves_nine_lexical_and_scientific_suffixes(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:ality": "high",
            "suffix:aster": "medium",
            "suffix:ician": "high",
            "suffix:manship": "medium",
            "suffix:arium": "medium",
            "suffix:cracy": "high",
            "suffix:ency": "high",
            "suffix:genous": "high",
            "suffix:metric": "high",
        }
        for affix_id, confidence in expected.items():
            record = by_id[affix_id]
            self.assertEqual(record["classification"], "derivational_suffix")
            self.assertEqual(record["confidence"], confidence)
            self.assertTrue(record["source_ids"])
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])
        self.assertIn("quality", by_id["suffix:ality"]["rationale"])
        self.assertIn("pejorative", by_id["suffix:aster"]["rationale"])
        self.assertIn("specializing", by_id["suffix:ician"]["rationale"])
        self.assertIn("skill", by_id["suffix:manship"]["rationale"])
        self.assertIn("place", by_id["suffix:arium"]["rationale"])
        self.assertIn("government", by_id["suffix:cracy"]["rationale"])
        self.assertIn("state", by_id["suffix:ency"]["rationale"])
        self.assertIn("yielding", by_id["suffix:genous"]["rationale"])
        self.assertIn("measurement", by_id["suffix:metric"]["rationale"])


    def test_twenty_third_batch_preserves_ten_medical_and_linguistic_suffixes(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:cidal": "high",
            "suffix:tomy": "high",
            "suffix:plasty": "high",
            "suffix:aemia": "high",
            "suffix:philia": "high",
            "suffix:philic": "high",
            "suffix:crat": "high",
            "suffix:archy": "high",
            "suffix:lytic": "high",
            "suffix:eous": "medium",
        }
        for affix_id, confidence in expected.items():
            record = by_id[affix_id]
            self.assertEqual(record["classification"], "derivational_suffix")
            self.assertEqual(record["confidence"], confidence)
            self.assertTrue(record["source_ids"])
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])
        self.assertIn("killing", by_id["suffix:cidal"]["rationale"])
        self.assertIn("incision", by_id["suffix:tomy"]["rationale"])
        self.assertIn("surgical repair", by_id["suffix:plasty"]["rationale"])
        self.assertIn("blood", by_id["suffix:aemia"]["rationale"])
        self.assertIn("affinity", by_id["suffix:philia"]["rationale"])
        self.assertIn("-phile", by_id["suffix:philic"]["rationale"])
        self.assertIn("ruler", by_id["suffix:crat"]["rationale"])
        self.assertIn("government", by_id["suffix:archy"]["rationale"])
        self.assertIn("lysis", by_id["suffix:lytic"]["rationale"])
        self.assertIn("adjectival", by_id["suffix:eous"]["rationale"])


    def test_twenty_fourth_batch_preserves_eight_descriptive_suffixes(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:phobe": ("person_noun_combining_form_corresponding_to_phobia", "high"),
            "suffix:phobia": ("derivational_suffix", "high"),
            "suffix:oid": ("similative_suffix", "medium"),
            "suffix:genic": ("layered_generation_and_suitability_adjective_forming_element", "high"),
            "suffix:tropic": ("derivational_suffix", "high"),
            "suffix:vorous": ("derivational_suffix", "high"),
            "suffix:aceous": ("learned_adjective_forming_suffix", "high"),
            "suffix:escent": ("derivational_suffix", "high"),
        }
        for affix_id, (classification, confidence) in expected.items():
            record = by_id[affix_id]
            self.assertEqual(record["classification"], classification)
            self.assertEqual(record["confidence"], confidence)
            self.assertTrue(record["source_ids"])
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])
        self.assertIn("fear", by_id["suffix:phobe"]["rationale"])
        self.assertIn("fear", by_id["suffix:phobia"]["rationale"])
        self.assertIn("resembling", by_id["suffix:oid"]["rationale"])
        self.assertIn("producing", by_id["suffix:genic"]["rationale"])
        self.assertIn("turned toward", by_id["suffix:tropic"]["rationale"])
        self.assertIn("eating", by_id["suffix:vorous"]["rationale"])
        self.assertIn("resembling", by_id["suffix:aceous"]["rationale"])
        self.assertIn("becoming", by_id["suffix:escent"]["rationale"])


    def test_twenty_sixth_batch_preserves_blend_splinter_and_name_suffix(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:preneur": ("entrepreneur_blend_splinter", "medium"),
            "suffix:onym": ("name_or_word_forming_combining_suffix", "high"),
        }
        for affix_id, (classification, confidence) in expected.items():
            record = by_id[affix_id]
            self.assertEqual(record["classification"], classification)
            self.assertEqual(record["confidence"], confidence)
            self.assertTrue(record["source_ids"])
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])
        self.assertIn("blend splinter", by_id["suffix:preneur"]["rationale"])
        self.assertIn("entrepreneur", by_id["suffix:preneur"]["rationale"])
        self.assertIn("name or word", by_id["suffix:onym"]["rationale"])


    def test_twenty_seventh_batch_distinguishes_eater_from_eating_practice(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:phage": ("eater_or_consuming_cell_person_noun_suffix", "high"),
            "suffix:phagy": ("eating_ingestion_practice_noun_suffix", "high"),
        }
        for affix_id, (classification, confidence) in expected.items():
            record = by_id[affix_id]
            self.assertEqual(record["classification"], classification)
            self.assertEqual(record["confidence"], confidence)
            self.assertTrue(record["source_ids"])
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])
        self.assertIn("one that eats", by_id["suffix:phage"]["rationale"])
        self.assertIn("eating, ingestion", by_id["suffix:phagy"]["rationale"])


    def test_twenty_eighth_batch_preserves_generation_origin_suffix(self):
        record = next(r for r in self.data["records"] if r["affix_id"] == "suffix:geny")
        self.assertEqual(record["classification"], "generation_origin_production_noun_suffix")
        self.assertEqual(record["confidence"], "high")
        self.assertTrue(record["source_ids"])
        self.assertEqual(record["edge_review_status"], "pending")
        self.assertFalse(record["edge_approved"])
        self.assertFalse(record["production_approved"])
        self.assertIn("generation, origin", record["rationale"])


    def test_twenty_ninth_batch_preserves_similative_and_evaluative_suffixes(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "suffix:esque": ("similative_suffix", "medium"),
            "suffix:ette": ("evaluative_diminutive_suffix", "medium"),
            "suffix:ling": ("multisense_noun_and_adverb_suffix", "medium"),
        }
        for affix_id, (classification, confidence) in expected.items():
            record = by_id[affix_id]
            self.assertEqual(record["classification"], classification)
            self.assertEqual(record["confidence"], confidence)
            self.assertTrue(record["source_ids"])
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])
        self.assertIn("resembling", by_id["suffix:esque"]["rationale"])
        self.assertIn("imitation", by_id["suffix:ette"]["rationale"])
        self.assertIn("derogatory", by_id["suffix:ling"]["rationale"])

if __name__ == "__main__":
    unittest.main()
