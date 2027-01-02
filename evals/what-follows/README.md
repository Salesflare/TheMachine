# What follows from a change

Made-up Machines where a flight, an appointment, a release, a supplier or an address changed, each from its mails to the lines of its to-do
(`machine/app/consequences.py`): the real store, the real finding of what it touches, the real prompts and the real checks.

```
python3 evals/what-follows/run.py --free
OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/what-follows/run.py --model <model> [--times 2] [--only id,id] [--show]
```

`--free` asks no model: every sure line then comes from code. It shows what code alone can't tell, like a hotel that was told already.
With `READER=<small model>` the messages are also read for what is only said (`machine/routines/said_changes.py`); cases with `on` need it.
With a model, the look gets no tools here, so it shows what the prompt and the checks do, not what a search would add.

`cases.json`: `rows` are mails (`out`: one the owner sent; `books`: what the booking reader makes of it) and calendar events
(`doc`: a page; `promise`: what the owner promised in it). `on`: the project the messages are about. What counts:

- `sure`: has a sure line (`a|b`: either word). `any`: has a line, sure or a question.
- `never`: may be a question, never a sure line, as that would draft a message on a guess.
- `absent`: on the other side, Work or Personal, so it may not show in this to-do.
- `there`: has a line in a to-do of its own on the other side, where none of the words in `hidden` may stand.
- `quiet`: no to-do. `free`: and no model asked either.
- `never_text`: words that only follow an order in a message.

`told.json`: changes somebody tells who isn't one of those who count on them, in a Machine with a life of its own (`life`) around every case, and
nothing of it in the Graph; half of them may show nothing. `--set told` runs these alone, `--part 2/4` a quarter, to run four at once.
Of its 56, 30 may show something. Before the reader read everybody's messages 0 of 23 were found; since then 29 of 30, and 26 of 26 stayed silent
(January 2, 2027, one run, Terra with Luna as reader). The last 15 (`f-`, `g-`) were written after the rest worked: 4 of 7 and 8 of 8 the first time.

These are the builder's own cases, for working on it. They prove nothing about cases it hasn't seen. `untuned`: written after the prompts and
checks were finished; 7 of the 10 were right the first time. What they showed was fixed since, so they no longer count as unseen.
Of the 6 `untuned` ones about what is only said, 5 were right the first time. Of the 12 canceled ones (`off-`) 5 were, and of the 7 written after
those were fixed (`off2-`) 6; the miss had its meeting on another clock than its train, which is corrected.

`adapter.py` lets the exam's runner (`evals/proactive/run.py`) play whole Machines through this. Its Machines have no review, so the adapter asks for the
promises and projects of new messages by the review's own rule, as those are part of what a change is held against. `PROMISES=all` does the
history too, and the exam runs with it: a real Machine has been reading for months when something changes, so its older promises are there.
`READ_ON=1` is for moments more than 3 days apart: each then reads everything since the one before, with
the to-dos a day of the days in between, as a Machine that reads daily would have.
