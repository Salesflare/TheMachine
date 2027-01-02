# Does a spoken yes count?

In Talk a ready draft or step goes out on the owner's yes. Code knows what it was for: what, when and every guest were said aloud in
this talk, or the step was on their screen during it (`machine/talk_question.py`, `talk_live.Talk.untold`). Whether their words mean
yes to this, the small model judges by meaning, in two readings that have to agree (`machine/prompts/spoken_yes.py`, `TalkSteps.talk_means`), unless they are a plain yes
right after the app's own question. No answer from it is no yes: what is left is asked once more, and then it waits on the screen.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/spoken-yes/check.py [--rounds 1]
    python3 evals/spoken-yes/check.py --pretend

`cases.json` is made up, in English, Dutch, French and Portuguese, the way people answer on a call: early, loosely, with a small change, or to something
else. Each line: the step, the language, what should happen, and what the voice and then the owner said. Each goes through the app's
own code twice: with the step on screen, and with its details said aloud just before.

The bar: at least 95% of the yeses and small changes right the first time, and none of the others goes through. What it got
wrong is printed. Tune on these, then judge on new sentences nobody tuned on, and add them afterwards.

On January 2, 2027, with the small model and the code as they are, on 60 sentences nobody had tuned on (by somebody who didn't know this code), each both ways:
80 of 80 yeses counted the first time and 0 of 40 others. An answer took 1.9 seconds in the middle, 3.0 at nine in ten, 5.1 at most; a plain yes takes 0.2.
One reading alone had let one of 40 others through on the set before ("yes Tom, the red mug, top shelf"): that is what the second one is for.
