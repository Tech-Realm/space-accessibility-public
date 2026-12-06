# Evidence: html-a11y-check

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check html-a11y-check`.

## Checks

```yaml
checks:
  - name: bad-flagged
    run: "python3 code/a11y.py outcome/fixtures/bad.html; test $? -eq 1"
    expect_regex: "3\\.1\\.1 <html> has no lang[\\s\\S]*2\\.4\\.2[\\s\\S]*h1 -> h3[\\s\\S]*without alt: IMG_2041[\\s\\S]*filename: logo\\.png[\\s\\S]*empty link: /cart[\\s\\S]*failures=9 files=1"
  - name: good-clean
    run: "python3 code/a11y.py outcome/fixtures/good.html"
    expect_stdout: "failures=0 files=1"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:20:41 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T00:21:03 | local-python | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T10:10:33 | local-python | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T17:55:48 | local-python | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T17:55:48 | local-python | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T17:55:49 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:07:44 | local-python | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T18:07:44 | local-python | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T18:07:44 | local-python | default | darwin-a8f040c2 | PASS | 0.12 |

## Inputs (fixtures)

- `outcome/fixtures/bad.html`
- `outcome/fixtures/good.html`

