# Finance engine contract (MVP workstream #3)

This contract describes the deterministic boundary between ingestion/agent
proposals and the finance engine. It does not encode a chart of accounts, tax
treatment, or categorisation policy. Those fields remain pack-dependent until
the official Close Level 1 pack and worked example are inspected.

## Normalized input

Each record must contain:

- an opaque `id`;
- an ISO calendar `date`;
- source `description`;
- an exact decimal `amount` represented on the wire as a string;
- an ISO currency code;
- one or more evidence IDs, each resolving to a source file, locator, and excerpt;
- an optional reference when the source provides one.

Amounts are parsed from strings with `Decimal`; floats, NaN, infinity, and
implicit rounding are rejected. The engine does not infer missing values.

## Matching

The deterministic matcher compares date, amount, currency, and reference for
exact equality. Outcomes are `matched`, `ambiguous`, or `unmatched`. Ambiguous
matches are never auto-selected. A source record is not counted twice because
duplicate document keys remain ambiguous and produce no selected match.

## Outputs

The engine returns:

- match results with candidate IDs and a reason;
- quarterly totals grouped by currency, with included record IDs and evidence IDs;
- reconciliation discrepancies with source/document totals, the signed
  difference, and both operand ID lists.
- evidence verification errors when a record references missing or incomplete
  source evidence.

Every calculated amount includes a human-readable calculation description and
is provisional until the review workflow signs it off. Unknown or unsupported
inputs must remain unknown and be surfaced as a question by the owning service.

## Pack-dependent acceptance

The exact Close Level 1 output names, quarter boundaries, client selection,
and worked-example comparison are intentionally not asserted here because the
official pack is not present in this checkout. They must be confirmed before
claiming Close Level 1 or closing the contract ticket.
