---
title: Model
area: settings
summary: Welk AI-model voor je werkt, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 192cfa6041a3aa67
---
In **Instellingen** zie je bij **Model** welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

## Inbegrepen AI of je eigen AI

Als je gehoste account dit aanbiedt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Er worden kleinere modellen gebruikt die geschikt zijn voor dagelijks gebruik: concepten gebruiken GPT-6.1 Terra, al het andere GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Zolang Inbegrepen actief is, laat een balk zien hoeveel je deze maand hebt gebruikt en wanneer je limiet wordt gereset.

Met Inbegrepen worden er minder to-do's vooraf opgesteld. Zo raakt je maandlimiet nooit op.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Je AI in je account, waar je kunt inloggen. Totdat je een eigen model koppelt, blijft Inbegrepen werken. Als je maandelijkse gebruik van Inbegrepen op is, zie je daar ook **Je eigen model koppelen**. Schakel je over op Inbegrepen nadat je de limiet van je eigen abonnement hebt bereikt, dan kan het werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over nadat het een testbericht heeft beantwoord. Lukt dat niet, dan blijft Inbegrepen werken en vertelt **AI** waarom, bijvoorbeeld: ‘Je AI heeft niet op tijd geantwoord.’ of ‘Je AI heeft de gebruikslimiet bereikt.’ Met **Opnieuw proberen** probeert je eigen model het nog eens.

Als een gehoste Machine geen werkende AI heeft, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, staat dat onder **Wacht op jou**. Met **Opnieuw inloggen** open je Je AI. Met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop doorgaan.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het geeft sneller antwoord dan GPT-6.1 Sol, voor dezelfde prijs.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. The Machine vernieuwt je login vroeg, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat het vernieuwen niet actief is of steeds mislukt, dan werkt je login nog wel en wordt het team daarvan op de hoogte gebracht. Als ChatGPT je uitlogt, staat dat onder **Wacht op jou**.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren staat dat onder **Wacht op jou** en krijg je één e-mail. Na afloop krijg je één melding en, als die nog niet is verstuurd, die e-mail. Tot je opnieuw inlogt, wordt werk op de achtergrond gepauzeerd. Met **Opnieuw inloggen** los je dit in één stap op en het werk gaat meteen weer verder.

Met een persoonlijk ChatGPT- of Claude-abonnement kunnen je chats standaard worden gebruikt om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het denkwerkniveau voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Meer denkwerk levert betere antwoorden op lastige vragen op, maar duurt langer en gebruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpen in voor de lastigste vragen en gebruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**: goede resultaten, met veel minder gebruik van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je dit voor één chat wijzigen, tik dan op het model of het denkwerkniveau onder het berichtvak. Kies daarna opnieuw de optie Instellingen om de instellingen te volgen.

Controles, je profiel en concepten die vooraf zijn opgesteld, gebruiken hun eigen model.

## Limieten

Heeft je abonnement gebruikslimieten, zoals de limieten van 5 uur en per week bij een ChatGPT- of Claude-abonnement, dan zie je hoeveel je hebt gebruikt en wanneer elke limiet wordt gereset. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet van 5 uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Werk op de achtergrond wordt nooit uitgevoerd met GPT-6 Astra. Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruikt het GPT-6.1 Sol, ook als GPT-6.2 Sol je hoofdmodel is. GPT-6.2 gebruikt daar de opgeslagen instructies niet opnieuw, waardoor het meer van je abonnement verbruikt. Vanaf OpenClaw 2026.11.10 gebruikt werk op de achtergrond weer je hoofdmodel. Voor je chats blijft het model gelden dat je hebt gekozen.

Voordat een controle begint, haalt een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, aanbiedingen en appmeldingen eruit die duidelijk geen aandacht nodig hebben. Zo gebruiken controles minder van je abonnement. Deze berichten blijven wel doorzoekbaar. Berichten van mensen, rekeningen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als je ChatGPT-abonnement nog resets over heeft, toont To-do's een korte melding zodra werk op de achtergrond langzamer gaat: bij ongeveer 65% van de limiet van 5 uur of 90% van de weeklimiet. De melding laat zien hoeveel je hebt gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je opnieuw aan de limieten, nadat je dit hebt bevestigd. × verbergt de melding totdat de limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra je op je Machine bij Codex bent ingelogd met hetzelfde ChatGPT-account. Tot die tijd staat **Resets inschakelen** bij To-do's en Instellingen. Hiermee open je de Codex-stap op je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Als een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Als je ChatGPT-abonnement resets heeft, begin je met **Een reset gebruiken** opnieuw aan de limieten. Is Codex niet ingelogd op een gehoste Machine, dan opent **Resets inschakelen** je installatiepagina. In andere gevallen opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet al is bereikt voordat je voor het eerst kijkt, staat dat bij To-do's. De eerste controle begint vanzelf zodra de limiet wordt gereset. Heeft het account van een API-sleutel geen credits meer, voeg dan credits toe bij je aanbieder. De eerste controle begint vervolgens binnen een paar minuten vanzelf. Een API-sleutel zonder gebruikslimieten die The Machine kan uitlezen, zoals een gratis Gemini-sleutel, geldt als beperkt als de aanbieder hem blijft weigeren. Het werk wacht dan een halfuur tussen pogingen.

Als de limiet is bereikt op een gehoste Machine die Inbegrepen AI aanbiedt, wordt één keer gevraagd: ‘Je ChatGPT-limiet is bereikt. Wil je tot de reset doorgaan met Inbegrepen AI?’ Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat ook bij de AI-stap op je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Bovenaan het dashboard staat dan: ‘Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset.’ Na de reset neemt je eigen model vanzelf weer over. Is je maandelijkse gebruik van Inbegrepen op, dan wordt het werk zoals eerder gepauzeerd wanneer de limiet is bereikt.

## Met een terugvalmodel

Heeft je Machine een terugvalmodel bij een ander abonnement of een andere aanbieder, dan neemt dat het over zodra een limiet is bereikt. Het werk hoeft dan niet te wachten. Bovenaan het dashboard staat: ‘ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt.’ Werkt het terugvalmodel niet meer, dan wordt het werk weer gepauzeerd.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt voor de rest van The Machine. Wijzig het op een gehoste Machine op je installatiepagina, onder Je AI of met **Login wijzigen** onder **AI**. Zie je [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md) voor meer informatie.
