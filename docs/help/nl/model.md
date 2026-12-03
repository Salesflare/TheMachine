---
title: Model
area: settings
summary: Welk AI-model je antwoorden geeft, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 19e90604f49b0503
---
Bij **Instellingen** > **Model** zie je welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

## Inbegrepen AI of je eigen model

Als je gehoste account deze optie biedt, kun je bij **AI** kiezen voor **Inbegrepen** of **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die prima zijn voor dagelijks gebruik: voor concepten wordt GPT-6.1 Terra gebruikt, voor al het andere GPT-6 Luna. Je eigen model gebruikt de krachtigere modellen van je abonnement. De balk laat zien hoeveel van je inbegrepen gebruik deze maand op is en wanneer het wordt gereset.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Je AI in je account, waar je kunt inloggen. Tot je een eigen model koppelt, blijft Inbegrepen werken. Als je inbegrepen gebruik voor deze maand op is, zie je daar ook **Je eigen model koppelen**. Als je na het bereiken van de limiet van je eigen abonnement overschakelt naar Inbegrepen, kan het werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Op een gehoste Machine met een ChatGPT-login is het hoofdmodel GPT-6.2 Sol. Dat geeft sneller antwoord dan GPT-6.1 Sol, voor dezelfde prijs.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. De login wordt op tijd vernieuwd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat dit niet werkt of steeds mislukt, dan werkt je login nog steeds en is het team hiervan op de hoogte. Als ChatGPT je uitlogt, zie je **Wacht op jou**.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je **Wacht op jou** en krijg je een e-mail. Zodra de login is verlopen, krijg je één melding en, als je die nog niet had ontvangen, ook die e-mail. Tot je opnieuw inlogt, wacht werk op de achtergrond. Met **Opnieuw inloggen** los je dit in één stap op. Het werk wordt meteen hervat.

Een persoonlijk ChatGPT- of Claude-abonnement kan je chats standaard gebruiken om te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de melding.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login ondersteunt.

Meer denkwerk geeft betere antwoorden op lastige vragen, maar duurt langer en gebruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpmodellen in voor de lastigste vragen en gebruikt het meeste van je abonnement. Een nieuwe Machine begint met **Weinig denkwerk**. Dat geeft goede resultaten en gebruikt veel minder van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je dit voor één chat wijzigen, tik dan onder het berichtenveld op het model of het niveau van het denkwerk. Kies opnieuw de optie Instellingen om de instelling te volgen.

Controles, je profiel en vooraf gemaakte concepten houden hun eigen model.

## Limieten

Heeft je abonnement gebruikslimieten, zoals de limieten per 5 uur en per week van een ChatGPT- of Claude-abonnement? Dan zie je hoeveel je hebt gebruikt en wanneer elke limiet wordt gereset. Alleen kijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet voor 5 uur. Controles op nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Werk op de achtergrond wordt nooit uitgevoerd met GPT-6 Astra. Met een ChatGPT-login en een oudere versie van OpenClaw dan 2026.11.10 wordt GPT-6.1 Sol gebruikt, ook als GPT-6.2 Sol je hoofdmodel is. GPT-6.2 gebruikt daar de gecachte instructies niet opnieuw en verbruikt dus meer van je abonnement. Vanaf OpenClaw 2026.11.10 gebruikt werk op de achtergrond weer je hoofdmodel. Voor je chats blijft het model dat je hebt gekozen behouden.

Vóór een controle filtert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, reclame en appmeldingen eruit die duidelijk geen aandacht nodig hebben. Zo gebruiken controles minder van je abonnement. Je kunt deze berichten nog steeds doorzoeken. Berichten van personen, een rekening, een beveiligingswaarschuwing of een inlogcode worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Heeft je ChatGPT-abonnement nog resets over? Dan verschijnt er bij To-do's een korte melding zodra werk op de achtergrond trager wordt: bij ongeveer 65% van de limiet voor 5 uur of 90% van de weeklimiet. De melding laat zien hoeveel je hebt gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je opnieuw aan de limieten, nadat je hebt bevestigd. Met × verberg je de melding tot de limiet wordt gereset. Zonder resets verschijnt er geen melding.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd zie je bij To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap op je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets? Dan begin je met **Een reset gebruiken** opnieuw aan de limieten. Op een gehoste Machine zonder ingelogde Codex opent **Resets inschakelen** in plaats daarvan je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet is bereikt voordat je voor het eerst hebt gekeken, zie je dat bij To-do's. Zodra de limiet wordt gereset, begint de eerste controle vanzelf. Is het tegoed van een API-sleutel op, vul dan tegoed aan bij je aanbieder. De eerste controle begint dan binnen enkele minuten vanzelf.

## Met een terugvalmodel

Heeft je Machine een terugvalmodel bij een ander abonnement of een andere aanbieder? Dan neemt dat het over zodra een limiet is bereikt, zodat er niets hoeft te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt, terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, worden de pauzes weer ingesteld.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt voor de rest van The Machine gebruikt. Wijzig het op een gehoste Machine op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Gebruik je je eigen computer? Bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [modelgids](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
