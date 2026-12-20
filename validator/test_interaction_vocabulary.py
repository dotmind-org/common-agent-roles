"""Offline regression tests for 0.8 compatibility and CPSV-AP classification."""
import copy
import json
from pathlib import Path
import sys
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from validator.validate_charter import validate
from validator.interaction_vocabulary import SCHEME, PRIMARY, concept_id, skos_graph
from tools.export_cpsv_ap import export


class InteractionVocabularyTests(unittest.TestCase):
    def setUp(self):
        self.old = yaml.safe_load((ROOT / "conformance/fixtures/charter.yaml").read_text())
        self.doc = copy.deepcopy(self.old)
        self.doc["spec"] = "common-agent-roles/0.8"

    def test_legacy_and_new_without_additions(self):
        self.assertEqual(validate(self.old), [])
        for primary in PRIMARY:
            self.doc["interaction"] = primary
            self.assertEqual(validate(self.doc), [])

    def test_external_primary_and_classifications(self):
        self.doc.update(interaction="urn:example:operations:1:independent-review",
                        interaction_scheme="urn:example:operations:1",
                        interaction_classifications=[
                            {"scheme": SCHEME, "concept": concept_id("challenge")},
                            {"scheme": SCHEME, "concept": concept_id("agency-initiated")},
                            {"scheme": "https://example.org/scheme/v1", "concept": "https://example.org/concept/one"}])
        self.assertEqual(validate(self.doc), [])
        self.doc.pop("interaction_scheme")
        self.assertTrue(validate(self.doc))

    def test_reject_conflicts_reserved_unknown_and_bad_identifiers(self):
        for refs in [
            [{"scheme": SCHEME, "concept": concept_id("pay")}],
            [{"scheme": SCHEME, "concept": concept_id("unknown")}],
            [{"scheme": SCHEME, "concept": concept_id("facet-operation")}],
            [{"scheme": "urn:example:scheme", "concept": concept_id("challenge")}],
            [{"scheme": "urn:example:scheme", "concept": "http://example.org/concept"}],
            [{"scheme": "https:///scheme", "concept": "urn:example:concept"}],
            [{"scheme": SCHEME, "concept": concept_id("challenge")}] * 2,
            [{"scheme": SCHEME, "concept": concept_id("challenge"), "grants": ["approve"]}],
        ]:
            with self.subTest(refs=refs):
                self.doc["interaction_classifications"] = refs
                self.assertTrue(validate(self.doc))
        self.doc.pop("interaction_classifications")
        self.doc.update(interaction=concept_id("challenge"), interaction_scheme=SCHEME)
        self.assertTrue(validate(self.doc))

    def test_old_versions_do_not_gain_new_fields(self):
        self.old["interaction_classifications"] = []
        self.assertTrue(validate(self.old))

    def test_registry_is_published_as_skos(self):
        published = json.loads((ROOT / "codelists/interaction-v1.jsonld").read_text())
        self.assertEqual(published, skos_graph())

    def test_cpsv_export_preserves_old_and_assistance_classifications(self):
        old = yaml.safe_load((ROOT / "examples/real-id/charter.yaml").read_text())
        old["service"]["assistance_listings"] = [{"number": "10.551", "program": "Example", "agency": "Example"}]
        old_service = next(n for n in export(old)["@graph"] if n["@type"] == "PublicService")
        self.assertEqual(old_service["isClassifiedBy"], ["https://fpi.omb.gov/program/10.551"])
        doc = copy.deepcopy(old)
        doc["spec"] = "common-agent-roles/0.8"
        doc["interaction_classifications"] = [{"scheme": SCHEME, "concept": concept_id("challenge")}]
        result = export(doc)
        service = next(n for n in result["@graph"] if n["@type"] == "PublicService")
        self.assertEqual(set(service["isClassifiedBy"]), {"https://fpi.omb.gov/program/10.551",
                                                          concept_id("request"), concept_id("challenge")})
        node = next(n for n in result["@graph"] if n["@id"] == concept_id("challenge"))
        self.assertEqual(node["@type"], "Concept")
        self.assertEqual(node["skos:inScheme"], {"@id": SCHEME})
        doc.update(interaction="urn:example:operations:1:review", interaction_scheme="urn:example:operations:1")
        result = export(doc)
        service = next(n for n in result["@graph"] if n["@type"] == "PublicService")
        self.assertIn(doc["interaction"], service["isClassifiedBy"])
        self.assertNotIn(concept_id("request"), service["isClassifiedBy"])
        self.assertIn(concept_id("challenge"), service["isClassifiedBy"])

    def test_relative_relationship_uses_independent_service_identity(self):
        doc = yaml.safe_load((ROOT / "examples/real-id/charter.yaml").read_text())
        doc["service"]["related_services"] = ["other-service"]
        other = copy.deepcopy(doc)
        other["id"] = "other-service"
        for base in (None, "https://example.org/services"):
            source_node = next(n for n in export(doc, base)["@graph"] if n["@type"] == "PublicService")
            target_node = next(n for n in export(other, base)["@graph"] if n["@type"] == "PublicService")
            self.assertEqual(source_node["relatedService"], [target_node["@id"]])
