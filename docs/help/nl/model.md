---
title: Model
area: settings
summary: Welk AI-model voor je werkt, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft verbruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 56e0b18fb398fe3f
---
**Instellingen**, **Model** laat zien welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

## Inbegrepen AI of je eigen model

Als je gehoste account dit aanbiedt, kun je bij **AI** kiezen voor **Inbegrepen** of **Je eigen**. Je kunt op elk moment weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: voor concepten wordt GPT-6.1 Terra gebruikt, voor al het andere GPT-6 Luna. Je eigen model gebruikt de krachtigere modellen van je abonnement. Zolang Inbegrepen actief is, laat een balk zien hoeveel van deze maand al is verbruikt en wanneer het gebruik wordt gereset.

De balk is helemaal gevuld zodra er voor de rest van de maand te weinig over is voor het volgende verzoek.

Met Inbegrepen worden minder to-do's vooraf opgesteld. Het gebruik wordt zo verdeeld dat het maandelijkse tegoed niet opraakt.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Je AI in je account, waar je kunt inloggen. Tot je een eigen model hebt gekoppeld, blijft Inbegrepen werken. Zodra het inbegrepen gebruik voor deze maand op is, zie je daar ook **Je eigen model koppelen**. Als je na het bereiken van de limiet van je eigen abonnement overschakelt naar Inbegrepen, kan het werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over als het een testbericht beantwoordt. Lukt dat niet, dan blijft Inbegrepen werken en laat **AI** zien waarom, bijvoorbeeld: "Je AI heeft niet op tijd geantwoord." of "Je AI heeft de gebruikslimiet bereikt." Met **Opnieuw proberen** vraag je het nog een keer aan je eigen model.

Een gehoste Machine zonder werkende AI, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, vermeldt dit onder **Wacht op jou**. **Opnieuw inloggen** opent Je AI en met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop doorgaan.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het geeft sneller antwoord dan GPT-6.1 Sol voor dezelfde prijs.

Als je ChatGPT-login verloopt, zie je dat onder **Wacht op jou**. Tijdens je werkuren laat je Machine je dit ook één keer weten via een telefoonmelding, Telegram en e-mail, afhankelijk van je instellingen. Met **Opnieuw inloggen** gaat het werk op de achtergrond weer door. Dit geldt ook voor logins bij andere modellen.

Als The Machine je ChatGPT-login automatisch vernieuwt, staat er **Ingelogd gehouden door The Machine**. De login wordt vroeg vernieuwd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat dit niet werkt of steeds mislukt, dan blijft je login werken en krijgt het team daar bericht van.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt hij ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je dit onder **Wacht op jou** en krijg je één e-mail. Is de login verlopen, dan krijg je één melding en, als die nog niet is verstuurd, ook die e-mail. Tot je opnieuw inlogt, wordt werk op de achtergrond gepauzeerd. Met **Opnieuw inloggen** los je dit in één stap op en gaat het werk meteen weer verder.

Een persoonlijk ChatGPT- of Claude-abonnement gebruikt je chats mogelijk standaard om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die bij je login beschikbaar zijn.

Meer denkwerk levert betere antwoorden op lastige vragen op, maar duurt langer en verbruikt meer van je abonnement. **Ultra denkwerk** schakelt voor de lastigste vragen extra hulp in en verbruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**. Dat geeft goede resultaten en verbruikt veel minder van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je dit voor één chat wijzigen, tik dan op het model of het niveau van het denkwerk onder het berichtvak. Kies opnieuw de optie van Instellingen om de instellingen te volgen.

Controles, je profiel en concepten die vooraf zijn opgesteld, gebruiken hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van ChatGPT- of Claude-abonnementen voor 5 uur en per week, zie je hoeveel er is verbruikt en wanneer elke limiet wordt gereset. Alleen kijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet voor 5 uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Werk op de achtergrond wordt nooit uitgevoerd met GPT-6 Astra. Met een ChatGPT-login en een oudere versie van OpenClaw dan 2026.11.10 wordt GPT-6.1 Sol gebruikt, ook als GPT-6.2 Sol je hoofdmodel is. GPT-6.2 hergebruikt daar namelijk de instructies uit de cache niet, waardoor het meer van je abonnement verbruikt. Vanaf OpenClaw 2026.11.10 gebruikt werk op de achtergrond weer je hoofdmodel. Voor je chats blijft het model dat je hebt gekozen actief.

Voordat er iets wordt gecontroleerd, filtert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, aanbiedingen en meldingen van apps eruit die duidelijk geen actie nodig hebben. Zo verbruiken controles minder van je abonnement. Je kunt deze berichten nog steeds doorzoeken. Berichten van personen, rekeningen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als je ChatGPT-abonnement nog resets heeft, laat To-do's een korte melding zien zodra werk op de achtergrond wordt vertraagd: bij ongeveer 65% van de limiet voor 5 uur of 90% van de weeklimiet. Je ziet hoeveel er is verbruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je opnieuw aan de limieten, nadat je dit hebt bevestigd. Met × verberg je de melding tot die limiet wordt gereset. Zonder resets verschijnt er geen melding.

Op een gehoste Machine kan je Machine resets zien en gebruiken zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd tonen To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap op je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wordt gepauzeerd en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets, dan begint **Een reset gebruiken** opnieuw aan de limieten. Op een gehoste Machine zonder ingelogde Codex opent **Resets inschakelen** in plaats daarvan je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet is bereikt voordat je voor het eerst hebt gekeken, laat To-do's dit weten. De eerste controle start vanzelf zodra de limiet wordt gereset. Is het tegoed van een account met een API-sleutel op, vul het dan aan bij je aanbieder. De eerste controle start dan binnen enkele minuten vanzelf. Een API-sleutel zonder gebruikslimieten die je kunt uitlezen, zoals een gratis Gemini-sleutel, wordt als beperkt beschouwd als de aanbieder de sleutel steeds weigert. Het werk wordt dan tussen pogingen een halfuur gepauzeerd.

De limieten van een sleutel voor een gratis abonnement zijn te laag voor je Machine. Wachten helpt dan niet. Als een sleutel voor een gratis abonnement, of een Gemini-sleutel die een korte test niet aankan, de limiet bereikt, staat er onder **Wacht op jou**: "Je AI-sleutel bereikt steeds de limieten, zoals bij sleutels voor gratis abonnementen." Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI en schakel je met **Inbegrepen AI gebruiken** met één druk op de knop over.

Als je AI-aanbieder je API-sleutel weigert voordat je voor het eerst hebt gekeken, bijvoorbeeld omdat de sleutel is verwijderd, wordt de eerste controle uitgesteld. Onder **Wacht op jou** staat: "Je API-sleutel werkt niet meer. Voeg een nieuwe sleutel toe of gebruik een andere AI." Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel kunt plakken. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel een korte test doorstaat, start de eerste controle vanzelf.

Bij andere limieten vraagt een gehoste Machine die Inbegrepen AI aanbiedt je het volgende zodra de limiet is bereikt: "Je ChatGPT-limiet is bereikt. Wil je tot de reset doorgaan met Inbegrepen AI?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat op de AI-stap van je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat bijvoorbeeld: "Inbegrepen AI wordt gebruikt tot je ChatGPT-limiet om 18:30 wordt gereset." Na de reset neemt je eigen model het vanzelf weer over. Is het inbegrepen gebruik voor deze maand op, dan wordt het werk zoals voorheen gepauzeerd zodra de limiet is bereikt.

Als Inbegrepen AI je hoofdmodel is en het maandelijkse gebruik op is, wordt het werk gepauzeerd tot de nieuwe maand. Bovenaan het dashboard staat dit, bijvoorbeeld: "De gebruikslimiet voor Inbegrepen AI is bereikt. Wordt gereset op 1 jan." Schakel over naar je eigen model via Instellingen, **Model** om eerder verder te gaan.

## Met een terugvalmodel

Als je Machine een terugvalmodel heeft bij een ander abonnement of een andere aanbieder, neemt dat model het over zodra een limiet is bereikt en wordt er niets gepauzeerd. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, worden de pauzes weer ingesteld.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt voor de rest van The Machine. Wijzig het op een gehoste Machine via je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Gebruik je je eigen computer, bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
