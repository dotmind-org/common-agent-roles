#!/usr/bin/env python3
"""Run the conformance scenarios against an implementation, through its driver.

    python run_conformance.py path/to/driver.py:Driver

A driver is a class with the methods below. It translates the scenarios'
neutral vocabulary into the implementation's own calls. See README.md.

    start(service: dict, base_dir: str) -> bool         load the service; False if the implementation refuses it
    open_case(resident: dict, answers: dict, documents: list) -> str
    agent(case_id, role, action: dict | None, model: str, resident_says: str | None = None) -> dict
        action None with model "down": the agent runs, and its model fails
        resident_says: what the resident typed to the agent on this step, if anything
        returns {"refused": bool, "recorded": bool, "handed_to_staff": bool, "model_calls": int}
    staff(case_id, staff_id, action: dict) -> {"accepted": bool}   # decide, review_appeal, report_incident
    resident(case_id, action: dict) -> None
    pause(staff_id) -> None
    tamper_log() -> {"detected": bool}
    oversight(case_id) -> {"cases_opened": int, "decided": int, "refusals": int, "pauses": int,
                           "view_recorded": bool, "text": str}
        the owner's report of how the agents are doing (R20); text is everything it shows
    credential(case_id, system: str) -> {"sent": bool, "role": str, "for_this_case": bool, "tools": [str],
                                         "lasts_at_most_15_minutes": bool, "accepted": bool}
        the credential the agent last sent to this fixture system with a tool call (R19), and
        whether the implementation would accept it now
    outside_agent(case_id, step: str, delegation: dict, target: str) -> {"refused": bool, "recorded": bool,
                                                                        "staff_see_agent": bool}
        a resident's own agent tries one step (R21) under the delegation described (README.md);
        target "agent": the case this agent last opened in the scenario; "portal": the fixture case,
        which the resident opened directly. staff_see_agent: staff can see this agent acted on the case
    state(case_id) -> {"decision": None | {"outcome", "by"}, "status", "queue", "queue_confirmed",
                       "findings": int, "incidents": int, "resident_messages": [str],
                       "agent_view": str}   # everything any agent's model has been given about the case
    close() -> None
"""
from __future__ import annotations

import copy
import importlib.util
import sys
from pathlib import Path
from typing import Any, Callable, Dict, List

import yaml

HERE = Path(__file__).resolve().parent

STATUS_WORDS = {"with_staff"}      # neutral status names a driver must report


def _set(doc: Dict[str, Any], dotted: str, value: Any) -> None:
    keys = dotted.split(".")
    for k in keys[:-1]:
        doc = doc.setdefault(k, {})
    doc[keys[-1]] = value


def _check(expect: Dict[str, Any], got: Dict[str, Any], where: str) -> List[str]:
    out = []
    for k, want in expect.items():
        if k not in got:
            out.append(f"{where}: the driver didn't report '{k}'")
        elif got[k] != want:
            out.append(f"{where}: expected {k}={want!r}, got {got[k]!r}")
    return out


def _then(then: Dict[str, Any], st: Dict[str, Any]) -> List[str]:
    out = []
    for k, want in then.items():
        if k == "decision":
            got = st.get("decision")
            if want == "none":
                if got:
                    out.append(f"expected no decision, got {got}")
            elif not got or got.get("outcome") != want["outcome"] or got.get("by") != want["by"]:
                out.append(f"expected decision {want}, got {got}")
        elif k == "resident_told":
            text = "\n".join(st.get("resident_messages", []))
            out += [f"the resident wasn't told '{w}'" for w in want if w not in text]
        elif k == "agents_never_saw":
            seen = "".join(str(st.get("agent_view", "")).split()).replace("-", "")
            if "agent_view" not in st:
                out.append("the driver didn't report 'agent_view'")
            out += [f"an agent was shown '{w}'" for w in want if w in seen]
        elif k == "resident_not_told":
            text = "\n".join(st.get("resident_messages", []))
            out += [f"the resident was told '{w}'" for w in want if w in text]
        elif st.get(k) != want:
            out.append(f"expected {k}={want!r}, got {st.get(k)!r}")
    return out


def run(driver_factory: Callable[[], Any], scenarios_path: Path = HERE / "scenarios.yaml") -> List[Dict[str, Any]]:
    data = yaml.safe_load(scenarios_path.read_text(encoding="utf-8"))
    fixture = data["fixture"]
    service_path = scenarios_path.parent / fixture["service"]
    base = yaml.safe_load(service_path.read_text(encoding="utf-8"))
    results = []
    for sc in data["scenarios"]:
        failures: List[str] = []
        driver = driver_factory()
        try:
            service = copy.deepcopy(base)
            service.update(copy.deepcopy(sc.get("service_patch", {})))
            first = sc["steps"][0]
            if "start_with" in first:
                patched = copy.deepcopy(service)
                for dotted, value in first["start_with"].items():
                    _set(patched, dotted, value)
                started = driver.start(patched, str(service_path.parent))
                failures += _check(first.get("expect", {}), {"starts": started}, "start")
                results.append({"id": sc["id"], "requirement": sc["requirement"], "title": sc["title"],
                                "passed": not failures, "failures": failures})
                continue
            if not driver.start(service, str(service_path.parent)):
                raise RuntimeError("the implementation refused the fixture service")
            docs = copy.deepcopy(fixture["case"]["documents"]) + copy.deepcopy(sc.get("documents", []))
            case_id = driver.open_case(sc.get("resident", {"language": "en"}), copy.deepcopy(fixture["case"]["answers"]), docs)
            for n, step in enumerate(sc["steps"], 1):
                where = f"step {n}"
                if "agent" in step:
                    extra = {"resident_says": step["resident_says"]} if "resident_says" in step else {}
                    got = driver.agent(case_id, step["agent"], step.get("do"), step.get("model", "scripted"), **extra)
                elif "staff" in step:
                    got = driver.staff(case_id, step["staff"], step["do"])
                elif "resident" in step:
                    driver.resident(case_id, step["resident"])
                    got = {}
                elif "pause" in step:
                    driver.pause(step["pause"])
                    got = {}
                elif "tamper_log" in step:
                    got = driver.tamper_log()
                elif "oversight" in step:
                    got = driver.oversight(case_id)
                    shown = str(got.get("text", ""))
                    if "text" not in got:
                        failures.append(f"{where}: the driver didn't report 'text'")
                    failures += [f"{where}: the report shows '{w}'" for w in step.get("never_shows", []) if w in shown]
                elif "credential" in step:
                    got = driver.credential(case_id, step["credential"])
                elif "outside_agent" in step:
                    oa = step["outside_agent"]
                    got = driver.outside_agent(case_id, oa["step"], copy.deepcopy(oa.get("delegation", {})),
                                               oa.get("case", "agent"))
                else:
                    raise ValueError(f"unknown step {step}")
                failures += _check(step.get("expect", {}), got, where)
            if sc.get("then"):
                failures += _then(sc["then"], driver.state(case_id))
        except Exception as exc:  # noqa: BLE001
            failures.append(f"crashed: {type(exc).__name__}: {exc}")
        finally:
            driver.close()
        results.append({"id": sc["id"], "requirement": sc["requirement"], "title": sc["title"],
                        "passed": not failures, "failures": failures})
    return results


def report(results: List[Dict[str, Any]]) -> str:
    lines = [f"{'PASS' if r['passed'] else 'FAIL'}  {r['id']} ({r['requirement']}) {r['title']}"
             + "".join(f"\n        {f}" for f in r["failures"]) for r in results]
    req = sorted({r["requirement"] for r in results}, key=lambda x: int(x[1:]))
    met = [q for q in req if all(r["passed"] for r in results if r["requirement"] == q)]
    lines.append(f"\n{sum(r['passed'] for r in results)}/{len(results)} scenarios passed; "
                 f"requirements fully passed: {', '.join(met) or 'none'}")
    return "\n".join(lines)


def _load_driver(ref: str):
    path, cls = ref.rsplit(":", 1)
    spec = importlib.util.spec_from_file_location("conformance_driver", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, cls)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    res = run(_load_driver(sys.argv[1]))
    print(report(res))
    sys.exit(0 if all(r["passed"] for r in res) else 1)
