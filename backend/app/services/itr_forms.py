"""ITR form selection and schema registry utilities."""
from __future__ import annotations

import json
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Optional


ITR_FORM_ORDER = ["ITR-1", "ITR-2", "ITR-3", "ITR-4", "ITR-5", "ITR-6", "ITR-7"]

SCHEMA_DIR = Path("/workspaces/Automated_Tax_Filling_agant/backend/data/itr_schemas")
SUMMARY_PATH = Path("/workspaces/Automated_Tax_Filling_agant/backend/data/itr_schemas_summary.json")


@dataclass(frozen=True)
class ITRSelection:
    """Normalized selection input used by the selector."""

    filing_status: str
    annual_income: float = 0.0
    has_business_income: bool = False
    has_professional_income: bool = False
    uses_presumptive_scheme: bool = False
    has_multiple_house_properties: bool = False
    has_capital_gains: bool = False
    has_foreign_assets: bool = False
    entity_type: Optional[str] = None


def _normalize(value: Optional[str]) -> str:
    return (value or "").strip().lower()


def _schema_path(form_name: str) -> Path:
    form_number = form_name.split("-")[-1].lower()
    return SCHEMA_DIR / f"itr{form_number}_schema.json"


@lru_cache(maxsize=1)
def load_schema_summary() -> Dict[str, Any]:
    if not SUMMARY_PATH.exists():
        return {"forms": {}}
    with SUMMARY_PATH.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def get_schema_metadata(form_name: str) -> Dict[str, Any]:
    summary = load_schema_summary().get("forms", {})
    metadata = summary.get(form_name, {}).copy()
    metadata["schema_path"] = str(_schema_path(form_name))
    metadata["exists"] = _schema_path(form_name).exists()
    return metadata


def load_itr_schema(form_name: str) -> Dict[str, Any]:
    path = _schema_path(form_name)
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def select_itr_form(selection: ITRSelection) -> Dict[str, Any]:
    filing_status = _normalize(selection.filing_status)
    entity_type = _normalize(selection.entity_type)

    if entity_type in {"company", "private company", "public company"} or filing_status == "company":
        return _build_result("ITR-6", "Company filings use ITR-6", ["ITR-6"])

    if entity_type in {"trust", "charity", "ngo", "scientific institute", "exempted entity", "section 8"}:
        return _build_result("ITR-7", "Exempted entities, trusts, charities, and similar filers use ITR-7", ["ITR-7"])

    if entity_type in {"llp", "partnership", "aop", "boi", "firm", "society", "association"}:
        return _build_result("ITR-5", "Partnerships, LLPs, AOPs, BOIs, firms, and societies use ITR-5", ["ITR-5"])

    if selection.has_business_income or selection.has_professional_income:
        return _build_result("ITR-3", "Business or professional income requires ITR-3", ["ITR-3"])

    if selection.uses_presumptive_scheme:
        return _build_result(
            "ITR-4",
            "Presumptive scheme filers with eligible income use ITR-4",
            ["ITR-4", "ITR-1", "ITR-2"],
        )

    if filing_status in {"individual", "huf", "resident individual", "non-resident individual"}:
        if (
            selection.annual_income <= 5_000_000
            and not selection.has_multiple_house_properties
            and not selection.has_capital_gains
            and not selection.has_foreign_assets
        ):
            return _build_result(
                "ITR-1",
                "Simple individual filing with income up to ₹50L and no complex income sources uses ITR-1",
                ["ITR-1", "ITR-2"],
            )

        return _build_result(
            "ITR-2",
            "Individuals and HUFs with no business or professional income but complex income sources use ITR-2",
            ["ITR-2"],
        )

    return _build_result(
        "ITR-2",
        "Defaulting to ITR-2 because the filing type is not a direct entity match",
        ["ITR-2"],
    )


def _build_result(selected_itr_form: str, reason: str, eligible_forms: List[str]) -> Dict[str, Any]:
    return {
        "selected_itr_form": selected_itr_form,
        "reason": reason,
        "schema_path": str(_schema_path(selected_itr_form)),
        "eligible_forms": eligible_forms,
        "schema_metadata": get_schema_metadata(selected_itr_form),
    }