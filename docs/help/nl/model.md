---
title: Model
area: settings
summary: Welk AI-model je antwoorden geeft, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 6e7088e0ae28dd37
---
Onder **Instellingen** > **Model** zie je welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

## Inbegrepen AI of je eigen model

Als je gehoste account dit aanbiedt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt op elk moment wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: concepten worden gemaakt met GPT-6.1 Terra, al het andere met GPT-6 Luna. Je eigen model gebruikt de krachtigere modellen van je abonnement. De balk laat zien hoeveel van je inbegrepen gebruik deze maand op is en wanneer het wordt gereset.

Met Inbegrepen worden minder to-do's vooraf opgesteld. Het gebruik wordt zo verdeeld dat je maandlimiet niet opraakt.

**Je eigen** gebruikt je login bij ChatGPT, Claude of een andere AI-dienst. **Je eigen model koppelen** opent Je AI in je account, waar je kunt inloggen. Tot je een eigen model koppelt, blijft Inbegrepen werken. Als je inbegrepen gebruik voor deze maand op is, verschijnt **Je eigen model koppelen** daar ook. Schakel je over op Inbegrepen nadat je de limiet van je eigen abonnement hebt bereikt, dan kan je werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het geeft sneller antwoord dan GPT-6.1 Sol, voor dezelfde prijs.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. The Machine vernieuwt je login op tijd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat dit niet werkt of steeds mislukt, dan werkt je login nog steeds en krijgt het team daarvan bericht. Als ChatGPT je uitlogt, zie je **Wacht op jou**.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je **Wacht op jou** en krijg je één e-mail. Als je login is verlopen, krijg je één melding en ook die e-mail als die nog niet is verstuurd. Tot je weer inlogt, wachten achtergrondtaken. Met **Opnieuw inloggen** los je dit in één stap op, waarna het werk meteen doorgaat.

Een persoonlijk ChatGPT- of Claude-abonnement kan je chats standaard gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de melding.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het denkwerkniveau voor je to-dochats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Meer denkwerk helpt bij lastige vragen, maar is trager en verbruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpen in voor de moeilijkste vragen en verbruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**. Dat geeft goede resultaten en verbruikt veel minder van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je dit voor één chat wijzigen? Tik dan onder het berichtveld op het model of het denkwerkniveau. Kies opnieuw de optie uit Instellingen om de instellingen te volgen.

Controles, je profiel en vooraf gemaakte concepten gebruiken hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van vijf uur en per week bij een ChatGPT- of Claude-abonnement, zie je hoeveel ervan is gebruikt en wanneer elke limiet wordt gereset. Alleen kijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondtaken laten ruimte over voor je eigen chats. Ze pauzeren bij ongeveer 65% van de limiet van vijf uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de weeklimiet per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Achtergrondtaken gebruiken nooit GPT-6 Astra. Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruiken ze GPT-6.1 Sol, ook als GPT-6.2 Sol je hoofdmodel is. GPT-6.2 hergebruikt daar namelijk de gecachte instructies niet, waardoor het meer van je abonnement verbruikt. Vanaf OpenClaw 2026.11.10 gebruiken achtergrondtaken weer je hoofdmodel. Voor je chats blijft het model staan dat je hebt gekozen.

Voor een controle haalt een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, aanbiedingen en appmeldingen eruit die duidelijk geen aandacht nodig hebben. Zo verbruiken controles minder van je abonnement. Je kunt die berichten nog steeds doorzoeken. Berichten van personen, facturen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat je een limiet bereikt

Als er nog resets over zijn voor je ChatGPT-abonnement, verschijnt bij To-do's een korte melding zodra achtergrondtaken vertragen: bij ongeveer 65% van de limiet van vijf uur of 90% van de weeklimiet. Je ziet hoeveel van de limiet is gebruikt en hoeveel resets je nog hebt. **Een reset gebruiken** zet de limieten opnieuw op nul nadat je dit bevestigt. Met × verberg je de melding totdat de limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine kan je Machine resets zien en gebruiken zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd staat bij To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap op je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Als je een limiet bereikt

Bovenaan het dashboard staat welke limiet je hebt bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Als er nog resets over zijn voor je ChatGPT-abonnement, zet **Een reset gebruiken** de limieten opnieuw op nul. Staat Codex op een gehoste Machine niet ingelogd, dan opent **Resets inschakelen** je installatiepagina. In andere gevallen opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als je de limiet bereikt voordat je voor het eerst kijkt, staat dat bij To-do's. De eerste controle start vanzelf zodra de limiet wordt gereset. Als het account van een API-sleutel geen tegoed meer heeft, voeg je tegoed toe via je aanbieder. De eerste controle start dan binnen enkele minuten vanzelf.

Een gehoste Machine waarop Inbegrepen AI beschikbaar is, vraagt zodra je de limiet bereikt: "Je ChatGPT-limiet is bereikt. Wil je verdergaan met Inbegrepen AI totdat de limiet wordt gereset?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat ook op de AI-stap van je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI wordt alleen gebruikt zolang je limiet is bereikt. Op het dashboard staat dan: "Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset." Zodra de limiet is gereset, neemt je eigen model het vanzelf weer over. Als je inbegrepen gebruik voor deze maand op is, wordt het werk weer gepauzeerd zodra je een limiet bereikt.

## Met een terugvalmodel

Heeft je Machine een terugvalmodel bij een ander abonnement of een andere aanbieder, dan neemt dat het over zodra je een limiet bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt. Je terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, wordt het werk weer gepauzeerd.

## Het hoofdmodel wijzigen

Het hoofdmodel is het model dat de rest van The Machine gebruikt. Op een gehoste Machine wijzig je dit op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Bekijk op je eigen computer [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
