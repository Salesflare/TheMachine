---
title: Model
area: settings
summary: Welk AI-model voor je werkt, hoeveel denkwerk het gebruikt en hoeveel van de limieten van je abonnement al zijn verbruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: de5e77a04b52f393
---
**Instellingen**, **Model** laat zien welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT die aan je Machine is gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Lees [Wisselen van AI of er een toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als dit beschikbaar is voor je gehoste account, kun je met **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: voor concepten wordt GPT-6.1 Terra gebruikt en voor al het andere GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Zolang Inbegrepen actief is, laat een balk zien hoeveel van deze maand al is verbruikt en wanneer het tegoed wordt vernieuwd.

De balk is helemaal vol zodra er voor de rest van de maand te weinig over is voor het volgende verzoek.

Met Inbegrepen worden minder to-do's vooraf klaargezet, zodat je maandtegoed nooit opraakt.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. **Je eigen model koppelen** opent Je AI in je account, waar je kunt inloggen. Totdat je een eigen AI hebt gekoppeld, blijft Inbegrepen werken. Als het inbegrepen maandtegoed op is, verschijnt ook daar **Je eigen model koppelen**. Schakel je over op Inbegrepen nadat de limiet van je eigen abonnement is bereikt, dan kan het werk meteen doorgaan: de limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen AI wordt pas gebruikt zodra die antwoord geeft op een testbericht. Lukt dat niet, dan blijft Inbegrepen actief en laat **AI** zien waarom, bijvoorbeeld: "Je AI heeft niet op tijd geantwoord." of "Je AI heeft de gebruikslimiet bereikt." Met **Opnieuw proberen** vraag je het nog een keer aan je eigen AI.

Heeft een gehoste Machine geen werkende AI, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, dan staat dat bij **Wacht op jou**. **Opnieuw inloggen** opent Je AI. Met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop doorgaan.

Op een gehoste Machine is GPT-6.2 Sol het hoofdmodel als je met ChatGPT bent ingelogd. Het geeft sneller antwoord dan GPT-6.1 Sol voor dezelfde prijs.

Als je ChatGPT-login verloopt, staat dat bij **Wacht op jou**. Tijdens je werkuren laat je Machine het je ook één keer weten via een telefoonmelding, Telegram en e-mail, afhankelijk van je instellingen. Met **Opnieuw inloggen** wordt werk op de achtergrond hervat. Deze melding geldt ook voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat dat bij **Ingelogd gehouden door The Machine**. Je login wordt op een rustig moment en op tijd vernieuwd, nooit terwijl er iets actief is. Staat er dat het niet lukt of steeds mislukt, dan werkt je login nog steeds en krijgt het team een melding.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren staat dat bij **Wacht op jou** en krijg je één e-mail. Zodra de login is verlopen, krijg je één melding en ook die e-mail als je die nog niet hebt ontvangen. Tot je weer inlogt, wacht werk op de achtergrond. Met **Opnieuw inloggen** los je dit in één stap op en wordt het werk meteen hervat.

Een persoonlijk ChatGPT- of Claude-abonnement kan standaard chats gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Als er een nieuwere versie verschijnt van een model in je lijst, kan je Machine die aan de keuzelijst toevoegen. Je Machine controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI houdt zijn eigen modellen.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar duurt langer en gebruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpmodellen in voor de moeilijkste vragen en gebruikt het meeste. Een nieuwe Machine begint met **Weinig denkwerk**: goede resultaten die veel minder van je abonnement gebruiken. Een wijziging geldt vanaf je volgende bericht.

Tik op het model of het niveau van denkwerk onder het berichtveld om dit voor één chat te wijzigen. Kies opnieuw de optie uit Instellingen om de instellingen te volgen.

Controles, je profiel en concepten die vooraf zijn klaargezet, houden hun eigen model.

## Limieten

Heeft je abonnement gebruikslimieten, zoals de limieten per 5 uur en per week van een ChatGPT- of Claude-abonnement, dan zie je hoeveel er is verbruikt en wanneer elke limiet wordt vernieuwd. Alleen kijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet voor 5 uur. Controles op nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Is GPT Astra je hoofdmodel, dan gebruikt werk op de achtergrond het nieuwste geschikte Sol-model in je lijst van dezelfde aanbieder. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra die een geschikt model vindt. Tot die tijd, of als je het enige Sol-model verwijdert, blijft werk op de achtergrond je hoofdmodel gebruiken. Astra wordt niet als terugvalmodel op de achtergrond gebruikt. Voor je chats blijft het model dat je hebt gekozen actief.

Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruikt werk op de achtergrond GPT-6.1 Sol in plaats van GPT-6.2 Sol, als dat is toegestaan. In die versie hergebruikt GPT-6.2 Sol de opgeslagen instructies niet, waardoor het meer van je abonnement gebruikt.

Voordat een controle begint, filtert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, reclame en appmeldingen eruit die duidelijk geen aandacht nodig hebben. Zo gebruiken controles minder van je abonnement. Je kunt ze nog steeds doorzoeken. Berichten van personen, facturen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Heeft je ChatGPT-abonnement nog resets over, dan verschijnt er bij To-do's een korte melding zodra werk op de achtergrond langzamer gaat: bij ongeveer 65% van de limiet voor 5 uur of 90% van de weeklimiet. Je ziet hoeveel er is verbruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** worden de limieten opnieuw ingesteld nadat je dit bevestigt. Met × verberg je de melding totdat die limiet wordt vernieuwd. Zonder resets verschijnt er geen melding.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd met hetzelfde ChatGPT-account. Tot die tijd staat bij To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap op je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt vernieuwd. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets, dan stelt **Een reset gebruiken** de limieten opnieuw in. Is Codex niet ingelogd op een gehoste Machine, dan opent **Resets inschakelen** je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Wordt de limiet bereikt voordat je voor het eerst hebt gekeken, dan staat dat bij To-do's. De eerste controle begint vanzelf zodra de limiet wordt vernieuwd. Zijn de tegoeden op van een account met een API-sleutel, voeg dan tegoed toe bij je aanbieder. De eerste controle begint dan binnen enkele minuten vanzelf. Een API-sleutel waarvoor geen gebruikslimieten kunnen worden uitgelezen, zoals een gratis Gemini-sleutel, geldt als beperkt als de aanbieder hem blijft weigeren. Het werk wacht dan telkens een halfuur voordat het opnieuw probeert.

De limieten van een sleutel met een gratis abonnement zijn te laag voor je Machine. Wachten helpt dan niet. Als een sleutel met een gratis abonnement, of een Gemini-sleutel die een korte test niet aankan, de limiet bereikt, staat bij **Wacht op jou**: "Je AI-sleutel loopt steeds tegen limieten aan, zoals sleutels met een gratis abonnement." Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over.

Als je AI niet op tijd antwoordt op de korte test, of als OpenClaw nog opstart, staat bij To-do's: "Je AI heeft nog niet geantwoord. Over een paar minuten wordt het opnieuw geprobeerd." Je hoeft niets te doen: de test wordt vanzelf opnieuw uitgevoerd.

Als je AI-aanbieder je API-sleutel of facturering weigert voordat je voor het eerst hebt gekeken, bijvoorbeeld omdat de sleutel is verwijderd, wacht de eerste controle. Bij **Wacht op jou** staat: "Je API-sleutel werkt niet meer. Controleer je tegoed, voeg een nieuwe sleutel toe of gebruik een andere AI."

Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel kunt plakken. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel antwoord geeft op een korte test, begint de eerste controle vanzelf.

Bij andere limieten vraagt een gehoste Machine die Inbegrepen AI aanbiedt het volgende zodra de limiet is bereikt: "Je ChatGPT-limiet is bereikt. Doorgaan met Inbegrepen AI totdat de limiet wordt vernieuwd?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat ook bij de AI-stap op je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat dan: "Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt vernieuwd." Na de reset neemt je eigen model het vanzelf weer over. Zodra het inbegrepen maandtegoed op is, moet je weer wachten tot de limiet wordt vernieuwd.

Als Inbegrepen AI je hoofdmodel is en het maandtegoed op is, wacht het werk tot de nieuwe maand. Bovenaan het dashboard staat dat, bijvoorbeeld: "De gebruikslimiet van Inbegrepen AI is bereikt. Wordt op 1 jan vernieuwd." Schakel vóór die tijd onder Instellingen, **Model** over op je eigen model om door te gaan.

## Met een terugvalmodel

Heeft je Machine een terugvalmodel bij een ander abonnement of een andere aanbieder, dan neemt dat het over zodra een limiet is bereikt en hoeft niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt. Je terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, worden de pauzes weer ingeschakeld.

Als de AI-dienst voor een to-do overbelast is of tijdelijk niet reageert, gaat de to-do verder met een werkend terugvalmodel dat je hebt ingesteld, zelfs als er al hulpmiddelen worden gebruikt. Zonder werkend terugvalmodel wacht de to-do en probeert die het maximaal zes uur opnieuw. Nieuwe to-do's beginnen nog steeds met je gebruikelijke model.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt voor de rest van The Machine gebruikt. Wijzig het op een gehoste Machine op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Lees op je eigen computer meer over [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
