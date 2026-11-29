---
title: Model
area: settings
summary: Welk AI-model je antwoorden geeft, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: 03987b180b9f0964
---
**Instellingen**, **Model** laat zien welk AI-model je **Achtergrondwerk** uitvoert en hoe je bent ingelogd, bijvoorbeeld met ChatGPT.

Op een gehoste Machine is GPT-6.2 Sol het hoofdmodel als je bent ingelogd met ChatGPT: het geeft sneller antwoord dan GPT-6.1 Sol voor dezelfde prijs.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren laat **Wacht op jou** dit zien en ontvang je één e-mail. Zodra de login is verlopen, ontvang je één melding en ook die e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, staat het achtergrondwerk stil. Met **Opnieuw inloggen** los je dit in één stap op en wordt het achtergrondwerk meteen hervat.

Een persoonlijk ChatGPT- of Claude-abonnement kan je chats standaard gebruiken om modellen te trainen: **Training met je gegevens uitschakelen** opent die instelling bij de aanbieder en **Gedaan** verbergt de regel.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar duurt langer en verbruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpmodellen in voor de moeilijkste vragen en verbruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**: goede resultaten voor veel minder van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je dit alleen voor één chat wijzigen? Tik dan onder het berichtvak op het model of het niveau van het denkwerk. Kies opnieuw voor **Instellingen** om de instelling te volgen.

Controles, je profiel en vooraf klaargezette concepten gebruiken hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van vijf uur en per week van een ChatGPT- of Claude-abonnement, zie je hoeveel je hebt verbruikt en wanneer elke limiet wordt gereset. Alleen kijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondwerk laat ruimte over voor je eigen chats. Het pauzeert bij ongeveer 65% van de limiet van vijf uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet; ander werk verbruikt ongeveer een zevende van de weeklimiet per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Achtergrondwerk draait nooit op GPT-6 Astra. Als je bent ingelogd met ChatGPT en OpenClaw ouder is dan 2026.11.10, gebruikt het GPT-6.1 Sol, ook als GPT-6.2 Sol je hoofdmodel is: GPT-6.2 hergebruikt daar de opgeslagen instructies niet, waardoor het meer van je abonnement verbruikt. Vanaf OpenClaw 2026.11.10 gebruikt achtergrondwerk weer je hoofdmodel. Je chats blijven het model gebruiken dat je hebt gekozen.

Voordat een controle begint, haalt een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, promoties en appmeldingen eruit die duidelijk geen aandacht nodig hebben. Zo verbruiken controles minder van je abonnement. Je kunt deze berichten nog steeds doorzoeken. Berichten van mensen, facturen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als je ChatGPT-abonnement nog resets heeft, toont To-do's een korte melding zodra achtergrondwerk trager wordt: bij ongeveer 65% van de limiet van vijf uur of 90% van de weeklimiet. Je ziet hoeveel je hebt verbruikt en hoeveel resets je nog hebt. **Een reset gebruiken** zet de limieten opnieuw in nadat je dit hebt bevestigd. Met × verberg je de melding tot die limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd tonen To-do's en Instellingen **Resets inschakelen**. Daarmee open je de Codex-stap van je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets, dan zet **Een reset gebruiken** de limieten opnieuw in. Op een gehoste Machine waarop Codex niet is ingelogd, opent **Resets inschakelen** je installatiepagina. In andere gevallen opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

## Met een terugvalmodel

Heeft je Machine een terugvalmodel van een ander abonnement of een andere aanbieder, dan neemt dat het over zodra een limiet is bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat "ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, worden de pauzes weer ingeschakeld.

## Het hoofdmodel wijzigen

Het hoofdmodel is het model dat de rest van The Machine gebruikt. Wijzig het op een gehoste Machine op je installatiepagina, onder Your AI. Gebruik je je eigen computer, bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
