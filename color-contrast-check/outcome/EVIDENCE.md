# Evidence: color-contrast-check

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check color-contrast-check`.

## Checks

```yaml
checks:
  - name: ratios
    run: "python3 code/contrast.py outcome/fixtures/pairs.txt"
    expect_regex: "#000000 on #ffffff ratio=21\\.00 AA-normal pass[\\s\\S]*#777777 on #ffffff ratio=4\\.48 AA-normal FAIL AA-large pass AAA-normal FAIL suggest #76767[56]"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:20:41 | local-python | default | darwin-a8f040c2 | FAIL | 0.04 |
| 2026-12-04T00:20:49 | local-python | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T00:21:03 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T10:10:33 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T17:55:47 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T17:55:47 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T17:55:48 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:07:44 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:07:44 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:07:44 | local-python | default | darwin-a8f040c2 | PASS | 0.05 |

## Inputs (fixtures)

- `outcome/fixtures/pairs.txt`

