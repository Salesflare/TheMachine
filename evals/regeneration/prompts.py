"""R0 regeneration eval: the prompts, frozen before the first call (protocol sections 4 and 6). The reader gets no
facts, rules, summaries or prompts of the Machine; only the blinded judge sees the Machine's facts, to tell "already
known". Both arms get the same text; arm C's experience block is the only
difference. FROZEN is their hash: tests/test_regeneration_eval.py fails when a prompt changes without it, so a change
is a decision, made before a run, never during one."""
import hashlib

READER = """You are reading part of one person's history, called the owner here. You are not their assistant and you do \
not act. Read the matter below and write short notes on what it shows about how the owner works and decides, who and \
what matters to them, and what an assistant acting for them should know next time.

Rules:
- Each note cites the evidence it rests on by id in brackets, such as [e12]. Use only ids shown below.
- Say whether a note is observed, stated by the owner, or your inference.
- Note evidence that goes against a note, if any.
- No advice to the owner, no summary of the messages themselves.

Messages (oldest first):
{messages}
{experience}
Notes:"""

EXPERIENCE = """
What the owner and their assistant did with this matter (oldest first):
{rows}
"""

FINDINGS = """Below are your notes on {count} matters from one person's history, called the owner. Turn them into at \
most 10 findings an assistant acting for the owner could use. Answer with a JSON array only. Each finding is an object:
- "claim": at most 240 characters
- "about": who or what it is about
- "scope": where it holds (one person, a kind of matter, everywhere)
- "basis": "observed", "owner" (the owner said so) or "inferred"
- "evidence": the ids it rests on, as cited in the notes, such as ["e12", "d3-1"]
- "dates": the dates of that evidence
- "against": ids of evidence against it, or []
- "confidence": "low", "medium" or "high"
A finding without evidence is left out.

Notes:
{notes}
"""

MERGE = """Below are findings from several readers of one person's history. Group the refs of findings that make the \
same claim about the same person or thing, with overlapping evidence. Every ref goes in exactly one group; a finding \
like no other is a group of one. Answer with a JSON array of arrays of refs only.

Findings:
{findings}
"""

HELDOUT = """A to-do from one person's assistant is below, with its messages. Predict what the owner did with it: \
"send_as_proposed" (sent the assistant's draft as it was), "edit" (changed the draft, then sent it), "not_needed" \
(dismissed it) or "snooze" (put it off). Things learned about the owner earlier may help; they may be empty.

Things learned about the owner:
{findings}

Messages (oldest first):
{messages}

Answer with one of the four words only."""

JUDGE = """You check one finding a reader wrote about a person, called the owner, against the evidence it cites. Give \
it exactly one label:
- new_useful: true by the evidence, useful to an assistant acting for the owner, and not in what the assistant already knows
- known: true, but the assistant already knows it (see below)
- wrong: the evidence does not support it, or goes against it
- wrong_person: true of someone else, not of who it names
- too_broad: true once, stated as a rule
- too_specific: true, but tied to one case or moment, so an assistant could not use it again
- outdated: was true, the evidence shows it no longer is
- duplicate: says the same as one of the other findings listed

Finding: {claim}
About: {about}. Scope: {scope}. Basis: {basis}.

Evidence it cites:
{evidence}

What the assistant already knows:
{facts}

Other findings:
{others}

Answer with the label only."""

ALL = (READER, EXPERIENCE, FINDINGS, MERGE, HELDOUT, JUDGE)
FROZEN = '337a3c8ff6759c6084b23a7fb1df200073d995acff1ff228d9db60d422f00f3e'


def digest():
    return hashlib.sha256('\x00'.join(ALL).encode()).hexdigest()
