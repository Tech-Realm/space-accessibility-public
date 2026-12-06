# Check text and UI colour pairs against WCAG contrast ratios (AA/AAA, normal and large text)

## Goal

Contrast ratio and AA/AAA pass/fail for each foreground/background pair (hex), plus the nearest passing darker/lighter foreground for failures.

Verified by: Known values: #000/#fff = 21.00; #777/#fff = 4.48 (fails AA normal); suggestion for #777 on white passes 4.5.

## Steps

1. List the design's text/background pairs (design tokens).
2. Run `python3 code/contrast.py pairs.txt`.
3. Replace failing colours with the suggested ones or adjust the palette.

## Edge cases

- Transparent colours must be flattened against their background first.
- Text over images needs a check against the worst-case pixel area.

## Don'ts

- Don't claim WCAG conformance from automated checks alone; automated tools catch roughly a third of issues, so do a manual keyboard and screen-reader pass too.
