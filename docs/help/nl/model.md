---
title: Model
area: settings
summary: Welk AI-model je antwoorden geeft, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 9cff4d9ebc0e5d1a
---
**Instellingen**, **Model** laat zien welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT dat aan je Machine is gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Bekijk [Wisselen van AI of een AI toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als je gehoste account dit ondersteunt, kun je bij **AI** kiezen voor **Inbegrepen** of **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: voor concepten wordt GPT-6.1 Terra gebruikt en voor al het andere GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Als Inbegrepen actief is, laat een balk zien hoeveel van deze maand al is verbruikt en wanneer de limiet wordt gereset.

De balk is helemaal gevuld zodra er voor de rest van de maand niet genoeg over is voor het volgende verzoek.

Met Inbegrepen worden minder to-do's vooraf als concept klaargezet. Zo wordt de maandlimiet nooit overschreden.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Je AI in je account, waar je kunt inloggen. Tot je een eigen model hebt gekoppeld, blijft Inbegrepen werken. Is het inbegrepen gebruik voor deze maand op, dan verschijnt **Je eigen model koppelen** ook daar. Wissel je naar Inbegrepen nadat je de limiet van je eigen abonnement hebt bereikt, dan kan je werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over nadat het een testbericht heeft beantwoord. Lukt dat niet, dan blijft Inbegrepen actief en geeft **AI** aan waarom, bijvoorbeeld: "Je AI heeft niet op tijd geantwoord." of "Je AI heeft de gebruikslimiet bereikt." Met **Opnieuw proberen** wordt je eigen model opnieuw geprobeerd.

Heeft een gehoste Machine geen werkende AI, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, dan staat dat bovenaan **To-do's**. Met **Opnieuw inloggen** open je Je AI. Met **Inbegrepen AI gebruiken** kan je werk met één druk op de knop doorgaan.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het geeft sneller antwoord dan GPT-6.1 Sol, voor dezelfde prijs.

Als je ChatGPT-login verloopt, verschijnt **Wacht op jou**. Tijdens werkuren laat je Machine je dat ook één keer weten via een melding op je telefoon, Telegram en e-mail, afhankelijk van je instellingen. Met **Opnieuw inloggen** gaat het werk op de achtergrond weer verder. Dezelfde melding geldt voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. Hij vernieuwt de login op tijd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat dit niet werkt of steeds mislukt, dan blijft je login werken en krijgt het team hiervan bericht.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren verschijnt **Wacht op jou** en krijg je één e-mail. Als de login is verlopen, krijg je één melding en ook die e-mail als je die nog niet hebt ontvangen. Tot je opnieuw inlogt, wacht het werk op de achtergrond. Met **Opnieuw inloggen** los je dit in één stap op, waarna het werk meteen weer verdergaat.

Met een persoonlijk ChatGPT- of Claude-abonnement kunnen je chats standaard worden gebruikt om AI te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de melding.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Als er een nieuwere versie verschijnt van een model in je lijst, kan je Machine die aan de keuzelijst toevoegen. Hij controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI houdt zijn eigen modellen.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar duurt langer en gebruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpen in voor de moeilijkste vragen en gebruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**: goede resultaten die veel minder van je abonnement gebruiken. Een wijziging geldt vanaf je volgende bericht.

Wil je dit alleen voor één chat wijzigen, tik dan onder het berichtenvak op het model of het niveau van het denkwerk. Kies opnieuw de optie Instellingen om de instelling daar te volgen.

Controles, je profiel en vooraf klaargezette concepten houden hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van vijf uur en een week bij een ChatGPT- of Claude-abonnement, zie je hoeveel ervan is gebruikt en wanneer elke limiet wordt gereset. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet voor vijf uur. Het controleren van nieuwe berichten gaat door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de weeklimiet per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Is GPT Astra je hoofdmodel, dan gebruikt werk op de achtergrond de nieuwste geschikte Sol uit je lijst van dezelfde aanbieder. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra hij een geschikt model vindt. Tot die tijd, of als je de enige Sol verwijdert, blijft werk op de achtergrond je hoofdmodel gebruiken. Astra wordt niet als terugvalmodel voor werk op de achtergrond gebruikt. Voor je chats blijft het model dat je hebt gekozen actief.

Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruikt werk op de achtergrond GPT-6.1 Sol in plaats van GPT-6.2 Sol, als dat is toegestaan. In die versie hergebruikt GPT-6.2 Sol de gecachte instructies niet en gebruikt het dus meer van je abonnement.

Voor een controle filtert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, aanbiedingen en appmeldingen eruit die duidelijk niets nodig hebben. Zo gebruiken controles minder van je abonnement. De berichten blijven doorzoekbaar. Berichten van mensen, rekeningen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Heeft je ChatGPT-abonnement nog resets over, dan toont To-do's één korte melding zodra werk op de achtergrond langzamer gaat: bij ongeveer 65% van de limiet voor vijf uur of 90% van de weeklimiet. Je ziet hoeveel er is gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je de limieten opnieuw, nadat je dit hebt bevestigd. Met × verberg je de melding tot de limiet is gereset. Zonder resets verschijnt er geen melding.

Op een gehoste Machine kan je Machine resets zien en gebruiken zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd tonen To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap op je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets, dan begin je met **Een reset gebruiken** opnieuw. Op een gehoste Machine waarop Codex niet is ingelogd, opent **Resets inschakelen** in plaats daarvan je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Wordt de limiet bereikt voordat je de eerste scan hebt bekeken, dan meldt To-do's dat. De eerste scan start vanzelf zodra de limiet is gereset. Is het tegoed op van een account met een API-sleutel, vul dan tegoed aan bij je aanbieder. De eerste scan start vervolgens binnen enkele minuten vanzelf. Een API-sleutel waarvan geen gebruikslimieten kunnen worden uitgelezen, zoals een gratis Gemini-sleutel, geldt als beperkt wanneer de aanbieder hem steeds weigert. Het werk wacht dan telkens een halfuur voordat het opnieuw probeert.

De limieten van een gratis API-sleutel zijn te laag voor je Machine. Wachten lost dat niet op. Als een gratis API-sleutel, of een Gemini-sleutel die één korte test niet aankan, de limiet bereikt, meldt **Wacht op jou**: "Je AI-sleutel loopt steeds tegen de limieten aan, zoals gratis sleutels." Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over.

Reageert je AI niet op tijd op de korte test, of is OpenClaw nog aan het opstarten, dan meldt To-do's: "Je AI heeft nog niet geantwoord. Over een paar minuten wordt het opnieuw geprobeerd." Je hoeft niets te doen. De test wordt vanzelf opnieuw uitgevoerd.

Weigert je AI-aanbieder je API-sleutel of de facturering voordat je de eerste scan hebt bekeken, bijvoorbeeld omdat de sleutel is verwijderd, dan wacht de eerste scan. **Wacht op jou** meldt: "Je API-sleutel werkt niet meer. Controleer het tegoed, voeg een nieuwe sleutel toe of gebruik een andere AI."

Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel kunt plakken. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel de korte test beantwoordt, start de eerste scan vanzelf.

Voor andere limieten vraagt een gehoste Machine met Inbegrepen AI, zodra de limiet is bereikt: "Je ChatGPT-limiet is bereikt. Doorgaan met Inbegrepen AI tot de limiet is gereset?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat op de AI-stap van je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat dan: "Inbegrepen AI wordt gebruikt tot je ChatGPT-limiet om 18:30 wordt gereset." Na de reset neemt je eigen model vanzelf weer over. Is het inbegrepen gebruik voor deze maand op, dan moet je zoals voorheen wachten tot de limiet is gereset.

Is Inbegrepen AI je hoofdmodel en is het maandelijkse gebruik op, dan wacht het werk tot de nieuwe maand. Bovenaan het dashboard staat dat, bijvoorbeeld: "De gebruikslimiet van Inbegrepen AI is bereikt. Wordt op 1 jan. gereset." Wissel via **Instellingen**, **Model** naar je eigen model om eerder verder te gaan.

## Met een terugvalmodel

Heeft je Machine een terugvalmodel bij een ander abonnement of een andere aanbieder, dan neemt dat het over zodra een limiet is bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt. Je terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, worden de pauzes weer ingeschakeld.

Als de AI-dienst voor een to-do overbelast is of tijdelijk niet reageert, gaat de to-do verder met een werkend terugvalmodel dat je hebt ingesteld, ook als er al hulpmiddelen worden gebruikt. Zonder werkend terugvalmodel wacht de to-do en probeert hij het maximaal zes uur opnieuw. Nieuwe to-do's starten nog steeds met je gebruikelijke model.

## Het hoofdmodel wijzigen

De rest van The Machine gebruikt het hoofdmodel. Wijzig dit op een gehoste Machine op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Gebruik je je eigen computer, bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [modellenhandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
