# What people ask Pages for

A made-up company and household (`world.py`) and requests in eight languages, each with its right answer. `run.py` makes each page through the
app's own way and a bigger model (gpt-6.1-terra) judges it; code checks its shape. `relay.py` holds the key and stops at a sum of money.
`plans.py` runs only the plan of a page.

| File | What | Written |
|---|---|---|
| `requests.json` | 40 | with the first version, tuned on |
| `requests-fresh*.json` | 20 each | fresh, then tuned on |
| `requests-final.json`, `requests-final-2.json` | 60 each | before one run each, then used to plan the next version |
| `requests-blind-3.json` | 60 | by a writer who saw only the made-up world and one line on what Pages is |

## The planner (99 plans of requests the small model had mostly failed)

| | gpt-6-luna | luna, medium thinking | terra, low thinking |
|---|---|---|---|
| Right plans | 51 | 58 | 72 |
| Would show something false | 2 | 5 | 3 |
| Median seconds | 4.6 | 6.8 | 2.6 |

## Version 32 on the third set, code frozen at `9d0c85fd8`, each request twice

| | Round 1 | Round 2 | Needed |
|---|---|---|---|
| Good, by the judge | 20 of 60 | 21 of 60 | 85% |
| Median seconds | 4.5 | 5.2 | |
| Pages over 10 s | 19 | 16 | |

34% in all, so version 32 was not taken. By hand, 28 of the 120 pages show something wrong: 5 a wrong number, 13 leave rows out or show the wrong ones without saying so, 10 say
that nothing is there when it is. On 9 pages the right answer can be argued with; with all of those counted as good it is 42%.

Terra planned better on requests that were known, and that did not carry over: these requests mostly ask for more than one thing, and a page that picks one ready table answers one of them.
