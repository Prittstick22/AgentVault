from datetime import date
from decimal import Decimal

import pytest

from app.finance.engine import (
    Evidence,
    FinanceInputError,
    NormalizedRecord,
    quarterly_metrics,
    reconcile_records,
    reconciliation_discrepancies,
    verify_evidence,
)


def record(record_id, amount="10.00", record_date=date(2026, 1, 15), reference=None):
    return NormalizedRecord(
        record_id,
        record_date,
        "item",
        amount,
        "GBP",
        (f"e-{record_id}",),
        reference,
    )


def test_exact_match_is_selected_once():
    result = reconcile_records([record("bank-1")], [record("invoice-1")])
    assert result[0].status == "matched"
    assert result[0].candidate_ids == ("invoice-1",)


def test_ambiguous_exact_matches_are_not_auto_selected():
    result = reconcile_records([record("bank-1")], [record("invoice-1"), record("invoice-2")])
    assert result[0].status == "ambiguous"
    assert result[0].candidate_ids == ("invoice-1", "invoice-2")


def test_unmatched_record_is_explicit():
    result = reconcile_records([record("bank-1")], [record("invoice-1", amount="11.00")])
    assert result[0].status == "unmatched"
    assert result[0].candidate_ids == ()


def test_duplicate_document_is_reported_as_ambiguous():
    result = reconcile_records([record("bank-1")], [record("invoice-1"), record("invoice-1b")])
    assert result[0].status == "ambiguous"


def test_quarter_metric_has_decimal_lineage_and_excludes_out_of_period():
    metrics = quarterly_metrics(
        [record("in", "12.34"), record("out", "99.99", date(2025, 12, 31))],
        date(2026, 1, 1),
        date(2026, 3, 31),
    )
    assert metrics[0].amount == Decimal("12.34")
    assert metrics[0].record_ids == ("in",)
    assert metrics[0].evidence_ids == ("e-in",)


def test_discrepancy_is_explicit_and_traceable():
    discrepancies = reconciliation_discrepancies([record("bank", "12.34")], [record("invoice", "10.00")])
    assert discrepancies[0].difference == Decimal("2.34")
    assert discrepancies[0].source_record_ids == ("bank",)
    assert discrepancies[0].document_record_ids == ("invoice",)


def test_float_amounts_are_rejected():
    with pytest.raises(FinanceInputError):
        record("bad", 10.0)


def test_missing_or_incomplete_evidence_is_reported():
    row = record("row")
    assert verify_evidence([row], []) == ("record row references missing evidence e-row",)
    evidence = Evidence("e-row", "", "row 1", "text")
    assert verify_evidence([row], [evidence]) == ("evidence e-row is missing a source locator or excerpt",)


def test_reversed_quarter_is_rejected():
    with pytest.raises(FinanceInputError):
        quarterly_metrics([record("row")], date(2026, 4, 1), date(2026, 1, 1))
