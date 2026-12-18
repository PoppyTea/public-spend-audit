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

## Candidate checks (from a first manual pass, October 2026)

Found by eye in one month of data. These are hypotheses to test in SQL, not conclusions.

| # | Check | Example seen | Why it matters |
|---|---|---|---|
| C1 | Same supplier, same amount, different date and transaction number | £99,999.00 to one supplier on 12 Oct and 19 Oct | Possible double payment, or a regular invoice |
| C2 | Amount just below a round limit (e.g. £99,999) | as above | Possible splitting to stay under an approval limit |
| C3 | One transaction number, several amounts or expense types | 1900433669 appears twice with different amounts | One payment split across lines, or a reused number |
| C4 | Many credits to one supplier on one day | 9 electricity credits to one supplier on 13 Oct | Batch reversal: does each credit match an earlier payment? |
| C5 | Penny credits | -£0.02, -£1.40 | Rounding or VAT corrections; noise to separate from real refunds |
| C6 | Credits with no matching payment | to be measured | Refunds whose original payment is outside the file or missing |
| C7 | Postcode formats from several countries | `95002` (US ZIP), `5232 BE` (Dutch) | Foreign suppliers; check the format before using postcodes |

## Status

Day 1: first manual pass done (see candidate checks). No code yet.

## Code review

Pull requests are reviewed by CodeRabbit **only on request** (`@coderabbitai review`),
for changes to logic: anything that computes, flags or drops data.
README edits and typos go in without review.

## Data licence

HMRC data is published on GOV.UK under the
[Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
