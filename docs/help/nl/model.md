---
title: Model
area: settings
summary: Welk AI-model voor je antwoordt, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft verbruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 3ae29b050dcdb1f1
---
Bij **Instellingen** > **Model** zie je welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

## Inbegrepen AI of je eigen AI

Als dit beschikbaar is voor je gehoste account, kun je bij **AI** kiezen voor **Inbegrepen** of **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor alledaags gebruik: voor concepten wordt GPT-6.1 Terra gebruikt en voor al het andere GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Zolang Inbegrepen actief is, laat een balk zien hoeveel van je gebruik voor deze maand op is en wanneer het wordt gereset.

De balk is vol zodra er voor de rest van de maand te weinig gebruik over is voor het volgende verzoek.

Met Inbegrepen worden minder to-do's vooraf opgesteld. Het tempo is zo ingesteld dat ze nooit je maandlimiet opgebruiken.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Je AI in je account, waar je inlogt. Totdat je een eigen model hebt gekoppeld, blijft Inbegrepen werken. Zodra je maandelijkse gebruik van Inbegrepen op is, verschijnt **Je eigen model koppelen** daar ook. Als je overstapt op Inbegrepen nadat je de limiet van je eigen abonnement hebt bereikt, kan je werk meteen verder. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over nadat het een testbericht heeft beantwoord. Lukt dat niet, dan blijft Inbegrepen actief en staat bij **AI** waarom, bijvoorbeeld: ‘Je AI reageerde niet op tijd.’ of ‘Je AI heeft de gebruikslimiet bereikt.’ Met **Opnieuw proberen** vraag je het nog eens aan je eigen model.

Heeft een gehoste Machine geen werkende AI, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is voltooid, dan staat dat onder **Wacht op jou**. Met **Opnieuw inloggen** open je Je AI. Met **Inbegrepen AI gebruiken** kan je werk met één druk op de knop verder.

Op een gehoste Machine met een ChatGPT-login is het hoofdmodel GPT-6.2 Sol. Dat geeft sneller antwoord dan GPT-6.1 Sol voor dezelfde prijs.

Als je ChatGPT-login verloopt, staat dat onder **Wacht op jou**. Tijdens je werkuren laat je Machine je dat ook één keer weten via een telefoonmelding, Telegram en e-mail, afhankelijk van je instellingen. Met **Opnieuw inloggen** wordt achtergrondwerk hervat. Deze melding geldt ook voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf actief houdt, staat dat bij **Ingelogd gehouden door The Machine**. The Machine verlengt de login op tijd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat het niet actief is of steeds mislukt, dan werkt je login nog steeds en is het team hiervan op de hoogte.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt de login ongeveer vier weken nadat je hebt ingelogd. Drie dagen van tevoren staat dit onder **Wacht op jou** en krijg je één e-mail. Nadat de login is verlopen, krijg je één melding en, als die nog niet is verstuurd, ook die e-mail. Tot je opnieuw inlogt, staat achtergrondwerk stil. Met **Opnieuw inloggen** los je dit in één stap op en wordt het werk meteen hervat.

Een persoonlijk ChatGPT- of Claude-abonnement kan standaard je chats gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je deze regel.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar duurt langer en verbruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpmodellen in voor de moeilijkste vragen en verbruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**. Dat levert goede resultaten op en verbruikt veel minder van je abonnement. Een wijziging geldt vanaf je volgende bericht.

Wil je dit alleen voor één chat wijzigen, tik dan onder het berichtvak op het model of het niveau van het denkwerk. Kies opnieuw de optie Instellingen om de instelling daar te volgen.

Controles, je profiel en concepten die vooraf worden opgesteld, gebruiken hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van vijf uur en per week voor een ChatGPT- of Claude-abonnement, zie je hoeveel ervan is verbruikt en wanneer elke limiet wordt gereset. Je abonnement bekijken verbruikt niets.

## Ruimte voor je eigen chats

Achtergrondwerk laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet van vijf uur. Het controleren van nieuwe berichten gaat door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Achtergrondwerk wordt nooit uitgevoerd met GPT-6 Astra. Met een ChatGPT-login en een oudere versie van OpenClaw dan 2026.11.10 gebruikt het GPT-6.1 Sol, ook als GPT-6.2 Sol je hoofdmodel is. GPT-6.2 hergebruikt daar de gecachte instructies niet en verbruikt daardoor meer van je abonnement. Vanaf OpenClaw 2026.11.10 gebruikt achtergrondwerk weer je hoofdmodel. Voor je chats blijft het model dat je hebt gekozen actief.

Voordat berichten worden gecontroleerd, filtert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, promoties en appmeldingen eruit die duidelijk geen aandacht nodig hebben. Zo verbruiken controles minder van je abonnement. Je kunt die berichten nog steeds doorzoeken. Berichten van mensen, rekeningen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat je een limiet bereikt

Als je ChatGPT-abonnement nog resets heeft, verschijnt er bij To-do's een korte melding zodra achtergrondwerk langzamer gaat: bij ongeveer 65% van de limiet van vijf uur of 90% van de weeklimiet. Je ziet hoeveel er is verbruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je opnieuw met de limieten, nadat je dit hebt bevestigd. Met × verberg je de melding totdat die limiet wordt gereset. Zonder resets verschijnt er geen melding.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd staat bij To-do's en Instellingen **Resets inschakelen**. Dit opent de Codex-stap van je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Als je een limiet bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Als je ChatGPT-abonnement resets heeft, begin je met **Een reset gebruiken** opnieuw met de limieten. Staat Codex niet ingelogd op een gehoste Machine, dan opent **Resets inschakelen** je installatiepagina. In andere gevallen opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als je de limiet bereikt voordat je voor het eerst kijkt, staat dat bij To-do's. De eerste controle begint vanzelf zodra de limiet wordt gereset. Zijn de credits van het account achter een API-sleutel op, voeg dan credits toe bij de aanbieder. De eerste controle begint dan binnen enkele minuten vanzelf. Een API-sleutel waarvan geen gebruikslimieten kunnen worden uitgelezen, zoals een gratis Gemini-sleutel, geldt als beperkt wanneer de aanbieder verzoeken blijft weigeren. Het werk wacht dan telkens een halfuur voordat het opnieuw probeert.

De limieten van een sleutel met een gratis abonnement zijn te laag voor je Machine. Wachten lost dat niet op. Wanneer een sleutel met een gratis abonnement, of een Gemini-sleutel die één korte test niet aankan, de limiet bereikt, staat onder **Wacht op jou**: ‘Je AI-sleutel bereikt steeds de limieten, zoals bij sleutels met een gratis abonnement.’ Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI. Met **Inbegrepen AI gebruiken** stap je met één druk op de knop over.

Voor andere limieten vraagt een gehoste Machine die Inbegrepen AI aanbiedt je na het bereiken van de limiet: ‘Je ChatGPT-limiet is bereikt. Wil je verdergaan met Inbegrepen AI totdat de limiet wordt gereset?’ Met **Inbegrepen AI gebruiken** kan je werk meteen verder. Dezelfde melding staat bij de AI-stap op je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat dan: ‘Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset.’ Na de reset neemt je eigen model vanzelf weer over. Zodra je maandelijkse gebruik van Inbegrepen op is, moet je zoals eerder wachten tot de limiet wordt gereset.

Als Inbegrepen AI je hoofdmodel is en het gebruik voor deze maand op is, wacht het werk tot de nieuwe maand. Bovenaan het dashboard staat dat, bijvoorbeeld: ‘De gebruikslimiet van Inbegrepen AI is bereikt. Wordt gereset op 1 jan.’ Stap over op je eigen model via **Instellingen** > **Model** om eerder verder te gaan.

## Met een terugvalmodel

Als je Machine een terugvalmodel heeft bij een ander abonnement of een andere aanbieder, neemt dat het over zodra een limiet wordt bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat: ‘ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt.’ Als het terugvalmodel niet meer werkt, wordt het werk weer gepauzeerd.

## Het hoofdmodel wijzigen

Het hoofdmodel is het model dat de rest van The Machine gebruikt. Wijzig het op een gehoste Machine via je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Zie je op je eigen computer [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [modellenhandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
