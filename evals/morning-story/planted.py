"""The second look alone: sentences written wrong on purpose (planted.json), each in a story with true ones. How many wrong ones it catches,
and how many true ones it takes for wrong. Same environment as run.py: python3 evals/morning-story/planted.py [--rounds 3]"""
import json
import sys

import run
from machine.prompts import morning_story as prompts


def main():
    rounds, used = int(sys.argv[sys.argv.index('--rounds') + 1]) if '--rounds' in sys.argv else 1, []
    caught = wrong = refused = right = 0
    for _ in range(rounds):
        for group in json.loads((run.HERE / 'planted.json').read_text()):
            case = next(c for c in json.loads((run.HERE / group['cases']).read_text()) if (c['lang'], c['name']) == (group['lang'], group['name']))
            for n, bad in enumerate(group['wrong']):  # one wrong one among the true, as in a story
                lines = [*group['right'][:n % 3], bad, *group['right'][n % 3:]]
                said = prompts.verdicts(run.ask(prompts.check_prompt(lines, run.items(case), run.TODAY, run.LAST), *run.CHECKER, used), len(lines))
                for line, why in zip(lines, said or ['no answer'] * len(lines)):
                    if line is bad:
                        caught, wrong = caught + bool(why), wrong + 1
                    else:
                        refused, right = refused + bool(why), right + 1
                    if bool(why) != (line is bad):
                        print('MISSED' if line is bad else 'REFUSED', group['lang'], line[0], why)
    print(f'caught {caught} of {wrong} wrong; refused {refused} of {right} true')


if __name__ == '__main__':
    main()
