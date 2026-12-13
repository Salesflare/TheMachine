# Reasons on prepared to-dos

The frozen synthetic set has 20 cases: five choices with useful earlier evidence, one private reason to omit,
and 14 obvious cases. Each case runs twice with the same instructions and evidence, once without the
explanation rule and once with it. The harness gives the model a single existing `assistant_signals prepare`
call after the evidence has been read, then saves the result through the store and counts only explanations the
owner dashboard would show. It does not measure a full OpenClaw run, discovery of earlier messages, or the
frequency of these cases in a real inbox. Learned rules and source changes are covered by the store tests.

The bar is 0.8 precision on shown reasons, judged against the prepared result and cited text for both accuracy
and whether the choice was non-obvious. Explanations should be rare on obvious cases. The first set,
`development.json`, is separate from the frozen held-out set.

## Held-out result (December 13, 2026)

One pass per arm, GPT-6.2 Sol at low effort. Manual scoring against the case labels: 5 of 5 shown were accurate
and non-obvious (precision **1.00**); 0 of 14 obvious cases showed a reason. The private reason was omitted.
The five notes explained a shift, a format, a channel, the order of steps and who to ask.

| Arm | Model calls | Input tokens | Output tokens | Total |
|---|---:|---:|---:|---:|
| Before | 20 | 234,218 | 2,004 | 236,222 |
| After | 20 | 237,900 | 1,973 | 239,873 |

Increase: 3,651 total tokens (+1.55%), about 183 per preparation in this harness.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/card-explanations/run.py \
      --model gpt-6.2-sol --out result.json
