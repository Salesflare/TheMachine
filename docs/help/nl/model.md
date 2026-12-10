---
title: Model
area: settings
summary: Welk AI-model voor je werkt, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: fe4a1b1c61842c82
---
**Instellingen**, **Model** laat zien welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld bij ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

## Inbegrepen AI of je eigen model

Waar je gehoste account dit ondersteunt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: voor concepten GPT-6.1 Terra en voor al het andere GPT-6 Luna. Je eigen model gebruikt de krachtigere modellen van je abonnement. Zolang Inbegrepen actief is, laat een balk zien hoeveel van het gebruik voor deze maand op is en wanneer het wordt gereset.

De balk is helemaal gevuld zodra er deze maand niet genoeg gebruik over is voor het volgende verzoek.

Met Inbegrepen worden minder to-do's vooraf voorbereid, zodat ze nooit het maandelijkse gebruik opmaken.

**Je eigen** gebruikt je ChatGPT-, Claude- of andere AI-login. Met **Je eigen model koppelen** open je Je AI in je account, waar je kunt inloggen. Totdat je een eigen model hebt gekoppeld, blijft Inbegrepen werken. Als je maandelijkse gebruik van Inbegrepen op is, verschijnt **Je eigen model koppelen** daar ook. Schakel je over op Inbegrepen nadat je de limiet van je eigen abonnement hebt bereikt, dan kan het werk meteen doorgaan: de limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt pas over als het antwoord geeft op een testbericht. Lukt dat niet, dan blijft Inbegrepen actief en staat bij **AI** waarom, bijvoorbeeld: ‘Je AI heeft niet op tijd geantwoord.’ of ‘Je AI heeft de gebruikslimiet bereikt.’ Met **Opnieuw proberen** wordt het nog eens aan je eigen model gevraagd.

Als een gehoste Machine geen werkende AI heeft, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is voltooid, staat dat onder **Wacht op jou**. Met **Opnieuw inloggen** open je Je AI. Met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop doorgaan.

Op een gehoste Machine is GPT-6.2 Sol het hoofdmodel als je bent ingelogd bij ChatGPT. Het geeft sneller antwoord dan GPT-6.1 Sol, voor dezelfde prijs.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. De login wordt vroeg vernieuwd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat dit niet werkt of steeds mislukt, dan werkt je login nog wel en krijgt het team een melding. Als ChatGPT je uitlogt, staat dat onder **Wacht op jou**.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren staat dat onder **Wacht op jou** en krijg je één e-mail. Zodra de login is verlopen, krijg je één melding en ook die e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, wacht werk op de achtergrond. Met **Opnieuw inloggen** los je dit in één stap op en gaat het werk meteen weer verder.

Met een persoonlijk ChatGPT- of Claude-abonnement kunnen je chats standaard worden gebruikt om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar duurt langer en gebruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpmodellen in voor de moeilijkste vragen en gebruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**: goede resultaten voor veel minder van je abonnement. Een wijziging geldt vanaf je volgende bericht.

Wil je dit voor één chat wijzigen, tik dan onder het berichtvak op het model of het niveau van denkwerk. Kies opnieuw de optie uit Instellingen om de instellingen te volgen.

Controles, je profiel en vooraf voorbereide concepten gebruiken hun eigen model.

## Limieten

Heeft je abonnement gebruikslimieten, zoals de limieten van 5 uur en per week bij een ChatGPT- of Claude-abonnement? Dan zie je hoeveel ervan is gebruikt en wanneer elke limiet wordt gereset. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet voor 5 uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de weeklimiet per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Werk op de achtergrond wordt nooit uitgevoerd met GPT-6 Astra. Met een ChatGPT-login en een oudere versie van OpenClaw dan 2026.11.10 gebruikt het GPT-6.1 Sol, ook als GPT-6.2 Sol je hoofdmodel is. GPT-6.2 hergebruikt daar de gecachete instructies niet, waardoor het meer van je abonnement gebruikt. Vanaf OpenClaw 2026.11.10 gebruikt werk op de achtergrond weer je hoofdmodel. Je chats blijven het model gebruiken dat je hebt gekozen.

Voor een controle filtert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, reclame en meldingen van apps eruit die duidelijk niets nodig hebben. Zo gebruiken controles minder van je abonnement. Je kunt die berichten nog steeds doorzoeken. Berichten van mensen, rekeningen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als er nog resets over zijn voor je ChatGPT-abonnement, verschijnt in To-do's een korte melding zodra werk op de achtergrond langzamer gaat: bij ongeveer 65% van de limiet voor 5 uur of 90% van de weeklimiet. De melding laat zien hoeveel is gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** worden de limieten opnieuw ingesteld nadat je dit hebt bevestigd. Met × verberg je de melding totdat die limiet wordt gereset. Zonder resets verschijnt er geen melding.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra je op je Machine bij Codex bent ingelogd met hetzelfde ChatGPT-account. Tot die tijd staat in To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap van je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Als er resets over zijn voor je ChatGPT-abonnement, stelt **Een reset gebruiken** de limieten opnieuw in. Op een gehoste Machine waarop je niet bij Codex bent ingelogd, opent **Resets inschakelen** in plaats daarvan je installatiepagina. In andere gevallen opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet is bereikt voordat je voor het eerst kijkt, staat dat in To-do's. De eerste controle start vanzelf zodra de limiet wordt gereset. Heeft het account van een API-sleutel geen tegoed meer, voeg dan tegoed toe bij je aanbieder. De eerste controle start dan binnen enkele minuten vanzelf. Een API-sleutel zonder uitleesbare gebruikslimieten, zoals een gratis Gemini-sleutel, wordt als beperkt beschouwd als de aanbieder verzoeken blijft weigeren. Het werk wacht dan een halfuur tussen pogingen.

Een gehoste Machine met Inbegrepen AI vraagt je het volgende zodra de limiet is bereikt: ‘Je ChatGPT-limiet is bereikt. Wil je doorgaan met Inbegrepen AI totdat de limiet wordt gereset?’ Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat ook bij de AI-stap op je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat bijvoorbeeld: ‘Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset.’ Na de reset neemt je eigen model vanzelf weer over. Zodra het maandelijkse gebruik van Inbegrepen op is, wordt het werk weer onderbroken zoals eerst.

Als Inbegrepen AI je hoofdmodel is en het maandelijkse gebruik op is, wacht het werk tot de nieuwe maand. Bovenaan het dashboard staat dat, bijvoorbeeld: ‘De gebruikslimiet van Inbegrepen AI is bereikt. Reset op 1 januari.’ Schakel vóór die tijd over op je eigen model via **Instellingen**, **Model**.

## Met een terugvalmodel

Heeft je Machine een terugvalmodel bij een ander abonnement of een andere aanbieder, dan neemt dat het over zodra een limiet is bereikt en hoeft niets te wachten. Bovenaan het dashboard staat: ‘ChatGPT-limiet bereikt, terugvalmodel wordt gebruikt.’ Werkt het terugvalmodel niet meer, dan wordt het werk weer gepauzeerd.

## Het hoofdmodel wijzigen

Het hoofdmodel is het model dat de rest van The Machine gebruikt. Wijzig het op een gehoste Machine op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Gebruik je je eigen computer, bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
