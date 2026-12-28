---
title: Model
area: settings
summary: Welk AI-model je antwoorden geeft, hoe lang het nadenkt en hoeveel van de limieten van je abonnement het heeft verbruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: db27d315713fcd0d
---
Bij **Instellingen**, **Model** zie je welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet. Staat het gekozen model niet in je ChatGPT- of Claude-abonnement, dan doet het eerstvolgende kleinere model uit je abonnement het werk. Je ziet dan welk model dat is.

De AI's waarmee je chat, zoals Claude of ChatGPT dat aan je Machine is gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Lees [Wisselen van AI of een AI toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als je gehoste account dit aanbiedt, kun je bij **AI** kiezen voor **Inbegrepen** of **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: concepten worden gemaakt met GPT-6.1 Terra, en al het andere met GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Bij **AI** zie je welk model het werk doet. Als Inbegrepen actief is, zie je op een balk hoeveel van deze maand is verbruikt en wanneer de limiet wordt gereset.

De balk is vol zodra er deze maand niet genoeg gebruik over is voor de volgende aanvraag.

Met Inbegrepen worden minder to-do's vooraf klaargezet. Zo raken ze het maandelijkse gebruik nooit op.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. **Je eigen model koppelen** opent Je AI in je account, waar je kunt inloggen. Tot je een eigen model koppelt, staat dat bij **AI** en blijft Inbegrepen werken. Als het maandelijkse gebruik van Inbegrepen op is en je nog geen eigen AI hebt, verschijnt **Je eigen model koppelen** daar ook.

Schakel je over op Inbegrepen nadat de limiet van je eigen abonnement is bereikt, dan kan het werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over zodra het een testbericht beantwoordt. Lukt dat niet, dan blijft Inbegrepen werken en staat bij **AI** waarom, bijvoorbeeld: "Je AI antwoordde niet op tijd." of "Je AI heeft de gebruikslimiet bereikt." Met **Opnieuw proberen** wordt je eigen model het nog een keer gevraagd.

Heeft een gehoste Machine geen werkende AI, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, dan zie je dat bovenaan **To-do's**. Met **Opnieuw inloggen** log je daar meteen in. Met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop verder.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het antwoordt sneller dan GPT-6.1 Sol, voor dezelfde prijs.

Als je ChatGPT-login verloopt, zie je dat bij **Wacht op jou**. Heb je eerder Inbegrepen AI op deze Machine gebruikt, dan doet die het werk totdat je weer inlogt.

Tijdens je werkuren laat je Machine je dat ook eenmalig weten via een melding op je telefoon, Telegram en e-mail, afhankelijk van je instellingen. Ben je drie dagen later nog steeds uitgelogd? Dan krijg je nog één e-mail met het aantal berichten dat wacht. Met **Opnieuw inloggen** open je het dashboard, waar je meteen kunt inloggen en achtergrondwerk weer opstart. Dezelfde melding geldt voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. Hij vernieuwt de login op tijd, op een rustig moment en nooit terwijl er iets actief is. Staat er dat het niet werkt of steeds mislukt, dan werkt je login nog wel en krijgt het team daar bericht van.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je dat bij **Wacht op jou** en krijg je één e-mail. Is de login verlopen, dan krijg je één melding en ook die e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, ligt achtergrondwerk stil.

Bij **Opnieuw inloggen** doorloop je één stap tegelijk: eerst **Claude openen**, daarna plak je de code die Claude laat zien. Je Machine stelt Claude een korte vraag en laat weten of het werkt. Stop je halverwege of wordt de code afgewezen, dan blijft je eerdere login ongewijzigd.

Met een persoonlijk ChatGPT- of Claude-abonnement kunnen je chats standaard worden gebruikt om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Als OpenClaw een deel van het werk doet

Op een Machine die je zelf beheert en waarop OpenClaw is ingeschakeld, doet The Machine zijn eigen werk en helpt OpenClaw mee. Mislukt een soort werk, zoals routines of het lezen van nieuwe berichten, twee keer achter elkaar, dan doet OpenClaw dat een dag lang. Bij **Instellingen**, **Model** staat dan om welk werk het gaat en wanneer The Machine het zelf opnieuw probeert: na een dag of bij de volgende update.

Een gebruikslimiet, een verlopen login, geen internet of je eigen **Stoppen** geldt niet als een mislukking. Heb je `own_loop` zelf in- of uitgeschakeld in `config.json`, dan blijft die instelling zoals jij hem hebt ingesteld. Lees [Werken zonder OpenClaw](without-openclaw.md).

## Rechtstreeks naar ChatGPT

Met een ChatGPT-abonnement kun je bij **Instellingen**, **Model** inloggen voor The Machine zelf. Wat je dan vraagt, gaat rechtstreeks naar ChatGPT, zodat je sneller antwoord krijgt. Dat geldt voor antwoorden, vragen in Zoeken en Hulp, en wijzigingen aan een concept. Het telt zoals altijd mee voor je ChatGPT-abonnement. Dit werkt alleen met ChatGPT Go, Plus, Pro of Business, niet met een gratis abonnement.

Werkt je Machine al met je ChatGPT-abonnement, dan kan er op **To-do's** een kaart verschijnen die je vraagt nog een keer in te loggen. Tot je dat doet, werkt alles zoals nu. Met **Later** verberg je de kaart een week. Dat kan een paar keer. De knop blijft staan bij **Instellingen**, **Model**.

Na het inloggen schakelt je Machine vanzelf over. Heeft je abonnement het model dat je hebt gekozen niet, of stelt je gezin vragen aan je Machine, dan blijft alles zoals het was. Bij **Instellingen**, **Model** staat waarom.

Als ChatGPT je login ooit beëindigt, gaat je Machine terug naar de eerdere werkwijze en vraagt hij je opnieuw in te loggen.

Bij **Ook voor werk dat hij zelf doet** kies je of reviews, briefings en concepten ook deze login gebruiken.

Je vraag en de berichten die nodig zijn om die te beantwoorden, gaan naar OpenAI. Als je dit inschakelt, gaan ook de gegevens die The Machine leest voor reviews, briefings en concepten naar OpenAI. Een vraag van iemand in je gezin gebruikt deze login nooit.

Je logt in op de eigen pagina van ChatGPT. In de app van The Machine op je telefoon of computer, en op de computer waarop je Machine draait, word je vanzelf weer ingelogd. In een andere browser kopieer je aan het einde één adres: nadat je akkoord bent gegaan, verschijnt er een pagina die niet opent. Kopieer het adres en plak het in het venster dat erop wacht. Heb je dat venster gesloten? Met **Tonen** bij **Instellingen**, **Model** open je het opnieuw.

De login wordt alleen bewaard op de computer of server waarop je Machine draait. Nergens anders. Zodra je bent ingelogd, kun je de login op elk apparaat bekijken en uitloggen.

Voor een ChatGPT Business-abonnement moet je eerst één instelling wijzigen. Een globale beheerder opent [deze pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) en zet **Use ChatGPT plan** op **Allowed**. Tot die tijd meldt ChatGPT dat je organisatie de toegang beperkt. Ben jij niet de beheerder? Met **Een notitie voor hen kopiëren** kopieer je de tekst om naar diegene te sturen. Log daarna opnieuw in.

Als je bent ingelogd, is **Ook voor werk dat hij zelf doet** een tweede keuze, die standaard uitstaat. Hiermee gebruik je deze login ook voor reviews, briefings en concepten die je Machine voorbereidt. Ook de berichten hiervoor gaan naar OpenAI.

Met **Gebruik beheren** open je de instellingen van ChatGPT. Daar zie je wat je apps hebben gebruikt en kun je voor elke app een limiet instellen. Staat er **Gebruiks limiet bereikt**, dan wachten die antwoorden totdat ChatGPT weer ruimte heeft.

Met **Uitloggen** beëindig je de login op ChatGPT en op je computer. Je andere ChatGPT-login blijft ongewijzigd.

## Model en denktijd voor chats

Kies onder **Chats** het model en de denktijd voor chats over to-do's en voor Hulp. Je ziet alleen de modellen en denktijdopties die je login biedt.

Als er een nieuwere versie uitkomt van een model dat al in je lijst staat, kan je Machine die aan de keuzelijst toevoegen. Hij controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI behoudt zijn eigen modellen.

Met meer denktijd worden antwoorden op moeilijke vragen beter, maar het duurt langer en er wordt meer van je abonnement gebruikt. **Ultra-denktijd** schakelt hulpmodellen in voor de moeilijkste vragen en gebruikt het meest. Een nieuwe Machine begint met **Lage denktijd**. Je krijgt daarmee goede resultaten en gebruikt veel minder van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je dit voor één chat wijzigen? Tik dan onder het berichtvenster op het model of de denktijd. Kies opnieuw de optie Instellingen om de instelling daar te volgen.

Controles, je profiel en concepten die vooraf worden klaargezet, houden hun eigen model.

## Limieten

Heeft je abonnement gebruikslimieten, zoals de limieten van ChatGPT of Claude per 5 uur en per week, dan zie je hoeveel er is gebruikt en wanneer elke limiet wordt gereset. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondwerk laat ruimte over voor je eigen chats. Het pauzeert wanneer ongeveer 65% van de limiet voor 5 uur is gebruikt. Controles op nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de weeklimiet per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Is GPT Astra je hoofdmodel, dan gebruikt achtergrondwerk het nieuwste geschikte Sol-model in je lijst van dezelfde aanbieder. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra hij een geschikt model vindt. Tot die tijd, of als je het enige Sol-model verwijdert, blijft achtergrondwerk je hoofdmodel gebruiken. Astra wordt niet als terugvalmodel voor achtergrondwerk gebruikt. Je chats blijven het model gebruiken dat je hebt gekozen.

Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruikt achtergrondwerk GPT-6.1 Sol in plaats van GPT-6.2 Sol, als dat mag. In die versie gebruikt GPT-6.2 Sol zijn opgeslagen instructies niet opnieuw en verbruikt het daardoor meer van je abonnement.

Voordat een controle begint, filtert een klein model nieuwsbrieven, reclame en appmeldingen eruit die duidelijk niets nodig hebben. Zo verbruiken controles minder van je abonnement. Deze berichten blijven doorzoekbaar. Berichten van personen, rekeningen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Heeft je ChatGPT-abonnement nog resets over, dan verschijnt er bij To-do's een korte melding zodra achtergrondwerk trager wordt: bij ongeveer 65% van de limiet voor 5 uur of 90% van de weeklimiet. Je ziet hoeveel er is gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** beginnen de limieten opnieuw, nadat je dit hebt bevestigd. Met × verberg je de melding totdat de limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd op hetzelfde ChatGPT-account. Tot die tijd staat bij To-do's en Instellingen **Resets inschakelen**. Hiermee log je met een code in bij Codex, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets, dan begint **Een reset gebruiken** de limieten opnieuw. Op een gehoste Machine waarop je niet bent ingelogd bij Codex, logt **Resets inschakelen** je eerst in bij Codex. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Is de limiet bereikt voordat je voor het eerst kijkt, dan staat dat bij To-do's. Zodra de limiet wordt gereset, begint de eerste controle vanzelf. Zijn de credits van een account met een API-sleutel op, voeg dan credits toe bij je aanbieder. De eerste controle begint daarna binnen enkele minuten vanzelf. Een API-sleutel waarvan je geen gebruikslimieten kunt uitlezen, zoals een gratis Gemini-sleutel, wordt als beperkt beschouwd als de aanbieder hem blijft weigeren. Het werk wacht dan een halfuur tussen pogingen.

De limieten van een sleutel met een gratis abonnement zijn te laag voor je Machine. Wachten helpt niet. Bereikt een sleutel met een gratis abonnement, of een Gemini-sleutel die een korte test niet aankan, de limiet, dan staat er bij **Wacht op jou**: "Je AI-sleutel bereikt steeds de limieten, zoals bij sleutels met een gratis abonnement." Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over.

Beantwoordt je AI de korte test niet op tijd, of is hij nog aan het opstarten, dan staat er bij To-do's: "Je AI heeft nog niet geantwoord. Over een paar minuten probeert hij het opnieuw." Je hoeft niets te doen. De test wordt vanzelf opnieuw uitgevoerd.

Weigert je AI-aanbieder je API-sleutel of de facturering voordat je voor het eerst kijkt, bijvoorbeeld omdat de sleutel is verwijderd, dan wacht de eerste controle. Bij **Wacht op jou** staat: "Je API-sleutel werkt niet meer. Controleer je tegoed, voeg een nieuwe sleutel toe of gebruik een andere AI."

Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel kunt plakken. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel een korte test beantwoordt, begint de eerste controle vanzelf.

Bij andere limieten vraagt een gehoste Machine die Inbegrepen AI aanbiedt je het volgende zodra de limiet is bereikt: "Je ChatGPT-limiet is bereikt. Doorgaan met Inbegrepen AI totdat de limiet wordt gereset?" Met **Inbegrepen AI gebruiken** kan je werk meteen verder. Bij **AI** zie je ook: "Je login werkt. De limiet wordt om 16:30 gereset." Voor een limiet hoef je niet opnieuw in te loggen.

Nadat je opnieuw bent ingelogd bij ChatGPT of Claude, test **AI** de login met één korte vraag. Je ziet "Het werkt" of wat er mis is. Na een ChatGPT-login start je Machine eerst opnieuw op. Dat duurt ongeveer een minuut.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat dan: "Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset." Na de reset neemt je eigen model het vanzelf weer over. Is het maandelijkse gebruik van Inbegrepen op, dan geldt de limiet weer zoals hiervoor.

Is het maandelijkse gebruik van Inbegrepen op en ben je ook ingelogd bij ChatGPT of Claude, dan doet die AI het werk tot de nieuwe maand. Bovenaan het dashboard staat dat, bijvoorbeeld: "Inbegrepen AI is op tot 1 jan. Je ChatGPT doet het werk tot die tijd." Daarna is Inbegrepen AI vanzelf weer beschikbaar. Een API-sleutel neemt het alleen over als die eerder je hoofdmodel gebruikte.

Met **ChatGPT niet meer gebruiken** beëindig je dit. Die keuze blijft ook in de volgende maanden gelden. Schakel dit opnieuw in bij Instellingen, **Model**.

Heb je geen eigen AI, of heeft ook die zijn limiet bereikt, dan wacht het werk. Bovenaan het dashboard staat dat, bijvoorbeeld: "De gebruikslimiet van Inbegrepen AI is bereikt. De limiet wordt gereset op 1 jan." De melding kan een minuut of twee later verschijnen.

ChatGPT laat je Machine niet weten wanneer je abonnement weer ruimte heeft. Daarom staat er dan geen tijd bij de melding. Wat je hebt gevraagd, blijft klaarstaan. Bij de to-do staat: "Je AI heeft zijn limiet bereikt. Ik ga verder zodra er weer ruimte is." Je Machine controleert het ongeveer elk halfuur opnieuw en gaat vanzelf verder.

Als je ChatGPT- of Claude-login verloopt, wacht een to-do op dezelfde manier. Er staat bijvoorbeeld: "Je bent uitgelogd bij ChatGPT. Log opnieuw in, dan ga ik verder." Niets wat je hebt gevraagd, gaat verloren.

## Met een terugvalmodel

Heeft je Machine een terugvalmodel bij een ander abonnement of een andere aanbieder, dan neemt dat het over zodra een limiet is bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt." Werkt het terugvalmodel niet meer, dan worden de taken weer gepauzeerd.

Is de AI-dienst voor een to-do overbelast of reageert die tijdelijk niet, dan gaat de to-do verder met een werkend terugvalmodel dat je hebt ingesteld, ook als er al hulpmiddelen zijn gebruikt. Is er geen werkend terugvalmodel, dan wacht de to-do en probeert hij het tot zes uur lang opnieuw. Nieuwe to-do's beginnen nog steeds met je gebruikelijke model.

## Het hoofdmodel wijzigen

Het hoofdmodel is het model dat de rest van The Machine gebruikt. Op een gehoste Machine wijzig je het op je installatiepagina, onder Je AI, of met **Je AI wijzigen** onder het model. Lees op je eigen computer de artikelen over [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
