# Evidence: pdf-accessibility-check

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check pdf-accessibility-check`.

## Checks

```yaml
checks:
  - name: tagged-passes
    run: "python3 code/pdf_a11y.py outcome/fixtures/tagged.pdf"
    expect_regex: "has_text +pass[\\s\\S]*RESULT PASS"
  - name: untagged-fails
    run: "python3 code/pdf_a11y.py outcome/fixtures/untagged.pdf; test $? -eq 1"
    expect_regex: "tagged +FAIL[\\s\\S]*has_text +pass[\\s\\S]*RESULT FAIL \\(4\\)"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:20:41 | local-python | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T00:21:04 | local-python | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T10:10:33 | local-python | default | darwin-a8f040c2 | PASS | 0.27 |
| 2026-12-04T17:55:50 | local-python | default | darwin-a8f040c2 | PASS | 0.68 |
| 2026-12-04T17:55:50 | local-python | default | darwin-a8f040c2 | PASS | 0.42 |
| 2026-12-04T17:55:51 | local-python | default | darwin-a8f040c2 | PASS | 0.69 |
| 2026-12-04T18:07:44 | local-python | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T18:07:44 | local-python | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T18:07:45 | local-python | default | darwin-a8f040c2 | PASS | 0.17 |

## Inputs (fixtures)

- `outcome/fixtures/tagged.pdf`
- `outcome/fixtures/untagged.pdf`

