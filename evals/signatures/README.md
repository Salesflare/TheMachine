# Email signatures

Are the details in people's signatures read right, and never put on someone else? Made-up senders, tuned on `signatures.json` (37). `signatures-fresh.json` (60 senders
in 25 countries, 22 traps) and `orgs-fresh.json` were written by someone who didn't see the code.

Bar: 95% of the details right, none on the wrong person. Measured on December 28, 2026 with gpt-6-luna, on sets nobody had tuned on, the first run of each:

| Set | Found | Right of what is kept | On the wrong person |
|---|---|---|---|
| First, 180 senders (12 lost to one reply that was no JSON) | 85.3% | 95.4% | 1 (a foundation's automatic mail) |
| Second, 100 senders, after fixing what the first showed | 91.2% | 97.3% | 0 |
| Third, 60 senders, after fixing what the second showed (`signatures-fresh.json`) | 98.5% | 99.4% | 0 |

About 290 tokens a signature (170 in, 120 out): 1,000 people with a signature are $0.08 at list price. Code takes 2 ms a sender.

    python3 evals/signatures/run.py --model gpt-6-luna --cases evals/signatures/signatures-fresh.json --orgs evals/signatures/orgs-fresh.json
