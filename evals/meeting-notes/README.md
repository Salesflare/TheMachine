# Meeting notes eval

Ten made-up meetings (`cases.json`, no real people or companies): a sales call, a board meeting, an internal sync, a
customer kickoff with only the app's notes, an interview, a partner call, an expert call, a 1:1, a supplier review with
both a transcript and the app's notes, and a Dutch sales call. Each comes with its participants as the Graph would know
them, names the Graph knows around them, earlier meetings and open promises where they matter, and the files shared
around it: email attachments and connected documents (a Google Doc, Notion pages). Seven have a planted mismatch
between what was said and a file; the expert call has a file that agrees (a false flag there counts against). Five
have a name the transcriber misheard, one of them with no known name to fix it to (inventing one counts as wrong).

`run.py` writes each meeting's notes two ways and has a model judge both:

- **old**: what the owner had before: main's writer, from the transcript alone, only when there were no notes; else
  the app's notes as they came;
- **new**: The Machine's notes with context (`meeting_writer.notes_prompt` and `written`).

The judge sees what was said, the context and the files, and counts the facts stated right or wrong, the next steps
with the right person, the mismatches pointed out, false flags and unsupported statements. Names fixed, missed or
invented and speaker labels left unnamed are counted by plain code.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/meeting-notes/run.py --old <main's machine/briefings/writer.py> --runs 2

## Results (2026-12-14, gpt-6.1-sol, low effort, 2 runs of 10 meetings)

| | old | new |
|---|---|---|
| Facts stated right | 73/76 (1 wrong) | 76/76 |
| Next steps with the right person | 42/42 | 42/42 |
| Mismatches with a file caught | 0/12 | 12/12 |
| False flags | 0 | 0 |
| Unsupported statements | 0 | 1 (a recap the judge didn't see) |
| Misheard names fixed | 6/12 (4 missed) | 12/12 (0 wrong) |
| "Speaker N" labels left | 4 | 0 |
| Tokens per written meeting (in / out) | 443 / 128 | 1,129 / 282 |

The improvement round (after the first run) kept the type's sections to what the rest doesn't say, kept next steps to
what someone took on (not something already scheduled), and kept People to a job title and a named organization.
"Old" writes nothing for the two meetings with app notes, so its token average is over 16 meetings, the new one's over 20.
