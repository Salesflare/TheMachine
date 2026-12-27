"""Write the larger made-up sets of the doc-about eval with a model, so whoever wrote the rules didn't write the documents.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/doc-about/make_set.py --world tune|held [--model gpt-6.1-terra]

What each document is about is decided here first (specs: a seed, a case and a record), the model only writes it. Then a
second call, which sees the document and the records but not what was asked for, says what it is about: where the two
differ, `label` holds both and a person decides (`about`) before anything is scored. Everything is made up."""
import argparse
import concurrent.futures
import json
import os
import random
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
P, O, J = 'person', 'org', 'project'
WORLDS = {
    'tune': {
        'nora': (P, 'Nora Lindqvist', {'emails': ['nora@fernhill.example'], 'org': 'fernhill'}),
        'tomf': (P, 'Tom Baker', {'emails': ['tom.baker@fernhill.example'], 'org': 'fernhill'}),
        'tomh': (P, 'Tom Baker', {'emails': ['tom@harborprint.example'], 'org': 'harbor'}),
        'priya': (P, 'Priya Raman', {'emails': ['priya@oakline.example'], 'org': 'oakline'}),
        'elena': (P, 'Elena Costa', {'emails': ['elena@brightwater.example'], 'org': 'brightwater'}),
        'jonas': (P, 'Jonas Weber', {'emails': ['jonas@acme.example']}),
        'grace': (P, 'Grace Hill', {'emails': ['grace@home.example']}),
        'ivo': (P, 'Ivo Petrov', {'emails': ['ivo@petrovbouw.example']}),
        'bram': (P, 'Bram de Vries', {'emails': ['bram@front.example'], 'org': 'front'}),
        'fernhill': (O, 'Fernhill Clinics', {'domain': 'fernhill.example'}),
        'oakline': (O, 'Oakline Logistics', {'domain': 'oakline.example'}),
        'brightwater': (O, 'Brightwater', {'domain': 'brightwater.example'}),
        'harbor': (O, 'Harbor Print', {'domain': 'harborprint.example'}),
        'front': (O, 'Front', {'domain': 'front.example'}),
        'rollout': (J, 'Fernhill rollout', {'people': ['nora', 'tomf', 'jonas'], 'orgs': ['fernhill'], 'what': 'putting check-in tablets in six clinics'}),
        'renewal': (J, 'Oakline renewal 2027', {'people': ['priya', 'jonas'], 'orgs': ['oakline'], 'what': 'renewing a logistics customer\'s contract for two years'}),
        'website': (J, 'Website', {'people': ['elena', 'jonas'], 'orgs': ['brightwater'], 'what': 'a new company website made with an agency'}),
        'kitchen': (J, 'Kitchen renovation', {'people': ['ivo'], 'orgs': [], 'what': 'renovating the kitchen at home'}),
    },
    'held': {
        'amelie': (P, 'Amélie Rousseau', {'emails': ['amelie.rousseau@verdane.example'], 'org': 'verdane'}),
        'joris': (P, 'Joris van den Berg', {'emails': ['joris@kadewerk.example'], 'org': 'kadewerk'}),
        'katrin': (P, 'Katrin Schäfer', {'emails': ['k.schaefer@nordlicht.example'], 'org': 'nordlicht'}),
        'danielv': (P, 'Daniel Moreau', {'emails': ['daniel.moreau@verdane.example'], 'org': 'verdane'}),
        'danielt': (P, 'Daniel Moreau', {'emails': ['daniel@tidewell.example'], 'org': 'tidewell'}),
        'sofia': (P, 'Sofia Marchetti', {'emails': ['sofia@tidewell.example'], 'org': 'tidewell'}),
        'will': (P, 'Will Carter', {'emails': ['will@pinnacle.example'], 'org': 'pinnacle'}),
        'may': (P, 'May Field', {'emails': ['may@home2.example']}),
        'femke': (P, 'Femke Jansen', {'emails': ['femke@acme.example']}),
        'omar': (P, 'Omar Haddad', {'emails': ['omar@haddadlaw.example'], 'org': 'haddad'}),
        'lucie': (P, 'Lucie Bernard', {'emails': ['lucie@acme.example']}),
        'pieterj': (P, 'Pieter Jan Claes', {'emails': ['pj@claestuin.example'], 'org': 'claes'}),
        'verdane': (O, 'Verdane Foods', {'domain': 'verdane.example'}),
        'kadewerk': (O, 'Kadewerk', {'domain': 'kadewerk.example'}),
        'nordlicht': (O, 'Nordlicht Optik GmbH', {'domain': 'nordlicht.example'}),
        'tidewell': (O, 'Tidewell Partners', {'domain': 'tidewell.example'}),
        'pinnacle': (O, 'Pinnacle', {'domain': 'pinnacle.example'}),
        'haddad': (O, 'Haddad Law', {'domain': 'haddadlaw.example'}),
        'claes': (O, 'Claes Tuin', {'domain': 'claestuin.example'}),
        'launch': (J, 'Verdane launch', {'people': ['amelie', 'danielv', 'femke'], 'orgs': ['verdane'], 'what': 'introducing a new snack line in 90 shops'}),
        'audit': (J, 'Nordlicht security audit', {'people': ['katrin', 'lucie'], 'orgs': ['nordlicht'], 'what': 'an outside check of an optician chain\'s systems'}),
        'office': (J, 'Office move', {'people': ['joris', 'femke'], 'orgs': ['kadewerk'], 'what': 'moving a 30-person office to another building'}),
        'onboarding': (J, 'Onboarding', {'people': ['lucie', 'will'], 'orgs': ['pinnacle'], 'what': 'a better first month for new customers'}),
        'fund': (J, 'Tidewell fund II', {'people': ['sofia', 'danielt', 'omar'], 'orgs': ['tidewell'], 'what': 'raising money from an investor'}),
        'garden': (J, 'Garden', {'people': ['pieterj'], 'orgs': ['claes'], 'what': 'redoing the garden behind the house'}),
    },
    'work': {  # whose note is it, the project's or the person's who does the work (work_specs)
        'hanna': (P, 'Hanna Virtanen', {'emails': ['hanna@virtanenroofs.example'], 'org': 'roofs'}),
        'mateo': (P, 'Mateo Silva', {'emails': ['mateo@silvadesign.example']}),
        'greet': (P, 'Greet Maes', {'emails': ['greet@maesbooks.example'], 'org': 'books'}),
        'oskar': (P, 'Oskar Lehmann', {'emails': ['oskar@lehmann-elektro.example'], 'org': 'elektro'}),
        'claire': (P, 'Claire Dubois', {'emails': ['claire@dubois.example']}),
        'ravi': (P, 'Ravi Menon', {'emails': ['ravi@tidalapps.example'], 'org': 'tidal'}),
        'roofs': (O, 'Virtanen Roofs', {'domain': 'virtanenroofs.example'}),
        'books': (O, 'Maes Accounting', {'domain': 'maesbooks.example'}),
        'elektro': (O, 'Lehmann Elektro', {'domain': 'lehmann-elektro.example'}),
        'tidal': (O, 'Tidal Apps', {'domain': 'tidalapps.example'}),
        'attic': (J, 'Attic conversion', {'people': ['hanna'], 'orgs': ['roofs'], 'what': 'turning the attic into a bedroom'}),
        'brand': (J, 'Rebrand', {'people': ['mateo'], 'orgs': [], 'what': 'a new logo and colors for a small company'}),
        'yearend': (J, 'Year-end closing', {'people': ['greet'], 'orgs': ['books'], 'what': 'closing the books and the tax return'}),
        'charging': (J, 'Charging points', {'people': ['oskar'], 'orgs': ['elektro'], 'what': 'eight car charging points in the parking lot'}),
        'cookbook': (J, 'Cookbook', {'people': ['claire'], 'orgs': [], 'what': 'a printed cookbook with forty family recipes'}),
        'booking': (J, 'Booking app', {'people': ['ravi'], 'orgs': ['tidal'], 'what': 'an app where members book a tennis court'}),
    },
    'check': {  # the same kind of notes about others, scored once
        'leila': (P, 'Leila Farouk', {'emails': ['leila@faroukevents.example'], 'org': 'events'}),
        'stefan': (P, 'Stefan Vogel', {'emails': ['stefan@vogel.example']}),
        'anneke': (P, 'Anneke Smit', {'emails': ['anneke@smitlegal.example'], 'org': 'legal'}),
        'paulo': (P, 'Paulo Nunes', {'emails': ['paulo@nunesfilms.example'], 'org': 'films'}),
        'irina': (P, 'Irina Kovač', {'emails': ['irina@kovac.example']}),
        'george': (P, 'George Whitfield', {'emails': ['george@boatyard.example'], 'org': 'boats'}),
        'events': (O, 'Farouk Events', {'domain': 'faroukevents.example'}),
        'legal': (O, 'Smit Legal', {'domain': 'smitlegal.example'}),
        'films': (O, 'Nunes Films', {'domain': 'nunesfilms.example'}),
        'boats': (O, 'Whitfield Boatyard', {'domain': 'boatyard.example'}),
        'party': (J, 'Summer party', {'people': ['leila'], 'orgs': ['events'], 'what': 'a party for eighty customers in June'}),
        'intranet': (J, 'Intranet', {'people': ['stefan'], 'orgs': [], 'what': 'an internal website for a team of sixty'}),
        'trademark': (J, 'Trademark filing', {'people': ['anneke'], 'orgs': ['legal'], 'what': 'registering a brand name in three countries'}),
        'video': (J, 'Product video', {'people': ['paulo'], 'orgs': ['films'], 'what': 'a two-minute film about a product'}),
        'survey': (J, 'Customer survey', {'people': ['irina'], 'orgs': [], 'what': 'asking four hundred customers what they miss'}),
        'boat': (J, 'Boat restoration', {'people': ['george'], 'orgs': ['boats'], 'what': 'making an old wooden sailing boat ready for summer'}),
    },
}
WORLDS['fresh'] = {i: tuple(r) for i, r in json.loads((HERE / 'fresh_world.json').read_text()).items()}  # fresh.jsonl: by hand, not by a model
WORLDS['last'] = {i: tuple(r) for i, r in json.loads((HERE / 'last_world.json').read_text())['records'].items()}  # last.jsonl, the same way
SIZES = {'tune': 1, 'held': 3}
LANGS = ('English', 'English', 'English', 'Dutch', 'French', 'German', 'Dutch and English mixed')
STYLES = ('half sentences typed fast on a phone', 'loose bullets with some empty ones', 'a few full paragraphs', 'Markdown with headings and checkboxes',
          'rough, with abbreviations and typos', 'a longer note of 300 to 450 words that wanders a little')
WRITE = '''Write one document from somebody's own notes or files. Everything is made up. It must feel real and a little messy, not like a test.

Language: {lang}. Style: {style}.
{ask}

Never write about the document itself, and never say who or what it is "about". Use only addresses ending in .example.
Answer with one JSON object: {{"title": the note's file name or the document's title (as a real person would name it), "text": the whole text, line breaks as \\n}}'''
AUDIT = '''Below are people, organizations and projects somebody knows, and one document from their notes or files. On which of these records' pages would its owner want this document listed, because the document is really about them or their matter?
Being named isn't enough: a list, a daily note, minutes of something else, an example or a side remark is not about each person it names. Two people can have the same name: pick one only when the document shows which one. A bare first name without anything else that shows who it is says nobody.

Records:
{records}

Folder: {folder}
Title: {title}
<<<
{text}
>>>

Answer with one JSON object: {{"about": [record ids]}}'''


def specs(world, rng):
    """[(case, record ids, folder, what the writer is asked)], decided before a word is written."""
    known = WORLDS[world]
    of = lambda kind: [i for i, r in known.items() if r[0] == kind]  # noqa: E731
    name = lambda i: known[i][1]  # noqa: E731
    twins = [i for i in of(P) if sum(name(i) == name(j) for j in of(P)) > 1]
    people, orgs, projects = [i for i in of(P) if i not in twins], of(O), of(J)
    firm = lambda i: f" from {name(known[i][2]['org'])}" if known[i][2].get('org') else ''  # noqa: E731
    crowd = lambda n: ', '.join(name(i) for i in rng.sample(people, min(n, len(people))))  # noqa: E731
    n, out = SIZES[world], []

    def add(count, make):
        for _ in range(count * n):
            out.append(make())

    def person_title():
        i = rng.choice(people)
        return 'person, title', [i], '', f'It is a note about one person, {name(i)}{firm(i)}. The title has their name. The text calls them by first name or "she"/"he".'

    def person_text():
        i = rng.choice(people)
        return 'person, text', [i], '', f'It is a note about one person, {name(i)}{firm(i)}: what they want, said or are like. The title does NOT name them. The full name comes at least once in the text.'

    def org_any():
        i = rng.choice(orgs)
        where = rng.choice(('The title names it.', 'The title does NOT name it.'))
        return 'organization', [i], '', f'It is about the organization {name(i)} (their website is {known[i][2]["domain"]}): how they work, what they buy, or a plan for them. {where}'

    def project_named():
        i = rng.choice(projects)
        where = rng.choice(('The title names the project.', 'The title does NOT name it, the text does.'))
        some = ', '.join(name(p) for p in known[i][2]['people'])
        return 'project, named', [i], '', f'It is a working document for the project "{name(i)}" ({known[i][2]["what"]}). People on it: {some}. {where}'

    def project_unnamed():
        i = rng.choice(projects)
        some = ', '.join(name(p) for p in known[i][2]['people'])
        return 'project, no name', [i], '', (f'It is a working document for a project: {known[i][2]["what"]}. People on it: {some}; at least two of them appear, mostly by first name. '
                                             f'Neither the title nor the text may contain the project\'s name "{name(i)}".')

    def filed():
        i = rng.choice(people + orgs + projects)
        what = known[i][2].get('what') or 'work they do together'
        return 'folder', [i], f'{rng.choice(("Projects", "Klanten", "Notes", "Archive/2026"))}/{name(i)}', f'It is a loose working note ({what}). It must not name any person, company or project.'

    def daily():
        day = f'2026-{rng.randint(1, 12):02}-{rng.randint(1, 28):02}'
        return 'daily note', [], 'Daily', f'It is a daily note of {day}, titled with that date. Many small unrelated things of one day, in which these people each come up once or twice: {crowd(rng.randint(3, 9))}. One organization comes up too: {name(rng.choice(orgs))}.'

    def minutes():
        i = rng.choice(projects)
        where = rng.choice(('The title names the project.', 'The project is named in the text only.'))
        return 'minutes', [i], '', f'It is the minutes of a meeting about the project "{name(i)}" ({known[i][2]["what"]}), with an attendee list of about ten names, among them {crowd(5)}, and action points with names. {where}'

    def web():
        words = rng.choice((('front', 'atlas'), ('website', 'brightwater')) if world == 'tune' else (('pinnacle', 'onboarding'), ('garden', 'may'), ('office', 'launch'), ('field', 'fund')))
        return 'web page', [], 'Clippings', f'It is a web article saved whole, with the site\'s menu and footer lines left in. A general subject that has nothing to do with the owner. The everyday words "{words[0]}" and "{words[1]}" come up several times, also at the start of sentences and in headings.'

    def template():
        return 'template', [], 'Templates', 'It is an empty template (a meeting, a project, a weekly review or an offer) with placeholders like {{date}} and <name>, and no real names.'

    def aside():
        i = rng.choice(people + orgs)
        return 'side remark', [], '', f'It is about something else entirely (a recipe, a book, a price rule, a trip, a how-to, a course). {name(i)} comes up in one or two sentences only, as an example, a source or a reminder.'

    def twin_known():
        i = rng.choice(twins)
        return 'same name, clear', [i], '', f'It is a note about {name(i)}, and the text shows which one: their company {name(known[i][2]["org"])} or their address {known[i][2]["emails"][0]} is in it.'

    def twin_open():
        i = rng.choice(twins)
        return 'same name, open', [], '', f'It is a short note about {name(i)}. Nothing in it says which {name(i)}: no company, no address, no project, no colleague.'

    def first_only():
        i = rng.choice(people)
        return 'first name only', [], '', f'It is a short note about somebody called {name(i).split()[0]}, only ever by that first name. No surname, company or project.'

    def list_():
        return 'list', [], '', f'It is a list (guests, a phone tree, invitations, a rota or a class) of 15 to 30 made-up names, with these among them: {crowd(6)}.'

    for count, make in ((8, person_title), (10, person_text), (9, org_any), (9, project_named), (7, project_unnamed), (4, filed), (7, daily), (5, minutes),
                        (5, web), (3, template), (7, aside), (4, twin_known), (3, twin_open), (3, first_only), (4, list_)):
        add(count, make)
    return out


def work_specs(world):
    """[(case, record ids, folder, what the writer is asked)]: notes in which one person's name keeps coming back."""
    known = WORLDS[world]
    out = []
    for i, (kind, name, m) in known.items():
        if kind != J:
            continue
        who = m['people'][0]
        person = known[who][1]
        busy = f'{person} does the work, so the name comes up at least four times, spread over the whole text (the full name at least once). It is about the work itself: measures, choices, costs, dates, what is left.'
        out += [('project in title', [i], '', f'It is a working document for the project "{name}" ({m["what"]}). The title names the project. {busy}')] * 5
        out += [('project in text', [i], '', f'It is a working document for the project "{name}" ({m["what"]}). The title does NOT name it, the text does, once or twice, by exactly that name. {busy}')] * 5
        out += [('person, project aside', [who], '', f'It is a note about one person, {person}: what they are like, their family, plans and worries, how they like to work with you. The title does NOT name them. '
                 f'The name comes up at least four times, spread over the text (the full name at least once). The project "{name}" ({m["what"]}) is named once, in passing.')] * 5
        out += [('person, title', [who], '', f'It is a note about one person, {person}. The title has their name. The project "{name}" ({m["what"]}) is named once, in passing.')] * 2
    return out


def ask(base, key, model, prompt, counts):
    body = {'model': model, 'input': prompt, 'reasoning': {'effort': 'low'}, 'max_output_tokens': 4000, 'text': {'format': {'type': 'json_object'}}}
    for attempt in range(6):
        try:
            request = urllib.request.Request(base + '/responses', json.dumps(body).encode(), {'Authorization': key, 'Content-Type': 'application/json'})
            with urllib.request.urlopen(request, timeout=300) as r:
                reply = json.load(r)
            usage = reply.get('usage') or {}
            counts['in'] += usage.get('input_tokens', 0)
            counts['out'] += usage.get('output_tokens', 0)
            return json.loads(''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or []))
        except (OSError, ValueError):
            if attempt == 5:
                raise
            time.sleep(2 ** attempt)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--world', required=True, choices=tuple(WORLDS))
    p.add_argument('--model', default='gpt-6.1-terra')
    p.add_argument('--limit', type=int, default=0)
    a = p.parse_args()
    base, key, counts = os.environ['OPENAI_BASE_URL'], os.environ['OPENAI_API_KEY'], {'in': 0, 'out': 0}
    rng, known = random.Random('doc-about ' + a.world), WORLDS[a.world]
    wanted = work_specs(a.world) if a.world in ('work', 'check') else specs(a.world, rng)
    jobs = [(n, case, about, folder, WRITE.format(lang=rng.choice(LANGS), style=rng.choice(STYLES), ask=text)) for n, (case, about, folder, text) in enumerate(wanted)]
    jobs = jobs[:a.limit] if a.limit else jobs
    records = '\n'.join(f'{i}: {kind} {name}' + (f" ({known[m['org']][1]})" if m.get('org') else '') + (f" ({m['what']})" if m.get('what') else '')
                        + (f" <{m['emails'][0]}>" if m.get('emails') else '') for i, (kind, name, m) in known.items())

    def make(job):
        n, case, about, folder, prompt = job
        made = ask(base, key, a.model, prompt, counts)
        title, text = str(made.get('title') or '')[:200].removesuffix('.md'), str(made.get('text') or '')
        said = ask(base, key, a.model, AUDIT.format(records=records, folder=folder or '(none)', title=title, text=text), counts)
        said = sorted(i for i in said.get('about') or () if i in known)
        same = said == sorted(about)
        return {'id': f'{a.world}{n:03}', 'case': case, 'folder': folder, 'title': title, 'text': text, 'about': sorted(about), **({} if same else {'audit': said})}

    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        rows = list(pool.map(make, jobs))
    (HERE / f'{a.world}.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows))
    price = {'gpt-6.1-terra': (1.0, 5.0), 'gpt-6-luna': (.1, .5)}[a.model]
    print(len(rows), 'documents,', sum('audit' in r for r in rows), 'to decide by hand;', counts, f"${counts['in'] * price[0] / 1e6 + counts['out'] * price[1] / 1e6:.2f}")


if __name__ == '__main__':
    main()
