---
title: Model
area: settings
summary: Welk AI-model voor je antwoordt, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 35f8614d48350083
---
Onder **Instellingen** > **Model** zie je welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT die aan je Machine is gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Zie [Wisselen van AI of een AI toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als je gehoste account dit ondersteunt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: concepten worden gemaakt met GPT-6.1 Terra en al het overige met GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Zolang Inbegrepen actief is, laat een balk zien hoeveel je deze maand hebt gebruikt en wanneer je gebruik wordt gereset.

De balk is vol zodra er te weinig van de maand over is voor de volgende aanvraag.

Met Inbegrepen worden minder to-do's vooraf opgesteld, zodat je maandlimiet nooit opraakt.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Je AI in je account, waar je inlogt. Totdat je een eigen model hebt gekoppeld, blijft Inbegrepen werken. Als je maandelijkse gebruikslimiet van Inbegrepen op is, verschijnt **Je eigen model koppelen** daar ook. Als je na het bereiken van de limiet van je eigen abonnement overschakelt naar Inbegrepen, kan het werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over nadat het een testbericht heeft beantwoord. Lukt dat niet, dan blijft Inbegrepen actief en laat **AI** zien waarom, bijvoorbeeld: ‘Je AI heeft niet op tijd geantwoord.’ of ‘Je AI heeft de gebruikslimiet bereikt.’ Met **Opnieuw proberen** vraag je het nog eens aan je eigen model.

Als een gehoste Machine geen werkende AI heeft, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, zie je dat onder **Wacht op jou**. Met **Opnieuw inloggen** open je Je AI, en met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop doorgaan.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het antwoordt sneller dan GPT-6.1 Sol voor dezelfde prijs.

Als je ChatGPT-login verloopt, zie je dat onder **Wacht op jou**. Tijdens je werkuren laat je Machine je dat ook één keer weten via een telefoonmelding, Telegram en e-mail, afhankelijk van je instellingen. Met **Opnieuw inloggen** wordt het werk op de achtergrond hervat. Deze melding geldt ook voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. Hij vernieuwt de login vroeg, op een rustig moment, en nooit terwijl er iets wordt uitgevoerd. Als er staat dat dit niet werkt of steeds mislukt, blijft je login wel werken en wordt het team hiervan op de hoogte gebracht.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt de login ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je dit onder **Wacht op jou** en krijg je één e-mail. Zodra de login is verlopen, krijg je één melding en ook die e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, ligt het werk op de achtergrond stil. Met **Opnieuw inloggen** los je dit in één stap op en wordt het werk meteen hervat.

Een persoonlijk ChatGPT- of Claude-abonnement kan je chats standaard gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die beschikbaar zijn voor je login.

Als er een nieuwere versie uitkomt van een model in je lijst, kan je Machine die aan de keuzelijst toevoegen. Hij controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI houdt zijn eigen modellen.

Meer denkwerk zorgt voor betere antwoorden op moeilijke vragen, maar duurt langer en gebruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpmodellen in voor de moeilijkste vragen en gebruikt het meeste. Een nieuwe Machine begint met **Weinig denkwerk**. Zo krijg je goede resultaten en gebruik je veel minder van je abonnement. Een wijziging geldt vanaf je volgende bericht.

Wil je dit alleen voor één chat aanpassen? Tik dan op het model of het niveau van het denkwerk onder het berichtvak. Kies opnieuw de optie Instellingen om de instellingen te volgen.

Controles, je profiel en concepten die vooraf zijn opgesteld, houden hun eigen model.

## Limieten

Heeft je abonnement gebruikslimieten, zoals de limieten van vijf uur en per week bij een ChatGPT- of Claude-abonnement? Dan zie je hoeveel je hebt gebruikt en wanneer elke limiet wordt gereset. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het wordt onderbroken bij ongeveer 65% van de limiet van vijf uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit onderbroken.

Als GPT Astra je hoofdmodel is, gebruikt werk op de achtergrond het nieuwste geschikte Sol-model van dezelfde aanbieder in je lijst. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra hij een geschikt model vindt. Tot die tijd, of als je het enige Sol-model verwijdert, blijft werk op de achtergrond je hoofdmodel gebruiken. Astra wordt niet als terugvalmodel voor achtergrondwerk gebruikt. Voor je chats blijft het model dat je hebt gekozen actief.

Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruikt werk op de achtergrond GPT-6.1 Sol in plaats van GPT-6.2 Sol, als dat is toegestaan. In die versie gebruikt GPT-6.2 Sol de opgeslagen instructies niet opnieuw en verbruikt het dus meer van je abonnement.

Voordat een controle wordt uitgevoerd, filtert een klein model (GPT-6 Luna bij ChatGPT, Haiku bij Claude) nieuwsbrieven, reclame en appmeldingen eruit waarvan duidelijk is dat ze geen actie vereisen. Zo verbruiken controles minder van je abonnement. De berichten blijven doorzoekbaar. Berichten van mensen, facturen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als je ChatGPT-abonnement nog resets over heeft, verschijnt er bij To-do's een korte melding zodra werk op de achtergrond wordt afgeremd: bij ongeveer 65% van de limiet van vijf uur of 90% van de weeklimiet. Je ziet hoeveel je hebt gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je opnieuw aan de limieten nadat je dit hebt bevestigd. Met × verberg je de melding totdat de limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd met hetzelfde ChatGPT-account. Tot die tijd zie je bij To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap op je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Als een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets, dan begin je met **Een reset gebruiken** opnieuw aan de limieten. Op een gehoste Machine waarop Codex niet is ingelogd, opent **Resets inschakelen** in plaats daarvan je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet al is bereikt voordat je voor het eerst kijkt, zie je dat bij To-do's. De eerste controle wordt vanzelf uitgevoerd zodra de limiet is gereset. Zijn de tegoeden van een account met een API-sleutel op, voeg dan tegoed toe bij je aanbieder. De eerste controle wordt dan binnen enkele minuten vanzelf uitgevoerd. Een API-sleutel waarvan de gebruikslimieten niet kunnen worden uitgelezen, zoals een gratis Gemini-sleutel, wordt als beperkt beschouwd als de aanbieder de sleutel blijft weigeren. Het werk wacht dan een halfuur tussen pogingen.

De limieten van een sleutel voor een gratis abonnement zijn te laag voor je Machine. Wachten helpt niet. Als een sleutel voor een gratis abonnement, of een Gemini-sleutel die een korte test niet aankan, de limiet bereikt, zie je onder **Wacht op jou**: ‘Je AI-sleutel bereikt steeds de limieten, zoals sleutels voor gratis abonnementen.’ Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI, en met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over.

Als je AI-aanbieder je API-sleutel weigert voordat de eerste controle is uitgevoerd, bijvoorbeeld omdat de sleutel is verwijderd, blijft de eerste controle wachten. Onder **Wacht op jou** staat: ‘Je API-sleutel werkt niet meer. Voeg een nieuwe sleutel toe of gebruik een andere AI.’ Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel kunt plakken. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel een korte test beantwoordt, wordt de eerste controle vanzelf uitgevoerd.

Voor andere limieten vraagt een gehoste Machine met Inbegrepen AI dit zodra de limiet is bereikt: ‘Je ChatGPT-limiet is bereikt. Doorgaan met Inbegrepen AI totdat de limiet wordt gereset?’ Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat ook op de AI-stap van je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Bovenaan het dashboard staat dan: ‘Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset.’ Na de reset neemt je eigen model het vanzelf weer over. Zodra je maandelijkse gebruik van Inbegrepen op is, wordt het werk weer zoals voorheen onderbroken door de limiet.

Als Inbegrepen AI je hoofdmodel is en je maandelijkse gebruik op is, wacht het werk tot de nieuwe maand. Bovenaan het dashboard staat dat, bijvoorbeeld: ‘De gebruikslimiet van Inbegrepen AI is bereikt. Wordt op 1 jan. gereset.’ Schakel via **Instellingen** > **Model** over naar je eigen model om eerder verder te gaan.

## Met een terugvalmodel

Heeft je Machine een terugvalmodel bij een ander abonnement of een andere aanbieder, dan neemt dat het over zodra een limiet is bereikt en hoeft niets te wachten. Bovenaan het dashboard staat: ‘ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt.’ Als het terugvalmodel niet meer werkt, wordt het werk weer onderbroken.

Als de AI-dienst voor een to-do overbelast is of even niet reageert, gaat de to-do verder met een werkend terugvalmodel dat je hebt ingesteld, zelfs als er al hulpmiddelen worden gebruikt. Is er geen werkend terugvalmodel, dan wacht de to-do en probeert hij het maximaal zes uur lang opnieuw. Nieuwe to-do's worden nog steeds gestart met je gebruikelijke model.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt voor de rest van The Machine gebruikt. Wijzig het op een gehoste Machine op je installatiepagina onder Je AI, of via **Login wijzigen** onder **AI**. Gebruik je je eigen computer? Bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
