---
title: Model
area: settings
summary: Welk AI-model je antwoorden geeft, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 3207943318029064
---
Bij **Instellingen**, **Model** zie je welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT die aan je Machine is gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Lees [Wisselen van AI of een AI toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als je gehoste account dit ondersteunt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: concepten worden gemaakt met GPT-6.1 Terra en al het andere met GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Terwijl Inbegrepen actief is, laat een balk zien hoeveel je deze maand hebt gebruikt en wanneer je tegoed wordt vernieuwd.

De balk is vol zodra je de rest van de maand te weinig tegoed hebt voor je volgende verzoek.

Met Inbegrepen worden er minder to-do's vooraf opgesteld. Zo wordt het gebruik verdeeld en raakt je maandtegoed nooit op.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Je AI in je account, waar je kunt inloggen. Totdat je een eigen model koppelt, blijft Inbegrepen werken. Als je inbegrepen maandtegoed op is, verschijnt **Je eigen model koppelen** daar ook. Als je overschakelt naar Inbegrepen nadat je de limiet van je eigen abonnement hebt bereikt, kan je werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over als het een testbericht beantwoordt. Lukt dat niet, dan blijft Inbegrepen actief en staat bij **AI** waarom, bijvoorbeeld: "Je AI reageerde niet op tijd." of "Je AI heeft de gebruikslimiet bereikt." Met **Opnieuw proberen** vraag je het nog eens aan je eigen model.

Als een gehoste Machine geen werkende AI heeft, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, staat dat onder **Wacht op jou**. Met **Opnieuw inloggen** open je Je AI. Met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop doorgaan.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het antwoordt sneller dan GPT-6.1 Sol voor dezelfde prijs.

Als je ChatGPT-login verloopt, staat dat onder **Wacht op jou**. Tijdens je werkuren laat je Machine het ook één keer weten via een telefoonmelding, Telegram en e-mail, afhankelijk van je instellingen. Met **Opnieuw inloggen** wordt het werk op de achtergrond hervat. Dit geldt ook voor logins bij andere modellen.

Als The Machine zelf je ChatGPT-login vernieuwt, staat er **Ingelogd gehouden door The Machine**. The Machine vernieuwt de login op tijd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Als er staat dat dit niet werkt of blijft mislukken, blijft je login wel werken en krijgt het team hiervan bericht.

Op een gehoste Machine is een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren staat dit onder **Wacht op jou** en krijg je één e-mail. Zodra de login is verlopen, krijg je één melding en ook die e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, wordt werk op de achtergrond gepauzeerd. Met **Opnieuw inloggen** los je dit in één stap op en wordt het werk meteen hervat.

Een persoonlijk ChatGPT- of Claude-abonnement kan standaard je chats gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de melding.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het denkwerkniveau voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login ondersteunt.

Als er een nieuwere versie verschijnt van een model in je lijst, kan je Machine die aan de keuzelijst toevoegen. Je Machine controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI houdt zijn eigen modellen.

Met meer denkwerk worden moeilijke vragen beter beantwoord, maar het duurt langer en er wordt meer van je abonnement gebruikt. **Ultra denkwerk** schakelt helpers in voor de moeilijkste vragen en gebruikt het meeste tegoed. Een nieuwe Machine begint met **Weinig denkwerk**: goede resultaten voor veel minder van je abonnement. Een wijziging geldt vanaf je volgende bericht.

Wil je dit alleen voor één chat wijzigen? Tik dan op het model of het denkwerkniveau onder het berichtvak. Kies opnieuw de instelling uit Instellingen om de algemene instellingen te volgen.

Controles, je profiel en concepten die vooraf worden klaargezet, houden hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van 5 uur en per week bij een ChatGPT- of Claude-abonnement, zie je hoeveel je hebt gebruikt en wanneer elke limiet wordt vernieuwd. Alleen kijken gebruikt je abonnement niet.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet voor 5 uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Als GPT Astra je hoofdmodel is, gebruikt werk op de achtergrond het nieuwste geschikte Sol-model in je lijst van dezelfde aanbieder. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra die een geschikt model vindt. Tot die tijd, of als je het enige Sol-model verwijdert, blijft werk op de achtergrond je hoofdmodel gebruiken. Astra wordt niet als terugvalmodel op de achtergrond gebruikt. Voor je chats blijft het model dat je hebt gekozen actief.

Met een ChatGPT-login en een versie van OpenClaw ouder dan 2026.11.10 gebruikt werk op de achtergrond GPT-6.1 Sol in plaats van GPT-6.2 Sol, als dat is toegestaan. In die versie hergebruikt GPT-6.2 Sol de gecachte instructies niet en gebruikt het daarom meer van je abonnement.

Voordat een controle begint, filtert een klein model (GPT-6 Luna bij ChatGPT, Haiku bij Claude) nieuwsbrieven, reclame en appmeldingen eruit die duidelijk niets vereisen. Zo gebruiken controles minder van je abonnement. De berichten blijven doorzoekbaar. Berichten van een persoon, een factuur, een beveiligingsmelding of een inlogcode worden altijd gecontroleerd.

## Voordat je een limiet bereikt

Als je ChatGPT-abonnement nog resets heeft, verschijnt er bij To-do's een korte melding zodra werk op de achtergrond langzamer gaat: bij ongeveer 65% van de limiet voor 5 uur of 90% van de weeklimiet. Je ziet hoeveel je hebt gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** zet je de limieten opnieuw in, nadat je dit hebt bevestigd. Met × verberg je de melding tot de limiet wordt vernieuwd. Als je geen resets hebt, verschijnt er geen melding.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd zie je bij To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap van je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Wanneer je een limiet bereikt

Bovenaan het dashboard staat welke limiet je hebt bereikt en wanneer die wordt vernieuwd. Het werk wordt gepauzeerd en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Als je ChatGPT-abonnement resets heeft, zet **Een reset gebruiken** de limieten opnieuw in. Op een gehoste Machine waar Codex niet is ingelogd, opent **Resets inschakelen** in plaats daarvan je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als je de limiet bereikt voordat je voor het eerst kijkt, staat dat bij To-do's. De eerste controle start vanzelf zodra de limiet wordt vernieuwd. Als het tegoed op het account van een API-sleutel op is, voeg je tegoed toe bij de aanbieder. De eerste controle start dan binnen enkele minuten vanzelf. Een API-sleutel zonder leesbare gebruikslimieten, zoals een gratis Gemini-sleutel, wordt als beperkt beschouwd als de aanbieder verzoeken blijft weigeren. Het werk wordt dan tussen pogingen een halfuur gepauzeerd.

De limieten van een sleutel met een gratis abonnement zijn te laag voor je Machine. Wachten helpt niet. Als een sleutel met een gratis abonnement, of een Gemini-sleutel die een korte test niet doorstaat, de limiet bereikt, staat onder **Wacht op jou**: "Je AI-sleutel bereikt steeds de limiet, zoals sleutels met een gratis abonnement." Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI en kun je met **Inbegrepen AI gebruiken** met één druk op de knop overschakelen.

Als je AI-aanbieder je API-sleutel weigert voordat je voor het eerst kijkt, bijvoorbeeld omdat de sleutel is verwijderd, wordt de eerste controle gepauzeerd. Onder **Wacht op jou** staat: "Je API-sleutel werkt niet meer. Voeg een nieuwe sleutel toe of gebruik een andere AI." Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel kunt plakken. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel een korte test doorstaat, start de eerste controle vanzelf.

Voor andere limieten vraagt een gehoste Machine met Inbegrepen AI je één keer wat je wilt doen zodra je de limiet hebt bereikt: "Je ChatGPT-limiet is bereikt. Wil je doorgaan met Inbegrepen AI totdat de limiet wordt vernieuwd?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat op de AI-stap van je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Bovenaan het dashboard staat dan: "Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt vernieuwd." Na de reset neemt je eigen model het vanzelf weer over. Zodra je inbegrepen maandtegoed op is, wordt het werk zoals voorheen gepauzeerd bij de limiet.

Als Inbegrepen AI je hoofdmodel is en je maandtegoed op is, wordt het werk gepauzeerd tot de nieuwe maand. Bovenaan het dashboard staat dat, bijvoorbeeld: "De gebruikslimiet van Inbegrepen AI is bereikt. Wordt op 1 jan. vernieuwd." Schakel vóór die tijd onder **Instellingen**, **Model** over naar je eigen model om door te gaan.

## Met een terugvalmodel

Als je Machine een terugvalmodel heeft bij een ander abonnement of een andere aanbieder, neemt dat het over zodra je een limiet bereikt. Het werk wordt dan niet gepauzeerd. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, wordt het werk weer gepauzeerd.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt voor de rest van The Machine. Op een gehoste Machine wijzig je het op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Gebruik je je eigen computer? Lees dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
