---
title: Model
area: settings
summary: Welk AI-model voor je werkt, hoeveel denkwerk het doet en hoeveel van je abonnementslimieten het heeft verbruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: c88f881ec6ca5322
---
Onder **Instellingen** > **Model** zie je welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT dat aan je Machine is gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Bekijk [Wisselen van AI of een AI toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als je gehoste account dit ondersteunt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd terugschakelen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: concepten gebruiken GPT-6.1 Terra, al het andere GPT-6 Luna. Je eigen AI gebruikt de sterkere modellen van je abonnement. Zolang Inbegrepen actief is, zie je op een balk hoeveel van je maandelijkse gebruik is verbruikt en wanneer het wordt vernieuwd.

De balk is vol zodra er voor de rest van de maand niet genoeg gebruik over is voor de volgende aanvraag.

Met Inbegrepen worden er minder to-do's vooraf opgesteld. Het gebruik wordt zo verdeeld dat je maandlimiet niet opraakt.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Je AI in je account, waar je kunt inloggen. Tot je een eigen model hebt gekoppeld, blijft Inbegrepen werken. Zodra je maandelijkse gebruik van Inbegrepen op is, verschijnt **Je eigen model koppelen** daar ook. Als je na het bereiken van de limiet van je eigen abonnement overschakelt naar Inbegrepen, kan je werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over als het een testbericht beantwoordt. Lukt dat niet, dan blijft Inbegrepen werken en staat bij **AI** waarom, bijvoorbeeld 'Je AI heeft niet op tijd geantwoord.' of 'Je AI heeft de gebruikslimiet bereikt.' Met **Opnieuw proberen** vraag je het nog eens aan je eigen model.

Een gehoste Machine zonder werkende AI, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, geeft dit aan bij **Wacht op jou**. Met **Opnieuw inloggen** open je Je AI. Met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop doorgaan.

Op een gehoste Machine met een ChatGPT-login is het hoofdmodel GPT-6.2 Sol. Het geeft sneller antwoord dan GPT-6.1 Sol, voor dezelfde prijs.

Als je ChatGPT-login verloopt, staat dat bij **Wacht op jou**. Tijdens werkuren laat je Machine het ook één keer weten via een telefoonmelding, Telegram en e-mail, afhankelijk van je instellingen. Met **Opnieuw inloggen** gaat achtergrondwerk weer verder. Dit geldt ook voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. Je login wordt ruim op tijd vernieuwd, op een rustig moment en nooit terwijl er iets actief is. Als er staat dat dit niet werkt of blijft mislukken, blijft je login wel werken en krijgt het team hiervan een melding.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar actief. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren staat dit bij **Wacht op jou** en ontvang je één e-mail. Zodra de login is verlopen, krijg je één melding en ook die e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, wacht achtergrondwerk. Met **Opnieuw inloggen** los je dit in één stap op, waarna het meteen weer verdergaat.

Een persoonlijk ChatGPT- of Claude-abonnement kan je chats standaard gebruiken om te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login ondersteunt.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar duurt langer en gebruikt meer van je abonnement. **Ultra denkwerk** schakelt helpers in voor de moeilijkste vragen en gebruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**. Dat geeft goede resultaten en gebruikt veel minder van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je dit voor één chat wijzigen? Tik dan onder het berichtenvak op het model of het niveau van het denkwerk. Kies opnieuw de optie Instellingen om de instellingen te volgen.

Controles, je profiel en concepten die vooraf zijn opgesteld, gebruiken hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van vijf uur en per week bij een ChatGPT- of Claude-abonnement, zie je hoeveel je hebt verbruikt en wanneer elke limiet wordt vernieuwd. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondwerk laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet van vijf uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Achtergrondwerk draait nooit op GPT-6 Astra. Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruikt het GPT-6.1 Sol, ook als GPT-6.2 Sol je hoofdmodel is. GPT-6.2 hergebruikt daar zijn opgeslagen instructies niet, waardoor het meer van je abonnement gebruikt. Vanaf OpenClaw 2026.11.10 gebruikt achtergrondwerk weer je hoofdmodel. Je chats blijven het model gebruiken dat je hebt gekozen.

Voordat een controle plaatsvindt, haalt een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, reclame en appmeldingen eruit die duidelijk niets nodig hebben. Zo gebruiken controles minder van je abonnement. Je kunt die berichten nog steeds doorzoeken. Berichten van mensen, facturen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als je ChatGPT-abonnement nog resets over heeft, verschijnt er bij To-do's een korte melding zodra achtergrondwerk langzamer gaat: bij ongeveer 65% van de limiet van vijf uur of 90% van de weeklimiet. De melding toont hoeveel je hebt verbruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** worden de limieten opnieuw ingesteld nadat je dit hebt bevestigd. × verbergt de melding totdat die limiet opnieuw wordt ingesteld. Als je geen resets hebt, verschijnt er niets nieuws.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd staat bij To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap van je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt vernieuwd. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Als je ChatGPT-abonnement resets heeft, worden met **Een reset gebruiken** de limieten opnieuw ingesteld. Op een gehoste Machine waarop Codex niet is ingelogd, opent **Resets inschakelen** je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet is bereikt voordat je voor het eerst kijkt, staat dat bij To-do's. Zodra de limiet wordt vernieuwd, begint de eerste controle vanzelf. Heeft een account met een API-sleutel geen tegoed meer, voeg dan tegoed toe bij je aanbieder. De eerste controle begint dan binnen enkele minuten vanzelf. Een API-sleutel zonder uitleesbare gebruikslimieten, zoals een gratis Gemini-sleutel, wordt als beperkt beschouwd als de aanbieder de sleutel blijft weigeren. Het werk wacht dan een halfuur tussen pogingen.

De limieten van een sleutel met een gratis abonnement zijn te laag voor je Machine. Wachten lost dat niet op. Als een gratis sleutel, of een Gemini-sleutel die een korte test niet aankan, de limiet bereikt, staat bij **Wacht op jou**: 'Je AI-sleutel bereikt steeds de limieten, zoals gratis sleutels.' Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI, en met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over.

Als je AI-aanbieder je API-sleutel weigert voordat je voor het eerst kijkt, bijvoorbeeld omdat de sleutel is verwijderd, wacht de eerste controle. Bij **Wacht op jou** staat: 'Je API-sleutel werkt niet meer. Voeg een nieuwe sleutel toe of gebruik een andere AI.' Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel kunt plakken. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel een korte test beantwoordt, begint de eerste controle vanzelf.

Bij andere limieten vraagt een gehoste Machine met Inbegrepen AI, zodra de limiet is bereikt: 'Je ChatGPT-limiet is bereikt. Wil je Inbegrepen AI gebruiken totdat de limiet wordt vernieuwd?' Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat op de AI-stap van je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Bovenaan het dashboard staat bijvoorbeeld: 'Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt vernieuwd.' Na het vernieuwen neemt je eigen model het vanzelf weer over. Zodra je maandelijkse gebruik van Inbegrepen op is, blijft het werk zoals eerder wachten.

Als Inbegrepen AI je hoofdmodel is en het maandelijkse gebruik op is, wacht het werk tot de nieuwe maand. Bovenaan het dashboard staat dit, bijvoorbeeld: 'De gebruikslimiet van Inbegrepen AI is bereikt. Wordt op 1 januari vernieuwd.' Schakel vóór die tijd bij **Instellingen** > **Model** over naar je eigen model om verder te gaan.

## Met een terugvalmodel

Heeft je Machine een terugvalmodel bij een ander abonnement of een andere aanbieder, dan neemt dat model het over zodra een limiet is bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat: 'De ChatGPT-limiet is bereikt. Je terugvalmodel wordt gebruikt.' Als het terugvalmodel niet meer werkt, wordt het werk weer gepauzeerd.

## Het hoofdmodel wijzigen

Het hoofdmodel is het model dat de rest van The Machine gebruikt. Wijzig het op een gehoste Machine op je installatiepagina, onder Je AI, of met **Login wijzigen** bij **AI**. Gebruik je je eigen computer? Bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
