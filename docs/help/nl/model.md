---
title: Model
area: settings
summary: Welk AI-model voor je antwoordt, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft verbruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 2ce0bdc7b0378a25
---
In **Instellingen** zie je bij **Model** welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

## Inbegrepen AI of je eigen model

Als je gehoste account dit aanbiedt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: voor concepten GPT-6.1 Terra en voor al het andere GPT-6 Luna. Je eigen model gebruikt de krachtigere modellen van je abonnement. Zolang Inbegrepen actief is, laat een balk zien hoeveel van deze maand al is verbruikt en wanneer je gebruik wordt gereset.

De balk is vol zodra er voor de rest van de maand te weinig gebruik over is voor de volgende aanvraag.

Met Inbegrepen worden minder to-do's vooraf klaargezet. Het gebruik wordt zo verdeeld dat je maandlimiet niet opraakt.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** ga je naar Je AI in je account, waar je kunt inloggen. Tot je een eigen model hebt gekoppeld, blijft Inbegrepen werken. Zodra het inbegrepen gebruik voor deze maand op is, zie je daar ook **Je eigen model koppelen**. Als je na het bereiken van de limiet van je eigen abonnement overschakelt naar Inbegrepen, kan je werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over als het een testbericht beantwoordt. Lukt dat niet, dan blijft Inbegrepen actief en staat bij **AI** waarom, bijvoorbeeld: "Je AI antwoordde niet op tijd." of "Je AI heeft de gebruikslimiet bereikt." Met **Opnieuw proberen** probeer je het nog eens met je eigen model.

Als een gehoste Machine geen werkende AI heeft, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, staat dat bij **Wacht op jou**. Met **Opnieuw inloggen** ga je naar Je AI. Met **Inbegrepen AI gebruiken** kan je werk met één druk op de knop doorgaan.

Op een gehoste Machine is GPT-6.2 Sol het hoofdmodel als je bent ingelogd met ChatGPT. Het antwoordt sneller dan GPT-6.1 Sol voor dezelfde prijs.

Als je ChatGPT-login verloopt, staat dat bij **Wacht op jou**. Tijdens je werkuren laat je Machine het je ook één keer weten via een melding op je telefoon, Telegram en e-mail, afhankelijk van je instellingen. Met **Opnieuw inloggen** wordt achtergrondwerk hervat. Dit geldt ook voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. De login wordt vroeg vernieuwd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat dit niet lukt of steeds mislukt, dan blijft je login werken en krijgt het team hiervan bericht.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren staat dit bij **Wacht op jou** en krijg je één e-mail. Zodra de login is verlopen, krijg je één melding en ook die e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, wordt achtergrondwerk gepauzeerd. Met **Opnieuw inloggen** los je dit in één stap op, waarna het werk meteen wordt hervat.

Een persoonlijk ChatGPT- of Claude-abonnement kan standaard je chats gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je deze melding.

## Model en denkwerk voor chats

Kies bij **Chats** het model en het niveau van denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar gaat langzamer en verbruikt meer van je abonnement. **Ultra denkwerk** schakelt hulp in voor de moeilijkste vragen en verbruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**. Dat levert goede resultaten op en verbruikt veel minder van je abonnement. Een wijziging geldt vanaf je volgende bericht.

Wil je dit voor één chat wijzigen? Tik dan onder het berichtvak op het model of het niveau van denkwerk. Kies opnieuw de optie Instellingen om de instellingen te volgen.

Controles, je profiel en concepten die vooraf worden klaargezet, gebruiken hun eigen model.

## Limieten

Heeft je abonnement gebruikslimieten, zoals de limieten per 5 uur en per week van een ChatGPT- of Claude-abonnement? Dan zie je hoeveel je hebt verbruikt en wanneer elke limiet wordt gereset. Alleen kijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondwerk laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet per 5 uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Achtergrondwerk wordt nooit uitgevoerd met GPT-6 Astra. Als je bent ingelogd met ChatGPT en OpenClaw ouder is dan 2026.11.10, gebruikt het GPT-6.1 Sol, ook als GPT-6.2 Sol je hoofdmodel is. GPT-6.2 gebruikt daar namelijk de opgeslagen instructies niet opnieuw, waardoor het meer van je abonnement verbruikt. Vanaf OpenClaw 2026.11.10 gebruikt achtergrondwerk weer je hoofdmodel. Voor je chats blijft het model dat je hebt gekozen actief.

Voor een controle zet een kleiner model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, aanbiedingen en appmeldingen apart die duidelijk geen aandacht nodig hebben. Zo verbruikt een controle minder van je abonnement. Deze berichten blijven doorzoekbaar. Berichten van personen, rekeningen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Heeft je ChatGPT-abonnement nog resets over? Dan verschijnt er bij To-do's een korte melding zodra achtergrondwerk langzamer wordt: bij ongeveer 65% van de limiet per 5 uur of 90% van de weeklimiet. Je ziet hoeveel je hebt verbruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je opnieuw aan de limieten, nadat je dit hebt bevestigd. Met × verberg je de melding tot die limiet wordt gereset. Als je geen resets over hebt, verschijnt er niets nieuws.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra je op je Machine bij Codex bent ingelogd met hetzelfde ChatGPT-account. Tot die tijd staat bij To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap van je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Als een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wordt gepauzeerd en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets? Met **Een reset gebruiken** begin je opnieuw aan de limieten. Op een gehoste Machine waarop je niet bent ingelogd bij Codex, opent **Resets inschakelen** in plaats daarvan je installatiepagina. In alle andere gevallen opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet wordt bereikt voordat je voor het eerst kijkt, staat dat bij To-do's. Zodra de limiet wordt gereset, begint die eerste controle vanzelf. Als het tegoed van een API-sleutel op is, vul je het aan bij je aanbieder. Daarna begint de eerste controle binnen enkele minuten vanzelf. Een API-sleutel zonder uitleesbare gebruikslimieten, zoals een gratis Gemini-sleutel, wordt als beperkt beschouwd als de aanbieder de sleutel steeds weigert. Het werk wordt dan tussen pogingen een halfuur gepauzeerd.

Een gehoste Machine die Inbegrepen AI aanbiedt, vraagt je zodra de limiet is bereikt: "Je ChatGPT-limiet is bereikt. Wil je doorgaan met Inbegrepen AI tot de limiet wordt gereset?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat ook bij de AI-stap op je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Bovenaan het dashboard staat bijvoorbeeld: "Inbegrepen AI wordt gebruikt tot je ChatGPT-limiet om 18:30 wordt gereset." Na de reset neemt je eigen model het vanzelf weer over. Zodra het inbegrepen gebruik van deze maand op is, wordt het werk weer gepauzeerd zoals eerder.

Als Inbegrepen AI je hoofdmodel is en het gebruik voor deze maand op is, wordt het werk gepauzeerd tot de nieuwe maand. Bovenaan het dashboard staat dat, bijvoorbeeld: "De gebruikslimiet van Inbegrepen AI is bereikt. Wordt gereset op 1 januari." Je kunt vóór die tijd doorgaan door bij **Instellingen** en **Model** over te schakelen naar je eigen model.

## Met een terugvalmodel

Als je Machine een terugvalmodel heeft dat bij een ander abonnement of een andere aanbieder hoort, neemt dat model het over wanneer een limiet wordt bereikt. Het werk wordt dan niet gepauzeerd. Bovenaan het dashboard staat: "De ChatGPT-limiet is bereikt. Je terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, wordt het werk weer gepauzeerd.

## Het hoofdmodel wijzigen

Het hoofdmodel is het model dat de rest van The Machine gebruikt. Wijzig het op een gehoste Machine op je installatiepagina, onder Je AI, of met **Login wijzigen** bij **AI**. Zie voor je eigen computer [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [modellenhandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
