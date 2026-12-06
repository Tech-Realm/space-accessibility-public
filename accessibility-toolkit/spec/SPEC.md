# accessibility-toolkit

**Saves:** Looking for and vetting 4 separate small packs: one install, one set of checks.
**Insight:** Each tool is small on its own; together, with fixtures and checks, they cover the routine accessibility jobs an agent otherwise rewrites each time.

This pack merges 4 earlier single-purpose packs. Nothing was rewritten: each tool keeps its own folder, spec, code, fixture and check.

## Goal

Pick the tool for the job, read its own spec, run it from its folder.

## Tools

| Tool | What it does | Spec |
|---|---|---|
| `alt-text-audit` | Audit image alt text across a site or docs folder (HTML and Markdown) and list missing, filename, redundant and overlong alts | `tools/alt-text-audit/spec/SPEC.md` |
| `color-contrast-check` | Check text and UI colour pairs against WCAG contrast ratios (AA/AAA, normal and large text) | `tools/color-contrast-check/spec/SPEC.md` |
| `plain-language-check` | Score text for plain language (reading grade, long sentences, long words) so content is readable for more people | `tools/plain-language-check/spec/SPEC.md` |
| `subtitle-srt-check` | Check an SRT subtitle file for overlaps, too-fast reading speed, long lines and too-short cues | `tools/subtitle-srt-check/spec/SPEC.md` |

## Routes (free first)

1. `local` (free): `cd tools/<tool>` and run the command in that tool's spec.

## Steps

1. Find the tool in the table.
2. `cd tools/<tool>` and follow `spec/SPEC.md` there (commands are written relative to that folder).
3. `lp pack check` on this pack runs every tool's check.

## Edge cases

- Each tool states its own limits in its spec.
- The old pack ids are archived, not deleted: `archive-2026-12/<tool>` holds the original pack.

## Don'ts

- Don't treat a tool's output as professional advice (legal, medical, engineering sign-off); they are calculators and checkers.

## Evidence

Every tool's original check runs unchanged from its folder; see `outcome/checks.yaml`.
