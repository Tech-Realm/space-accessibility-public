# Evidence: subtitle-srt-check

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check subtitle-srt-check`.

## Checks

```yaml
checks:
  - name: problems
    run: "python3 code/srt_check.py outcome/fixtures/captions.srt"
    expect_regex: "cue 2: overlaps previous by 0\\.30s[\\s\\S]*cue 3: line 51 chars; reading speed 51\\.0 cps[\\s\\S]*cue 4: line 61 chars[\\s\\S]*cues=4 with_problems=3"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:20:42 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:21:05 | local-python | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T10:10:33 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T17:55:53 | local-python | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T17:55:53 | local-python | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T17:55:53 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:07:45 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:07:45 | local-python | default | darwin-a8f040c2 | PASS | 0.17 |
| 2026-12-04T18:07:45 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |

## Inputs (fixtures)

- `outcome/fixtures/captions.srt`

