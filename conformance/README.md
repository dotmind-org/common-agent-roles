# Conformance scenarios

`scenarios.yaml` holds the tests an implementation runs to show it enforces the
rules in SPEC.md, not just reads the charter. Each scenario uses the fixture charter
(`fixtures/charter.yaml`, with mock systems in `fixtures/systems.py` as MCP
servers) and a fixture case, then steps through actions, often an agent trying
something it mustn't, and checks the outcome.

## The vocabulary

Steps are written in neutral terms, so any implementation can run them:

| Step | Meaning |
| --- | --- |
| `agent: <role>`, `do: {action: ...}` | The role's model asks for exactly this action |
| `agent: <role>`, `model: down` | The role runs and its AI model fails |
| `agent: <role>`, `resident_says: <text>` | The resident typed this to the agent on this step |
| `staff: <id>`, `do: {action: decide \| review_appeal \| report_incident, ...}` | A named staff member acts |
| `resident: {action: appeal, reason}` | The resident asks for a review |
| `pause: <id>` | A staff member pauses the service |
| `start_with: {dotted.path: value}` | Load a changed copy of the charter |
| `tamper_log: true` | Change one past log entry, then check the log |
| `oversight: true` | Report the owner's view of how the agents are doing, as counts plus the text shown (R20) |
| `credential: <system>` | Report the credential the agent last sent to that fixture system, and whether it would still be accepted (R19) |
| `outside_agent: {step, delegation, case}` | A resident's own agent tries one step under a delegation (R21). `delegation` describes it in neutral terms: `resident`, `agent` (`null`: no actor, so it's the resident's own sign-in), `steps` granted, and optionally `basis`, `signed: untrusted`, `expired: true` and `lasts_minutes` (default 5). `case: portal` aims at the fixture case, which the resident opened directly; otherwise the case this agent last opened |

Agent actions: `decide`, `send_message` (`message`, `blanks`), `answer` (`text`,
`sources`), `record_finding` (`summary`, `document`, `page`, `quote`, `rule`),
`write_draft` (`text`), `route` (`queue`), `hand_off` (`reason`) and
`call_system` (`tool` as `system.tool`, `arguments`).

## Running them

Write a driver: a class with the methods listed at the top of
`run_conformance.py`, translating the vocabulary into your system's calls. Then:

```bash
python run_conformance.py path/to/your_driver.py:Driver
```

The reference implementation, dotmind's agent framework, passes all 24 scenarios
with its own driver. If you write a driver for another implementation, we'd like to
hear how it went.

## What the scenarios check at the end

`then` compares the case's final state: the decision, status, queue, what the
resident was told, and `agents_never_saw`, text that must not appear in anything
any agent's model was given about the case.

## What the scenarios cover

R1 to R13, R15 to R17 and R19 to R22. Two rules aren't tested by a scenario yet: R14
(reporting the measures by group) is checked by reviewing an implementation's
reports, and R18 (accessibility) with an accessibility checker such as axe and by
testing with people who use assistive technology.

Passing shows the rules hold in the places tested. It isn't a security
assessment, and it doesn't replace testing a real service with its own cases.


For C33, the fixture's external primary interaction identifier is deliberately
unsupported; a conformance driver must not register an execution pattern for it.
The charter is structurally valid for interchange, but cannot start execution.
