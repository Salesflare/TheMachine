"""Offline replay: offer selection and whether a proposed coaching point can be shown, not model fluency."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from machine.briefings.rehearsal import turn, useful

# Human-labeled briefings, including valuable read-only ones. Main has no isolated practice action.
cases = [
    (True, 'So far', 'The buyer asked to cut the pilot to two sites.', 'Open questions', 'Will they accept a shorter trial?'),
    (True, 'Agreed earlier', 'The team agreed to freeze hiring.', 'Still open', 'Find a lead for the new shift.'),
    (True, 'Changed since', 'The launch moved forward a month.', 'Open promises', 'Deliver a training plan before launch.'),
    (True, 'So far', 'The customer rejected a yearly term.', 'Decide or bring', 'Set a minimum contract length.'),
    (True, 'Agreed earlier', 'Two stores will test the scanner.', 'Open questions', 'Who signs off on a wider rollout?'),
    (False, 'Who', 'A conference organizer.', 'Organization', 'A regional publishing group.'),
    (False, 'Who', 'The venue manager.', 'Decide or bring', 'Bring a photo ID.'),
    (False, 'So far', 'The invite was accepted last week.', 'Who', 'The local user group.'),
    (False, 'Agreed earlier', 'The migration is finished.', 'Changed since', 'The final report is available.'),
    (False, 'Organization', 'They build storefronts.', 'Open questions', 'What markets do they cover?'),
    # Harder: history with a one-word open point, or an open point with no history at all
    (True, 'Last contact', 'They pushed back on the price in the last call.', 'Still open', 'Agree the discount ceiling.'),
    (True, 'Changed since', 'Their new CFO joined and froze new tools.', 'Decide or bring', 'A one-page ROI summary.'),
    (False, 'So far', 'Intro call went well.', 'Still open', 'TBD'),
    (False, 'Who', 'The new CFO, no earlier contact.', 'Open questions', 'What budget cycle do they run?'),
]
scores = [0, 0, 0]
for wanted, a, x, b, y in cases:
    body = f'**{a}:** {x}\n\n**{b}:** {y}'
    for index, offer in enumerate([False, True, useful(body)]):
        scores[index] += offer == wanted
print(f'Correct offers or abstentions out of {len(cases)} (main, all, practice):', scores)
if scores[2] <= max(scores[:2]):
    raise SystemExit('The practice offer does not beat main and all')

args = {'pairs': [{'question': 'How big is the pilot?', 'answer': 'Two stores, then we expand.'}], 'finish': True}
good = dict(answer='then we expand', quote='Who signs off on a wider rollout?', missed='Expansion still needs a decision.',
            stronger='Who should approve expansion after the two stores report back?')
brief = '**Agreed earlier:** Two stores will test the scanner.\n\n**Open questions:** Who signs off on a wider rollout?'
checks = [good, dict(good, quote='The budget has doubled.'), dict(good, answer='Three sites'), dict(good, stronger=''), {}]
shown = [bool(turn(lambda _: json.dumps(reply), brief, args, 'en')) for reply in checks]
print('Feedback shown (supported, invented evidence, invented answer, incomplete, empty):', shown)
if shown != [True, False, False, False, False]:
    raise SystemExit('Typed practice feedback check failed')

# A spoken run (Talk live): its last eight exchanges get the same evidence check as typed practice
spoken = {'finish': True, 'pairs': [{'question': f'Point {n}?', 'answer': f'Answer {n}'} for n in range(5)]
          + [{'question': 'Who approves the rollout?', 'answer': 'I think the regional lead, we expand after two stores.'}]}
checks = [dict(good, answer='we expand after two stores'), dict(good, answer='we expand to ten stores'), dict(good, quote='The CFO approves.')]
shown = [bool(turn(lambda _: json.dumps(reply), brief, spoken, 'en')) for reply in checks]
print('Spoken-run feedback shown (supported, invented answer, invented evidence):', shown)
if shown != [True, False, False]:
    raise SystemExit('Spoken-run feedback check failed')
