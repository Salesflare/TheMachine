---
title: Model
area: settings
summary: Welk AI-model je antwoorden geeft, hoeveel denkwerk het doet en hoeveel van je abonnementslimiet het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py
order: 5
translated: b1f7b648785beeff
---
**Instellingen**, **Model** laat zien welk AI-model je **Achtergrondwerk** uitvoert en hoe je bent ingelogd, bijvoorbeeld met ChatGPT.

Op een gehoste Machine is het hoofdmodel met een ChatGPT-login GPT-6.2 Sol: snellere antwoorden dan GPT-6.1 Sol voor dezelfde prijs.

Als The Machine je ChatGPT-login automatisch vernieuwt, staat er **Ingelogd gehouden door The Machine**. Hij vernieuwt de login ruim op tijd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat het vernieuwen niet lukt of steeds mislukt, dan werkt je login nog steeds en krijgt het team hiervan bericht. Als ChatGPT je uitlogt, zie je dat bij **Wacht op jou**.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je dit bij **Wacht op jou** en krijg je een e-mail. Als de login is verlopen, krijg je één melding en ook die e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, staat achtergrondwerk stil. Met **Opnieuw inloggen** los je dit in één stap op en wordt het meteen hervat.

Een persoonlijk ChatGPT- of Claude-abonnement kan je chats standaard gebruiken om modellen te trainen: met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Model en denkwerk voor chats

Kies onder **Chats** het model en niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die beschikbaar zijn met je login.

Meer denkwerk helpt bij moeilijke vragen, maar duurt langer en gebruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpmodellen in voor de moeilijkste vragen en gebruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**: goede resultaten voor veel minder van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je dit maar voor één chat wijzigen? Tik dan onder het berichtenvak op het model of het niveau van het denkwerk. Kies opnieuw de optie Instellingen om de instellingen te volgen.

Controles, je profiel en vooraf opgestelde concepten gebruiken hun eigen model.

## Limieten

Heeft je abonnement gebruikslimieten, zoals de limieten van 5 uur en per week bij een ChatGPT- of Claude-abonnement, dan zie je hoeveel ervan is gebruikt en wanneer elke limiet wordt vernieuwd. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondwerk houdt ruimte vrij voor je eigen chats. Het pauzeert bij ongeveer 65% van de limiet van 5 uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de weeklimiet per dag. Een login zonder limieten, zoals een API-sleutel, pauzeert nooit.

Achtergrondwerk wordt nooit uitgevoerd op GPT-6 Astra. Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruikt achtergrondwerk GPT-6.1 Sol, ook als je hoofdmodel GPT-6.2 Sol is. GPT-6.2 hergebruikt daar de gecachte instructies niet, waardoor het meer van je abonnement gebruikt. Vanaf OpenClaw 2026.11.10 gebruikt achtergrondwerk weer je hoofdmodel. Voor je chats blijft het model staan dat je hebt gekozen.

Vóór een controle filtert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, reclame en appmeldingen eruit die duidelijk geen aandacht nodig hebben. Zo gebruiken controles minder van je abonnement. Je kunt die berichten nog steeds doorzoeken. Berichten van mensen, rekeningen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Zijn er nog resets over op je ChatGPT-abonnement, dan toont To-do's een korte melding zodra achtergrondwerk vertraagt: bij ongeveer 65% van de limiet van 5 uur of 90% van de weeklimiet. Je ziet hoeveel er is gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** stel je de limieten opnieuw in nadat je dit hebt bevestigd. Met × verberg je de melding tot die limiet wordt vernieuwd. Zonder resets verschijnt er geen melding.

Op een gehoste Machine kan je Machine resets zien en gebruiken zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd zie je bij To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap op je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt vernieuwd. Werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets, dan stelt **Een reset gebruiken** de limieten opnieuw in. Staat Codex niet ingelogd op een gehoste Machine, dan opent **Resets inschakelen** je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Wordt de limiet bereikt voordat je voor het eerst controleert, dan laat To-do's dit zien. De eerste controle start vanzelf zodra de limiet wordt vernieuwd. Zijn de tegoeden van een API-sleutel op, voeg dan tegoed toe bij je aanbieder. De eerste controle start vervolgens vanzelf binnen enkele minuten.

## Met een terugvalmodel

Heeft je Machine een terugvalmodel bij een ander abonnement of een andere aanbieder, dan neemt dat het over zodra een limiet is bereikt en hoeft er niets te wachten. Bovenaan het dashboard staat: ‘ChatGPT-limiet bereikt, terugvalmodel wordt gebruikt.’ Werkt het terugvalmodel niet meer, dan worden de taken weer gepauzeerd.

## Het hoofdmodel wijzigen

Het hoofdmodel is het model dat de rest van The Machine gebruikt. Wijzig het op een gehoste Machine op je installatiepagina, onder Je AI. Bekijk op je eigen computer [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
