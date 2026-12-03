---
title: Model
area: settings
summary: Welk AI-model voor je werkt, hoeveel denkwerk het gebruikt en hoeveel van de limieten van je abonnement al op zijn.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: f04021c2e028f26a
---
**Instellingen**, **Model** laat zien welke AI-modellen het werk voor je doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

## Inbegrepen AI of je eigen model

Als je gehoste account dit aanbiedt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: voor concepten wordt GPT-6.1 Terra gebruikt en voor de rest GPT-6 Luna. Je eigen model gebruikt de krachtigere modellen van je abonnement. De balk laat zien hoeveel van deze maandelijkse inbegrepen gebruik op is en wanneer het wordt gereset.

**Je eigen** gebruikt je login bij ChatGPT, Claude of een andere AI-dienst. **Je eigen model koppelen** opent Je AI in je account, waar je kunt inloggen. Tot je een eigen model koppelt, blijft Inbegrepen werken. Als het inbegrepen gebruik van deze maand op is, verschijnt **Je eigen model koppelen** daar ook. Schakel je over op Inbegrepen nadat de limiet van je eigen abonnement is bereikt, dan kan het werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het geeft sneller antwoord dan GPT-6.1 Sol, voor dezelfde prijs.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. The Machine vernieuwt de login op tijd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat het vernieuwen niet loopt of steeds mislukt, dan werkt je login nog steeds en krijgt het team dat te horen. Als ChatGPT je uitlogt, staat er **Wacht op jou**.

Op een gehoste Machine is een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt hij ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren staat er **Wacht op jou** en krijg je één e-mail. Als de login is verlopen, krijg je één melding en ook die e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, wacht achtergrondwerk. Met **Opnieuw inloggen** los je dit in één stap op en wordt het werk meteen hervat.

Een persoonlijk ChatGPT- of Claude-abonnement gebruikt je chats mogelijk standaard om modellen te trainen. **Training met je gegevens uitschakelen** opent die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het denkwerkniveau voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die bij je login beschikbaar zijn.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar duurt langer en verbruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpmodellen in voor de moeilijkste vragen en verbruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**. Dat levert goede resultaten op en verbruikt veel minder van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Als je dit voor één chat wilt wijzigen, tik je onder het berichtenvak op het model of het denkwerkniveau. Kies de optie uit Instellingen opnieuw om de instellingen te volgen.

Controles, je profiel en concepten die vooraf zijn klaargezet, gebruiken hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van 5 uur en per week bij een ChatGPT- of Claude-abonnement, zie je hoeveel er is verbruikt en wanneer elke limiet wordt gereset. Alleen kijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondwerk laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet van 5 uur. Controles op nieuwe berichten gaan door tot ongeveer 90% van de wekelijkse limiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Achtergrondwerk wordt nooit uitgevoerd op GPT-6 Astra. Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruikt het GPT-6.1 Sol, ook als GPT-6.2 Sol je hoofdmodel is. GPT-6.2 hergebruikt daar namelijk de gecachte instructies niet, waardoor het meer van je abonnement verbruikt. Vanaf OpenClaw 2026.11.10 gebruikt achtergrondwerk weer je hoofdmodel. Voor je chats blijft het model dat je hebt gekozen gelden.

Voordat een controle begint, haalt een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, promoties en appmeldingen eruit die duidelijk niets nodig hebben. Zo verbruiken controles minder van je abonnement. Je kunt die berichten nog steeds doorzoeken. Berichten van mensen, facturen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als je ChatGPT-abonnement nog resets over heeft, toont To-do's een korte regel zodra achtergrondwerk langzamer gaat: bij ongeveer 65% van de limiet van 5 uur of 90% van de wekelijkse limiet. Je ziet hoeveel er is verbruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je opnieuw, nadat je dit hebt bevestigd. Met × verberg je de regel totdat die limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd met hetzelfde ChatGPT-account. Tot die tijd staat er bij To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap van je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Als je ChatGPT-abonnement resets heeft, begint **Een reset gebruiken** opnieuw. Op een gehoste Machine waarop Codex niet is ingelogd, opent **Resets inschakelen** in plaats daarvan je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet is bereikt voordat je voor het eerst kijkt, staat dat bij To-do's. De eerste controle begint vanzelf zodra de limiet wordt gereset. Als het account van een API-sleutel geen tegoed meer heeft, voeg je tegoed toe bij je aanbieder. De eerste controle begint dan binnen enkele minuten vanzelf.

Tijdens de installatie, tot je eerste to-do's, vraagt een gehoste Machine die Inbegrepen AI aanbiedt je eenmalig zodra de limiet is bereikt: "Je ChatGPT-limiet is bereikt. Doorgaan met Inbegrepen AI totdat de limiet wordt gereset?" Met **Inbegrepen AI gebruiken** kan de installatie meteen doorgaan. Dezelfde regel staat ook bij de AI-stap op je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat dan: "Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset." Na de reset neemt je eigen model vanzelf weer over. Als het inbegrepen gebruik van deze maand op is, blijft het werk zoals eerder wachten op de limiet.

## Met een terugvalmodel

Als je Machine een terugvalmodel heeft bij een ander abonnement of een andere aanbieder, neemt dat het over zodra een limiet is bereikt. Het werk hoeft dan niet te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, wordt het werk weer gepauzeerd.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt voor de rest van The Machine. Wijzig het op een gehoste Machine op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Gebruik je je eigen computer, bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
