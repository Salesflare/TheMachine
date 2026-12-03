---
title: Model
area: settings
summary: Welk AI-model je antwoorden geeft, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: e5c778af4a0f6674
---
**Instellingen**, **Model** laat zien welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

## Inbegrepen AI of je eigen model

Als je gehoste account dit aanbiedt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd weer terugschakelen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die prima zijn voor dagelijks gebruik: voor concepten wordt GPT-6.1 Terra gebruikt en voor al het andere GPT-6 Luna. Je eigen model gebruikt de krachtigere modellen van je abonnement. De balk laat zien hoeveel van het inbegrepen gebruik voor deze maand op is en wanneer het wordt gereset.

**Je eigen** gebruikt je ChatGPT-, Claude- of andere AI-login. Met **Je eigen model koppelen** open je Je AI in je account, waar je kunt inloggen. Tot je een eigen model koppelt, blijft Inbegrepen werken. Zodra het inbegrepen gebruik van deze maand op is, verschijnt **Je eigen model koppelen** daar ook. Schakel je over op Inbegrepen nadat de limiet van je eigen abonnement is bereikt, dan kan het werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Op een gehoste Machine met een ChatGPT-login is het hoofdmodel GPT-6.2 Sol. Dat geeft sneller antwoord dan GPT-6.1 Sol, voor dezelfde prijs.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. De login wordt op tijd vernieuwd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat dit niet lukt of steeds mislukt, dan werkt je login nog wel en krijgt het team dit te horen. Als ChatGPT je uitlogt, laat **Wacht op jou** dat zien.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren laat **Wacht op jou** dat zien en krijg je één e-mail. Zodra de login is verlopen, krijg je één melding en ook die e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, wacht werk op de achtergrond. Met **Opnieuw inloggen** los je dit in één stap op, waarna het werk meteen weer doorgaat.

Een persoonlijk ChatGPT- of Claude-abonnement kan standaard je chats gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Help. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Meer denkwerk geeft betere antwoorden op lastige vragen, maar duurt langer en gebruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpmodellen in voor de lastigste vragen en gebruikt het meest. Een nieuwe Machine begint op **Weinig denkwerk**. Dat geeft goede resultaten en gebruikt veel minder van je abonnement. Een wijziging geldt vanaf je volgende bericht.

Wil je dit voor één chat wijzigen, tik dan onder het berichtvak op het model of het niveau van het denkwerk. Kies opnieuw de optie Instellingen om de chat de instellingen te laten volgen.

Controles, je profiel en concepten die vooraf zijn klaargezet, gebruiken hun eigen model.

## Limieten

Heeft je abonnement gebruikslimieten, zoals de limieten per 5 uur en per week van een ChatGPT- of Claude-abonnement, dan zie je hoeveel je hebt gebruikt en wanneer elke limiet wordt gereset. Alleen kijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet per 5 uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de weeklimiet per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Werk op de achtergrond wordt nooit uitgevoerd met GPT-6 Astra. Met een ChatGPT-login en een oudere versie van OpenClaw dan 2026.11.10 wordt GPT-6.1 Sol gebruikt, ook als GPT-6.2 Sol je hoofdmodel is. GPT-6.2 gebruikt daar zijn opgeslagen instructies namelijk niet opnieuw, waardoor het meer van je abonnement verbruikt. Vanaf OpenClaw 2026.11.10 gebruikt werk op de achtergrond weer je hoofdmodel. Voor je chats blijft het model dat je hebt gekozen gelden.

Voordat een controle begint, haalt een klein model nieuwsbrieven, aanbiedingen en appmeldingen eruit die duidelijk geen actie nodig hebben. Zo verbruiken controles minder van je abonnement. Deze berichten blijven wel doorzoekbaar. Berichten van mensen, facturen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Heeft je ChatGPT-abonnement nog resets over, dan verschijnt er bij To-do's een korte melding zodra werk op de achtergrond wordt vertraagd: bij ongeveer 65% van de limiet per 5 uur of 90% van de weeklimiet. Je ziet hoeveel er is verbruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je opnieuw, nadat je dit hebt bevestigd. Met × verberg je de melding tot die limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine kan je Machine resets zien en gebruiken zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd tonen To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap van je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets, dan begin je met **Een reset gebruiken** opnieuw. Op een gehoste Machine waarop Codex niet is ingelogd, opent **Resets inschakelen** in plaats daarvan je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Is de limiet bereikt voordat je voor het eerst hebt gekeken, dan laat To-do's dat zien. De eerste controle begint vanzelf zodra de limiet wordt gereset. Zijn de credits van het account voor een API-sleutel op, voeg dan credits toe bij je aanbieder. De eerste controle begint daarna vanzelf binnen enkele minuten.

Een gehoste Machine die Inbegrepen AI aanbiedt, vraagt je zodra de limiet is bereikt: "Je ChatGPT-limiet is bereikt. Wil je doorgaan met Inbegrepen AI totdat de limiet wordt gereset?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat ook op de AI-stap van je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat dan: "Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset." Na de reset neemt je eigen model het vanzelf weer over. Zodra het inbegrepen gebruik van deze maand op is, wordt het werk zoals voorheen gepauzeerd.

## Met een reservemodel

Heeft je Machine een reservemodel bij een ander abonnement of een andere aanbieder, dan neemt dat het over zodra een limiet is bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt, je reservemodel wordt gebruikt." Werkt het reservemodel niet meer, dan wordt het werk weer gepauzeerd.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt voor de rest van The Machine. Op een gehoste Machine wijzig je het op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Bekijk voor je eigen computer [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
