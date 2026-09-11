"""Validation and transparent scoring for benchmark runs."""

from __future__ import annotations

from collections import defaultdict
from typing import Any


VALID_STATUSES = {"completed", "blocked"}
VALID_FACT_STATUSES = {"correct", "incorrect", "missing"}


def index_cases(payload: dict[str, Any]) -> dict[str, dict[str, Any]]:
    cases = payload.get("cases", [])
    indexed = {case["case_id"]: case for case in cases}
    if len(indexed) != len(cases):
        raise ValueError("case_id values must be unique")
    return indexed


def validate(cases_payload: dict[str, Any], runs_payload: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    try:
        cases = index_cases(cases_payload)
    except (KeyError, ValueError) as error:
        return [str(error)]

    for case_id, case in cases.items():
        if not case.get("required_sections"):
            errors.append(f"{case_id}: required_sections is required")
        gold_ids = [fact["id"] for fact in case.get("gold_facts", [])]
        if len(gold_ids) != len(set(gold_ids)):
            errors.append(f"{case_id}: gold fact ids must be unique")

    for index, run in enumerate(runs_payload.get("runs", [])):
        prefix = f"run[{index}]"
        if run.get("case_id") not in cases:
            errors.append(f"{prefix}: unknown case_id")
        if run.get("status") not in VALID_STATUSES:
            errors.append(f"{prefix}: status must be completed or blocked")
        if run.get("status") == "blocked" and not run.get("blocked_reason"):
            errors.append(f"{prefix}: blocked runs need blocked_reason")
        for fact in run.get("facts", []):
            if fact.get("status") not in VALID_FACT_STATUSES:
                errors.append(f"{prefix}: invalid fact status")
    return errors


def score_run(case: dict[str, Any], run: dict[str, Any]) -> dict[str, Any]:
    if run["status"] == "blocked":
        return {"status": "blocked", "reason": run["blocked_reason"]}

    required = set(case["required_sections"])
    present = set(run.get("sections_present", []))
    gold = {fact["id"]: fact for fact in case.get("gold_facts", [])}
    submitted = {fact["id"]: fact for fact in run.get("facts", [])}
    total_weight = sum(fact.get("weight", 1) for fact in gold.values())
    correct_weight = sum(
        gold[fact_id].get("weight", 1)
        for fact_id, fact in submitted.items()
        if fact_id in gold and fact.get("status") == "correct"
    )
    assessed = [fact for fact in submitted.values() if fact.get("status") != "missing"]
    correct = [fact for fact in assessed if fact.get("status") == "correct"]
    anchor_required = [fact for fact in gold.values() if fact.get("requires_anchor")]
    anchored = [
        submitted.get(fact["id"], {})
        for fact in anchor_required
        if submitted.get(fact["id"], {}).get("anchor_verified")
    ]
    delivery = run.get("delivery", {})

    return {
        "status": "completed",
        "contract_score": len(required & present) / len(required) if required else None,
        "fact_recall": correct_weight / total_weight if total_weight else None,
        "fact_precision": len(correct) / len(assessed) if assessed else None,
        "grounding_score": len(anchored) / len(anchor_required) if anchor_required else None,
        "delivery_score": 1.0 if delivery.get("export_ready") else 0.5 if delivery.get("format") else 0.0,
        "input_steps": run.get("input_steps"),
        "time_to_final_result_seconds": run.get("time_to_final_result_seconds"),
    }


def report(cases_payload: dict[str, Any], runs_payload: dict[str, Any]) -> list[dict[str, Any]]:
    cases = index_cases(cases_payload)
    rows = []
    for run in runs_payload.get("runs", []):
        row = {"case_id": run["case_id"], "system": run["system"]}
        row.update(score_run(cases[run["case_id"]], run))
        rows.append(row)
    return rows


def by_system(rows: list[dict[str, Any]]) -> dict[str, dict[str, int]]:
    summary: dict[str, dict[str, int]] = defaultdict(lambda: {"completed": 0, "blocked": 0})
    for row in rows:
        summary[row["system"]][row["status"]] += 1
    return dict(summary)
