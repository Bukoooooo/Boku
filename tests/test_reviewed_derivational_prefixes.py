import json
import unittest
from pathlib import Path


class ReviewedDerivationalPrefixesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path("data/research/derivational_prefixes_reviewed.json")
        cls.data = json.loads(path.read_text(encoding="utf-8"))

    def test_expected_prefixes_and_initial_position(self):
        records = self.data["records"]
        self.assertEqual(len(records), 353)
        ids = {record["affix_id"] for record in records}
        self.assertEqual(len(ids), len(records))
        for record in records:
            self.assertIn("initial", record["position"])
            self.assertTrue(record["rationale"])
            self.assertTrue(record["source_ids"])
            self.assertTrue(all(0 <= source_id < len(self.data["shared_sources"]) for source_id in record["source_ids"]))
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])


    def test_sixth_prefix_batch_preserves_medical_and_si_prefixes(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["prefix:centi"]["reviewed_class"], "quantitative_measure_prefix")
        self.assertEqual(by_id["prefix:femto"]["reviewed_class"], "quantitative_measure_prefix")
        self.assertEqual(by_id["prefix:tera"]["reviewed_class"], "quantitative_measure_prefix")
        self.assertEqual(by_id["prefix:deci"]["reviewed_class"], "quantitative_measure_prefix")
        self.assertEqual(by_id["prefix:myelo"]["reviewed_class"], "medical_multisense_combining_form")
        self.assertEqual(by_id["prefix:seleno"]["reviewed_class"], "scientific_multisense_combining_form")
        self.assertEqual(by_id["prefix:video"]["reviewed_class"], "clipped_media_compound_element")

    def test_fifth_medical_and_scientific_batch_preserves_specialized_forms(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["prefix:kilo"]["reviewed_class"], "quantitative_measure_prefix")
        self.assertEqual(by_id["prefix:geno"]["reviewed_class"], "multisense_biological_combining_form")
        self.assertEqual(by_id["prefix:video"]["reviewed_class"], "clipped_media_compound_element")
        self.assertEqual(by_id["prefix:haemo"]["reviewed_class"], "blood_combining_form_variant")
        self.assertEqual(by_id["prefix:nephro"]["reviewed_class"], "medical_combining_form")
        self.assertEqual(by_id["prefix:sur"]["reviewed_class"], "historical_loan_prefix")
        self.assertEqual(by_id["prefix:muco"]["reviewed_class"], "medical_combining_form")

    def test_geographic_and_free_compound_elements_are_not_forced_into_prefixation(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["prefix:Euro"]["reviewed_class"], "european_geographic_combining_form")
        self.assertEqual(by_id["prefix:Afro"]["reviewed_class"], "african_cultural_combining_form")
        self.assertEqual(by_id["prefix:ad"]["reviewed_class"], "directional_multisense_prefix")
        self.assertEqual(by_id["prefix:grand"]["reviewed_class"], "free_kinship_compound_element")
        self.assertEqual(by_id["prefix:step"]["reviewed_class"], "free_kinship_compound_element")
        self.assertEqual(by_id["prefix:were"]["reviewed_class"], "historical_male_compound_element")
        self.assertEqual(by_id["prefix:to"]["reviewed_class"], "free_prepositional_compound_element")

    def test_fourth_scientific_prefix_batch_preserves_homonyms_and_si_values(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["prefix:pedo"]["reviewed_class"], "homonymous_medical_combining_form")
        self.assertEqual(by_id["prefix:an"]["reviewed_class"], "homonymous_multisense_allomorph")
        self.assertEqual(by_id["prefix:pico"]["reviewed_class"], "quantitative_measure_prefix")
        self.assertEqual(by_id["prefix:giga"]["reviewed_class"], "quantitative_measure_prefix")
        self.assertEqual(by_id["prefix:hepta"]["reviewed_class"], "quantitative_combining_form")
        self.assertEqual(by_id["prefix:ecto"]["reviewed_class"], "locative_combining_form")

    def test_third_prefix_batch_separates_allomorphs_and_free_compound_elements(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["prefix:im"]["reviewed_class"], "negative_prefix_allomorph")
        self.assertEqual(by_id["prefix:il"]["reviewed_class"], "negative_prefix_allomorph")
        self.assertEqual(by_id["prefix:ir"]["reviewed_class"], "negative_prefix_allomorph")
        self.assertEqual(by_id["prefix:after"]["reviewed_class"], "free_temporal_compound_element")
        self.assertEqual(by_id["prefix:hexa"]["reviewed_class"], "quantitative_combining_form")
        self.assertEqual(by_id["prefix:gastro"]["reviewed_class"], "medical_combining_form")
        self.assertEqual(by_id["prefix:dys"]["reviewed_class"], "medical_evaluative_combining_form")

    def test_medical_and_scientific_combining_forms_keep_senses_distinct(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["prefix:sero"]["reviewed_class"], "medical_combining_form")
        self.assertEqual(by_id["prefix:eigen"]["reviewed_class"], "technical_combining_form")
        self.assertEqual(by_id["prefix:fluoro"]["reviewed_class"], "chemical_multisense_combining_form")
        self.assertEqual(by_id["prefix:oxy"]["reviewed_class"], "chemical_multisense_combining_form")
        self.assertEqual(by_id["prefix:osmo"]["reviewed_class"], "technical_multisense_combining_form")
        self.assertEqual(by_id["prefix:milli"]["reviewed_class"], "quantitative_measure_prefix")
        self.assertEqual(by_id["prefix:andro"]["reviewed_class"], "biological_multisense_combining_form")

    def test_second_batch_preserves_combining_form_and_historical_distinctions(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["prefix:immuno"]["reviewed_class"], "medical_combining_form")
        self.assertEqual(by_id["prefix:cyber"]["reviewed_class"], "modern_combining_form")
        self.assertEqual(by_id["prefix:be"]["reviewed_class"], "historical_multisense_prefix")
        self.assertEqual(by_id["prefix:a"]["reviewed_class"], "homonymous_multisense_prefix")
        self.assertEqual(by_id["prefix:palaeo"]["reviewed_class"], "temporal_combining_form_variant")
        self.assertIn("initial", by_id["prefix:multi"]["position"])



    def test_fourth_batch_preserves_numerical_and_scientific_senses(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:tri": "quantitative_numerical_prefix",
            "prefix:oligo": "quantitative_scientific_combining_form",
            "prefix:penta": "quantitative_numerical_combining_form",
            "prefix:epi": "multisense_locative_temporal_prefix",
            "prefix:mal": "negative_evaluative_prefix",
            "prefix:ortho": "multisense_scientific_combining_form",
            "prefix:osteo": "medical_combining_form",
            "prefix:glyco": "biochemical_combining_form",
            "prefix:organo": "multisense_scientific_combining_form",
            "prefix:stereo": "scientific_spatial_combining_form",
        }
        for affix_id, reviewed_class in expected.items():
            self.assertEqual(by_id[affix_id]["reviewed_class"], reviewed_class)
            self.assertTrue(by_id[affix_id]["rationale"])
            self.assertTrue(by_id[affix_id]["source_ids"])
        self.assertIn("ep-", by_id["prefix:epi"]["rationale"])
        self.assertIn("glyc-", by_id["prefix:glyco"]["rationale"])
        self.assertIn("stere-", by_id["prefix:stereo"]["rationale"])
        self.assertIn("not simply interchangeable", by_id["prefix:organo"]["rationale"])

    def test_third_batch_scientific_and_numerical_forms(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:tetra": "quantitative_numerical_prefix",
            "prefix:phyto": "botanical_combining_form",
            "prefix:cardio": "medical_combining_form",
            "prefix:myo": "medical_combining_form",
            "prefix:phospho": "biochemical_combining_form",
            "prefix:allo": "multisense_scientific_combining_form",
            "prefix:meso": "locative_scientific_combining_form",
            "prefix:xeno": "relational_scientific_combining_form",
            "prefix:exo": "locative_scientific_combining_form",
        }
        for affix_id, reviewed_class in expected.items():
            self.assertEqual(by_id[affix_id]["reviewed_class"], reviewed_class)
            self.assertTrue(by_id[affix_id]["rationale"])
            self.assertTrue(by_id[affix_id]["source_ids"])
        self.assertIn("phyt-", by_id["prefix:phyto"]["rationale"])
        self.assertIn("my-", by_id["prefix:myo"]["rationale"])
        self.assertIn("phosph-", by_id["prefix:phospho"]["rationale"])
        self.assertIn("all-", by_id["prefix:allo"]["rationale"])
        self.assertIn("xen-", by_id["prefix:xeno"]["rationale"])

    def test_multisense_and_allomorphic_forms_remain_explicit(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["prefix:un"]["reviewed_class"], "multisense_prefix")
        self.assertEqual(by_id["prefix:in"]["reviewed_class"], "homonymous_and_allomorphic_prefix")
        self.assertIn("il-", by_id["prefix:in"]["rationale"])
        self.assertEqual(by_id["prefix:over"]["reviewed_class"], "multisense_prefix")


    def test_seventh_prefix_batch_distinguishes_fantasy_mer_from_greek_homonyms(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        mer = by_id["prefix:mer"]
        self.assertEqual(mer["reviewed_class"], "fantasy_mermaid_associated_prefix")
        self.assertIn("Greek mer-/mero-", mer["rationale"])
        self.assertIn("sea-creature", mer["rationale"])
        self.assertTrue(mer["source_ids"])
        self.assertEqual(mer["edge_review_status"], "pending")
        self.assertFalse(mer["edge_approved"])
        self.assertFalse(mer["production_approved"])



    def test_seventh_scientific_combining_form_batch_preserves_senses_and_allomorphs(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:adeno": "medical_gland_combining_form",
            "prefix:audio": "hearing_sound_and_sound_reproduction_combining_form",
            "prefix:carbo": "carbon_chemical_combining_form",
            "prefix:cyano": "multisense_blue_and_cyanide_chemical_combining_form",
            "prefix:gluco": "glucose_related_biochemical_combining_form",
            "prefix:pneumo": "multisense_lung_air_and_respiration_combining_form",
            "prefix:thrombo": "blood_clot_and_coagulation_combining_form",
            "prefix:spectro": "spectrum_and_spectroscopic_combining_form",
            "prefix:sulfo": "sulfur_and_sulfonyl_chemical_combining_form",
            "prefix:cosmo": "world_universe_and_space_combining_form",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["reviewed_class"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("aden-", by_id["prefix:adeno"]["rationale"])
        self.assertIn("standalone", by_id["prefix:audio"]["rationale"])
        self.assertIn("carb-", by_id["prefix:carbo"]["rationale"])
        self.assertIn("cyan-", by_id["prefix:cyano"]["rationale"])
        self.assertIn("glyco-", by_id["prefix:gluco"]["rationale"])
        self.assertIn("pneum-", by_id["prefix:pneumo"]["rationale"])
        self.assertIn("thromb-", by_id["prefix:thrombo"]["rationale"])
        self.assertIn("spectroscopy", by_id["prefix:spectro"]["rationale"])
        self.assertIn("sulfur", by_id["prefix:sulfo"]["rationale"])
        self.assertIn("cosm-", by_id["prefix:cosmo"]["rationale"])


    def test_eighth_scientific_and_modern_combining_form_batch_preserves_polysemy(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:chondro": "multisense_cartilage_and_granular_medical_combining_form",
            "prefix:hydroxy": "chemical_hydroxyl_group_combining_form",
            "prefix:hypno": "multisense_sleep_and_hypnosis_combining_form",
            "prefix:heli": "multisense_helio_variant_and_helicopter_clipping_combining_form",
            "prefix:copro": "multisense_fecal_and_obscene_medical_combining_form",
            "prefix:amphi": "multisense_both_sides_around_and_two_combining_form",
            "prefix:veno": "vein_anatomical_combining_form",
            "prefix:anarcho": "anarchism_related_compound_forming_combining_element",
            "prefix:robo": "robot_and_automation_combining_form",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["reviewed_class"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("chondr-", by_id["prefix:chondro"]["rationale"])
        self.assertIn("hydrox-", by_id["prefix:hydroxy"]["rationale"])
        self.assertIn("hypn-", by_id["prefix:hypno"]["rationale"])
        self.assertIn("helicopter", by_id["prefix:heli"]["rationale"])
        self.assertIn("copr-", by_id["prefix:copro"]["rationale"])
        self.assertIn("ambi-", by_id["prefix:amphi"]["rationale"])
        self.assertIn("Latin-derived", by_id["prefix:veno"]["rationale"])
        self.assertIn("not a general negative prefix", by_id["prefix:anarcho"]["rationale"])
        self.assertIn("robot", by_id["prefix:robo"]["rationale"])


    def test_ninth_scientific_combining_form_batch_preserves_allomorphs_and_homonyms(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:dermato": "skin_medical_combining_form",
            "prefix:sesqui": "one_and_a_half_and_chemical_ratio_combining_form",
            "prefix:ichno": "trace_track_and_footprint_combining_form",
            "prefix:reno": "kidney_anatomical_combining_form",
            "prefix:octo": "eight_numerical_combining_form",
            "prefix:agri": "agriculture_and_farming_combining_form",
            "prefix:atto": "SI_prefix_factor_of_ten_to_the_minus_eighteen",
            "prefix:oro": "multisense_mountain_and_mouth_combining_form",
            "prefix:proteo": "protein_biochemical_combining_form",
            "prefix:vibro": "vibration_mechanical_combining_form",
            "prefix:temporo": "temple_anatomical_combining_form",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["reviewed_class"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("dermat-", by_id["prefix:dermato"]["rationale"])
        self.assertIn("two", by_id["prefix:sesqui"]["rationale"])
        self.assertIn("ichn-", by_id["prefix:ichno"]["rationale"])
        self.assertIn("reni-", by_id["prefix:reno"]["rationale"])
        self.assertIn("octa-", by_id["prefix:octo"]["rationale"])
        self.assertIn("agro-", by_id["prefix:agri"]["rationale"])
        self.assertIn("10^-18", by_id["prefix:atto"]["rationale"])
        self.assertIn("two distinct", by_id["prefix:oro"]["rationale"])
        self.assertIn("prote-", by_id["prefix:proteo"]["rationale"])
        self.assertIn("vibration", by_id["prefix:vibro"]["rationale"])
        self.assertIn("temple", by_id["prefix:temporo"]["rationale"])


    def test_eighth_prefix_batch_preserves_clipped_and_homonymous_senses(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:perma": "clipped_permanent_fixed_state_prefix",
            "prefix:ur": "multisense_germanic_original_and_greek_urinary_prefix",
            "prefix:viro": "virus_related_scientific_combining_form",
            "prefix:visuo": "vision_and_sight_scientific_combining_form",
            "prefix:yester": "archaic_previous_period_time_combining_form",
        }
        for key, classification in expected.items():
            record = by_id[key]
            self.assertEqual(record["reviewed_class"], classification)
            self.assertTrue(record["source_ids"])
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])
        self.assertIn("homonymous", by_id["prefix:ur"]["rationale"])
        self.assertIn("urinary", by_id["prefix:ur"]["rationale"])
        self.assertIn("virus", by_id["prefix:viro"]["rationale"])
        self.assertIn("visuospatial", by_id["prefix:visuo"]["rationale"])
        self.assertIn("unproductive", by_id["prefix:yester"]["rationale"])



    def test_ninth_prefix_batch_distinguishes_historical_and_free_compound_elements(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:at": "homonymous_old_english_and_latin_assimilated_prefix",
            "prefix:with": "historical_english_prefix_away_back_against",
            "prefix:great": "free_family_generation_compound_modifier",
            "prefix:basi": "anatomical_botanical_base_position_combining_form",
            "prefix:disto": "dental_directional_distal_combining_form",
        }
        for key, classification in expected.items():
            record = by_id[key]
            self.assertEqual(record["reviewed_class"], classification)
            self.assertTrue(record["source_ids"])
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])
        self.assertIn("assimilated", by_id["prefix:at"]["rationale"])
        self.assertIn("preposition", by_id["prefix:with"]["rationale"])
        self.assertIn("not a bound prefix", by_id["prefix:great"]["rationale"])
        self.assertIn("at or near the base", by_id["prefix:basi"]["rationale"])
        self.assertIn("distal", by_id["prefix:disto"]["rationale"])



    def test_tenth_technical_and_numerical_combining_form_batch_preserves_exact_senses(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:idio": "individual_personal_or_peculiar_combining_form",
            "prefix:iatro": "medicine_healer_and_medical_combining_form",
            "prefix:iodo": "iodine_chemical_combining_form",
            "prefix:twi": "two_or_twice_native_numerical_combining_form",
            "prefix:exa": "SI_prefix_factor_of_ten_to_the_eighteenth",
            "prefix:peta": "SI_prefix_factor_of_ten_to_the_fifteenth",
            "prefix:zetta": "SI_prefix_factor_of_ten_to_the_twenty_first",
            "prefix:leuco": "multisense_white_and_white_blood_cell_combining_form",
            "prefix:rhizo": "root_botanical_and_biological_combining_form",
            "prefix:sclero": "multisense_hardness_and_sclera_combining_form",
            "prefix:nona": "nine_numerical_combining_form_with_non_homograph_warning",
            "prefix:toxico": "poison_toxicity_and_poisoning_combining_form",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["reviewed_class"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("personal", by_id["prefix:idio"]["rationale"])
        self.assertIn("healer", by_id["prefix:iatro"]["rationale"])
        self.assertIn("iod-", by_id["prefix:iodo"]["rationale"])
        self.assertIn("two or twice", by_id["prefix:twi"]["rationale"])
        self.assertIn("10^18", by_id["prefix:exa"]["rationale"])
        self.assertIn("10^15", by_id["prefix:peta"]["rationale"])
        self.assertIn("10^21", by_id["prefix:zetta"]["rationale"])
        self.assertIn("leuko-", by_id["prefix:leuco"]["rationale"])
        self.assertIn("rhiz-", by_id["prefix:rhizo"]["rationale"].lower())
        self.assertIn("sclera", by_id["prefix:sclero"]["rationale"])
        self.assertIn("negative non-", by_id["prefix:nona"]["rationale"])
        self.assertIn("toxo-", by_id["prefix:toxico"]["rationale"])


    def test_eleventh_scientific_and_modern_combining_form_batch_preserves_senses(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:gravi": "weight_heaviness_and_gravity_combining_form",
            "prefix:glio": "glia_glial_cells_and_glue_combining_form",
            "prefix:mesio": "dental_direction_toward_midline_combining_form",
            "prefix:proximo": "anatomical_near_or_proximal_combining_form",
            "prefix:tribo": "friction_mechanical_and_physical_combining_form",
            "prefix:mito": "multisense_thread_mitosis_and_mitochondria_combining_form",
            "prefix:pauci": "few_or_small_number_latin_combining_form",
            "prefix:sulpho": "british_orthographic_variant_of_sulfo_sulfur_combining_form",
            "prefix:uber": "informal_german_derived_extreme_degree_combining_form",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["reviewed_class"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("Latin-derived", by_id["prefix:gravi"]["rationale"])
        self.assertIn("gli-", by_id["prefix:glio"]["rationale"])
        self.assertIn("dental nomenclature", by_id["prefix:mesio"]["rationale"])
        self.assertIn("next month", by_id["prefix:proximo"]["rationale"])
        self.assertIn("friction", by_id["prefix:tribo"]["rationale"])
        self.assertIn("mitochondria", by_id["prefix:mito"]["rationale"])
        self.assertIn("few", by_id["prefix:pauci"]["rationale"])
        self.assertIn("British spelling", by_id["prefix:sulpho"]["rationale"])
        self.assertIn("German-derived", by_id["prefix:uber"]["rationale"])


    def test_twelfth_geographic_historical_and_technical_combining_form_batch(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:regio": "regional_position_and_regioselectivity_chemical_combining_form",
            "prefix:Anglo": "English_or_England_proper_name_combining_form",
            "prefix:afore": "before_or_earlier_native_combining_form",
            "prefix:nether": "lower_or_below_free_compound_element",
            "prefix:acro": "height_top_tip_and_body_extremity_combining_form",
            "prefix:athero": "fatty_substance_or_arterial_plaque_medical_combining_form",
            "prefix:caudo": "tail_or_tail_end_anatomical_combining_form",
            "prefix:gero": "modern_clipped_old_age_and_aging_combining_form",
            "prefix:ichthyo": "fish_and_fish_related_combining_form",
            "prefix:yotta": "SI_prefix_factor_of_ten_to_the_twenty_fourth",
            "prefix:necro": "death_corpse_and_dead_tissue_combining_form",
            "prefix:musculo": "muscle_anatomical_combining_form",
        }
        for key, classification in expected.items():
            self.assertEqual(by_id[key]["reviewed_class"], classification)
            self.assertTrue(by_id[key]["source_ids"])
            self.assertEqual(by_id[key]["edge_review_status"], "pending")
            self.assertFalse(by_id[key]["edge_approved"])
            self.assertFalse(by_id[key]["production_approved"])
        self.assertIn("regioselectivity", by_id["prefix:regio"]["rationale"])
        self.assertIn("England", by_id["prefix:Anglo"]["rationale"])
        self.assertIn("before", by_id["prefix:afore"]["rationale"])
        self.assertIn("not a bound prefix", by_id["prefix:nether"]["rationale"])
        self.assertIn("extremity", by_id["prefix:acro"]["rationale"])
        self.assertIn("plaque", by_id["prefix:athero"]["rationale"])
        self.assertIn("tail", by_id["prefix:caudo"]["rationale"])
        self.assertIn("clipped", by_id["prefix:gero"]["rationale"])
        self.assertIn("ichthy-", by_id["prefix:ichthyo"]["rationale"])
        self.assertIn("10^24", by_id["prefix:yotta"]["rationale"])
        self.assertIn("necr-", by_id["prefix:necro"]["rationale"])
        self.assertIn("muscle", by_id["prefix:musculo"]["rationale"])


    def test_thirteenth_batch_preserves_specialized_anatomical_and_scientific_forms(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:apico": "anatomical_phonetic_apical_combining_form",
            "prefix:cervico": "neck_cervix_anatomical_combining_form",
            "prefix:labio": "labial_anatomical_phonetic_combining_form",
            "prefix:leuko": "white_medical_biological_combining_form",
            "prefix:occipito": "occipital_anatomical_combining_form",
            "prefix:ovo": "egg_ovum_biological_combining_form",
            "prefix:physico": "physical_physics_compounding_form",
            "prefix:supero": "anatomical_superior_position_combining_form",
        }
        for affix_id, reviewed_class in expected.items():
            self.assertEqual(by_id[affix_id]["reviewed_class"], reviewed_class)
            self.assertTrue(by_id[affix_id]["rationale"])
            self.assertTrue(by_id[affix_id]["source_ids"])
            self.assertEqual(by_id[affix_id]["edge_review_status"], "pending")
            self.assertFalse(by_id[affix_id]["edge_approved"])
            self.assertFalse(by_id[affix_id]["production_approved"])
        self.assertIn("leuco-", by_id["prefix:leuko"]["rationale"])
        self.assertIn("physio-", by_id["prefix:physico"]["rationale"])
        self.assertIn("super-", by_id["prefix:supero"]["rationale"])

    def test_fourteenth_batch_preserves_scientific_numerical_and_medical_forms(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:boro": "boron_chemical_combining_form",
            "prefix:dermo": "skin_anatomical_combining_form_variant",
            "prefix:deutero": "second_and_deuterium_scientific_combining_form",
            "prefix:dodeca": "quantitative_twelve_combining_form",
            "prefix:feto": "fetal_medical_combining_form",
            "prefix:lexico": "lexical_words_and_lexicon_combining_form",
            "prefix:quinque": "quantitative_five_latin_combining_form",
            "prefix:spatio": "spatial_space_combining_form",
        }
        for affix_id, reviewed_class in expected.items():
            self.assertEqual(by_id[affix_id]["reviewed_class"], reviewed_class)
            self.assertTrue(by_id[affix_id]["rationale"])
            self.assertTrue(by_id[affix_id]["source_ids"])
            self.assertEqual(by_id[affix_id]["edge_review_status"], "pending")
            self.assertFalse(by_id[affix_id]["edge_approved"])
            self.assertFalse(by_id[affix_id]["production_approved"])
        self.assertIn("deuterium", by_id["prefix:deutero"]["rationale"])
        self.assertIn("penta-", by_id["prefix:quinque"]["rationale"])
        self.assertIn("dermato-", by_id["prefix:dermo"]["rationale"])

    def test_fifteenth_batch_preserves_numerical_chemical_and_compound_senses(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:bis": "chemical_multiplicative_two_combining_form",
            "prefix:chemico": "chemical_and_scientific_combining_form",
            "prefix:duo": "quantitative_two_combining_form",
            "prefix:medico": "medical_and_combining_form",
            "prefix:politico": "political_and_combining_form",
            "prefix:zepto": "SI_submultiple_prefix_10_to_minus_21",
        }
        for affix_id, reviewed_class in expected.items():
            self.assertEqual(by_id[affix_id]["reviewed_class"], reviewed_class)
            self.assertTrue(by_id[affix_id]["rationale"])
            self.assertTrue(by_id[affix_id]["source_ids"])
            self.assertEqual(by_id[affix_id]["edge_review_status"], "pending")
            self.assertFalse(by_id[affix_id]["edge_approved"])
            self.assertFalse(by_id[affix_id]["production_approved"])
        self.assertIn("duodec-", by_id["prefix:duo"]["rationale"])
        self.assertIn("chemical nomenclature", by_id["prefix:bis"]["rationale"])
        self.assertIn("10^-21", by_id["prefix:zepto"]["rationale"])

    def test_sixteenth_batch_preserves_official_si_hecto_and_yocto(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:hecto": "SI_multiple_prefix_10_to_2",
            "prefix:yocto": "SI_submultiple_prefix_10_to_minus_24",
        }
        for affix_id, reviewed_class in expected.items():
            record = by_id[affix_id]
            self.assertEqual(record["reviewed_class"], reviewed_class)
            self.assertEqual(record["confidence"], "high")
            self.assertTrue(record["source_ids"])
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])
        self.assertIn("10^2", by_id["prefix:hecto"]["rationale"])
        self.assertIn("10^-24", by_id["prefix:yocto"]["rationale"])
        source = self.data["shared_sources"][by_id["prefix:hecto"]["source_ids"][0]]
        self.assertIn("NIST", source["name"])


    def test_seventeenth_batch_preserves_six_scientific_and_anatomical_forms(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:actino": "radiation_and_radiated_structure_combining_form",
            "prefix:karyo": "cell_nucleus_combining_form",
            "prefix:retino": "retina_related_medical_combining_form",
            "prefix:tubulo": "tubule_microtubule_scientific_combining_form",
            "prefix:vestibulo": "vestibular_anatomical_combining_form",
            "prefix:vasculo": "blood_vessel_vascular_combining_form",
        }
        for affix_id, reviewed_class in expected.items():
            record = by_id[affix_id]
            self.assertEqual(record["reviewed_class"], reviewed_class)
            self.assertEqual(record["confidence"], "high")
            self.assertTrue(record["source_ids"])
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])
        self.assertIn("ray", by_id["prefix:actino"]["rationale"])
        self.assertIn("nucleus", by_id["prefix:karyo"]["rationale"])
        self.assertIn("retina", by_id["prefix:retino"]["rationale"])
        self.assertIn("microtubule", by_id["prefix:tubulo"]["rationale"])
        self.assertIn("vestibule", by_id["prefix:vestibulo"]["rationale"])
        self.assertIn("blood vessel", by_id["prefix:vasculo"]["rationale"])


    def test_eighteenth_batch_preserves_five_chemical_spatial_and_lexical_forms(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:dextro": "rightward_and_dextrorotatory_combining_form",
            "prefix:biblio": "book_and_bible_combining_form",
            "prefix:keto": "ketone_chemical_combining_form",
            "prefix:lyso": "dissolution_and_lysis_combining_form",
            "prefix:bucco": "cheek_and_oral_anatomical_combining_form",
        }
        for affix_id, reviewed_class in expected.items():
            record = by_id[affix_id]
            self.assertEqual(record["reviewed_class"], reviewed_class)
            self.assertEqual(record["confidence"], "high")
            self.assertTrue(record["source_ids"])
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])
        self.assertIn("right", by_id["prefix:dextro"]["rationale"])
        self.assertIn("books", by_id["prefix:biblio"]["rationale"])
        self.assertIn("ketone", by_id["prefix:keto"]["rationale"])
        self.assertIn("lysis", by_id["prefix:lyso"]["rationale"])
        self.assertIn("cheek", by_id["prefix:bucco"]["rationale"])


    def test_nineteenth_batch_preserves_five_spatial_and_technical_prefixes(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:infero": ("inferior_anatomical_direction_prefix", "high"),
            "prefix:acousto": ("sound_scientific_combining_form", "high"),
            "prefix:visco": ("viscosity_related_scientific_combining_form", "high"),
            "prefix:roto": ("rotary_action_technical_combining_form", "medium"),
            "prefix:quad": ("four_element_technical_prefix", "medium"),
        }
        for affix_id, (reviewed_class, confidence) in expected.items():
            record = by_id[affix_id]
            self.assertEqual(record["reviewed_class"], reviewed_class)
            self.assertEqual(record["confidence"], confidence)
            self.assertTrue(record["source_ids"])
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])
        self.assertIn("inferior", by_id["prefix:infero"]["rationale"])
        self.assertIn("sound", by_id["prefix:acousto"]["rationale"])
        self.assertIn("viscosity", by_id["prefix:visco"]["rationale"])
        self.assertIn("rotary", by_id["prefix:roto"]["rationale"])
        self.assertIn("four elements", by_id["prefix:quad"]["rationale"])
        self.assertIn("clipped free form", by_id["prefix:quad"]["rationale"])


    def test_twentieth_batch_preserves_four_anatomical_and_quantitative_forms(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:matri": ("mother_and_motherhood_combining_form", "high"),
            "prefix:pent": ("five_numeric_combining_form", "medium"),
            "prefix:rostro": ("beak_rostrum_anatomical_combining_form", "high"),
            "prefix:viscero": ("viscera_internal_organs_combining_form", "high"),
        }
        for affix_id, (reviewed_class, confidence) in expected.items():
            record = by_id[affix_id]
            self.assertEqual(record["reviewed_class"], reviewed_class)
            self.assertEqual(record["confidence"], confidence)
            self.assertTrue(record["source_ids"])
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])
        self.assertIn("mother", by_id["prefix:matri"]["rationale"])
        self.assertIn("five", by_id["prefix:pent"]["rationale"])
        self.assertIn("penthouse", by_id["prefix:pent"]["rationale"])
        self.assertIn("rostrum", by_id["prefix:rostro"]["rationale"])
        self.assertIn("viscera", by_id["prefix:viscero"]["rationale"])


    def test_twenty_first_batch_preserves_four_assimilated_and_technical_prefixes(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        expected = {
            "prefix:com": ("together_with_assimilated_latin_prefix", "high"),
            "prefix:vice": ("deputy_in_place_of_prefix", "high"),
            "prefix:eka": ("Sanskrit_one_technical_numeric_prefix", "medium"),
            "prefix:ac": ("ad_assimilated_form_before_c_prefix", "medium"),
        }
        for affix_id, (reviewed_class, confidence) in expected.items():
            record = by_id[affix_id]
            self.assertEqual(record["reviewed_class"], reviewed_class)
            self.assertEqual(record["confidence"], confidence)
            self.assertTrue(record["source_ids"])
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])
        self.assertIn("together", by_id["prefix:com"]["rationale"])
        self.assertIn("deputy", by_id["prefix:vice"]["rationale"])
        self.assertIn("Sanskrit", by_id["prefix:eka"]["rationale"])
        self.assertIn("assimilated", by_id["prefix:ac"]["rationale"])

if __name__ == "__main__":
    unittest.main()
