---
title: Model
area: settings
summary: Welk AI-model je antwoorden geeft, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft verbruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: 1ea849d773157d19
---
In **Instellingen** en **Model** zie je welk AI-model je **Achtergrondwerk** uitvoert en hoe je bent ingelogd, bijvoorbeeld met ChatGPT.

Op een gehoste Machine is het hoofdmodel met een ChatGPT-login GPT-6.2 Sol. Die geeft sneller antwoord dan GPT-6.1 Sol, voor dezelfde prijs.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren laat **Wacht op jou** dit zien en krijg je één e-mail. Zodra de login is verlopen, krijg je één melding en die e-mail als die nog niet was verstuurd. Tot je opnieuw inlogt, worden controles op nieuwe berichten gepauzeerd. Met **Opnieuw inloggen** los je dit in één stap op en worden de controles meteen hervat.

Een persoonlijk ChatGPT- of Claude-abonnement kan standaard je chats gebruiken om te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die beschikbaar zijn met je login.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar duurt langer en verbruikt meer van je abonnement. **Ultra denkwerk** schakelt hulptools in voor de moeilijkste vragen en verbruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**. Dat levert goede resultaten op en verbruikt veel minder van je abonnement. Een wijziging geldt vanaf je volgende bericht.

Wil je dit maar voor één chat wijzigen? Tik dan op het model of het niveau van het denkwerk onder het berichtvak. Kies opnieuw de optie uit Instellingen om de instelling uit Instellingen te gebruiken.

Controles, je profiel en vooraf klaargezette concepten gebruiken hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van vijf uur en per week bij een ChatGPT- of Claude-abonnement, zie je hoeveel je hebt verbruikt en wanneer elke limiet opnieuw wordt ingesteld. Alleen kijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondwerk laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet van vijf uur. Controles op nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Achtergrondwerk wordt nooit uitgevoerd met GPT-6 Astra. Met een ChatGPT-login en OpenClaw ouder dan 2026.11.10 gebruikt het GPT-6.1 Sol, ook als je hoofdmodel GPT-6.2 Sol is. GPT-6.2 hergebruikt daar namelijk de gecachete instructies niet, waardoor het meer van je abonnement verbruikt. Vanaf OpenClaw 2026.11.10 gebruikt achtergrondwerk weer je hoofdmodel. Je chats blijven het model gebruiken dat je hebt gekozen.

Voordat een controle plaatsvindt, haalt een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, reclame en appmeldingen eruit die duidelijk geen aandacht nodig hebben. Zo verbruiken controles minder van je abonnement. Je kunt die berichten nog steeds doorzoeken. Berichten van mensen, rekeningen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als er nog resets over zijn op je ChatGPT-abonnement, toont To-do's een korte melding zodra achtergrondwerk trager wordt: bij ongeveer 65% van de limiet van vijf uur of 90% van de weeklimiet. Je ziet hoeveel je hebt verbruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je opnieuw aan de limieten, nadat je hebt bevestigd. Met × verberg je de melding totdat die limiet opnieuw wordt ingesteld. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd zie je in To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap op je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die opnieuw wordt ingesteld. Het werk wordt gepauzeerd en gaat daarna verder waar het gebleven was. Er gaat niets verloren. Als je ChatGPT-abonnement resets heeft, begin je met **Een reset gebruiken** opnieuw aan de limieten. Is Codex niet ingelogd op een gehoste Machine, dan opent **Resets inschakelen** je installatiepagina. In andere gevallen opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

## Met een terugvalmodel

Heeft je Machine een terugvalmodel van een ander abonnement of een andere aanbieder, dan neemt dat het over zodra een limiet is bereikt. Er wordt dan niets gepauzeerd. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, worden de pauzes weer ingeschakeld.

## Het hoofdmodel wijzigen

Het hoofdmodel is het model dat de rest van The Machine gebruikt. Wijzig het op een gehoste Machine op je installatiepagina, onder Your AI. Op je eigen computer lees je meer in [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
