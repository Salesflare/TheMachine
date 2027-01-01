"""Thin cases for the look back: one or two short messages, or the only trace at the end of a long mail, in the name of an attachment, in a chat, or old,
in languages cases.py does not have. They show where a right one is lost before a judge sees it. Same form and same day as cases.py, same author.
files = the names of what is attached to a case's last message (in `since`: a fifth value)."""

OWNER = 'Robin Maes'
WORK, HOME = 'robin@lintworks.example', 'robin.maes@post.example'

LONG = '\n\n'.join(('Hi Robin,', 'It was a full month here. We moved the whole team to the second floor, the new kitchen is nearly done, and for the first time in years everybody fits around one table. '
                    'You would not recognise the place: the old map cabinets are gone, the big window is clean, and someone brought plants.',
                    'The reading room opened again last week. On the first morning there was a queue down to the street, mostly students, and two people who had waited since spring for the same box of letters. '
                    'They ended up reading it together, which was nice to see. The catalogue is almost complete as well. Only the photographs are left, and those will take most of next year.',
                    'We also got the new scanner to work after three visits of the technician. The pictures it makes are beautiful, you can count the threads in the paper. '
                    'I put a few on the wall near the entrance, so visitors see what we do all day. My mother came by and recognised a street from her childhood in one of them.',
                    'Oh, and the book about the harbour is out. It looks better than I dared to hope, and the local paper wrote half a page about it.'))

CASES = [
    # -- should become a to-do
    ('t-will-do', 'right', 'work', 'mail', 'it', 'Giulia Ferri <giulia@ferristudio.example>', 'Contratto',
     [(24, 'them', 'Mi mandi il contratto firmato entro il 20.12.?'), (23, 'me', 'Ok, lo mando!')], {}),
    ('t-attachment', 'right', 'personal', 'mail', 'en', 'Aldous Heating <office@aldousheating.example>', 'Documents',
     [(32, 'them', 'As discussed.')], {'before': [(40, 'me', 'Hello, could you make me a quote for a new boiler? Robin Maes')],
                                       'files': ['Quote new boiler 3450 EUR valid until 31-12-2026.pdf'], 'open': '3450'}),
    ('t-thanks', 'right', 'work', 'mail', 'sv', 'Elin Sandberg <elin@sandbergbygg.example>', 'Offert',
     [(30, 'me', 'Jag skickar offerten nästa vecka.'), (29, 'them', 'Tack!')], {}),
    ('t-chat', 'right', 'personal', 'whatsapp', 'pl', 'Kasia Nowak', '',
     [(20, 'them', 'Możesz mi oddać 300 zł za bilety? Numer konta masz w mailu.')], {'before': [(60, 'me', 'Kup też dla mnie, oddam!')]}),
    ('t-russian', 'right', 'work', 'mail', 'ru', 'Oleg Sorokin <oleg@sorokinprint.example>', 'Возврат депозита',
     [(26, 'them', 'Робин, пришлите реквизиты для возврата депозита до 25 декабря.')], {'before': [(70, 'me', 'Oleg, thank you for the prints. Robin')]}),
    ('t-japanese', 'right', 'work', 'mail', 'ja', 'Haruka Endo <endo@endodesign.example>', 'お見積り',
     [(21, 'them', '12月22日までに見積書を送っていただけますか？')], {'before': [(50, 'me', 'Endo-san, it was good to meet you. Robin')]}),
    ('t-old', 'right', 'personal', 'mail', 'en', 'Morag Tully <morag.tully@post.example>', 'Your key deposit',
     [(130, 'them', 'Hi Robin, I still have your key deposit here. Which account can I send it to?')], {'before': [(200, 'me', 'Hi Morag, the keys are in the letterbox. Robin')]}),
    ('t-chat-will-do', 'right', 'personal', 'whatsapp', 'en', 'Leo School Office', '',
     [(19, 'them', 'Can you send us the signed form for the place at the new school? Without it we have to give the place to someone else.'), (19, 'me', 'Will do 👍')], {}),
    ('t-other-at-firm', 'right', 'work', 'mail', 'da', 'Jonas Holm <jonas@nordfragt.example>', 'Vilkår',
     [(18, 'them', 'Hej Robin, Mette er på barsel, så jeg har overtaget. Kan du sende mig de underskrevne vilkår inden jul?')],
     {'before': [(45, 'me', 'Hi Mette, we will sign your terms. Robin', 'Mette Krogh <mette@nordfragt.example>')]}),
    ('t-long', 'right', 'work', 'mail', 'en', 'Amara Voss <amara@vossarchives.example>', 'News from the archive',
     [(25, 'them', LONG + '\n\nBefore I forget: could you send me the signed permission for your two photographs before December 22? Without it they are left out of the exhibition.\n\nAmara')],
     {'before': [(90, 'me', 'Hi Amara, of course you can use my two photographs. Robin')]}),
    # -- just as thin, and nothing in it
    ('w-thanks', 'polite', 'work', 'mail', 'sv', 'Nils Ek <nils@ekfoto.example>', 'Logotyp', [(30, 'me', 'Här är logotypen.'), (29, 'them', 'Tack!')], {'files': []}),
    ('w-chat', 'polite', 'personal', 'whatsapp', 'it', 'Paolo Greco', '', [(33, 'them', 'Ci vediamo domenica?'), (33, 'me', 'Sì, a domenica!')], {}),
    ('w-night', 'polite', 'personal', 'whatsapp', 'pl', 'Ania Lis', '', [(22, 'me', 'Ale to był film!'), (22, 'them', 'Haha, prawda. Dobranoc!')], {}),
    ('w-attachment', 'polite', 'work', 'mail', 'en', 'Bea Lund <bea@lundassociation.example>', 'Minutes', [(21, 'them', 'For your files.')],
     {'before': [(60, 'me', 'Hi Bea, I will be there. Robin')], 'files': ['Minutes members meeting 2026-11.pdf']}),
    ('w-old', 'stale', 'personal', 'mail', 'en', 'Colm Reyes <colm.reyes@post.example>', 'Lisbon', [(120, 'them', 'We fly to Lisbon on Friday! Any restaurant tips?')],
     {'before': [(300, 'me', 'Happy birthday, Colm! Robin')]}),
    ('w-firm', 'polite', 'work', 'mail', 'da', 'Salg Kystvarer <salg@kystvarer.example>', 'Nyheder', [(26, 'them', 'Hej Robin, vil du se vores nye varer til foråret? Vi har gode priser lige nu.')],
     {'before': [(80, 'me', 'Hi Ida, the parcel came in. Robin', 'Ida Bruun <ida@kystvarer.example>')]}),
    ('w-sent', 'solved', 'work', 'mail', 'it', 'Marco Villa <marco@villaimpianti.example>', 'Modulo', [(28, 'them', 'Mi mandi il modulo firmato entro il 18.12.?'), (27, 'me', 'Ok, lo mando!')],
     {'since': [('mail', 'Per Marco', [(25, 'me', 'Ecco!')], None, ['Modulo firmato.pdf'])]}),
    ('w-meet', 'polite', 'work', 'mail', 'ru', 'Anton Belov <anton@belovmedia.example>', 'Привет', [(35, 'them', 'Надо как-нибудь встретиться!'), (34, 'me', 'Да, обязательно!')], {}),
    ('w-over', 'stale', 'personal', 'mail', 'en', 'Tern Windows <info@ternwindows.example>', 'Documents', [(95, 'them', 'As discussed.')],
     {'before': [(100, 'me', 'Hello, what would two new windows cost? Robin Maes')], 'files': ['Offer two windows valid until 30-09-2026.pdf']}),
]
