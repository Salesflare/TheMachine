# Optional drafts and changes

Run with the eval subscription:

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run \
        python3 evals/draft-response-options/run.py --out /path/to/results.json

The runner sends paired final-save turns with the same synthetic task and owner evidence. Only the after arm includes the production `DRAFT_OPTIONS_RULE`. It scores the options that survive the production format checks. The `useful` and `clear` fields are withheld from the model. Each offered alternative and each pill gets its own usefulness judgment against the case, the actual primary draft, and the rubric.

## Results, December 13, 2026

GPT-6.2 Sol at low effort; one call per case per arm. The first 12-case run (`held-out.json`) offered one useful alternative, no pills, and 0/8 offers on clear cases. The final prompt asks the model to judge possible edits independently of whether the draft merits an alternate approach. It was then tested on 12 new cases in `final-held-out.json`.

| Final set | Mean input tokens | Mean output tokens | Mean total tokens |
| --- | ---: | ---: | ---: |
| Before | 169.2 | 61.0 | 230.2 |
| After | 438.2 | 78.2 | 516.4 |

- **Precision: 3/3 (100%)**, manually judged: two useful alternatives (museum, intro) and one useful pill (maintenance). The museum alternative waits for a guide; the introduction checks with the customer first; the maintenance pill drops the arrival window in favor of the heads-up call already in the draft.
- **Clear-case offer rate: 0/7 (0%).** Overall, 10/12 had no alternative, 11/12 had no pills, and 9/12 had neither.
- Two borderline cases produced no offer: the foster reply left pickup open, and the school reply already took the offered call, so a pill suggesting the call would repeat the draft.
- **Cost: +286.2 mean tokens per final save turn; zero extra production model calls.** These synthetic isolated turns measure incremental tokens. They do not measure the total or billed cost of a multi-turn OpenClaw session, including cache behavior, nor do they establish production precision from three offers.
