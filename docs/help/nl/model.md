---
title: Model
area: settings
summary: Welk AI-model je werk doet, hoeveel denktijd het gebruikt en hoeveel van de limieten van je abonnement al zijn verbruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: ae98b017b8d10fd6
---
**Instellingen**, **Model** laat zien welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT die aan je Machine zijn gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Lees [Wisselen van AI of er een toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als je gehoste account dit aanbiedt, kun je met **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: concepten worden gemaakt met GPT-6.1 Terra en al het andere met GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Zolang Inbegrepen actief is, laat een balk zien hoeveel van het gebruik voor deze maand op is en wanneer het wordt gereset.

De balk is helemaal vol als er voor de rest van de maand te weinig gebruik over is voor de volgende opdracht.

Met Inbegrepen worden minder to-do's vooraf opgesteld. Het gebruik wordt zo verdeeld dat het maandelijkse tegoed niet opraakt.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Jouw AI in je account, waar je kunt inloggen. Tot je een eigen model hebt gekoppeld, staat dat bij **AI** en blijft Inbegrepen werken. Als het inbegrepen gebruik voor deze maand op is en je nog geen eigen AI hebt, zie je daar ook **Je eigen model koppelen**.

Als je na het bereiken van de limiet van je eigen abonnement overschakelt naar Inbegrepen, kan het werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen AI neemt het pas over als hij een testbericht beantwoordt. Lukt dat niet, dan blijft Inbegrepen werken en staat bij **AI** waarom, bijvoorbeeld: "Je AI antwoordde niet op tijd." of "Je AI heeft de gebruikslimiet bereikt." Met **Opnieuw proberen** vraag je het nog een keer aan je eigen AI.

Als een gehoste Machine geen werkende AI heeft, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, staat dat bovenaan **To-do's**. Met **Opnieuw inloggen** open je Jouw AI. Met **Inbegrepen AI gebruiken** kan het werk met één tik doorgaan.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het antwoordt sneller dan GPT-6.1 Sol voor dezelfde prijs.

Als je ChatGPT-login verloopt, zie je dat bij **Wacht op jou**. Als je eerder op deze Machine Inbegrepen AI hebt gebruikt, doet die het werk totdat je weer inlogt.

Tijdens je werkuren laat je Machine het je ook één keer weten via een melding op je telefoon, Telegram en e-mail, afhankelijk van je instellingen. Ben je drie dagen later nog steeds uitgelogd? Dan krijg je nog één e-mail met het aantal berichten dat op je wacht. Met **Opnieuw inloggen** wordt achtergrondwerk hervat. Deze melding geldt ook voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat dat bij **Ingelogd gehouden door The Machine**. Hij vernieuwt je login op tijd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat het vernieuwen niet actief is of steeds mislukt? Je login werkt nog steeds en het team krijgt daar een melding van.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je dat bij **Wacht op jou** en krijg je één e-mail. Na het verlopen krijg je één melding en, als die nog niet is verstuurd, ook die e-mail. Achtergrondwerk wacht totdat je weer inlogt. Met **Opnieuw inloggen** los je dit in één stap op, waarna het werk meteen wordt hervat.

Een persoonlijk ChatGPT- of Claude-abonnement gebruikt je chats standaard misschien om AI te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de melding.

## Rechtstreeks naar ChatGPT

Met een ChatGPT-abonnement kun je inloggen voor The Machine zelf via **Instellingen**, **Model**. Wat je dan vraagt, gaat rechtstreeks naar ChatGPT, zodat je sneller antwoord krijgt. Dit geldt voor antwoorden, vragen in Zoeken en Hulp, en wijzigingen aan een concept. Het telt zoals altijd mee voor je ChatGPT-abonnement. Alleen beschikbaar met ChatGPT Go, Plus, Pro of Business.

Als je Machine al met je ChatGPT-abonnement werkt, kan er op **To-do's** een kaart staan die je vraagt nog een keer in te loggen. Tot je dat doet, blijft alles werken zoals nu. Met **Later** verberg je de kaart een week. Dat kan een paar keer. De knop blijft beschikbaar via **Instellingen**, **Model**.

Nadat je bent ingelogd, schakelt je Machine vanzelf over. Heeft je abonnement het gekozen model niet, of stelt je gezin vragen aan je Machine? Dan blijft alles zoals het was en staat bij **Instellingen**, **Model** waarom.

Als ChatGPT de login ooit beëindigt, gaat je Machine terug naar de eerdere manier van werken en vraagt hij je opnieuw in te loggen.

Met **Ook voor werk dat hij zelf doet** kies je of controles, briefings en concepten ook deze login gebruiken.

Je vraag en de berichten die nodig zijn om die te beantwoorden, gaan naar OpenAI. Als je dit inschakelt, gaan ook de gegevens die The Machine leest voor controles, briefings en concepten naar OpenAI. Een vraag van iemand in je gezin gebruikt deze login nooit.

Je logt in op de eigen pagina van ChatGPT. In de app van The Machine op je telefoon of computer, en op de computer waarop je Machine draait, word je daarna vanzelf weer ingelogd. Gebruik je een andere browser? Dan kopieer je aan het einde één adres: nadat je akkoord bent gegaan, verschijnt er een pagina die niet wordt geopend. Kopieer het adres en plak het in **Instellingen**, **Model**.

De login wordt alleen bewaard op de computer of server waarop je Machine draait. Nergens anders. Nadat je bent ingelogd, kun je de login op elk apparaat bekijken en uitloggen.

Voor een ChatGPT Business-abonnement moet eerst één instelling worden aangepast: een globale beheerder opent [deze pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) en stelt **Use ChatGPT plan** in op **Allowed**. Tot die tijd laat ChatGPT weten dat je organisatie de toegang beperkt. Ben je niet de beheerder? Met **Een notitie voor hen kopiëren** kopieer je een bericht om door te sturen. Log daarna opnieuw in.

Nadat je bent ingelogd, is **Ook voor werk dat hij zelf doet** een tweede keuze die uitstaat totdat je die inschakelt. Dit geldt voor controles, briefings en concepten die The Machine voorbereidt. Ook de berichten hiervoor gaan naar OpenAI.

Met **Gebruik beheren** open je de instellingen van ChatGPT. Daar zie je wat je apps hebben gebruikt en kun je voor elke app een limiet instellen. Als je **Gebruiks limiet bereikt** ziet, wachten de antwoorden totdat ChatGPT weer ruimte heeft.

Met **Uitloggen** beëindig je de login daar en op je computer. Je andere ChatGPT-login blijft ongewijzigd.

## Model en denktijd voor chats

Kies onder **Chats** het model en de denktijd voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Als er een nieuwere versie uitkomt van een model in je lijst, kan je Machine die toevoegen aan de keuzelijst. Hij controleert dit elke dag en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI gebruikt eigen modellen.

Met meer denktijd zijn antwoorden op moeilijke vragen beter, maar het duurt langer en er wordt meer van je abonnement gebruikt. Met **Ultra-denktijd** worden er helpers ingeschakeld voor de moeilijkste vragen. Dit gebruikt het meeste van je abonnement. Een nieuwe Machine begint met **Lage denktijd**. Daarmee krijg je goede resultaten en gebruik je veel minder van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je dit voor één chat wijzigen? Tik dan onder het berichtveld op het model of de denktijd. Kies de optie Instellingen om de instelling van Instellingen te gebruiken.

Controles, je profiel en concepten die vooraf worden opgesteld, gebruiken elk hun eigen model.

## Limieten

Heeft je abonnement gebruikslimieten, zoals de limieten per 5 uur en per week van een ChatGPT- of Claude-abonnement? Dan zie je hoeveel er is gebruikt en wanneer elke limiet wordt gereset. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondwerk laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet per 5 uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Als GPT Astra je hoofdmodel is, gebruikt achtergrondwerk het nieuwste geschikte Sol-model van dezelfde aanbieder in je lijst. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra hij een geschikt model vindt. Tot die tijd, of als je het enige Sol-model verwijdert, blijft achtergrondwerk je hoofdmodel gebruiken. Astra wordt niet als reserve voor achtergrondwerk gebruikt. Voor je chats blijft het gekozen model actief.

Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruikt achtergrondwerk GPT-6.1 Sol in plaats van GPT-6.2 Sol, als dat is toegestaan. In die versie gebruikt GPT-6.2 Sol de opgeslagen instructies niet opnieuw, waardoor er meer van je abonnement wordt gebruikt.

Voor een controle filtert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, reclame en appmeldingen eruit die duidelijk geen aandacht nodig hebben. Zo gebruikt de controle minder van je abonnement. Je kunt die berichten nog steeds doorzoeken. Berichten van een persoon, een rekening, een beveiligingswaarschuwing of een inlogcode worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Heeft je ChatGPT-abonnement nog resets over? Dan toont To-do's één keer een korte melding zodra achtergrondwerk langzamer gaat, bij ongeveer 65% van de limiet per 5 uur of 90% van de weeklimiet. Je ziet hoeveel er is gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je opnieuw met de limieten, nadat je dit hebt bevestigd. Met × verberg je de melding totdat die limiet wordt gereset. Zonder resets verschijnt er geen melding.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd met hetzelfde ChatGPT-account. Tot die tijd tonen To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap van je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Als een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets? Met **Een reset gebruiken** begin je opnieuw met de limieten. Op een gehoste Machine zonder ingelogde Codex open je met **Resets inschakelen** je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet is bereikt voordat je voor het eerst hebt gekeken, laat To-do's dat weten. Zodra de limiet wordt gereset, begint de eerste controle vanzelf. Zijn de tegoeden van een API-account op? Vul dan tegoed aan bij je aanbieder. De eerste controle begint dan binnen een paar minuten vanzelf. Een API-sleutel waarvan de gebruikslimieten niet kunnen worden uitgelezen, zoals een gratis Gemini-sleutel, wordt als beperkt beschouwd als de aanbieder hem blijft weigeren. Het werk wacht dan een halfuur tussen pogingen.

De limieten van een gratis API-sleutel zijn te laag voor je Machine. Wachten helpt niet. Als een gratis API-sleutel of een Gemini-sleutel die een korte test niet kan uitvoeren de limiet bereikt, staat er bij **Wacht op jou**: "Je AI-sleutel bereikt steeds de limieten, zoals bij gratis sleutels." Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Jouw AI. Met **Inbegrepen AI gebruiken** schakel je met één tik over.

Als je AI niet op tijd antwoordt op de korte test of nog aan het opstarten is, staat er in To-do's: "Je AI heeft nog niet geantwoord. Over een paar minuten probeert hij het opnieuw." Je hoeft niets te doen. De test wordt vanzelf opnieuw uitgevoerd.

Als je AI-aanbieder je API-sleutel of facturering weigert voordat je voor het eerst hebt gekeken, bijvoorbeeld omdat de sleutel is verwijderd, wacht de eerste controle. Bij **Wacht op jou** staat: "Je API-sleutel werkt niet meer. Controleer het tegoed, voeg een nieuwe sleutel toe of gebruik een andere AI."

Op een gehoste Machine open je met **Kies je AI** Jouw AI, waar je een nieuwe sleutel plakt. Met **Inbegrepen AI gebruiken** schakel je met één tik over. Zodra de nieuwe sleutel een korte test beantwoordt, begint de eerste controle vanzelf.

Bij andere limieten vraagt een gehoste Machine met Inbegrepen AI je zodra de limiet is bereikt: "Je ChatGPT-limiet is bereikt. Wil je Inbegrepen AI gebruiken totdat de limiet wordt gereset?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat ook op de AI-stap van je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat bijvoorbeeld: "Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset." Na de reset neemt je eigen model het vanzelf weer over. Zodra het inbegrepen gebruik voor deze maand op is, wacht het werk zoals eerder.

Als het inbegrepen gebruik voor deze maand op is en je ook bij ChatGPT of Claude bent ingelogd, doet die AI het werk tot de nieuwe maand. Bovenaan het dashboard staat dat, bijvoorbeeld: "Het inbegrepen gebruik van AI is op tot 1 jan. Je ChatGPT doet het werk tot die tijd." Daarna is Inbegrepen AI vanzelf weer beschikbaar. Een API-sleutel neemt het alleen over als die eerder je hoofdmodel gebruikte.

Met **Stoppen met ChatGPT** beëindig je dit, ook voor de komende maanden. Schakel het weer in via Instellingen, **Model**.

Heb je geen eigen AI of heeft die ook de limiet bereikt? Dan wacht het werk. Bovenaan het dashboard staat bijvoorbeeld: "De gebruikslimiet van Inbegrepen AI is bereikt. Wordt gereset op 1 jan."

## Met een reservemodel

Heeft je Machine een reservemodel bij een ander abonnement of een andere aanbieder? Dan neemt dat het over als een limiet is bereikt en hoeft niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt. Je reservemodel wordt gebruikt." Als het reservemodel niet meer werkt, wordt het werk weer gepauzeerd.

Als de AI-dienst voor een to-do overbelast is of tijdelijk niet reageert, gaat de to-do verder met een werkend reservemodel dat je hebt ingesteld, zelfs als hij al hulpmiddelen gebruikt. Zonder een werkend reservemodel wacht de to-do en probeert hij het maximaal zes uur lang opnieuw. Nieuwe to-do's beginnen nog steeds met je gebruikelijke model.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt voor de rest van The Machine. Op een gehoste Machine wijzig je het op je installatiepagina, onder Jouw AI, of met **Login wijzigen** onder **AI**. Bekijk op je eigen computer de artikelen over [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
