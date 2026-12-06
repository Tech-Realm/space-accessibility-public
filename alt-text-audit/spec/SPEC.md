# Audit image alt text across a site or docs folder (HTML and Markdown) and list missing, filename, redundant and overlong alts

## Goal

A CSV of every image with its alt text and a verdict (ok, missing, filename, redundant 'image of', too long > 150 chars, duplicate across different images) so writers can fix them in one pass.

Verified by: Fixture folder: 5 images; each problem type is detected once and the good alt is 'ok'.

## Steps

1. Run `python3 code/alt_audit.py content/ > alt-report.csv`.
2. Open in a spreadsheet; write new alt text per the decision tree.
3. Re-run until no rows are flagged.

## Edge cases

- Markdown reference-style images are not parsed.
- The same alt for the same image src is fine; only the same alt for different images is flagged.

## Don'ts

- Don't claim WCAG conformance from automated checks alone; automated tools catch roughly a third of issues, so do a manual keyboard and screen-reader pass too.
- Don't auto-generate alt text and publish without a human reading it.
