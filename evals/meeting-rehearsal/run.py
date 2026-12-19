"""Offline replay: offer selection and whether a proposed coaching point can be shown, not model fluency."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from meeting_rehearsal import turn, useful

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
]
scores = [0, 0, 0]
for wanted, a, x, b, y in cases:
    body = f'**{a}:** {x}\n\n**{b}:** {y}'
    for index, offer in enumerate([False, True, useful(body)]):
        scores[index] += offer == wanted
print('Correct offers or abstentions out of 10 (main, all, practice):', scores)
assert scores[2] > max(scores[:2])

args = {'pairs': [{'question': 'How big is the pilot?', 'answer': 'Two stores, then we expand.'}], 'finish': True}
good = dict(answer='then we expand', quote='Who signs off on a wider rollout?', missed='Expansion still needs a decision.',
            stronger='Who should approve expansion after the two stores report back?')
brief = '**Agreed earlier:** Two stores will test the scanner.\n\n**Open questions:** Who signs off on a wider rollout?'
checks = [good, dict(good, quote='The budget has doubled.'), dict(good, answer='Three sites'), dict(good, stronger=''), {}]
shown = [bool(turn(lambda _: json.dumps(reply), brief, args, 'en')) for reply in checks]
print('Feedback shown (supported, invented evidence, invented answer, incomplete, empty):', shown)
assert shown == [True, False, False, False, False]
