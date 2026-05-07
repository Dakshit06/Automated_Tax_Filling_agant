"""Regression tests for ITR selection logic."""

from app.services.itr_forms import ITRSelection, select_itr_form


def test_select_itr_1_for_simple_individual_return():
    result = select_itr_form(
        ITRSelection(
            filing_status="individual",
            annual_income=750000,
            has_business_income=False,
            has_professional_income=False,
            has_multiple_house_properties=False,
            has_capital_gains=False,
            has_foreign_assets=False,
        )
    )

    assert result["selected_itr_form"] == "ITR-1"


def test_select_itr_3_for_business_income():
    result = select_itr_form(
        ITRSelection(
            filing_status="individual",
            annual_income=1200000,
            has_business_income=True,
        )
    )

    assert result["selected_itr_form"] == "ITR-3"


def test_select_itr_6_for_company():
    result = select_itr_form(
        ITRSelection(
            filing_status="company",
            annual_income=50000000,
            entity_type="company",
        )
    )

    assert result["selected_itr_form"] == "ITR-6"