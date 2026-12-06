<!-- lp:generated:start -->
# Accessibility (public packs): pack index

Space `accessibility-public` · category documents-research · visibility public-approved · owner waleed

## accessibility

### alt-text-audit 1.0.0

Audit image alt text across a site or docs folder (HTML and Markdown) and list missing, filename, redundant and overlong alts

Goal: A CSV of every image with its alt text and a verdict (ok, missing, filename, redundant 'image of', too long > 150 chars, duplicate across different images) so writers can fix them in one pass. Verified by: Fixture folder: 5 images; each problem type is detected once and the good alt is 'ok'.

- path: `alt-text-audit/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 10/10

### color-contrast-check 1.0.0

Check text and UI colour pairs against WCAG contrast ratios (AA/AAA, normal and large text)

Goal: Contrast ratio and AA/AAA pass/fail for each foreground/background pair (hex), plus the nearest passing darker/lighter foreground for failures. Verified by: Known values: #000/#fff = 21.00; #777/#fff = 4.48 (fails AA normal); suggestion for #777 on white passes 4.5.

- path: `color-contrast-check/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 9/10

### html-a11y-check 1.0.0

Check HTML pages for common WCAG failures (missing lang/title/alt/labels, heading skips, empty links and buttons, duplicate ids)

Goal: A per-file list of automated WCAG 2.2 failures with the success criterion for each, from static HTML (built site output or saved pages). Verified by: Bad fixture reports the 9 planted failures with their SC numbers; good fixture reports 0.

- path: `html-a11y-check/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local-python · reliability 9/9

### pdf-accessibility-check 1.0.0

Check a PDF for the basics of an accessible document: tagged, language set, title shown, real text (not a scan)

Goal: A pass/fail list for a PDF: tagged (MarkInfo/StructTreeRoot), document language, title + DisplayDocTitle, tab order follows structure, extractable text (not image-only), from a stdlib scan plus pdftotext. Verified by: Generated tagged fixture passes all 5 checks; untagged fixture fails tagged/lang/t

- path: `pdf-accessibility-check/`
- keys: none
- tools: python3, pdftotext
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local-python · reliability 9/9

### plain-language-check 1.0.0

Score text for plain language (reading grade, long sentences, long words) so content is readable for more people

Goal: Flesch reading ease, Flesch-Kincaid grade, average sentence length, and a list of sentences over 25 words, for a text or Markdown file. Verified by: Simple fixture scores grade < 6; dense fixture scores grade > 14 and its 40+ word sentence is listed.

- path: `plain-language-check/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local-python · reliability 9/9

### subtitle-srt-check 1.0.0

Check an SRT subtitle file for overlaps, too-fast reading speed, long lines and too-short cues

Goal: A per-cue list of subtitle problems (overlapping times, duration < 1 s or > 7 s, > 2 lines, line > 42 chars, reading speed > 17 chars/s) with a summary, so captions meet common accessibility guidelines. Verified by: Fixture with 4 cues: overlap, fast cue and long line are each reported; the clean cu

- path: `subtitle-srt-check/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 9/9
<!-- lp:generated:end -->
