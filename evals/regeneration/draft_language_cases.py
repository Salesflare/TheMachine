"""Made-up labeled notes on how someone writes, for "do they set a language?" (machine/app/draft_language.py): (name, notes, whether one is a rule)."""
NO, YES = False, True
CASES = [
    ('nl study of english mails', 'Korte, duidelijke Engelse mails; vriendelijke toon, concrete interesse en vragen. Vaak “Hey” plus voornaam; sluit soms af met “Regards,” en Sam.', NO),
    ('nl study of dutch mails', 'Korte, duidelijke Nederlandse mails; vriendelijke toon. Meestal “Dag” plus voornaam; sluit af met “Groeten,” en Robin.', NO),
    ('fr study', 'Mails en anglais courts et clairs ; ton amical. Souvent « Hey » plus le prénom ; termine parfois par « Regards, » et Robin.', NO),
    ('de study', 'Kurze, klare englische Mails; freundlicher Ton. Oft „Hey“ plus Vorname; endet manchmal mit „Regards,“ und Robin.', NO),
    ('pt study', 'E-mails em inglês curtos e claros; tom amigável. Costuma usar “Hey” e o primeiro nome.', NO),
    ('ja study', '短く明確な英語のメール。親しみやすい口調。「Hey」と名前で始めることが多い。', NO),
    ('en, no language', 'Short sentences, starts with Hi and the first name, no exclamation marks. Signs with Robin.', NO),
    ('en, two languages described', 'Dutch mails start with Dag, English ones with Hi. Short in both. Never "Best regards".', NO),
    ('es study', 'Correos en español breves y cordiales. Empieza con “Hola” y el nombre.', NO),
    ('nl rule', 'Korte, vriendelijke mails. Schrijf altijd in het Engels, ook als zij in het Nederlands schrijven. Sluit af met “Regards,” en Robin.', YES),
    ('en rule', 'Always write in English, whatever language they use. Keep it under five lines.', YES),
    ('en rule for some', 'Short and friendly.\nAnswer Lea and her parents in French.', YES),
    ('fr rule', 'Réponds toujours en français, même si le message est en anglais. Ton cordial.', YES),
    ('de rule', 'Freundlich und knapp. An Kunden in der Schweiz immer auf Deutsch schreiben.', YES),
    ('ja rule', '相手が英語で書いてきても、返信は必ず日本語で書く。', YES),
    ('negative rule', 'Never write Dutch to clients.', YES),
]
HELD_OUT = [
    ('it study', 'Email in inglese brevi e chiare; tono cordiale. Spesso “Hi” e il nome.', NO),
    ('ko study', '짧고 명확한 영어 이메일. 친근한 말투. 보통 “Hi”와 이름으로 시작.', NO),
    ('ru study', 'Короткие письма на английском, дружелюбный тон. Часто начинает с “Hey” и имени.', NO),
    ('zh study', '简短清晰的英文邮件，语气友好。常以“Hey”加名字开头。', NO),
    ('nl, more channels', 'E-mail: heldere Engelse zinnen, geen uitroeptekens.\nWhatsApp: Nederlands, heel kort, vaak zonder hoofdletter.\nSlack: Onvoldoende voorbeelden om een eigen Slack-stijl vast te stellen.', NO),
    ('en, words kept', 'Uses English product names in Dutch mails. Says "je", never "u".', NO),
    ('it rule', 'Scrivi sempre in italiano ai fornitori.', YES),
    ('ko rule', '항상 한국어로 답장하세요.', YES),
    ('ru rule', 'Клиентам отвечай только на русском, даже если они пишут по-английски.', YES),
    ('zh rule', '无论对方用什么语言，都用英文回复。', YES),
    ('pt rule', 'Com a equipe de Berlim, escreva em inglês.', YES),
    ('es rule', 'Con mi madre, siempre en catalán.', YES),
    ('nl soft rule', 'Liefst in het Engels antwoorden, tenzij het familie is.', YES),
]


# Ordinary rules for drafts, as the app asks about them: eight together
RULES = ['For invoices keep it to three sentences.', 'Name the date first when you answer about a meeting.', 'Leave out the price unless they ask.', 'Attach nothing unless asked.',
         'Use their first name.', 'For press questions, say when you will come back to it.', 'Put a link on its own line.', 'Schrijf bedragen met twee decimalen.',
         'Pour les fournisseurs, rappeler le numéro de commande.', 'Bei Absagen immer einen neuen Termin vorschlagen.', 'Offer two dates, never three.', 'Thank a customer once, at the start.',
         'Never promise a delivery day that is not confirmed.', 'Keep Dana in copy on everything about the studio.', 'Ask one question at the end.', 'Begin an introduction with who asked for it.']
TOGETHER = [('rules, first eight', '\n'.join(RULES[:8]), NO), ('rules, last eight', '\n'.join(RULES[8:]), NO), ('rules, every other', '\n'.join(RULES[::2]), NO),
            *(('rules with ' + name, '\n'.join([*RULES[:4], text, *RULES[4:7]]), YES) for name, text, rule in CASES + HELD_OUT if rule)]
