---
title: Model
area: settings
summary: Welk AI-model je antwoorden geeft, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft verbruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5c2289071402c44b
---
Onder **Instellingen** vind je bij **Model** welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

## Inbegrepen AI of je eigen AI

Als je gehoste account dit ondersteunt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Deze optie gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: voor concepten GPT-6.1 Terra en voor al het andere GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. De balk laat zien hoeveel van je inbegrepen gebruik deze maand op is en wanneer het wordt gereset.

**Je eigen** gebruikt je ChatGPT-, Claude- of andere AI-login. Met **Je eigen model koppelen** open je Je AI in je account, waar je kunt inloggen. Zolang je nog niets van jezelf hebt gekoppeld, blijft Inbegrepen werken. Als je inbegrepen gebruik van deze maand op is, zie je daar ook **Je eigen model koppelen**.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het geeft sneller antwoord dan GPT-6.1 Sol, voor dezelfde prijs.

Als The Machine je ChatGPT-login automatisch vernieuwt, staat er **Ingelogd gehouden door The Machine**. De login wordt op tijd vernieuwd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat het niet werkt of steeds mislukt, dan blijft je login werken en krijgt het team hiervan bericht. Als ChatGPT je uitlogt, zie je **Wacht op jou**.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt hij ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je **Wacht op jou** en krijg je één e-mail. Zodra de login is verlopen, krijg je één melding en de e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, worden achtergrondtaken gepauzeerd. Met **Opnieuw inloggen** los je dit in één stap op en worden de taken meteen hervat.

Een persoonlijk ChatGPT- of Claude-abonnement kan je chats standaard gebruiken om te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het denkwerkniveau voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die bij je login beschikbaar zijn.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar duurt langer en verbruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpprogramma's in voor de moeilijkste vragen en verbruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**. Dat geeft goede resultaten en verbruikt veel minder van je abonnement. Een wijziging geldt vanaf je volgende bericht.

Wil je dit maar voor één chat wijzigen, tik dan onder het berichtveld op het model of het denkwerkniveau. Kies opnieuw de instelling om de chat de instellingen te laten volgen.

Controles, je profiel en vooraf gemaakte concepten houden hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van ChatGPT- of Claude-abonnementen van 5 uur en per week, zie je hoeveel ervan is verbruikt en wanneer elke limiet wordt gereset. Alleen kijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondtaken laten ruimte over voor je eigen chats. Ze worden gepauzeerd bij ongeveer 65% van de limiet van 5 uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Andere taken gebruiken ongeveer een zevende van de weeklimiet per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Achtergrondtaken worden nooit uitgevoerd met GPT-6 Astra. Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruiken ze GPT-6.1 Sol, ook als GPT-6.2 Sol je hoofdmodel is. GPT-6.2 gebruikt daar zijn gecachte instructies niet opnieuw, waardoor het meer van je abonnement verbruikt. Vanaf OpenClaw 2026.11.10 gebruiken achtergrondtaken weer je hoofdmodel. Voor je chats blijft het model behouden dat je hebt gekozen.

Voor een controle filtert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, reclame en meldingen van apps eruit als er duidelijk niets mee hoeft te gebeuren. Zo verbruiken controles minder van je abonnement. Je kunt die berichten nog steeds doorzoeken. Berichten van een persoon, een rekening, een beveiligingswaarschuwing of een inlogcode worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als je ChatGPT-abonnement nog resets heeft, verschijnt er bij To-do's een korte melding zodra achtergrondtaken langzamer gaan: bij ongeveer 65% van de limiet van 5 uur of 90% van de weeklimiet. De melding laat zien hoeveel van de limiet is verbruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je na bevestiging opnieuw met de limieten. Met × verberg je de melding totdat de limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine ziet je Machine je resets en gebruikt hij ze zodra je op je Machine met Codex bent ingelogd op hetzelfde ChatGPT-account. Tot die tijd zie je bij To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap op je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Als een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Als je ChatGPT-abonnement resets heeft, begint **Een reset gebruiken** opnieuw met de limieten. Op een gehoste Machine zonder ingelogde Codex opent **Resets inschakelen** in plaats daarvan je installatiepagina. In alle andere gevallen opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet wordt bereikt voordat je voor het eerst kijkt, staat dat bij To-do's. De eerste controle start vanzelf zodra de limiet wordt gereset. Als het account van een API-sleutel geen tegoed meer heeft, voeg je tegoed toe bij je aanbieder. De eerste controle start dan binnen enkele minuten vanzelf.

## Met een terugvalmodel

Als je Machine een terugvalmodel heeft bij een ander abonnement of een andere aanbieder, neemt dat het over zodra een limiet is bereikt. Het werk wordt dan niet gepauzeerd. Bovenaan het dashboard staat: 'ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt.' Als het terugvalmodel niet meer werkt, wordt het werk weer gepauzeerd.

## Het hoofdmodel wijzigen

Het hoofdmodel is het model dat de rest van The Machine gebruikt. Op een gehoste Machine wijzig je het op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Gebruik je je eigen computer, bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
