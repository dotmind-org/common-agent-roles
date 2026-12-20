# Common Agent Roles

**A draft open standard for public services that use AI agents.** Version 0.8, for comment.

Common Agent Roles defines seven reusable agent roles for public services, once,
each with a job and a standing limit. Every service then gets an **AI Service
Charter**: a short file saying how the roles are set up there, what they may
reach, what residents are told, and where a person decides. It's written for the
people who own the service, and it's precise enough for software to enforce.

## The roles

| Role | Its job | Its standing limit |
| --- | --- | --- |
| Guide | Explains the service and next steps | Answers only from the charter's sources; never says someone doesn't qualify |
| Collect | Gathers information and files | Never turns anyone away |
| Verify | Checks documents and facts against records and rules | Every finding shows its evidence |
| Route | Sends the case to the right queue | Only the charter's queues |
| Prepare | Summarizes the case and drafts the next step | Drafts only: staff decide |
| Communicate | Keeps residents informed | Approved messages only |
| Learn | Measures how the service works, by group | Reports to people; changes nothing |

No role can make a decision or move money, in any service. A charter can set a role up or leave
it out, but can't add roles or lift a limit; new roles come only through the standard.

## An AI Service Charter

```yaml
spec: common-agent-roles/0.3
id: real-id
name: REAL ID document pre-check
interaction: request

signoff:
  owner: "A named DMV manager at the pilot location, such as the customer service lead (none is named here: this is an example)"
  decisions_only_a_person_makes:
    - Accepting any document
    - Whether someone gets a REAL ID
  ai_disclosure: "You're using an automated assistant. Its advice isn't a DMV decision: a clerk checks your original documents at the visit."
  non_digital_routes: [Walk in without a pre-check, Phone help]
  how_to_challenge: "Counter decisions follow the DMV's existing review process."
  pause:
    who_can_pause: The named owner at the pilot location
    fallback_message: "Our pre-check assistant is paused. You can just walk in."

roles:
  verify:
    does: Checks the documents against the published rules, follows the name chain from birth certificate to current name, and flags problems with the exact text behind them.
    uses: [R-ORIGINALS, R-NAME-CHAIN]
    systems: [docrules.categories_covered, docrules.name_chain]
    person_decides: The clerk checks every original at the visit; a flag is advice only.
  # ... guide, collect, route, prepare, communicate, plus rules, messages, queues, measures
```

## How it fits what agencies already use

A charter can describe the service itself in the terms of the EU's Core Public
Service Vocabulary (CPSV-AP), and export it for any catalog that reads CPSV-AP.
It also points to the agency's own governance records (risk tier, impact
assessment, AI FactSheet, public AI inventory entry, incident plan) and turns the
parts that concern a running service into rules software must keep. The spec sets
out how the standard relates to CPSV-AP, the GovAI Coalition's templates, the NIST AI
Risk Management Framework and the World Economic Forum's readiness framework.

## Why

Agencies are being offered AI agents by many vendors, each describing its agents
and safeguards differently. Common roles and a shared charter let an agency use one
vocabulary across services and vendors; write down, once per service, where a person
decides and what agents may touch, in words its staff and lawyers can review; ask
any vendor to run the service from that charter and test that they enforce it; and
keep the same description when it changes vendor, model or cloud.

## What's here

| | |
| --- | --- |
| [SPEC.md](SPEC.md) | The standard: the roles, the charter format, rules for a valid charter, and the rules (R1 to R22) a system running a charter must follow |
| [schema/](schema/) | The JSON Schema for a charter |
| [validator/](validator/) | `pip install -r validator/requirements.txt`, then `python validator/validate_charter.py charter.yaml` |
| [tools/](tools/) | `export_cpsv_ap.py`, `export_hsds.py` and `export_schema_org.py`: export a charter's service description as CPSV-AP JSON-LD (EU-style catalogs), Open Referral HSDS 3.0 (211s and resource directories) and schema.org GovernmentService (search engines) |
| [codelists/](codelists/) | The published vocabularies a charter's codes come from (EU life and business events, channel types, languages, the US federal life experiences), each with its source; includes the versioned SKOS interaction vocabulary |
| [conformance/](conformance/) | 30 scenarios a system runs, through a small driver, to show it enforces the rules |
| [examples/](examples/) | Four illustrative charters: a benefits application, a document pre-check, a road problem report and a business license renewal with a fee |

The examples are illustrative: synthetic, with simplified rules. They aren't any
agency's policy, and no agency has reviewed or endorsed them.

## Status

This is an early draft, based on four illustrative services and one reference
implementation, [dotmind](https://www.dotmind.org)'s agent framework, which passes
every conformance scenario. It hasn't yet been used for a live service. It will
change; see [CHANGELOG.md](CHANGELOG.md).

## Comment

Open an issue, or email hello@dotmind.org. We're most interested in services whose
shape doesn't fit, roles that seem missing or wrongly limited, and requirements from
state AI policies that we've missed. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

The specification is under [CC BY 4.0](LICENSE-SPEC.md). The schema, validator,
conformance scenarios and examples are under the [Apache License 2.0](LICENSE).

