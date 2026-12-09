import unittest

from scripts.preassess_classified_affix_edges import build_ledger, make_assessment


def edge(edge_id, affix_id, source, source_pos, target, target_pos):
    return {
        "edge_id": edge_id, "affix_id": affix_id,
        "source": {"lemma": source, "pos": source_pos},
        "target": {"lemma": target, "pos": target_pos},
        "source_rows": [1],
        "affix_classification_sources": [{"name": "Dictionary"}],
    }


class PreassessClassifiedAffixEdgesTests(unittest.TestCase):
    def test_safe_pos_rules_and_conservative_fallback(self):
        ness = make_assessment(edge("1", "suffix:ness", "kind", "adjective", "kindness", "noun"))
        self.assertEqual(ness["preliminary_assessment"], "likely_valid_derivational_formation")
        self.assertEqual(ness["assessment_confidence"], "high")
        comparative = make_assessment(edge("2", "suffix:er", "fast", "adjective", "faster", "adjective"))
        self.assertEqual(comparative["preliminary_assessment"], "likely_inflectional_or_non_derivational")
        unknown = make_assessment(edge("3", "suffix:ness", "kind", "noun", "kindness", "noun"))
        self.assertEqual(unknown["preliminary_assessment"], "pending")








    def test_eleventh_suffix_batch_routes_surface_and_compound_patterns_to_review(self):
        cases = [
            ("suffix:t", "keep", "verb", "kept", "verb", "likely_inflectional_or_non_derivational"),
            ("suffix:n", "know", "verb", "known", "verb", "likely_inflectional_or_non_derivational"),
            ("suffix:ar", "circle", "noun", "circular", "adjective", "needs_sense_review"),
            ("suffix:on", "electric", "adjective", "electron", "noun", "needs_sense_review"),
            ("suffix:et", "baron", "noun", "baronet", "noun", "needs_sense_review"),
            ("suffix:ton", "Castle", "noun", "Castleton", "noun", "needs_sense_review"),
            ("suffix:speak", "news", "noun", "Newspeak", "noun", "needs_sense_review"),
            ("suffix:kind", "human", "noun", "humankind", "noun", "needs_sense_review"),
        ]
        for i, (affix, source, source_pos, target, target_pos, expected) in enumerate(cases, 120):
            result = make_assessment(edge(str(i), affix, source, source_pos, target, target_pos))
            self.assertEqual(result["preliminary_assessment"], expected, affix)

    def test_ninth_suffix_batch_requires_historical_or_layered_review(self):
        cases = [
            ("suffix:kin", "lamb", "noun", "lambkin", "noun"),
            ("suffix:ium", "ammonia", "noun", "ammonium", "noun"),
            ("suffix:iferous", "gold", "noun", "auriferous", "adjective"),
            ("suffix:ferous", "conifer", "noun", "coniferous", "adjective"),
            ("suffix:phile", "book", "noun", "bibliophile", "noun"),
            ("suffix:ure", "close", "verb", "closure", "noun"),
            ("suffix:athon", "walk", "verb", "walkathon", "noun"),
            ("suffix:core", "cottage", "noun", "cottagecore", "noun"),
            ("suffix:ual", "text", "noun", "textual", "adjective"),
            ("suffix:ably", "accept", "verb", "acceptably", "adverb"),
        ]
        for i, (affix, source, source_pos, target, target_pos) in enumerate(cases, 90):
            result = make_assessment(edge(str(i), affix, source, source_pos, target, target_pos))
            self.assertEqual(result["preliminary_assessment"], "needs_sense_review", affix)

    def test_six_final_combining_form_rules_require_sense_review(self):
        cases = [
            ("suffix:phobia", "agora", "noun", "agoraphobia", "noun"),
            ("suffix:cide", "insect", "noun", "insecticide", "noun"),
            ("suffix:ectomy", "appendix", "noun", "appendectomy", "noun"),
            ("suffix:meter", "thermo", "noun", "thermometer", "noun"),
            ("suffix:gram", "tele", "noun", "telegram", "noun"),
            ("suffix:graphy", "photo", "noun", "photography", "noun"),
        ]
        for i, (affix, source, source_pos, target, target_pos) in enumerate(cases, 70):
            result = make_assessment(edge(str(i), affix, source, source_pos, target, target_pos))
            self.assertEqual(result["preliminary_assessment"], "needs_sense_review", affix)

    def test_eighth_suffix_batch_routes_supported_patterns_to_review(self):
        cases = [
            ("suffix:fy", "pure", "adjective", "purify", "verb"),
            ("suffix:tion", "elect", "verb", "election", "noun"),
            ("suffix:eer", "auction", "noun", "auctioneer", "noun"),
            ("suffix:ics", "acoustic", "adjective", "acoustics", "noun"),
            ("suffix:ative", "talk", "verb", "talkative", "adjective"),
            ("suffix:arian", "library", "noun", "librarian", "noun"),
            ("suffix:iform", "sponge", "noun", "spongiform", "adjective"),
            ("suffix:osis", "dermat", "noun", "dermatosis", "noun"),
        ]
        for i, (affix, source, source_pos, target, target_pos) in enumerate(cases, 50):
            result = make_assessment(edge(str(i), affix, source, source_pos, target, target_pos))
            self.assertEqual(result["preliminary_assessment"], "needs_sense_review", affix)

    def test_seventh_suffix_batch_routes_all_supported_patterns_to_review(self):
        cases = [
            ("suffix:in", "adrenal", "adjective", "adrenalin", "noun"),
            ("suffix:le", "crack", "verb", "crackle", "verb"),
            ("suffix:o", "cheap", "adjective", "cheapo", "noun"),
            ("suffix:son", "Adam", "noun", "Adamson", "noun"),
            ("suffix:woman", "chair", "noun", "chairwoman", "noun"),
            ("suffix:ville", "panic", "noun", "panicville", "noun"),
            ("suffix:work", "bead", "noun", "beadwork", "noun"),
            ("suffix:land", "grass", "noun", "grassland", "noun"),
            ("suffix:side", "river", "noun", "riverside", "noun"),
            ("suffix:fest", "talk", "noun", "talkfest", "noun"),
        ]
        for i, (affix, source, source_pos, target, target_pos) in enumerate(cases, 30):
            result = make_assessment(edge(str(i), affix, source, source_pos, target, target_pos))
            self.assertEqual(result["preliminary_assessment"], "needs_sense_review", affix)

    def test_sixth_suffix_batch_routes_semantic_patterns_to_review(self):
        wide = make_assessment(edge("22", "suffix:wide", "Europe", "noun", "Europe-wide", "adjective"))
        self.assertEqual(wide["preliminary_assessment"], "needs_sense_review")
        free = make_assessment(edge("23", "suffix:free", "stress", "noun", "stress-free", "adjective"))
        self.assertEqual(free["preliminary_assessment"], "needs_sense_review")
        wear = make_assessment(edge("24", "suffix:wear", "sport", "noun", "sportswear", "noun"))
        self.assertEqual(wear["preliminary_assessment"], "needs_sense_review")
        gate = make_assessment(edge("25", "suffix:gate", "climate", "noun", "climategate", "noun"))
        self.assertEqual(gate["preliminary_assessment"], "needs_sense_review")
        most = make_assessment(edge("26", "suffix:most", "south", "noun", "southmost", "adjective"))
        self.assertEqual(most["preliminary_assessment"], "needs_sense_review")

    def test_fifth_suffix_batch_avoids_automatic_positive_edges(self):
        an = make_assessment(edge("18", "suffix:an", "Africa", "noun", "African", "adjective"))
        self.assertEqual(an["preliminary_assessment"], "needs_sense_review")
        ie = make_assessment(edge("19", "suffix:ie", "aunt", "noun", "auntie", "noun"))
        self.assertEqual(ie["preliminary_assessment"], "needs_sense_review")
        plural = make_assessment(edge("20", "suffix:s", "book", "noun", "books", "noun"))
        self.assertEqual(plural["preliminary_assessment"], "needs_sense_review")
        present = make_assessment(edge("21", "suffix:s", "work", "verb", "works", "verb"))
        self.assertEqual(present["preliminary_assessment"], "likely_inflectional_or_non_derivational")

    def test_fourth_prefix_and_suffix_batch_rules(self):
        im = make_assessment(edge("14", "prefix:im", "possible", "adjective", "impossible", "adjective"))
        self.assertEqual(im["preliminary_assessment"], "likely_valid_derivational_formation")
        gastro = make_assessment(edge("15", "prefix:gastro", "intestinal", "adjective", "gastrointestinal", "adjective"))
        self.assertEqual(gastro["preliminary_assessment"], "needs_sense_review")
        ous = make_assessment(edge("16", "suffix:ous", "danger", "noun", "dangerous", "adjective"))
        self.assertEqual(ous["preliminary_assessment"], "needs_sense_review")
        age = make_assessment(edge("17", "suffix:age", "use", "verb", "usage", "noun"))
        self.assertEqual(age["preliminary_assessment"], "needs_sense_review")

    def test_third_suffix_batch_distinguishes_compound_and_inflectional_patterns(self):
        wise = make_assessment(edge("10", "suffix:wise", "clock", "noun", "clockwise", "adverb"))
        self.assertEqual(wise["preliminary_assessment"], "likely_valid_derivational_formation")
        man = make_assessment(edge("11", "suffix:man", "post", "noun", "postman", "noun"))
        self.assertEqual(man["preliminary_assessment"], "needs_sense_review")
        en = make_assessment(edge("12", "suffix:en", "take", "verb", "taken", "verb"))
        self.assertEqual(en["preliminary_assessment"], "likely_inflectional_or_non_derivational")
        dom = make_assessment(edge("13", "suffix:dom", "free", "adjective", "freedom", "noun"))
        self.assertEqual(dom["preliminary_assessment"], "likely_valid_derivational_formation")

    def test_second_suffix_batch_uses_layering_and_compound_cautions(self):
        ify = make_assessment(edge("7", "suffix:ify", "pure", "adjective", "purify", "verb"))
        self.assertEqual(ify["preliminary_assessment"], "likely_valid_derivational_formation")
        proof = make_assessment(edge("8", "suffix:proof", "water", "noun", "waterproof", "adjective"))
        self.assertEqual(proof["preliminary_assessment"], "likely_valid_derivational_formation")
        self.assertIn("suffix", proof["assessment_rationale"])
        ordinal = make_assessment(edge("9", "suffix:th", "four", "numeral", "fourth", "numeral"))
        self.assertEqual(ordinal["preliminary_assessment"], "likely_inflectional_or_non_derivational")

    def test_prefix_rules_are_conservative_and_in_requires_sense_review(self):
        non = make_assessment(edge("4", "prefix:non", "payment", "noun", "nonpayment", "noun"))
        self.assertEqual(non["preliminary_assessment"], "likely_valid_derivational_formation")
        self.assertIn("negation", non["assessment_rationale"])
        in_prefix = make_assessment(edge("5", "prefix:in", "secure", "adjective", "insecure", "adjective"))
        self.assertEqual(in_prefix["preliminary_assessment"], "needs_sense_review")
        self.assertIn("homonymous", in_prefix["assessment_rationale"])
        unsupported = make_assessment(edge("6", "prefix:re", "form", "noun", "reform", "noun"))
        self.assertEqual(unsupported["preliminary_assessment"], "pending")


    def test_tenth_suffix_batch_routes_multiplicative_and_compound_elements_to_review(self):
        fold = make_assessment(edge("27", "suffix:fold", "eight", "noun", "eightfold", "adjective"))
        self.assertEqual(fold["preliminary_assessment"], "needs_sense_review")
        craft = make_assessment(edge("28", "suffix:craft", "space", "noun", "spacecraft", "noun"))
        self.assertEqual(craft["preliminary_assessment"], "needs_sense_review")
        self.assertIn("free compound-forming second element", craft["assessment_rationale"])
        omics = make_assessment(edge("29", "suffix:omics", "gene", "noun", "genomics", "noun"))
        self.assertEqual(omics["preliminary_assessment"], "needs_sense_review")
        aholic = make_assessment(edge("30", "suffix:aholic", "chocolate", "noun", "chocaholic", "noun"))
        self.assertEqual(aholic["preliminary_assessment"], "needs_sense_review")
        for result in (fold, craft, omics, aholic):
            self.assertNotEqual(result["preliminary_assessment"], "likely_valid_derivational_formation")


    def test_twelfth_suffix_batch_keeps_classical_and_compound_edges_in_review(self):
        cases = [
            ("suffix:ia", "academy", "noun", "academia", "noun"),
            ("suffix:ide", "bromine", "noun", "bromide", "noun"),
            ("suffix:ridden", "crime", "noun", "crime-ridden", "adjective"),
            ("suffix:burger", "cheese", "noun", "cheeseburger", "noun"),
            ("suffix:atory", "accuse", "verb", "accusatory", "adjective"),
            ("suffix:genic", "acid", "adjective", "acidogenic", "adjective"),
            ("suffix:phobic", "cancer", "noun", "cancerphobic", "adjective"),
            ("suffix:holic", "chocolate", "noun", "chocoholic", "noun"),
        ]
        for i, (affix, source, source_pos, target, target_pos) in enumerate(cases, 140):
            result = make_assessment(edge(str(i), affix, source, source_pos, target, target_pos))
            self.assertEqual(result["preliminary_assessment"], "needs_sense_review", affix)
            self.assertNotEqual(result["preliminary_assessment"], "likely_valid_derivational_formation")


    def test_thirteenth_suffix_batch_routes_compounds_and_layered_forms_to_review(self):
        cases = [
            ("suffix:bound", "home", "noun", "homebound", "adjective"),
            ("suffix:ologist", "biology", "noun", "biologist", "noun"),
            ("suffix:bot", "chat", "noun", "chatbot", "noun"),
            ("suffix:centric", "city", "noun", "citycentric", "adjective"),
            ("suffix:emia", "band", "noun", "bandemia", "noun"),
            ("suffix:oma", "fibroblast", "noun", "fibroblastoma", "noun"),
            ("suffix:ious", "felon", "noun", "felonious", "adjective"),
            ("suffix:icity", "authentic", "adjective", "authenticity", "noun"),
        ]
        for i, (affix, source, source_pos, target, target_pos) in enumerate(cases, 160):
            result = make_assessment(edge(str(i), affix, source, source_pos, target, target_pos))
            self.assertEqual(result["preliminary_assessment"], "needs_sense_review", affix)
            self.assertNotEqual(result["preliminary_assessment"], "likely_valid_derivational_formation")


    def test_fourteenth_suffix_and_prefix_batch_remains_sense_review(self):
        cases = [
            ("suffix:phobe", "xenophobia", "noun", "xenophobe", "noun"),
            ("suffix:ana", "Canada", "noun", "Canadiana", "noun"),
            ("suffix:ty", "cruel", "adjective", "cruelty", "noun"),
            ("suffix:yl", "ethane", "noun", "ethyl", "noun"),
            ("suffix:aceous", "herb", "noun", "herbaceous", "adjective"),
            ("suffix:person", "chair", "noun", "chairperson", "noun"),
            ("suffix:off", "bake", "verb", "bake-off", "noun"),
            ("suffix:ass", "large", "adjective", "large-ass", "adjective"),
            ("suffix:tard", "concept", "noun", "concept-tard", "noun"),
            ("prefix:mer", "boy", "noun", "merboy", "noun"),
        ]
        for i, (affix, source, source_pos, target, target_pos) in enumerate(cases, 180):
            result = make_assessment(edge(str(i), affix, source, source_pos, target, target_pos))
            self.assertEqual(result["preliminary_assessment"], "needs_sense_review", affix)
            self.assertNotEqual(result["preliminary_assessment"], "likely_valid_derivational_formation")


    def test_fifteenth_learned_suffix_batch_remains_sense_review(self):
        cases = [
            ("suffix:ent", "absorb", "verb", "absorbent", "adjective"),
            ("suffix:atic", "drama", "noun", "dramatic", "adjective"),
            ("suffix:itude", "apt", "adjective", "aptitude", "noun"),
            ("suffix:fication", "clarify", "verb", "clarification", "noun"),
            ("suffix:metry", "symmetric", "adjective", "symmetry", "noun"),
            ("suffix:scope", "tele", "noun", "telescope", "noun"),
            ("suffix:genesis", "pathogen", "noun", "pathogenesis", "noun"),
            ("suffix:mania", "book", "noun", "bookmania", "noun"),
            ("suffix:pathy", "sympathetic", "adjective", "sympathy", "noun"),
            ("suffix:ocracy", "plutocrat", "noun", "plutocracy", "noun"),
            ("suffix:ose", "globe", "noun", "globose", "adjective"),
            ("suffix:ule", "glob", "noun", "globule", "noun"),
        ]
        for i, (affix, source, source_pos, target, target_pos) in enumerate(cases, 220):
            result = make_assessment(edge(str(i), affix, source, source_pos, target, target_pos))
            self.assertEqual(result["preliminary_assessment"], "needs_sense_review", affix)
            self.assertNotEqual(result["preliminary_assessment"], "likely_valid_derivational_formation")


    def test_sixteenth_suffix_batch_routes_learned_and_compound_forms_to_review(self):
        cases = [
            ("suffix:ean", "Argentina", "noun", "Argentinean", "adjective"),
            ("suffix:rix", "aviator", "noun", "aviatrix", "noun"),
            ("suffix:uria", "albumin", "noun", "albuminuria", "noun"),
            ("suffix:mobile", "blood", "noun", "bloodmobile", "noun"),
            ("suffix:cast", "web", "noun", "webcast", "noun"),
            ("suffix:ene", "ethane", "noun", "ethene", "noun"),
            ("suffix:ergic", "choline", "noun", "cholinergic", "adjective"),
            ("suffix:tastic", "cheese", "noun", "cheesetastic", "adjective"),
            ("suffix:long", "week", "noun", "weeklong", "adjective"),
            ("suffix:ade", "block", "noun", "blockade", "noun"),
        ]
        for i, (affix, source, source_pos, target, target_pos) in enumerate(cases, 250):
            result = make_assessment(edge(str(i), affix, source, source_pos, target, target_pos))
            self.assertEqual(result["preliminary_assessment"], "needs_sense_review", affix)
            self.assertNotEqual(result["preliminary_assessment"], "likely_valid_derivational_formation")


    def test_seventeenth_suffix_batch_separates_derivation_from_contraction(self):
        cases = [
            ("suffix:ane", "prop", "noun", "propane", "noun", "needs_sense_review"),
            ("suffix:eme", "phone", "noun", "phoneme", "noun", "needs_sense_review"),
            ("suffix:iana", "Canada", "noun", "Canadiana", "noun", "needs_sense_review"),
            ("suffix:ista", "bar", "noun", "barista", "noun", "needs_sense_review"),
            ("suffix:sies", "back", "noun", "backsies", "noun", "needs_sense_review"),
            ("suffix:n't", "can", "verb", "can't", "verb", "likely_inflectional_or_non_derivational"),
        ]
        for i, (affix, source, source_pos, target, target_pos, expected) in enumerate(cases, 280):
            result = make_assessment(edge(str(i), affix, source, source_pos, target, target_pos))
            self.assertEqual(result["preliminary_assessment"], expected, affix)


    def test_eighth_prefix_batch_routes_clipped_and_technical_forms_to_review(self):
        cases = [
            ("prefix:perma", "ban", "verb", "permaban", "noun"),
            ("prefix:ur", "text", "noun", "urtext", "noun"),
            ("prefix:viro", "cell", "noun", "virocell", "noun"),
            ("prefix:visuo", "spatial", "adjective", "visuospatial", "adjective"),
            ("prefix:yester", "year", "noun", "yesteryear", "noun"),
        ]
        for i, (affix, source, source_pos, target, target_pos) in enumerate(cases, 300):
            result = make_assessment(edge(str(i), affix, source, source_pos, target, target_pos))
            self.assertEqual(result["preliminary_assessment"], "needs_sense_review", affix)
            self.assertNotEqual(result["preliminary_assessment"], "likely_valid_derivational_formation")


    def test_ninth_prefix_batch_routes_historical_and_compound_forms_to_review(self):
        cases = [
            ("prefix:at", "run", "verb", "atrun", "verb"),
            ("prefix:with", "draw", "verb", "withdraw", "verb"),
            ("prefix:great", "grandmother", "noun", "great-grandmother", "noun"),
            ("prefix:basi", "cranial", "adjective", "basicranial", "adjective"),
            ("prefix:disto", "lingual", "adjective", "distolingual", "adjective"),
        ]
        for i, (affix, source, source_pos, target, target_pos) in enumerate(cases, 330):
            result = make_assessment(edge(str(i), affix, source, source_pos, target, target_pos))
            self.assertEqual(result["preliminary_assessment"], "needs_sense_review", affix)
            self.assertNotEqual(result["preliminary_assessment"], "likely_valid_derivational_formation")

    def test_manual_entries_override_generated_triage(self):
        queue = {"edges": [
            edge("1", "suffix:ness", "kind", "adjective", "kindness", "noun"),
            edge("2", "suffix:able", "read", "verb", "readable", "adjective"),
        ]}
        manual = {"entries": [{
            "edge_id": "1", "affix_id": "suffix:ness",
            "source": "kind", "target": "kindness", "source_rows": [1],
            "preliminary_assessment": "needs_sense_review",
            "assessment_confidence": "low", "assessment_rationale": "Manual override.",
            "human_review_status": "pending", "human_decision": "pending",
            "human_reviewer": None, "human_review_date": None, "human_notes": "",
            "edge_approved": False, "production_approved": False,
        }]}
        ledger = build_ledger(queue, manual)
        self.assertEqual(ledger["entries"][0]["preliminary_assessment"], "needs_sense_review")
        self.assertEqual(ledger["entries"][0]["assessment_rationale"], "Manual override.")
        self.assertEqual(ledger["entries"][1]["preliminary_assessment"], "likely_valid_derivational_formation")
        self.assertFalse(ledger["entries"][1]["edge_approved"])
        self.assertFalse(ledger["entries"][1]["production_approved"])

    def test_stale_manual_entry_fails(self):
        with self.assertRaisesRegex(ValueError, "stale edge IDs"):
            build_ledger({"edges": []}, {"entries": [{"edge_id": "stale"}]})


    def test_negative_nt_is_inflectional_not_derivational(self):
        result = make_assessment(edge("240", "suffix:n't", "is", "verb", "isn't", "verb"))
        self.assertEqual(result["preliminary_assessment"], "likely_inflectional_or_non_derivational")


if __name__ == "__main__":
    unittest.main()
