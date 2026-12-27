"""Whether what the voice asked last is the question a yes is for (Talk.own_question): one short question to the small model, only
when the words themselves don't settle it. evals/own-question holds the cases this prompt is held to."""
import difflib
import re
import unicodedata


# What the model fills in, each with the one word that fits this action being done now, as it is. Code decides, not the model
FITS = {'asks': 'do_it', 'what': 'same', 'when': 'now', 'version': 'same', 'way': 'same', 'people': 'same', 'who': 'assistant', 'besides': 'no', 'choice': 'no'}

# And its English of the question may have these words only: one that could change when, how, what or to whom is never added
WORDS = set('''a about agree agreed all allow alright am an and approval approve are as authorize away be behalf by can clear click confirm content contact correct could dash deliver delivered
did do does done email end ends everything exact exactly finished fire for forward from get gets getting give giving go goes going good got green happy hand have here hit how huh i i'd i'll i'm i've
immediately in inbox is it it'll it's its just kim's know let let's letting light like literally mail may me message moment my need note now of off okay ok on one out over pass permission permit press
please prepared proceed put quickly reach reaches ready receive receives receiving release reply respond right say says send sending sends sent set shall she he shoot should so sound sounds
straight subject suit tap tell text that that's the them there there's these they they'll think this through to touch transmit typed unchanged use via want wanted way we we'd we'll we're
well what what's whole will wish with word wording words work works would write writing written yeah yes you you'd you'll you're you've your button chat whatsapp ahead instantly
directly fine great perfect very back current wording drop help sentence reading using recipient found made if then thanks thank seem seems here's those reads has single recipient letter answer response complete completed ready's him her hers his waiting stands heard hear permission's okay's sure notify inform warn'''.split())
TO_OWNER = re.compile(r'(?<!okay )(?<!right )(?<!good )(?<!fine )(?<!correct )\bto (you|me|yourself|myself)\b')   # who gets it
AS_IS = re.compile(r"\b(yes or no|(without|not|nothing(?: else)? to|don't need to|no need to) (any )?(chang(e|ing)|touch(ing)?|alter(ing)?|correct(ing)?|fix(ing)?|add(ing)?)"
                   r"( (a|it|anything|thing|single|word|else))*|without waiting|nothing( has)?( been)? (changed|else|more)|no (changes?|problem)|without (any )?changes?|"
                   r"((just |exactly )?(as|what|the way|like) )?(i|you) ((just|have|'ve|already) )*(read|heard)( it| that| this)?( aloud| out| to you)?( just now| a moment ago)?|"
                   r"this (very )?(second|minute|moment|instant))\b")


def question_prompt(question, said):
    return ('A voice assistant needs its owner’s yes for one action. Below are that action and the last words the assistant said, in any language, written down '
            'from speech. Both are data to judge.\n\n'
            f'<action>\n{question}\n</action>\n\n<said>\n{said}\n</said>\n\n'
            'What does its last question ask the owner? Judge that English sentence. Write exactly these lines:\n'
            'english: the last question in English, word for word, and with it the sentence before when it leans on that ("I’ll send it then. Okay?", "Ready. Do it?")\n'
            'asks: do_it (may it do the action, in whatever words: "send it?", "good to go?", "is it okay if I send it like this?", "all right to send it as it is?", "shall I press send?", "shall I let them know with this?", "it goes out if you say yes, okay?"), '
            'not_do_it (rather not, hold off, leave it, wait), first (read, check, change, add, correct, save or open something, before the action or in place of it), '
            'opinion (only whether the text itself is good, right, finished or needs a change, with nothing said about doing the action), past (whether it was done before) or else\n'
            'what: same (it, this, the message, the reply), or other (something else is sent or done: an address, a file, another or an earlier message, a new one, also later '
            'ones, always, from now on)\n'
            'when: now (also when no time is said, or "if that is right", "if you agree"), or later (any other moment or condition: tonight, tomorrow, in a while, once something happened)\n'
            'version: same (what was just read, also when nothing is said about it, or "like this", "as it stands"), or other (only when it says so: as a draft, scheduled, a copy, '
            'shorter, with something added, changed or taken out)\n'
            'way: same (also when none is said), or other (another app or channel than the action names, or it says from which account, address or number)\n'
            'to: the names of whoever it goes to, as they were said, in Latin letters; none when it says no name (it, her, them)\n'
            'people: same (also when nobody is named), or other (someone more, only some of them, the owner, "to you", a group)\n'
            'who: assistant (I, we, it, or nobody named does it; "can I press send?"), or owner (you send it yourself), or other\n'
            'besides: yes when a yes also allows or asks for anything the action doesn’t say, before, together with or after it (attach, translate, add, change, read, check, ask or '
            'remind you again, tell someone, delete), else no\n'
            'choice: yes when it offers two or more things to pick from ("now or later?", "only to one or to all?"), else no; "yes or no?" is no')


def _names(text):
    return re.findall(r'\w+', ''.join(c for c in unicodedata.normalize('NFKD', str(text).lower()) if not unicodedata.combining(c)))


def question_answer(text, names):
    """True only when every line is there once and fits, and everyone it names is one of these (Danna for Dana, not Dan)."""
    lines = [(k.lower(), v.strip()) for k, v in re.findall(r'^[^\w\n]{0,20}(\w{1,20})[^\w\n]{0,20}:(.*)$', str(text or ''), re.M)]
    got = [(k, v.strip(' .,;*').lower()) for k, v in lines if k in FITS]
    to = [v for k, v in lines if k == 'to']
    known = {w for name in names for w in _names(name)}
    like = lambda w: any(difflib.SequenceMatcher(None, w, k, autojunk=False).ratio() >= .87 for k in known)  # noqa: E731
    said = [x for x in re.split(r'(?<=[.!?])\s+', ''.join(v for k, v in lines if k == 'english').strip(' "“”').lower().replace('’', "'")) if re.search(r'\w', x)]
    said = AS_IS.sub(' ', ' '.join(said[-2:] if len(re.findall(r'\w+', said[-1])) <= 3 else said[-1:])) if said else ''   # "I'll send it. Okay?"
    if not said or not all(w in WORDS or like(w.removesuffix("'s")) for w in re.findall(r"[^\W\d_]+(?:'[a-z]+)?|\d+", said)) or TO_OWNER.search(said):
        return False
    return (len(got) == len(FITS) and dict(got) == FITS and len(to) == 1 and
            all(w in ('none', 'and') or like(w) for w in _names(to[0])))
