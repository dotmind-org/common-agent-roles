# Changelog: Common Agent Roles

## 0.8, draft for comment (December 2026)

- Add optional `interaction_classifications` and versioned SKOS interaction
  vocabulary (primary interaction, operation, initiation), with external concept
  scheme references; preserve the six primary interaction shorthand values and
  permit an explicitly identified external primary concept, blocked for execution
  until supported. Validity rule
  18 and R22; scenarios C31–C33. Classifications cannot authorize execution.
- CPSV-AP exports map 0.8 classifications to `m8g:isClassifiedBy` without
  changing existing classification mappings for older exports. Align bare
  relationship identifiers with independently exported targets (corrects a
  prior namespace mismatch). All 0.1–0.7 charters stay
  valid under their original schemas. No claim that this vocabulary is complete.

## 0.7, draft for comment (December 2026)

- Residents' own agents: an optional `acting_for` section says what an outside agent,
  an AI agent the resident chose, may do for them in the service: on what `bases`
  (the resident themself, an authorized representative, a guardian, a power of
  attorney), which `steps` (`open`, `view`, `ask`, `provide`, `submit`, `appeal`) are
  `allowed` or kept for people, and how staff see what it did. Validity rule 17.
- Implementation rule R21. Outside agents act only under a delegation signed by an
  identity provider the agency trusts (a JSON Web Token naming the resident in `sub`
  and the agent in the RFC 8693 `act` claim, with the granted steps in `scope`,
  lasting at most 60 minutes), only for steps the charter allows, only on cases they
  opened for the same resident, and not while the service is paused. Every step and
  refusal is recorded and shown to staff. Scenarios C25 to C30, with a new
  `outside_agent` step for drivers.
- Charters for 0.1 to 0.6 stay valid. A service without `acting_for` accepts no
  outside agent, as before.

## 0.6, draft for comment (December 2026)

- US sources in the service description: `status`, `languages`, `keywords`,
  `area_codes` (Census GEOIDs), `assistance_listings` (SAM.gov), `federal_life_experiences`
  (OMB A-11 Section 280), `contact_points`; channels gain `url`, `phones`, `email`,
  `address` and `languages`; evidence gains the form's `url` and `languages`.
- `codelists/`: the EU vocabularies CPSV-AP recommends (life events, business events,
  channel types, languages) and the federal life experiences, each with its source.
  Validity rules 15 and 16.
- Two new exports: Open Referral HSDS 3.0 (`tools/export_hsds.py`) and schema.org
  GovernmentService (`tools/export_schema_org.py`). The CPSV-AP export uses the EU
  vocabularies instead of dotmind's own channel types, and still passes CPSV-AP 3.2.0's
  SHACL shapes.
- No new rules for implementations. Charters for 0.1 to 0.5 stay valid.

## 0.5, draft for comment (December 2026)

- Oversight: implementation rule R20. The service's owner and the people who can
  pause it see how the agents are doing for any period: cases, each role's actions
  and handoffs, refusals by rule, how often staff overruled an agent, model
  failures, pauses and incidents. Counts only, exportable, and each view recorded.
  Scenario C24.
- No new charter fields. Charters for 0.1 to 0.4 stay valid.

## 0.4, draft for comment (December 2026)

- Agent identity: implementation rule R19. Agents act under temporary credentials,
  one per role, case, session and system, limited to the role's listed tools,
  expiring within 15 minutes, sent with every MCP tool call in `_meta`, recorded in
  the log and revoked when the service is paused. Scenarios C22 and C23.
- How the standard relates to NASCIO's 2026 report on agentic AI: its five phases,
  its security guidance and its seven recommendations.
- No new charter fields. Charters for 0.1 to 0.3 stay valid.

## 0.3, draft for comment (December 2026)

- Service description: an optional `service` section in the terms of the EU's
  CPSV-AP 3.2 (competent authority, area, processing time, life and business
  events, requirements with evidence, outputs, costs, channels, legal sources,
  related and required services); rules can name the `requirement` they check;
  validity rules 12 to 14.
- `tools/export_cpsv_ap.py` exports a charter's service description as CPSV-AP
  JSON-LD; the four example exports pass CPSV-AP 3.2.0's SHACL shapes.
- How the standard relates to CPSV-AP. Charters for 0.1 and 0.2 stay valid.

## 0.2, draft for comment (December 2026)

- Money: a new optional `payments` section (`where_to_pay`, `money_tools`); validity
  rules 9 and 10; implementation rules R15 (agents never move money) and R16 (card
  details never reach an agent); scenarios C18 to C20. Charters for 0.1 stay valid.
- Governance: an optional `governance` section pointing to the agency's own records
  (risk tier, impact assessment, FactSheet, public listing, incident plan, records,
  privacy, training, accessibility); validity rule 11; R17 (incidents) and R18
  (WCAG 2.1 AA); scenario C21; how the standard relates to the GovAI Coalition
  templates and the NIST AI RMF.
- A fourth illustrative service, a business license renewal, where a fee is paid.
- Added "How this relates to other work" (informative): how a charter and the
  rules meet the bounded autonomy and roadmap steps in the World Economic Forum's
  readiness framework for agentic AI in government. No change to the format or rules.

## 0.1, draft for comment (December 2026)

- First draft: seven common agent roles with their jobs and standing limits; the
  AI Service Charter format; rules for a valid charter; rules R1 to R14 for
  implementations; extensions (`x-`); JSON Schema; a stand-alone validator; and
  17 conformance scenarios covering R1 to R13.
- Based on three illustrative services (a benefits application, a document
  pre-check and a road problem report) and one reference implementation,
  dotmind's agent framework.

