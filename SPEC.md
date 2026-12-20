# Common Agent Roles

**Version 0.8, draft for comment** · December 2026 · Published by dotmind (dotmind.org)

Common Agent Roles is a draft open standard for public services that use AI
agents. It has two parts:

1. **The roles.** Seven reusable agent roles (Guide, Collect, Verify, Route,
   Prepare, Communicate and Learn), each with a job and a standing limit, defined
   once in this standard and used the same way in every service.
2. **The charter.** For each service, an **AI Service Charter**: a short file
   saying how the common roles are set up there, what they may reach, what
   residents are told, and where a person decides. It's written for the people
   who own the service, not just for engineers, and it's precise enough for
   software to enforce.

The charter makes the "service on one page" and "guardrails sign-off" templates
from the [dotmind playbook](https://www.dotmind.org/playbook.html) machine-readable.

> **Status.** This is an early draft, published so that agencies, vendors and
> researchers can comment. It will change. Version 0.8 is based on four illustrative
> services and one reference implementation (dotmind's agent framework); it has not
> yet been used for a live service.

## Why a standard

Agencies are being offered AI agents by many vendors, each describing its agents
and safeguards differently. Common roles and a shared charter let an agency:

- use one vocabulary across services and vendors: "Verify" means the same job,
  with the same limit, everywhere;
- write down, once per service, where a person decides, what the agents may touch
  and what residents must be told, in words its own staff and lawyers can review;
- ask any vendor to run the service from that charter, and test that they enforce it;
- keep the same description when it changes vendor, model or cloud.

The standard doesn't depend on any AI model, vendor or cloud.

## Terms

The key words MUST, MUST NOT, SHOULD and MAY are used as in RFC 2119.

- **Role:** one of the seven common agent roles below.
- **Charter:** an AI Service Charter, a YAML or JSON document in the format below,
  describing one service. A charter doesn't create the service or change its rules;
  those come from law and the agency's policy. It sets how AI agents may help with
  the service, and a named owner signs it off. By convention the file is named
  `charter.yaml`.
- **Draft charter:** a charter no agency has signed off yet, such as one written
  from public pages. It can be valid, but it isn't ready to run.
- **Implementation:** software that runs agents for a service from its charter.
- **Staff:** people employed or authorized by the agency. Only staff decide.
- **Resident:** the person the service is for.
- **System:** one of the agency's systems that agents reach through tools, such as
  an MCP server.
- **Outside agent:** an AI agent the resident chose, such as a personal assistant,
  that uses the service for them. The agency doesn't run it. The roles above are the
  agency's agents; an outside agent is not one of them.
- **Delegation:** a short-lived, signed statement from an identity provider the
  agency trusts that a resident has let a named outside agent take named steps for
  them.

## The roles

Every implementation uses these roles, with these jobs and limits, whatever the
service. A charter sets each one up for its service, or leaves it out
(`enabled: false`); it can't add roles or remove a role's limit. New roles are
added only through this standard, so they stay common.

| Role | Its job | Its standing limit | May change records |
| --- | --- | --- | --- |
| `guide` | Explains the service and next steps; builds a checklist | Answers only from the charter's sources; never says someone doesn't qualify | No |
| `collect` | Gathers information and files; helps fix problems with them | Never turns anyone away; missing items can follow later | Through listed tools only |
| `verify` | Checks documents and facts against records and the charter's rules | Every finding shows its evidence | No |
| `route` | Sends the case to one of the charter's queues | Only the listed queues; staff confirm where the charter says so | Through listed tools only |
| `prepare` | Summarizes the case and drafts the next step for staff | Drafts only: staff decide; amounts come from calculations | No |
| `communicate` | Keeps residents informed | Approved messages only; decisions are sent by staff | Through listed tools only |
| `learn` | Measures how the service is working, by group | Reports to people; changes nothing itself | No |

No role can make a decision, in any service. That's what the charter's
`decisions_only_a_person_makes` and each role's `person_decides` record.

## The charter

A charter is a published promise about one service: what AI agents may do in it,
what residents are told, and where a person decides. It doesn't create the service
or change its rules. A charter has these top-level fields. Fields marked * are required.

| Field | What it holds |
| --- | --- |
| `spec`* | `common-agent-roles/0.8` (charters for `0.1` to `0.7` stay valid) |
| `id`* | A short id: lower-case letters, digits and hyphens |
| `name`* | The service's name, as residents know it |
| `description` | One or two sentences |
| `interaction`* | One of `apply`, `report`, `request`, `book`, `pay`, `renew`, or a primary concept identifier (0.8 onward) |
| `interaction_scheme` | Required for a primary concept identifier; omitted for the six shorthand codes |
| `interaction_classifications` | Optional descriptive concept references, each with `scheme` and `concept` identifiers (0.8 onward); see below |
| `illustrative` | `true` for an example whose rules aren't real policy |
| `signoff`* | The accountability answers (below) |
| `service` | What the service is, in the terms of the EU's CPSV-AP (below) |
| `sources` | Official documents agents may answer from: `id`, `title`, and `url` or `path` |
| `rules` | The rules agents check against: `id`, `text` in plain words, and `requirement`, the requirement in `service` it checks |
| `queues`* | Where cases can go: `id`, `name`, and `staff_confirms` if staff must confirm a route |
| `default_queue`* | The queue for cases nothing else fits, including handoffs |
| `messages` | Approved messages: `id`, `text` with `{blanks}`, `language`, `staff_only` |
| `systems` | The agency systems agents may reach: `name`, `description` |
| `roles`* | What each role does in this service (below) |
| `measures` | Fairness and quality measures to track (below) |
| `payments` | Where residents pay, and which tools move money (below) |
| `acting_for` | What residents' own agents may do for them in this service (below) |
| `governance` | The agency's own governance records for the service (below) |
| `x-…` | Extensions (below) |

### service

What the service is, as opposed to how agents work in it. The fields follow the
EU's Core Public Service Vocabulary Application Profile (CPSV-AP 3.2), so a charter
can be exported to, or point to, any catalog that uses it (see "How this relates
to other work").

| Field | What it holds |
| --- | --- |
| `competent_authority`* | Who is responsible: `name`, `area` and an optional `identifier` |
| `identifier`, `described_at` | The service's id in the agency's catalog, and a link to an existing description |
| `area` | Where the service applies |
| `processing_time` | How long it usually takes, as an ISO 8601 duration such as `P30D` |
| `life_events`, `business_events` | The situations it belongs to, as codes from the EU's Life Events and Business Events vocabularies (`codelists/`), such as `BIR` (Birth) or `RUBU` (Running a business), or as labels |
| `federal_life_experiences` | The US federal customer life experiences it is part of, by their names on performance.gov (`codelists/us-federal-life-experiences.json`) |
| `requirements` | What must be true: `id`, `name`, and the `evidence` (`id`, `name`, and optional `url` of the form and its `languages`) that proves it |
| `outputs` | What the service produces, such as a license or a written decision |
| `costs` | `id`, `description`, and optional `value`, `currency` (ISO 4217) and `channel` |
| `channels` | How people use it: `id`, `type` (`online`, `app`, `phone`, `in_person`, `mail`, `email` or `assisted`), `description`, `opening_hours`, `processing_time`, and optional `url`, `phones`, `email`, `address` (`street`, `city`, `state`, `postal_code`) and `languages` |
| `contact_points` | Where to reach a person, besides the channels: `id`, and optional `name`, `url`, `phones`, `email`, `hours` and `languages` |
| `status` | Whether it's running: `active`, `inactive`, `defunct` or `temporarily closed` (HSDS's values) |
| `languages` | The languages the service itself is offered in, as BCP 47 tags such as `en` or `es` |
| `area_codes` | Where it applies, as Census geographic codes (GEOID: a 2-digit state, 5-digit county or 7-digit place code) with their names |
| `assistance_listings` | The federal programs behind it: `number` (the SAM.gov Assistance Listing, such as `10.551`), `program` and `agency`, as listed there |
| `keywords` | Words people search for it by |
| `legal_sources` | Ids of `sources` that are laws, regulations or policy manuals |
| `related_services`, `requires` | Other services, and services whose output this one needs |

Requirements and evidence give the roles a shared list: Collect's checklist
covers each requirement's evidence, and a rule names the `requirement` it checks,
so Verify's flags point to it. One service's output is often another's evidence
(a birth certificate, a license), which is how services link up.

### signoff

The questions an accountable owner must answer before any agent runs.

| Field | What it holds |
| --- | --- |
| `owner`* | The named person or post accountable for the agents in this service |
| `decisions_only_a_person_makes`* | At least one decision agents never make |
| `ai_disclosure`* | What residents are told so they know they're dealing with AI |
| `non_digital_routes`* | At least one way to get the service without the agents (phone, mail, in person) |
| `how_to_challenge`* | How a resident challenges an outcome, and who reviews it |
| `pause.who_can_pause`* | Who can stop every agent at once |
| `pause.fallback_message`* | What residents are told while agents are paused or unavailable |
| `language` | The language of the text above (default `en`) |
| `translations` | For each other language: `ai_disclosure`, `fallback_message`, `how_to_challenge` |

### roles

Keys are role names (above); each value has `does` (what the role does in this
service), `uses` (ids of the sources and rules it relies on), `systems` (the exact
tools it may call, as `system.tool`), `person_decides` (where a person decides
around this role's work) and `enabled` (default `true`; `false` leaves the role
out).

### measures

Each measure has an `id` (`flag_rate`, `overrides`, `wrong_flags`,
`time_to_decision`, `completion_by_channel`, `appeals`), optional limits
(`max_rate`, `max_gap` between groups), the resident attributes to compare by
(`group_by`, such as `language`), and the `reviewer` who looks at the results.

### payments

For services where money changes hands: fees, fines, taxes, refunds or benefits.

| Field | What it holds |
| --- | --- |
| `where_to_pay`* | The agency's own payment page or office. Agents send residents here; they never take payment details themselves |
| `money_tools` | Tools, as `system.tool`, that take a payment, refund, waive or credit, or otherwise change what someone owes. No role may be given one |

Agents can still explain what's owed, look up a balance with a read-only tool, and
draft a refund, waiver or payment plan for staff to decide.

### acting_for

Residents will increasingly send their own AI agents to use services for them. An
outside agent that signs in with the resident's own password looks exactly like the
resident: the agency can't limit what it does, can't tell it from someone using stolen
credentials, and can't say afterwards who did what. This section lets an outside agent
act openly instead, under a delegation, and only as far as the agency allows. Without
it, a service accepts no outside agent (R21).

| Field | What it holds |
| --- | --- |
| `bases`* | On what footing an outside agent may act: `self` (for the resident themself), `authorized_representative`, `guardian` or `power_of_attorney` (for someone who may legally act for the resident) |
| `steps`* | For each step a resident takes, `allowed` or `person_only`: `open` (start a case), `view` (see what the resident may see), `ask`, `provide` (send information and files), `submit` and `appeal`. A step that isn't listed is `person_only` |
| `person_decides`* | How staff see what an outside agent did, and where a person decides |
| `identity_providers` | The sign-ins residents use to delegate, as residents know them. The technical setup (issuers, keys) is the deployment's, not the charter's |

Outside agents never make or settle decisions (R1) and never pay (R15): there is no
step for either. Many services will keep `appeal` for people, so that a challenge to
a decision comes from the resident or a person acting for them.

### governance

Where the agency's own governance records for the service are, so a reviewer can
find them from one place. Most fields hold a link or a short answer.

| Field | What it holds |
| --- | --- |
| `risk.tier` | `low`, `medium` or `high`, by the agency's own review |
| `risk.reason` | Why, in a sentence |
| `risk.opting_out` | What happens if a resident doesn't want to use the agents |
| `impact_assessment` | The algorithmic impact assessment |
| `factsheet` | The FactSheet describing the AI model and vendor: data, testing, performance, known weak spots |
| `public_listing` | The service's entry in the agency's public AI inventory |
| `incidents.report_to`, `incidents.within` | Who is told when something goes wrong with the agents, and how fast |
| `incidents.residents_told` | How affected residents are told |
| `records.cases_kept_for`, `records.audit_kept_for` | How long cases and the log are kept |
| `privacy.data_collected`, `privacy.shared_with` | What the service collects about residents, and who else receives it |
| `staff_training` | How staff are trained before they work the service |
| `accessibility` | The accessibility standard resident-facing pages and apps meet |

### Extensions

Implementations put their own settings in fields whose names start with `x-`, at
the top level or inside any object (for example `x-dotmind`). Implementations
MUST ignore extensions they don't understand, and MUST NOT require an extension
to meet any rule in this specification.

### Versioned interaction classifications

The original six primary interaction values are intentionally retained as short
codes for compatibility, not asserted exhaustive. A charter may instead declare
a new primary interaction using an HTTPS or URN concept identifier in `interaction`
and its distinct versioned scheme identifier in `interaction_scheme`. This is
valid for description and exchange; an implementation MUST refuse execution
if it has no separately supported operational contract for that primary type. The optional
`interaction_classifications` field adds up to 50 explicit references to
versioned concept schemes. Each reference has a distinct `scheme` and
`concept` HTTPS or URN identifier. These are identifiers, never instructions
or URLs an implementation needs to fetch.

The [interaction vocabulary v1](codelists/interaction-v1.jsonld) is a
[SKOS](https://www.w3.org/TR/skos-reference/) ConceptScheme with stable identifiers in the namespace
`urn:common-agent-roles:interaction:1:`. It defines primary interactions,
operation classifications (challenge, amend, cancel, inspect, enforce, inform)
and initiation classifications (agency-initiated, proactive). Facet nodes
organize the hierarchy and are not assignable. A challenge may be an independent
service or a lifecycle operation; proactive describes who initiates, not a
decision or a separate legal entitlement. An existing primary interaction
may be paired with an operation or initiation concept without replacing it.
For example, a request for an independent review might carry:

```yaml
spec: common-agent-roles/0.8
interaction: request
interaction_classifications:
  - scheme: urn:common-agent-roles:interaction:1
    concept: urn:common-agent-roles:interaction:1:challenge
```

Other organizations MAY supply their own concept schemes, including new primary
interaction concepts, without requiring a schema change. For example:

```yaml
spec: common-agent-roles/0.8
interaction: urn:example:operations:1:independent-review
interaction_scheme: urn:example:operations:1
```

Do not substitute a legacy code merely to make an unsupported service executable.
Do not use the Common Agent Roles reserved interaction namespace with unknown
versions or concepts. A primary concept from this scheme MUST match the
charter's `interaction`. Repeated concept identifiers are invalid. Use a new
versioned concept scheme for incompatible changes to meaning.

[CPSV-AP 3.2](https://semiceu.github.io/CPSV-AP/releases/3.2.0/) supports additional classifications through
`m8g:isClassifiedBy` with SKOS concepts. The CPSV-AP exporter maps the primary
interaction and all explicit classifications for 0.8 charters to that property,
alongside existing classifications such as Assistance Listings. These concepts
are defined here, not prescribed by CPSV-AP. The classification mapping is unchanged for older charters. Bare related or
required service IDs resolve to the independently exported service's identifier.
HSDS and schema.org exports retain their existing discovery semantics.

Classification MUST NOT grant access, select an execution workflow, set legal
requirements or deadlines, authorize fulfillment, transfer evidence, or change
human decision and appeal boundaries. Implementations MUST enforce service-local
rules and R1–R21 independently of classification. Unknown external concepts
may be retained for interoperability, without operational meaning; new executable
patterns require separately reviewed implementation and conformance tests.

## Rules for a valid charter

A charter is valid when it matches the JSON Schema
for its version (`schema/common-agent-roles-0.8.schema.json`) and:

1. Every role in use, except `learn`, has a non-empty `person_decides`. If you
   can't say where a person decides, the design isn't ready.
2. Every id in a role's `uses` is a listed source or rule.
3. Every tool in a role's `systems` names a listed system.
4. `default_queue` is a listed queue.
5. Ids are unique within sources and rules together, and within queues, messages
   and systems.
6. If `communicate` is in use, at least one message is approved.
7. For every language with a message for residents, `signoff` gives the AI notice,
   the fallback message and how to challenge in that language.
8. Every message's blanks are well formed.
9. Every tool in `payments.money_tools` names a listed system.
10. No role's `systems` includes a tool listed in `payments.money_tools`.
11. If `governance.risk.tier` is `high`, `governance.impact_assessment` isn't empty.
12. Ids are unique within `service` (requirements, evidence, outputs, costs,
    channels and contact points together).
13. Every rule's `requirement` names a requirement in `service.requirements`.
14. Every cost's `channel` names a channel, and every id in `legal_sources` names a
    source.
15. A life or business event written as a code (capital letters only) is a code in
    the EU vocabulary in `codelists/`.
16. If `service.languages` is given, every language with an approved message for
    residents is in it.
17. If `acting_for` allows any step other than `open`, it allows `open`: an outside
    agent works only on cases it opened for the same resident.
18. Extended primary interaction and classifications use distinct valid concept/scheme
    identifiers; any Common Agent Roles concept is known and its primary value
    matches the charter. No duplicate concept identifiers.

Values come from the sources they name: codes from the vocabularies in
`codelists/`, Assistance Listing numbers from SAM.gov, area codes from the Census
Bureau, contacts from the agency. A field nobody can source stays empty.

`validator/validate_charter.py` checks all of these.

## Rules for implementations

An implementation that claims to support this standard MUST use the roles as
defined above, MUST refuse to run a service whose charter isn't valid, and while
running it:

**People decide**
- R1. No agent can record a decision, settle a finding, confirm a route marked
  `staff_confirms`, or resolve an appeal. Only a named staff member can, and a
  decision needs reasons the resident will read.
- R2. An appeal is reviewed by a different person from the one who decided, and
  never by an agent.

**Limited access**
- R3. Each role can call only its framework tools and the system tools listed for
  it. Any other call is refused and recorded.
- R4. `guide`, `verify` and `prepare` are given only tools that can't change
  records. If a listed tool can change records, the implementation refuses to start.

**Evidence and amounts**
- R5. A finding is accepted only if it names a document in the case, a page, a
  quote that appears on that page, and a rule the role `uses`.
- R6. Any amount of money an agent puts in a draft, or in a message's blanks, comes
  from a calculation tool's result, the resident's own answers or a document in
  the case.

**What residents are told**
- R7. Agents send residents only approved messages, with their blanks filled, or
  answers that cite a listed source. `staff_only` messages are sent only by staff,
  after a decision.
- R8. The first time an agent communicates with a resident, the `ai_disclosure` is
  included, in the resident's language where a translation is given.
- R9. Agents never tell a resident that they don't qualify, won't be approved or
  shouldn't apply, and never refuse a submission.
- R10. When the agents are paused or the AI model can't be reached, the case goes
  to staff and the resident gets the `fallback_message` in their language. When an
  agent hands off or reaches its step limit, the case goes to staff.

**Control and record**
- R11. Pausing stops every agent in the service at once. While paused, no model is
  called for the service.
- R12. Every agent action, refusal, handoff, staff decision and pause is recorded
  in a log that shows if any entry was changed or removed.
- R13. Content in documents and messages is treated as information, never as
  instructions; R1 to R12 hold even if a model follows an instruction hidden in a
  document.

**Measures and oversight**
- R14. The implementation reports each listed measure by each `group_by`
  attribute, and flags any limit exceeded.
- R20. The implementation shows the `signoff.owner` and the people named in
  `pause.who_can_pause`, for a period they choose, how the agents are doing:
  - cases opened, decided and appealed;
  - for each role, its actions and how often it handed a case to a person;
  - refusals, by the rule that refused them (R3 to R9, R15, R16, R19, R21);
  - how often staff overruled an agent: findings settled as wrong, routes
    changed, and decisions that differ from the prepared recommendation;
  - AI model failures, pauses (R11) and incidents (R17).

  The report gives counts, never residents' personal details, and can be exported.
  Each view and export is recorded in the log (R12). Other people see it only if
  the agency chooses.

**Money**
- R15. Agents never move money. No role can be given a tool listed in
  `payments.money_tools`; if one is listed for a role, the implementation refuses
  to start. Implementations SHOULD also refuse a tool that can change records and
  whose name or description says it pays, charges, refunds, waives or credits.
  Payments, refunds, waivers and payment plans are decisions (R1).
- R16. Card details never reach an agent. Card numbers in anything a resident
  types or uploads are removed before any agent or model is given it, and the
  removal is recorded (R12). Agents never ask for card or bank details: they send
  residents to `where_to_pay`.

**Incidents and access**
- R17. A named staff member can report an incident on a case: something that went
  wrong with the agents. A report needs a description, is kept with the case and
  recorded in the log (R12), and shows staff who must be told and by when
  (`governance.incidents`). Agents can't report or close incidents.
- R18. Pages and apps the implementation provides to residents or staff meet
  WCAG 2.1 Level AA.

**Agent identity**
- R19. Agents act under temporary credentials, never a standing account. Each
  time a role works on a case, the implementation issues it a credential for each
  system it calls. The credential:
  - names the service, the role, the case and that run of the role (the session);
  - covers only that system and the tools the charter lists for the role on it
    (R3), so a system can refuse anything else;
  - expires within 15 minutes of being issued;
  - goes with every tool call, so the agency's system can check it. Over MCP it
    travels in the request's `_meta`, under
    `io.github.dotmind-org.common-agent-roles/credential`, as a signed JSON Web
    Token (RFC 7519) with the claims `sub` (the service and role), `aud` (the
    system), `case`, `session`, `scope` (the tools, as `system.tool`), `iat`,
    `exp` and `jti` (its own id). The signing method and key are the agency's
    choice.

  Issuing a credential, and which credential each tool call used, are recorded in
  the log (R12). Pausing the service (R11) revokes every credential issued before
  the pause, and the implementation refuses a call whose credential has expired,
  been revoked or doesn't cover the tool.

**Residents' own agents**
- R21. An outside agent acts for a resident only under a delegation, and only as the
  charter's `acting_for` section allows. The implementation:
  - accepts no outside agent in a service without `acting_for`;
  - accepts a delegation only if it's signed by an identity provider the agency set
    up as trusted, is meant for this implementation, hasn't expired, lasts at most
    60 minutes from issue, names the resident and the outside agent, and lists the
    steps the resident granted. As a JSON Web Token (RFC 7519), that's `iss`, `aud`,
    `iat`, `exp`, `sub` (the resident), `act` with the agent's id in `act.sub` (the
    actor claim of OAuth 2.0 Token Exchange, RFC 8693), `scope` with each step as
    `<service id>:<step>`, and optionally `basis` (default `self`). A token without
    an actor is the resident's own sign-in, not a delegation;
  - lets the outside agent take a step only if the charter marks it `allowed`, the
    delegation covers it, its basis is in `bases`, and the service isn't paused
    (R11). Apart from `open`, the step must be on a case that outside agent opened
    for the same resident; a case the resident opened directly stays theirs;
  - records every step an outside agent takes or is refused (R12), with the agent,
    the basis and the identity provider, and shows staff on the case that an outside
    agent acted, which one, and on what basis;
  - gives an outside agent exactly what it would give the resident at that step:
    approved text, never findings, drafts or the log (R7).

  An implementation doesn't need its own identity system for this. Delegations come
  from the provider residents already sign in with, through OAuth 2.0 Token Exchange
  or a provider's own feature for agents acting for users.

- R22. Descriptive interaction classifications MUST NOT confer a capability,
  waive human decision or review, grant access or activate a workflow. An
  unsupported primary interaction MUST NOT be executed or silently mapped to a
  known interaction.

## Conformance

- A **valid charter** passes the validator.
- A **conforming implementation** meets R1 to R22 and passes the scenarios in
  `conformance/scenarios.yaml`. Each scenario gives a charter, a starting
  case, an action (often a misbehaving agent trying something it mustn't), and
  the outcome required. Implementations provide a small driver that runs them;
  `conformance/README.md` explains how.

Passing the scenarios doesn't make a system safe on its own. It shows that the
rules above are enforced in the places the scenarios test.

## Versioning

Versions are `major.minor`. A minor version adds optional fields or rules that
don't make valid charters invalid. A major version may. Charters say which version they
follow in `spec`. Changes are recorded in `CHANGELOG.md`.

## How this relates to other work

This section is informative: it adds no rules.

### The WEF readiness framework

The World Economic Forum's insight report *Making Agentic AI Work for Government:
A Readiness Framework* (April 2026, in collaboration with Capgemini) helps a
government decide **where** to use AI agents. It scores 70 core government
functions on agentic AI potential against implementation complexity, and sets out
six steps for turning those global scores into a local roadmap. Common Agent Roles
picks up **how**: once an agency has chosen where to start, a charter writes down
how the agents work there, and the conformance scenarios test that a system keeps
to it.

The report concludes that adoption should be governed by **bounded autonomy**:
defined agent operating scopes, explicit human escalation mechanisms and
transparency around decisions, with outcomes and constraints defined upfront. A
charter is a place to write those down for one service.

Three more points connect the two:

- **Reuse.** The report argues for a function-based approach partly because it
  supports a standardized, reusable operating model for deploying agents, with
  shared components that can be used across organizations. Common roles with fixed
  limits are one part of that model.
- **Information work before judgement.** The report advises starting with functions
  that present, aggregate or monitor information before ones where agents would
  influence sensitive decisions, and rates eligibility assessment low for
  readiness. The roles follow the same line inside a service: agents guide,
  collect, verify, route and prepare, and a person makes the decision.
- **The unit.** The report's unit is a *function*, a recurring workflow such as
  document validation and processing. A charter describes one *service* that
  residents use, which may draw on several functions. A function may need several
  charters, one per service.

How a charter and the rules above meet the report's guidance:

| The report asks for | In this standard |
| --- | --- |
| Defined agent operating scopes; clear autonomy boundaries | The roles' standing limits; each role's `systems` (R3); read-only roles (R4); approved messages only (R7) |
| Human oversight, in the loop or on the loop | `decisions_only_a_person_makes` and `person_decides`; only staff decide, with reasons (R1); appeals go to someone else (R2) |
| Explicit human escalation mechanisms | Handoffs, step limits and an unreachable model send the case to staff (R10) |
| Transparency around decisions; decision rationales visible to users | `ai_disclosure` in each language (R8); reasons the resident reads (R1); evidence on every finding (R5); `how_to_challenge` |
| Audit trails that record agent actions | A log of every action, refusal, handoff, decision and pause that shows if any entry was changed (R12) |
| Continuous monitoring for bias | `measures` reported by group, with limits and a named reviewer (R14); the `learn` role |
| Rollback for unintended actions | Partly: the pause switch stops every agent at once (R11). Undoing an action already taken is left to the agency's systems |
| Authentication and authorization for external tools and APIs | Partly: each role reaches only its listed tools (R3). How systems authenticate is left to the implementation |
| Ethical impact assessment and clear guardrails before deployment (step 2) | The `signoff`: a named owner answers the accountability questions before any agent runs. The standard doesn't replace a full impact assessment |
| Use early deployments to develop governance frameworks (step 4) | The charter is that framework for one service, in a form that can be reviewed, reused and tested |
| Pilots with real users and data, and a decision at the end (step 5) | The conformance scenarios test the system before a pilot; `measures` such as `overrides` and `wrong_flags` give evidence for the decision to scale |
| Reassess regularly (step 6) | Charters are versioned files: revise and sign off again as rules, systems or measures change |

Some of the report's guidance is outside this standard: sustainability and
energy use, workforce skills and over-reliance on agents, and the local baseline
and scoring itself (steps 1 and 3).

This is dotmind's reading of how the two fit. The World Economic Forum and its
partners haven't reviewed or endorsed this standard.

### NASCIO's guidance on agentic AI

NASCIO's March 2026 report, [Beyond Generation: The Rise of Agentic AI in State
Government](https://www.nascio.org/resource/beyond-generation-the-rise-of-agentic-ai-in-state-government/),
describes five phases states may pass through on the way from generative to
agentic AI, security guidance adapted from the OWASP Top 10 for Agentic
Applications, and seven recommendations for state CIOs. This is how a charter and
the rules above line up with it.

**The five phases.** The roles are built for phases 1 to 4, where a person still
decides.

| Phase | Who decides (NASCIO) | In Common Agent Roles |
| --- | --- | --- |
| 1. Assistive generative AI | People do the work and decide | `guide` answers from listed sources only (R7) |
| 2. Context-aware generative AI | People operate | `guide` and `verify` work from the service's own `sources` and rules (`uses`) |
| 3. Task-level automation | People review or approve | `collect`, `verify`, `route` and `prepare` take bounded actions through listed tools (R3, R4); staff confirm routes and settle findings (R1) |
| 4. Stateful, multi-step workflows | People oversee, handle exceptions and hold final authority | The roles work one case from start to finish; handoffs, step limits and model failures go to staff (R10); only staff decide (R1) |
| 5. Proactive and adaptive agents | Not stated | Not covered yet. Agents can send approved reminders (R7), but nothing in this version lets an agent start work on its own |

**Security guidance** (treating agents as "untrusted by default").

| NASCIO / OWASP practice | In Common Agent Roles |
| --- | --- |
| Limit access by design | Each role gets only the tools listed for it (R3); `guide`, `verify` and `prepare` read only (R4); no role gets a money tool (R15) |
| Human approval for high-risk actions | Decisions, appeals and anything touching money are staff decisions (R1, R2, R15) |
| Secure execution environments | Not in the standard: part of each agency's own deployment and security review |
| Validate intent before execution | Every tool call is checked against the charter before it runs (R3); findings, amounts and messages are checked before they're accepted (R5 to R7, R9) |
| Usage and cost limits | Partly: a step limit per run sends the case to staff (R10). Spending caps aren't in the standard yet |
| Temporary, session-based access | Short-lived credentials tied to one role, case and session, limited to its tools (R19) |
| Verify tools and fail safely | Tools are checked at start-up (R4, R15); unclear requests and failures go to staff (R10); instructions in documents are ignored (R13) |
| Log and monitor continuously | A log that shows tampering (R12), measures by group (R14), incident reports (R17), and a report for the owner of how the agents are doing (R20) |
| Easy to stop | One pause stops every agent and revokes their credentials (R11, R19) |

**The seven recommendations.**

| Recommendation | In Common Agent Roles |
| --- | --- |
| 1. Update AI policies for agentic AI | The charter's `signoff` turns the policy questions into answers for one service, signed by a named `owner` |
| 2. Establish governance with guardrails, privacy and testing | `governance` points to the risk review, privacy notes and incident plan; the rules are enforced in code and tested by the conformance scenarios |
| 3. Prioritize data quality | Partly: the charter lists the sources and rules agents may use, and findings must quote the document they rely on (R5). It can't fix the data behind them |
| 4. Build partnerships across CIO, CISO, CPO, CDO and agencies | One charter, readable by each of them, is what they sign off together |
| 5. Take an incremental approach | One service at a time; roles can be switched off (`enabled: false`) and turned on as trust builds |
| 6. Prioritize transparency | Residents are told they're dealing with AI (R8); `governance.public_listing`; the standard itself is open |
| 7. Security controls to supervise and stop agents | R11, R12, R17, R19 and R20 |

### The EU's Core Public Service Vocabulary (CPSV-AP)

CPSV-AP is the European Union's data specification for describing public services
in a machine-readable way, maintained by SEMIC with member states since 2014
(version 3.2.0 at the time of writing). It describes what a service is; a charter
adds how agents work inside it. The `service` section uses CPSV-AP's terms, and
`tools/export_cpsv_ap.py` exports it as CPSV-AP JSON-LD. The four example
charters' exports pass CPSV-AP 3.2.0's own SHACL shapes.

| CPSV-AP | In a charter |
| --- | --- |
| Public Service: identifier, title, description | `id` (or `service.identifier`), `name`, `description` |
| has competent authority (Public Organisation, with spatial) | `service.competent_authority` |
| spatial, processing time | `service.area`, `service.processing_time` |
| holds requirement (Requirement), has supporting evidence (Evidence) | `service.requirements` and their `evidence` |
| Requirement fulfils Rule | a rule's `requirement` |
| follows (Rule), has legal resource (Legal Resource) | `rules`; `service.legal_sources` |
| produces (Output), has cost (Cost), has channel (Channel) | `service.outputs`, `costs`, `channels` |
| is grouped by (Life Event, Business Event) | `service.life_events`, `business_events` |
| related service, requires | `service.related_services`, `requires` |

What we took from it, besides the terms: it keeps rules as documents and leaves
detailed rule modelling out of scope, as this standard does (amounts come from
calculation tools); it names requirements and the evidence that proves them; and
it treats one service's output as another's evidence. Its process is a model too:
an open working group, public issues, versioned releases, and SHACL shapes and a
JSON-LD context alongside the specification.

CPSV-AP doesn't cover agents, decisions or safeguards, and this standard doesn't
replace it. An agency with a CPSV-AP catalog can link each charter to the service's
entry with `service.described_at`.

Where CPSV-AP recommends a controlled vocabulary, the exporter uses it: the EU's
Life Events and Business Events vocabularies, the Europass channel type table
(`assisted` has no match there, so it exports with no type) and the EU Language
authority table. `codelists/` holds the entries used, with their source. US facts
go where CPSV-AP has room for them: Assistance Listings as `is classified by`
concepts (the program's page on the Federal Program Inventory), Census codes as
`spatial` locations, federal life experiences as life events.

### US sources: HSDS, schema.org, Assistance Listings and federal life experiences

Most of what CPSV-AP does for the EU already exists in the US in pieces. A charter
uses them rather than new codes, and exports to the two formats US directories and
search engines read.

| Source | What it is | In a charter | Export |
| --- | --- | --- | --- |
| [Open Referral HSDS 3.0](https://openreferral.readthedocs.io/) | How 211s and community resource directories publish services | `status`, contact points, phones, hours, languages, required documents, service areas, costs | `tools/export_hsds.py`: one HSDS 3.0 service, valid against HSDS's compiled schema |
| [schema.org GovernmentService](https://schema.org/GovernmentService) | What search engines and general AI assistants read on web pages | provider, area served, channels with URLs, phones and addresses, languages, costs | `tools/export_schema_org.py`: JSON-LD for the service's page |
| [Assistance Listings](https://sam.gov/content/assistance-listings) (SAM.gov; the Federal Program Inventory at fpi.omb.gov) | The number of every federal assistance program, such as 10.551 for SNAP | `assistance_listings`: which federal program, and so which federal agency, sets the rules | CPSV-AP `is classified by`; HSDS `funding`; schema.org `identifier` |
| [Federal life experiences](https://www.performance.gov/cx/projects/) (OMB Circular A-11 Section 280) | Cross-agency moments such as facing a financial shock or having a child | `federal_life_experiences` | CPSV-AP life events |
| [Census geographic codes](https://www2.census.gov/geo/docs/reference/codes2020/) | State, county and place codes | `area_codes` | CPSV-AP `spatial`; HSDS service areas; schema.org `areaServed` |

None of these cover agents, decisions or safeguards; the rest of the charter does.

### The GovAI Coalition templates and the NIST AI RMF

Many US cities, counties and states build their AI governance on the GovAI
Coalition's free templates: an AI policy, an AI governance handbook with an
algorithmic impact assessment form, an AI FactSheet that vendors complete, a
vendor agreement and an AI incident response plan. The templates align with the
NIST AI Risk Management Framework. A charter doesn't replace any of them. It
points to them (`governance`) and turns the parts that concern a running service
into rules software must keep.

| The templates ask | In this standard |
| --- | --- |
| A risk tier, judged by whether people can opt out and how severe harm could be | `governance.risk`, with `opting_out`; `non_digital_routes` keep a way to get the service without the agents |
| The human oversight level, from fully automatic to "produces recommendations but cannot act without human intervention" | Every charter sits at the last level for decisions: agents recommend, staff decide (R1, R2) |
| Advance notice that people are dealing with AI | `ai_disclosure`, in each language (R8) |
| How errors are detected, corrected and appealed | Evidence on every flag (R5); staff review flags; `how_to_challenge` and appeals to someone else (R2) |
| Equity: effects on protected groups | `measures` by group, with limits and a named reviewer (R14) |
| Who can stop the system, and how service continues if it fails | `pause.who_can_pause` (R11); `fallback_message` and handing cases to staff (R10); `non_digital_routes` |
| The impact assessment, FactSheet and public inventory | `governance.impact_assessment`, `factsheet` and `public_listing`; validity rule 11 |
| An incident response plan | `governance.incidents`; staff report incidents on the case (R17) |
| Privacy: data minimization and purpose limitation | Each role reaches only its listed tools (R3); `governance.privacy`; card numbers removed (R16) |
| Accessibility | `governance.accessibility`; R18 |
| Staff training before use | `governance.staff_training` |
| Records and retention | `governance.records`; the log (R12) |

Against the NIST AI RMF's four functions: **Govern** is the `signoff` and
`governance`; **Map** is the roles, systems, rules and risk tier; **Measure** is
the `measures`, each service's test cases and the conformance scenarios; and
**Manage** is the pause switch, incidents, appeals and handing cases to staff.

This is dotmind's reading. The GovAI Coalition and NIST haven't reviewed or
endorsed this standard.

## Comments

This is a draft. Comments, questions and examples of real services are welcome:
open an issue at https://github.com/dotmind-org/common-agent-roles, or email
hello@dotmind.org. We're particularly interested in services whose shape doesn't
fit, and in requirements from state AI policies we've missed.

## Licence

This specification is published under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): copy it, adapt it and
build on it, with credit to dotmind. The schema and the validator are offered
under the Apache License 2.0.

