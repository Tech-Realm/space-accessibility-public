# Evidence: plain-language-check

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check plain-language-check`.

## Checks

```yaml
checks:
  - name: simple-low-grade
    run: "python3 code/readability.py outcome/fixtures/simple.md"
    expect_regex: "grade=[0-5]\\.\\d"
  - name: dense-high-grade
    run: "python3 code/readability.py outcome/fixtures/dense.md"
    expect_regex: "grade=(1[4-9]|[2-9]\\d)\\.\\d[\\s\\S]*LONG \\(\\d\\d words\\)"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:20:42 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T00:21:04 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T10:10:33 | local-python | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T17:55:52 | local-python | default | darwin-a8f040c2 | PASS | 0.29 |
| 2026-12-04T17:55:52 | local-python | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T17:55:52 | local-python | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T18:07:44 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:07:44 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:07:45 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |

## Inputs (fixtures)

- `outcome/fixtures/dense.md`
- `outcome/fixtures/simple.md`

