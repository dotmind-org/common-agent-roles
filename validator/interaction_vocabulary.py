"""Common Agent Roles interaction vocabulary v1; descriptive metadata only.

This module is standalone and deliberately has no network or execution hooks.
The same definitions are exported as SKOS JSON-LD in codelists/.
"""
from __future__ import annotations

import re
from urllib.parse import urlsplit

SCHEME = "urn:common-agent-roles:interaction:1"
NAMESPACE = "urn:common-agent-roles:interaction:"
IRI = re.compile(r"^(?:https://[^\s]+|urn:[^\s]+)$")
PRIMARY = ("apply", "report", "request", "book", "pay", "renew")
# Each tuple is (facet, label, definition). Facets are not assignable concepts.
CONCEPTS = {
    "apply": ("primary", "Apply", "Initiate consideration of an entitlement, permission or status."),
    "report": ("primary", "Report", "Notify an authority of an event, condition or fact."),
    "request": ("primary", "Request", "Ask for a record, response, action or service."),
    "book": ("primary", "Book", "Ask to arrange a time or reserve capacity."),
    "pay": ("primary", "Pay", "Initiate a payment-related interaction."),
    "renew": ("primary", "Renew", "Ask to extend an existing permission, status or service."),
    "challenge": ("operation", "Challenge", "Seek review of an action, outcome or decision."),
    "amend": ("operation", "Amend", "Seek a change to existing information, records or terms."),
    "cancel": ("operation", "Cancel", "Seek withdrawal, surrender, cancellation or termination."),
    "inspect": ("operation", "Inspect", "Assess a condition, site, record or compliance with requirements."),
    "enforce": ("operation", "Enforce", "Address potential noncompliance through an authorized process."),
    "inform": ("operation", "Inform", "Provide or seek information without implying an adjudication."),
    "agency-initiated": ("initiation", "Agency initiated", "The competent authority initiates the interaction."),
    "proactive": ("initiation", "Proactive", "The authority offers or initiates a service without a prior individual request."),
}
FACETS = {"primary": "Primary interaction", "operation": "Operation classification", "initiation": "Initiation classification"}


def concept_id(code: str) -> str:
    return f"{SCHEME}:{code}"


def valid_iri(value) -> bool:
    if (not isinstance(value, str) or len(value) > 500 or not IRI.fullmatch(value)
            or any(ord(char) < 33 or ord(char) == 127 or char in '<>"\\' for char in value)):
        return False
    if value.startswith("urn:"):
        return re.fullmatch(r"urn:[A-Za-z0-9][A-Za-z0-9-]{0,31}:[^\s]+", value) is not None
    try:
        parsed = urlsplit(value)
        return bool(parsed.hostname) and parsed.username is None and parsed.password is None
    except ValueError:
        return False


def primary_errors(interaction, scheme=None) -> list[str]:
    """Six shorthand codes or an explicitly identified external primary concept."""
    if interaction in PRIMARY:
        return [] if scheme is None else ["Legacy primary interaction must not supply interaction_scheme"]
    if not valid_iri(interaction) or not valid_iri(scheme) or interaction == scheme:
        return ["Extended primary interaction requires distinct HTTPS or URN concept and interaction_scheme"]
    if interaction.startswith(NAMESPACE) or scheme.startswith(NAMESPACE):
        return ["Reserved Common Agent Roles interaction namespace requires a supported primary code"]
    return []


def primary_reference(interaction, scheme=None) -> dict:
    errors = primary_errors(interaction, scheme)
    if errors:
        raise ValueError("; ".join(errors))
    if interaction in PRIMARY:
        return {"scheme": SCHEME, "concept": concept_id(interaction)}
    return {"scheme": scheme, "concept": interaction}


def classification_errors(interaction, classifications, scheme=None) -> list[str]:
    """Validate references, without fetching any URI or inferring authority."""
    if not isinstance(classifications, list) or len(classifications) > 50:
        return ["interaction_classifications must be a list of at most 50 references"]
    errors, seen = [], set()
    if not primary_errors(interaction, scheme):
        primary = primary_reference(interaction, scheme)
    else:
        primary = None
    for item in classifications:
        if not isinstance(item, dict) or set(item) != {"scheme", "concept"}:
            errors.append("Each interaction classification requires exactly scheme and concept")
            continue
        scheme, concept = item["scheme"], item["concept"]
        if not valid_iri(scheme) or not valid_iri(concept) or scheme == concept:
            errors.append("Interaction classification requires distinct HTTPS or URN identifiers")
            continue
        if concept in seen:
            errors.append(f"Duplicate interaction concept: {concept}")
        if primary and concept == primary["concept"] and scheme != primary["scheme"]:
            errors.append("Primary interaction concept must use its declared scheme")
        seen.add(concept)
        if scheme.startswith(NAMESPACE) or concept.startswith(NAMESPACE):
            code = concept.removeprefix(SCHEME + ":")
            if scheme != SCHEME or concept != concept_id(code) or code not in CONCEPTS:
                errors.append("Unknown or mismatched Common Agent Roles interaction concept/scheme")
            elif CONCEPTS[code][0] == "primary" and code != interaction:
                errors.append("Primary interaction concept must match interaction")
    return errors


def skos_graph() -> dict:
    nodes = [{"@id": SCHEME, "@type": "skos:ConceptScheme",
              "skos:prefLabel": {"@value": "Common Agent Roles interaction vocabulary v1", "@language": "en"},
              "skos:hasTopConcept": [{"@id": concept_id(f"facet-{f}")} for f in FACETS]}]
    for facet, label in FACETS.items():
        nodes.append({"@id": concept_id(f"facet-{facet}"), "@type": "skos:Concept",
                      "skos:prefLabel": {"@value": label, "@language": "en"},
                      "skos:inScheme": {"@id": SCHEME}, "skos:topConceptOf": {"@id": SCHEME}})
    for code, (facet, label, definition) in CONCEPTS.items():
        nodes.append({"@id": concept_id(code), "@type": "skos:Concept",
                      "skos:prefLabel": {"@value": label, "@language": "en"},
                      "skos:definition": {"@value": definition, "@language": "en"},
                      "skos:notation": code, "skos:inScheme": {"@id": SCHEME},
                      "skos:broader": {"@id": concept_id(f"facet-{facet}")}})
    return {"@context": {"skos": "http://www.w3.org/2004/02/skos/core#"}, "@graph": nodes}
