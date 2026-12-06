<!-- lp:generated:start -->
# Accessibility (public packs): pack index

Space `accessibility-public` · category documents-research · visibility public-approved · owner waleed

## accessibility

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

## documents-research

### accessibility-toolkit 1.0.0

4 small accessibility tools in one pack, each with its own spec, fixture and check: alt-text-audit, color-contrast-check, plain-language-check, subtitle-srt-check.

Goal: Pick the tool for the job, read its own spec, run it from its folder.

- path: `accessibility-toolkit/`
- keys: none
- tools: python3
- tested with: claude-fable-5-2
- checks: L1 executed · 5/5 via local · reliability 1/1
<!-- lp:generated:end -->
