---
title: Model
area: settings
summary: Welk AI-model voor je antwoordt, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: b57673949ff04127
---
**Instellingen**, **Model** laat zien welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

## Inbegrepen AI of je eigen model

Als je gehoste account dit aanbiedt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: concepten gebruiken GPT-6.1 Terra, al het andere GPT-6 Luna. Je eigen model gebruikt de krachtigere modellen van je abonnement. De balk laat zien hoeveel van je inbegrepen gebruik deze maand op is en wanneer het weer wordt aangevuld.

Met Inbegrepen worden er minder to-do's vooraf opgesteld. Zo wordt het gebruik verdeeld en raakt je maandtegoed nooit op.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI-dienst. **Je eigen model koppelen** opent Je AI in je account, waar je kunt inloggen. Tot je een eigen model koppelt, blijft Inbegrepen werken. Als je inbegrepen gebruik voor deze maand op is, zie je **Je eigen model koppelen** daar ook. Als je na het bereiken van de limiet van je eigen abonnement overschakelt naar Inbegrepen, kan het werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Dat geeft voor dezelfde prijs sneller antwoord dan GPT-6.1 Sol.

Als The Machine je ChatGPT-login automatisch vernieuwt, staat er **Ingelogd gehouden door The Machine**. De login wordt op tijd vernieuwd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Als er staat dat het vernieuwen niet werkt of blijft mislukken, werkt je login nog wel en krijgt het team een melding. Als ChatGPT je uitlogt, zie je **Wacht op jou**.

Op een gehoste Machine is een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je **Wacht op jou** en krijg je één e-mail. Als de login is verlopen, krijg je één melding en ook die e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, wachten taken op de achtergrond. Met **Opnieuw inloggen** los je dit in één stap op. Daarna gaan ze meteen weer verder.

Een persoonlijk ChatGPT- of Claude-abonnement gebruikt je chats mogelijk standaard om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de melding.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Meer denkwerk levert betere antwoorden op lastige vragen op, maar is trager en gebruikt meer van je abonnement. **Ultra denkwerk** schakelt helpers in voor de lastigste vragen en gebruikt het meeste. Een nieuwe Machine begint met **Weinig denkwerk**: goede resultaten die veel minder van je abonnement gebruiken. Een wijziging geldt vanaf je volgende bericht.

Wil je dit voor één chat wijzigen, tik dan onder het berichtveld op het model of het niveau van het denkwerk. Kies opnieuw de optie Instellingen om de instellingen te volgen.

Controles, je profiel en concepten die vooraf worden opgesteld, gebruiken elk hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten per 5 uur en per week van een ChatGPT- of Claude-abonnement, zie je hoeveel je hebt gebruikt en wanneer elke limiet wordt aangevuld. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet per 5 uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Werk op de achtergrond wordt nooit uitgevoerd met GPT-6 Astra. Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 wordt GPT-6.1 Sol gebruikt, ook als GPT-6.2 Sol je hoofdmodel is. GPT-6.2 hergebruikt daar de opgeslagen instructies niet, waardoor het meer van je abonnement gebruikt. Vanaf OpenClaw 2026.11.10 gebruikt werk op de achtergrond weer je hoofdmodel. Voor je chats blijft het model dat je hebt gekozen gelden.

Voordat een controle begint, filtert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, reclame en meldingen van apps eruit als daar duidelijk niets mee hoeft te gebeuren. Zo gebruiken controles minder van je abonnement. Je kunt die berichten nog steeds doorzoeken. Berichten van mensen, facturen, beveiligingswaarschuwingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als je ChatGPT-abonnement nog resets heeft, toont To-do's een korte melding zodra werk op de achtergrond langzamer gaat: bij ongeveer 65% van de limiet per 5 uur of 90% van de weeklimiet. Je ziet hoeveel je hebt gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** worden de limieten opnieuw ingesteld, nadat je dit hebt bevestigd. Met × verberg je de melding totdat die limiet opnieuw wordt ingesteld. Als je geen resets hebt, verschijnt er niets nieuws.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd zie je in To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap van je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die opnieuw wordt ingesteld. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Als je ChatGPT-abonnement resets heeft, stelt **Een reset gebruiken** de limieten opnieuw in. Op een gehoste Machine waarop Codex niet is ingelogd, opent **Resets inschakelen** je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet al is bereikt voordat je voor het eerst kijkt, staat dat in To-do's. De eerste controle begint vanzelf zodra de limiet opnieuw wordt ingesteld. Is het tegoed van een account met een API-sleutel op, voeg dan tegoed toe via je aanbieder. De eerste controle begint daarna binnen enkele minuten vanzelf. Een API-sleutel zonder gebruikslimieten, zoals een gratis Gemini-sleutel, wordt als beperkt beschouwd als de aanbieder aanvragen blijft weigeren. Het werk wacht dan telkens een halfuur voordat het opnieuw probeert.

Een gehoste Machine die Inbegrepen AI aanbiedt, vraagt zodra de limiet is bereikt: "Je ChatGPT-limiet is bereikt. Wil je doorgaan met Inbegrepen AI tot de limiet opnieuw wordt ingesteld?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat ook bij de AI-stap op je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat: "Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 opnieuw wordt ingesteld." Daarna neemt je eigen model het automatisch weer over. Als je inbegrepen gebruik voor deze maand op is, wordt het werk zoals voorheen gepauzeerd.

## Met een terugvalmodel

Als je Machine een terugvalmodel heeft bij een ander abonnement of een andere aanbieder, neemt dat het over zodra een limiet is bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, wordt het werk weer gepauzeerd.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt voor de rest van The Machine. Op een gehoste Machine kun je het wijzigen op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Gebruik je je eigen computer, bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [modellenhandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
