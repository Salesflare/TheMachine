---
title: Model
area: settings
summary: Welk AI-model je antwoorden geeft, hoeveel denktijd hij krijgt en hoeveel van je gebruikslimiet al is verbruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5d858ea7e6019ec2
---
Onder **Instellingen**, **Model** zie je welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT dat aan je Machine is gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Bekijk [Wisselen van AI of een AI toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als je gehoste account deze optie biedt, kun je met **AI** kiezen voor **Inbegrepen** of **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: concepten worden gemaakt met GPT-6.1 Terra, de rest met GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Onder **AI** zie je welke AI het werk doet. Zolang Inbegrepen actief is, laat een balk zien hoeveel van deze maand al is verbruikt en wanneer je gebruik wordt gereset.

De balk is vol zodra er deze maand te weinig over is voor het volgende verzoek.

Met Inbegrepen worden minder to-do's vooraf opgesteld, zodat ze je maandelijkse gebruik niet opmaken.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. **Je eigen model koppelen** opent Je AI in je account, waar je kunt inloggen. Tot je een eigen model hebt gekoppeld, staat dat onder **AI** en blijft Inbegrepen werken. Als je maandelijkse gebruik van Inbegrepen op is en je nog geen eigen AI hebt, verschijnt **Je eigen model koppelen** daar ook.

Als je overschakelt op Inbegrepen nadat je de limiet van je eigen abonnement hebt bereikt, kan het werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen AI neemt het werk pas over nadat hij een testbericht heeft beantwoord. Lukt dat niet, dan blijft Inbegrepen werken en zie je onder **AI** waarom, bijvoorbeeld: 'Je AI antwoordde niet op tijd.' of 'Je AI heeft zijn gebruikslimiet bereikt.' Met **Opnieuw proberen** vraag je het nogmaals aan je eigen AI.

Als een gehoste Machine geen werkende AI heeft, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is voltooid, staat dat bovenaan **To-do's**. Met **Opnieuw inloggen** open je Je AI. Met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop doorgaan.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het antwoordt sneller dan GPT-6.1 Sol, voor dezelfde prijs.

Als je ChatGPT-login verloopt, zie je **Wacht op jou**. Als je eerder Inbegrepen AI op deze Machine hebt gebruikt, doet die het werk totdat je opnieuw inlogt.

Tijdens je werkuren laat je Machine je ook één keer iets weten via een melding op je telefoon, Telegram en e-mail, afhankelijk van je instellingen. Ben je drie dagen later nog steeds uitgelogd? Dan krijg je nog één e-mail met het aantal berichten dat wacht. Met **Opnieuw inloggen** gaat werk op de achtergrond weer verder. Deze melding geldt ook voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. Je login wordt op tijd vernieuwd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat dit niet werkt of steeds mislukt, dan blijft je login werken en krijgt het team hiervan bericht.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt hij ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je **Wacht op jou** en krijg je één e-mail. Nadat de login is verlopen, krijg je één melding en ook die e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, staat werk op de achtergrond stil. Met **Opnieuw inloggen** los je dit in één stap op en gaat het werk meteen weer verder.

Met een persoonlijk ChatGPT- of Claude-abonnement kunnen je chats standaard worden gebruikt om AI te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Rechtstreeks naar ChatGPT

Met een ChatGPT-abonnement kun je onder **Instellingen**, **Model** inloggen voor The Machine zelf. Wat je daarna vraagt, gaat rechtstreeks naar ChatGPT, zodat je sneller antwoord krijgt. Dit geldt voor antwoorden, vragen in Zoeken en Hulp, en wijzigingen in een concept. Het telt nog steeds mee voor je ChatGPT-abonnement. Alleen beschikbaar met ChatGPT Go, Plus, Pro of Business.

Als je Machine al met je ChatGPT-abonnement werkt, kan er een kaart op **To-do's** staan die je vraagt om nog een keer in te loggen. Tot je dat doet, werkt alles zoals nu. Met **Later** verberg je de kaart een week. Dat kan een paar keer. De knop blijft in **Instellingen**, **Model** staan.

Nadat je bent ingelogd, schakelt je Machine zelf over. Heeft je abonnement het model dat je hebt gekozen niet, of stelt je gezin vragen aan je Machine, dan blijft alles zoals het was. Onder **Instellingen**, **Model** staat waarom.

Als je ChatGPT-login ooit verloopt, gaat je Machine terug naar de eerdere werkwijze en vraagt hij je opnieuw in te loggen.

Onder **Ook voor werk dat hij zelf doet** kies je of controles, briefings en concepten ook deze login gebruiken.

Je vraag en de berichten die nodig zijn om die te beantwoorden, gaan naar OpenAI. Ook gaat naar OpenAI wat je Machine leest voor controles, briefings en concepten als je deze optie inschakelt. Een vraag van iemand in je Family gebruikt deze login nooit.

Je logt in op de eigen pagina van ChatGPT. In de app van The Machine op je telefoon of computer, en op de computer waarop je Machine draait, word je daarna vanzelf weer ingelogd. In een andere browser kopieer je één adres aan het einde. Nadat je akkoord bent gegaan, verschijnt er een pagina die niet opent. Kopieer het adres en plak het in **Instellingen**, **Model**.

De login wordt alleen bewaard op de computer of server waarop je Machine draait. Zodra je bent ingelogd, kun je de login op elk apparaat bekijken en uitloggen.

Voor een ChatGPT Business-abonnement moet eerst één instelling worden gewijzigd. Een globale beheerder opent [deze pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) en stelt **Use ChatGPT plan** in op **Allowed**. Tot die tijd zegt ChatGPT dat je organisatie de toegang beperkt. Ben je niet de beheerder? Met **Een notitie voor hen kopiëren** kopieer je een bericht om naar diegene te sturen. Log daarna opnieuw in.

Zodra je bent ingelogd, is **Ook voor werk dat hij zelf doet** een tweede keuze die standaard uitstaat. Hiermee bepaal je of ChatGPT ook de controles, briefings en concepten maakt die je Machine voorbereidt. Ook de berichten hiervoor gaan naar OpenAI.

Met **Gebruik beheren** open je de instellingen van ChatGPT. Daar zie je wat je apps hebben gebruikt en kun je voor elke app een limiet instellen. Als je **Gebruiks limiet bereikt** ziet, wachten die antwoorden totdat ChatGPT weer ruimte heeft.

Met **Uitloggen** beëindig je de login hier en op je computer. Je andere ChatGPT-login blijft ongewijzigd.

## Model en denktijd voor chats

Kies onder **Chats** het model en de denktijd voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login biedt.

Als er een nieuwere versie verschijnt van een model in je lijst, kan je Machine die toevoegen aan de keuzelijst. Hij controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI houdt zijn eigen modellen.

Met meer denktijd krijg je betere antwoorden op moeilijke vragen, maar het duurt langer en gebruikt meer van je abonnement. **Ultradenktijd** schakelt hulpmodellen in voor de moeilijkste vragen en gebruikt het meest. Een nieuwe Machine begint met **Weinig denktijd**. Je krijgt goede resultaten en gebruikt veel minder van je abonnement. Een wijziging geldt vanaf je volgende bericht.

Wil je dit alleen voor één chat wijzigen? Tik dan onder het berichtvak op het model of de denktijd. Kies opnieuw de optie Instellingen om de instellingen te volgen.

Controles, je profiel en concepten die vooraf worden gemaakt, houden hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van ChatGPT of Claude per vijf uur en per week, zie je hoeveel er is gebruikt en wanneer elke limiet wordt gereset. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het pauzeert bij ongeveer 65% van de limiet voor vijf uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de wekelijkse limiet. Ander werk gebruikt ongeveer een zevende van de wekelijkse limiet per dag. Een login zonder limieten, zoals een API-sleutel, pauzeert nooit.

Als GPT Astra je hoofdmodel is, gebruikt werk op de achtergrond het nieuwste geschikte Sol-model in je lijst van dezelfde aanbieder. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra hij een geschikt model vindt. Tot die tijd, of als je het enige Sol-model verwijdert, blijft werk op de achtergrond je hoofdmodel gebruiken. Astra wordt niet als terugvalmodel op de achtergrond gebruikt. Je chats blijven het model gebruiken dat je hebt gekozen.

Met een ChatGPT-login en een oudere versie van OpenClaw dan 2026.11.10 gebruikt werk op de achtergrond GPT-6.1 Sol in plaats van GPT-6.2 Sol, als dat is toegestaan. In die versie hergebruikt GPT-6.2 Sol zijn gecachte instructies niet, waardoor het meer van je abonnement gebruikt.

Voor een controle haalt een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, aanbiedingen en appmeldingen eruit die duidelijk geen actie vereisen. Zo gebruiken controles minder van je abonnement. Deze berichten blijven doorzoekbaar. Berichten van personen, facturen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat je een limiet bereikt

Als er nog resets over zijn voor je ChatGPT-abonnement, verschijnt er bij To-do's een korte melding zodra werk op de achtergrond langzamer gaat: bij ongeveer 65% van de limiet voor vijf uur of 90% van de wekelijkse limiet. Je ziet hoeveel er is gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je na bevestiging opnieuw met de limieten. Met × verberg je de melding totdat die limiet wordt gereset. Zonder resets verschijnt er geen melding.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd staat bij To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap op je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Als je een limiet bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Als er resets zijn voor je ChatGPT-abonnement, begin je met **Een reset gebruiken** opnieuw met de limieten. Op een gehoste Machine waarop Codex niet is ingelogd, opent **Resets inschakelen** je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet wordt bereikt voordat je voor het eerst kijkt, staat dat bij To-do's. De eerste controle begint vanzelf zodra de limiet wordt gereset. Heeft een account met een API-sleutel geen tegoed meer, voeg dan tegoed toe bij je aanbieder. De eerste controle begint dan binnen enkele minuten vanzelf. Een API-sleutel waarvan de gebruikslimieten niet kunnen worden uitgelezen, zoals een gratis Gemini-sleutel, wordt als beperkt beschouwd als de aanbieder hem blijft weigeren. Het werk wacht dan een halfuur tussen pogingen.

De limieten van een gratis sleutel zijn te laag voor je Machine. Wachten helpt niet. Als een sleutel met een gratis abonnement, of een Gemini-sleutel die een korte test niet aankan, de limiet bereikt, staat er bij **Wacht op jou**: 'Je AI-sleutel loopt steeds tegen zijn limieten aan, zoals dat ook bij sleutels met een gratis abonnement gebeurt.' Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over.

Als je AI niet op tijd op de korte test antwoordt, of nog aan het opstarten is, staat er bij To-do's: 'Je AI heeft nog niet geantwoord. Over een paar minuten probeert hij het opnieuw.' Je hoeft niets te doen. De test wordt vanzelf opnieuw uitgevoerd.

Als je AI-aanbieder je API-sleutel of de facturering weigert voordat je voor het eerst kijkt, bijvoorbeeld omdat de sleutel is verwijderd, wacht de eerste controle. Bij **Wacht op jou** staat: 'Je API-sleutel werkt niet meer. Controleer je tegoed, voeg een nieuwe sleutel toe of gebruik een andere AI.'

Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel kunt plakken. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel een korte test beantwoordt, begint de eerste controle vanzelf.

Voor andere limieten vraagt een gehoste Machine met Inbegrepen AI je om een keuze zodra de limiet is bereikt: 'Je ChatGPT-limiet is bereikt. Doorgaan met Inbegrepen AI totdat de limiet wordt gereset?' Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Onder **AI** staat ook: 'Je login werkt. De limiet wordt om 16:30 gereset.' Voor een limiet hoef je niet opnieuw in te loggen.

Nadat je opnieuw bent ingelogd bij ChatGPT of Claude, test **AI** de login met één korte vraag. Je ziet 'Het werkt' of wat er mis is. Na een ChatGPT-login start je Machine eerst opnieuw op. Dat duurt ongeveer een minuut.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat dan: 'Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset.' Nadat de limiet is gereset, neemt je eigen model vanzelf weer over. Zodra het maandelijkse gebruik van Inbegrepen op is, geldt de limiet weer zoals daarvoor.

Als je maandelijkse gebruik van Inbegrepen op is en je ook bent ingelogd bij ChatGPT of Claude, neemt die AI het werk over tot de nieuwe maand. Bovenaan het dashboard staat dat, bijvoorbeeld: 'Inbegrepen AI is op tot 1 jan. Je ChatGPT doet het werk tot die tijd.' Daarna is Inbegrepen AI vanzelf weer beschikbaar. Een API-sleutel neemt het alleen over als die eerder je hoofdmodel uitvoerde.

Met **Stoppen met ChatGPT gebruiken** beëindig je dit, ook voor de komende maanden. Je kunt dit weer inschakelen onder Instellingen, **Model**.

Als je geen eigen AI hebt of die ook de limiet heeft bereikt, wacht het werk. Bovenaan het dashboard staat dat, bijvoorbeeld: 'De gebruikslimiet van Inbegrepen AI is bereikt. Wordt gereset op 1 jan.'

## Met een terugvalmodel

Als je Machine een terugvalmodel heeft bij een ander abonnement of een andere aanbieder, neemt dat het over zodra een limiet is bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat: 'ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt.' Als het terugvalmodel niet meer werkt, wordt het werk weer gepauzeerd.

Als de AI-dienst voor een to-do overbelast is of even niet reageert, gaat de to-do verder met een werkend terugvalmodel dat je hebt ingesteld, zelfs als er al hulpmiddelen worden gebruikt. Zonder werkend terugvalmodel wacht de to-do en probeert hij het maximaal zes uur opnieuw. Nieuwe to-do's beginnen nog steeds met je gebruikelijke model.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt door de rest van The Machine. Op een gehoste Machine wijzig je het op je installatiepagina, onder Je AI, of met **Je AI wijzigen** onder het model. Gebruik je je eigen computer? Bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [modellenhandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
