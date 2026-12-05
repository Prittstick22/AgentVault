"""Deterministic, evidence-first finance primitives.

The module deliberately contains no chart-of-account or tax assumptions.  It
only operates on normalized records supplied by ingestion/agent layers and
keeps every output linked to its input evidence.
"""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation
from typing import Iterable, Sequence


class FinanceInputError(ValueError):
    """Raised when a normalized finance input is not safe to calculate."""


def parse_decimal(value: str | Decimal) -> Decimal:
    """Parse a decimal without accepting floats or silently rounding."""

    if isinstance(value, Decimal):
        result = value
    elif isinstance(value, str):
        try:
            result = Decimal(value)
        except InvalidOperation as exc:
            raise FinanceInputError(f"invalid decimal: {value!r}") from exc
    else:
        raise FinanceInputError("amounts must be Decimal instances or strings")
    if not result.is_finite():
        raise FinanceInputError("amounts must be finite")
    return result


@dataclass(frozen=True)
class Evidence:
    id: str
    source_file: str
    locator: str
    excerpt: str


@dataclass(frozen=True)
class NormalizedRecord:
    id: str
    record_date: date
    description: str
    amount: str | Decimal
    currency: str
    evidence_ids: tuple[str, ...]
    reference: str | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "amount", parse_decimal(self.amount))
        if not self.id or not self.currency or not self.evidence_ids:
            raise FinanceInputError("record id, currency and evidence are required")


@dataclass(frozen=True)
class MatchResult:
    source_id: str
    candidate_ids: tuple[str, ...]
    status: str
    reason: str


def verify_evidence(
    records: Iterable[NormalizedRecord],
    evidence: Iterable[Evidence],
) -> tuple[str, ...]:
    """Return deterministic verification errors for record evidence links."""

    evidence_by_id = {item.id: item for item in evidence}
    errors: list[str] = []
    for record in records:
        for evidence_id in record.evidence_ids:
            item = evidence_by_id.get(evidence_id)
            if item is None:
                errors.append(f"record {record.id} references missing evidence {evidence_id}")
                continue
            if not item.source_file or not item.locator or not item.excerpt:
                errors.append(f"evidence {evidence_id} is missing a source locator or excerpt")
    return tuple(errors)


def _match_key(record: NormalizedRecord) -> tuple[date, Decimal, str, str | None]:
    return (record.record_date, record.amount, record.currency.upper(), record.reference)


def reconcile_records(
    source_records: Sequence[NormalizedRecord],
    document_records: Sequence[NormalizedRecord],
) -> tuple[MatchResult, ...]:
    """Match records only when all normalized identity fields are equal.

    A source row can never be counted twice: duplicate document keys are
    returned as ``ambiguous`` and are not auto-selected.
    """

    by_key: dict[tuple[date, Decimal, str, str | None], list[NormalizedRecord]] = {}
    for record in document_records:
        by_key.setdefault(_match_key(record), []).append(record)

    results: list[MatchResult] = []
    for source in source_records:
        candidates = by_key.get(_match_key(source), [])
        ids = tuple(record.id for record in candidates)
        if len(candidates) == 1:
            results.append(MatchResult(source.id, ids, "matched", "all normalized match fields equal"))
        elif len(candidates) > 1:
            results.append(MatchResult(source.id, ids, "ambiguous", "multiple documents share the exact match key"))
        else:
            results.append(MatchResult(source.id, (), "unmatched", "no document shares the exact match key"))
    return tuple(results)


@dataclass(frozen=True)
class Metric:
    id: str
    label: str
    amount: Decimal
    currency: str
    record_ids: tuple[str, ...]
    evidence_ids: tuple[str, ...]
    calculation: str
    status: str


@dataclass(frozen=True)
class ReconciliationDiscrepancy:
    currency: str
    source_total: Decimal
    document_total: Decimal
    difference: Decimal
    source_record_ids: tuple[str, ...]
    document_record_ids: tuple[str, ...]


def quarterly_metrics(
    records: Iterable[NormalizedRecord],
    quarter_start: date,
    quarter_end: date,
) -> tuple[Metric, ...]:
    """Return one evidence-linked total per currency for an inclusive quarter."""

    if quarter_end < quarter_start:
        raise FinanceInputError("quarter end must not precede quarter start")
    grouped: dict[str, list[NormalizedRecord]] = {}
    for record in records:
        if quarter_start <= record.record_date <= quarter_end:
            grouped.setdefault(record.currency.upper(), []).append(record)

    metrics: list[Metric] = []
    for currency in sorted(grouped):
        included = grouped[currency]
        amount = sum((record.amount for record in included), Decimal("0"))
        record_ids = tuple(record.id for record in included)
        evidence_ids = tuple(dict.fromkeys(evidence for record in included for evidence in record.evidence_ids))
        metrics.append(
            Metric(
                id=f"quarter-total-{currency.lower()}",
                label=f"quarter total ({currency})",
                amount=amount,
                currency=currency,
                record_ids=record_ids,
                evidence_ids=evidence_ids,
                calculation="sum of included normalized records in the inclusive quarter",
                status="provisional",
            )
        )
    return tuple(metrics)


def reconciliation_discrepancies(
    source_records: Iterable[NormalizedRecord],
    document_records: Iterable[NormalizedRecord],
) -> tuple[ReconciliationDiscrepancy, ...]:
    """Compare source/document totals by currency without hiding differences."""

    source = list(source_records)
    documents = list(document_records)
    currencies = sorted({r.currency.upper() for r in source} | {r.currency.upper() for r in documents})
    discrepancies: list[ReconciliationDiscrepancy] = []
    for currency in currencies:
        source_rows = [r for r in source if r.currency.upper() == currency]
        document_rows = [r for r in documents if r.currency.upper() == currency]
        source_total = sum((r.amount for r in source_rows), Decimal("0"))
        document_total = sum((r.amount for r in document_rows), Decimal("0"))
        difference = source_total - document_total
        if difference:
            discrepancies.append(
                ReconciliationDiscrepancy(
                    currency,
                    source_total,
                    document_total,
                    difference,
                    tuple(r.id for r in source_rows),
                    tuple(r.id for r in document_rows),
                )
            )
    return tuple(discrepancies)
