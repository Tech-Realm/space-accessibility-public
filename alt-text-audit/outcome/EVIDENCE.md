# Evidence: alt-text-audit

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check alt-text-audit`.

## Checks

```yaml
checks:
  - name: verdicts
    run: "python3 code/alt_audit.py outcome/fixtures/site"
    expect_regex: "a\\.jpg,Team at the 2026 launch event,duplicate for different images[\\s\\S]*b\\.jpg,,missing[\\s\\S]*c\\.png,DSC_0042,filename[\\s\\S]*Image of a red bicycle,redundant prefix[\\s\\S]*images=5 flagged=5"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:20:41 | local-python | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T00:21:03 | local-python | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:10:32 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T17:55:40 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T17:55:46 | local-python | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T17:55:47 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T17:55:47 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:07:43 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T18:07:43 | local-python | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T18:07:43 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |

## Inputs (fixtures)

- `outcome/fixtures/site`

