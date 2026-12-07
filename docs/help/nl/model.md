---
title: Model
area: settings
summary: Welk AI-model voor je werkt, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 6a43257c9456ca0c
---
**Instellingen**, **Model** laat zien welke AI-modellen het werk voor je doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

## Inbegrepen AI of je eigen model

Als je gehoste account dit aanbiedt, kun je bij **AI** kiezen voor **Inbegrepen** of **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen is geen login nodig. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: voor concepten GPT-6.1 Terra en voor al het andere GPT-6 Luna. Je eigen model gebruikt de krachtigere modellen van je abonnement. De balk laat zien hoeveel van je inbegrepen gebruik deze maand op is en wanneer het wordt gereset.

Met Inbegrepen worden minder to-do's vooraf klaargezet, zodat je maandelijkse limiet niet opraakt.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. **Je eigen model koppelen** opent Je AI in je account, waar je kunt inloggen. Tot je een eigen model koppelt, blijft Inbegrepen werken. Als je inbegrepen gebruik voor deze maand op is, verschijnt ook daar **Je eigen model koppelen**. Als je na het bereiken van de limiet van je eigen abonnement overschakelt naar Inbegrepen, kan het werk meteen doorgaan: de limieten van je abonnement gelden niet voor Inbegrepen.

Als een gehoste Machine geen werkende AI heeft, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, staat dat onder **Wacht op jou**. **Opnieuw inloggen** opent Je AI en met **Inbegrepen AI gebruiken** kan het werk met één klik doorgaan.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het geeft sneller antwoord dan GPT-6.1 Sol voor dezelfde prijs.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. De login wordt op tijd vernieuwd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Als erbij staat dat dit niet werkt of steeds mislukt, werkt je login nog steeds en krijgt het team hiervan bericht. Als ChatGPT je uitlogt, staat dat onder **Wacht op jou**.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt hij ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren verschijnt een melding onder **Wacht op jou** en krijg je één e-mail. Zodra de login is verlopen, krijg je één melding en ook die e-mail als die nog niet was verstuurd. Tot je opnieuw inlogt, staat werk op de achtergrond stil. **Opnieuw inloggen** lost dit in één stap op, waarna het werk meteen weer doorgaat.

Bij een persoonlijk ChatGPT- of Claude-abonnement kunnen je chats standaard worden gebruikt om modellen te trainen. **Training met je gegevens uitschakelen** opent die instelling bij de aanbieder. Met **Gedaan** verberg je de melding.

## Model en denkwerk voor chats

Kies onder **Chats** het model en niveau van denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Meer denkwerk geeft betere antwoorden op lastige vragen, maar duurt langer en gebruikt meer van je abonnement. **Ultra denkwerk** schakelt helpers in voor de lastigste vragen en gebruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**: goede resultaten voor veel minder van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je dit voor één chat wijzigen? Tik dan op het model of niveau van denkwerk onder het berichtvak. Kies opnieuw de instelling van Instellingen om de chat die instelling te laten volgen.

Controles, je profiel en concepten die vooraf worden klaargezet, gebruiken hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten per 5 uur en per week van een ChatGPT- of Claude-abonnement, zie je hoeveel je hebt gebruikt en wanneer elke limiet wordt gereset. Alleen kijken gebruikt je abonnement niet.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het wordt gepauzeerd wanneer je ongeveer 65% van de limiet voor 5 uur hebt gebruikt. Controles op nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de weeklimiet per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Werk op de achtergrond wordt nooit uitgevoerd met GPT-6 Astra. Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruikt het GPT-6.1 Sol, ook als GPT-6.2 Sol je hoofdmodel is. GPT-6.2 gebruikt daar zijn opgeslagen instructies niet opnieuw, waardoor het meer van je abonnement gebruikt. Vanaf OpenClaw 2026.11.10 gebruikt werk op de achtergrond weer je hoofdmodel. Voor je chats blijft het model dat je hebt gekozen gelden.

Voordat een controle begint, filtert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, aanbiedingen en meldingen van apps eruit als daar duidelijk niets mee hoeft te gebeuren. Zo gebruiken controles minder van je abonnement. Je kunt die berichten nog steeds doorzoeken. Een bericht van een persoon, een rekening, een beveiligingswaarschuwing of een inlogcode wordt altijd gecontroleerd.

## Voordat je een limiet bereikt

Als je ChatGPT-abonnement nog resets heeft, verschijnt in To-do's een korte melding zodra werk op de achtergrond langzamer gaat: bij ongeveer 65% van de limiet voor 5 uur of 90% van de weeklimiet. Je ziet hoeveel je hebt gebruikt en hoeveel resets je nog hebt. **Een reset gebruiken** begint opnieuw met de limieten, nadat je dit hebt bevestigd. Met × verberg je de melding tot de limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd met hetzelfde ChatGPT-account. Tot die tijd staat in To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap van je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Als je een limiet bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wordt gepauzeerd en gaat daarna verder waar het gebleven was. Er gaat niets verloren. Als je ChatGPT-abonnement resets heeft, begint **Een reset gebruiken** opnieuw met de limieten. Op een gehoste Machine waarop Codex niet is ingelogd, opent **Resets inschakelen** je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als je de limiet bereikt voordat je voor het eerst hebt gekeken, staat dat in To-do's. De eerste controle begint vanzelf zodra de limiet is gereset. Als het tegoed op is van het account bij een API-sleutel, vul je het aan bij je aanbieder. De eerste controle begint dan binnen enkele minuten vanzelf. Een API-sleutel zonder uitleesbare gebruikslimieten, zoals een gratis Gemini-sleutel, telt als beperkt als de aanbieder verzoeken blijft weigeren. Werk wacht dan een half uur tussen pogingen.

Een gehoste Machine waarop Inbegrepen AI beschikbaar is, vraagt je één keer wanneer je de limiet bereikt: "Je ChatGPT-limiet is bereikt. Wil je doorgaan met Inbegrepen AI tot de limiet is gereset?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat op de AI-stap van je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat: "Inbegrepen AI wordt gebruikt tot je ChatGPT-limiet om 18:30 wordt gereset." Na de reset neemt je eigen model vanzelf weer over. Als je inbegrepen gebruik voor deze maand op is, wordt het werk weer zoals eerder door de limiet gepauzeerd.

## Met een terugvalmodel

Als je Machine een terugvalmodel heeft bij een ander abonnement of een andere aanbieder, neemt dat het over zodra je een limiet bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, wordt het werk weer gepauzeerd.

## Het hoofdmodel wijzigen

Het hoofdmodel is het model dat de rest van The Machine gebruikt. Wijzig het op een gehoste Machine op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Bekijk op je eigen computer [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
