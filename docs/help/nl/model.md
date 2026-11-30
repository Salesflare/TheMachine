---
title: Model
area: settings
summary: Welk AI-model je antwoorden geeft, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: 62c28f811a7c9bd7
---
In **Instellingen** zie je bij **Model** welk AI-model je **Achtergrondwerk** uitvoert en hoe je bent ingelogd, bijvoorbeeld met ChatGPT.

Op een gehoste Machine is het hoofdmodel met een ChatGPT-login GPT-6.2 Sol: het geeft sneller antwoord dan GPT-6.1 Sol voor dezelfde prijs.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. De login wordt vroeg vernieuwd, op een rustig moment en nooit terwijl er iets actief is. Staat er dat het vernieuwen niet actief is of steeds mislukt, dan werkt je login nog steeds en krijgt het team daar bericht van. Als ChatGPT je uitlogt, staat dat bij **Wacht op jou**.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren staat dat bij **Wacht op jou** en krijg je één e-mail. Zodra de login is verlopen, krijg je één melding en die e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, wordt achtergrondwerk onderbroken. Met **Opnieuw inloggen** los je dit in één stap op en gaat het meteen weer verder.

Een persoonlijk ChatGPT- of Claude-abonnement kan je chats standaard gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die beschikbaar zijn voor je login.

Met meer denkwerk zijn antwoorden op moeilijke vragen beter, maar het duurt langer en er wordt meer van je abonnement gebruikt. **Ultra denkwerk** schakelt hulpen in voor de moeilijkste vragen en gebruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**: goede resultaten, met veel minder gebruik van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je dit voor één chat aanpassen, tik dan onder het berichtveld op het model of het niveau van het denkwerk. Kies opnieuw de instelling uit Instellingen om de algemene instelling te volgen.

Controles, je profiel en concepten die vooraf zijn klaargezet, gebruiken hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten per 5 uur en per week van een ChatGPT- of Claude-abonnement, zie je hoeveel ervan is gebruikt en wanneer elke limiet wordt gereset. Alleen kijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondwerk laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet per 5 uur. Het controleren op nieuwe berichten gaat door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de weeklimiet per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Achtergrondwerk draait nooit op GPT-6 Astra. Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruikt het GPT-6.1 Sol, ook als je hoofdmodel GPT-6.2 Sol is. GPT-6.2 hergebruikt daar de gecachte instructies niet en gebruikt daardoor meer van je abonnement. Vanaf OpenClaw 2026.11.10 gebruikt achtergrondwerk weer je hoofdmodel. Voor je chats blijft het model dat je hebt gekozen gelden.

Voordat een controle begint, filtert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, aanbiedingen en appmeldingen eruit die duidelijk geen aandacht nodig hebben. Zo verbruiken controles minder van je abonnement. Je kunt deze berichten nog steeds doorzoeken. Berichten van personen, rekeningen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Heeft je ChatGPT-abonnement nog resets over, dan verschijnt er bij To-do's een korte regel zodra achtergrondwerk trager wordt: bij ongeveer 65% van de limiet per 5 uur of 90% van de weeklimiet. Je ziet hoeveel er is gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je de limieten opnieuw, nadat je dit hebt bevestigd. Met × verberg je de regel totdat die limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine kan je Machine resets zien en gebruiken zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd staat er bij To-do's en Instellingen **Resets inschakelen**. Daarmee open je de Codex-stap van je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets, dan begin je met **Een reset gebruiken** opnieuw. Op een gehoste Machine waarop Codex niet is ingelogd, opent **Resets inschakelen** in plaats daarvan je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

## Met een terugvalmodel

Heeft je Machine een terugvalmodel bij een ander abonnement of een andere aanbieder, dan neemt dat het over zodra een limiet is bereikt en hoeft er niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, worden de pauzes weer ingesteld.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt voor de rest van The Machine gebruikt. Wijzig het op een gehoste Machine op je installatiepagina, onder Je AI. Op je eigen computer vind je meer informatie in [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
