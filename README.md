# public-spend-audit

Data-quality checks and analysis of public payment data, starting with
[HMRC: spending over £25,000](https://www.gov.uk/government/collections/hmrc-spending-over-25000),
a monthly CSV of every HMRC payment above £25,000.

Internal nickname: **PIES** 🐕, a sniffer dog for missing pennies.

## Goal

Treat a public payments ledger the way a finance team would before trusting it:

1. **Clean** the monthly CSVs in Python (dates, amounts, supplier names, placeholders).
2. **Check** them in SQL: duplicate payments, credits without a matching payment,
   one supplier under several names, month-to-month totals.
3. **Automate** the run, so each new month is downloaded, checked and reported.
4. **Report** findings in plain language, with assumptions stated.

## Pipeline

```
gov.uk CSV ─▶ data/raw ─▶ src/ (clean) ─▶ data/clean ─▶ sql/ (checks) ─▶ reports/
```

## Structure

| Folder | What lives there |
|---|---|
| `data/raw/` | Downloaded CSVs, untouched (not committed) |
| `data/clean/` | Cleaned files (not committed) |
| `src/` | Python: download and cleaning |
| `sql/` | SQL checks and analysis |
| `reports/` | Findings, one file per run |

## Status

Day 1: exploring the first file by hand. No code yet.

## Data licence

HMRC data is published on GOV.UK under the
[Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
