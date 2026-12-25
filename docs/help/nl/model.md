---
title: Model
area: settings
summary: Welk AI-model voor je antwoordt, hoeveel denktijd het krijgt en hoeveel van de limieten van je abonnement het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 8cea10f01bcb6bb8
---
In **Instellingen**, **Model** zie je welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT die je aan je Machine hebt gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Lees [Een AI wisselen of toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als je gehoste account dit ondersteunt, kun je bij **AI** kiezen voor **Inbegrepen** of **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Er worden kleinere modellen gebruikt die geschikt zijn voor dagelijks gebruik: voor concepten GPT-6.1 Terra, voor al het andere GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Bij **AI** zie je welk model het werk doet. Als Inbegrepen actief is, laat een balk zien hoeveel van je maandelijkse gebruik op is en wanneer dit wordt gereset.

De balk is helemaal vol zodra er voor de rest van de maand te weinig gebruik over is voor het volgende verzoek.

Met Inbegrepen worden er minder to-do's vooraf opgesteld. Zo raken ze niet op voordat de maand voorbij is.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Je AI in je account, waar je inlogt. Zolang je geen eigen AI hebt gekoppeld, staat dat bij **AI** en blijft Inbegrepen werken. Als je maandelijkse gebruik van Inbegrepen op is en je nog geen eigen AI hebt, verschijnt **Je eigen model koppelen** daar ook.

Als je na het bereiken van de limiet van je eigen abonnement overschakelt op Inbegrepen, kan het werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen AI neemt het pas over nadat die een testbericht heeft beantwoord. Lukt dat niet, dan blijft Inbegrepen actief en staat bij **AI** waarom, bijvoorbeeld: "Je AI antwoordde niet op tijd." of "Je AI heeft de gebruikslimiet bereikt." Met **Opnieuw proberen** vraag je het nog eens aan je eigen AI.

Als er op een gehoste Machine geen AI werkt, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is voltooid, staat dat bovenaan **To-do's**. Met **Opnieuw inloggen** open je Je AI. Met **Inbegrepen AI gebruiken** kan het werk meteen doorgaan.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het antwoordt sneller dan GPT-6.1 Sol, voor dezelfde prijs.

Als je ChatGPT-login verloopt, zie je dat bij **Wacht op jou**. Als je eerder Inbegrepen AI hebt gebruikt op deze Machine, doet die het werk totdat je weer inlogt.

Tijdens je werkuren laat je Machine je dit ook één keer weten via een telefoonmelding, Telegram en e-mail, afhankelijk van je instellingen. Ben je drie dagen later nog steeds uitgelogd? Dan krijg je nog één e-mail met het aantal berichten dat klaarstaat. Met **Opnieuw inloggen** wordt het werk op de achtergrond hervat. Deze melding geldt ook voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat dat bij **Ingelogd gehouden door The Machine**. The Machine vernieuwt je login op tijd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Als er staat dat dit niet werkt of steeds mislukt, blijft je login gewoon werken en krijgt het team hiervan bericht.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je dit bij **Wacht op jou** en krijg je één e-mail. Nadat de login is verlopen, krijg je één melding en ook die e-mail als je die nog niet hebt ontvangen. Tot je weer inlogt, staat het werk op de achtergrond stil. Met **Opnieuw inloggen** los je dit in één stap op en wordt het werk meteen hervat.

Met een persoonlijk ChatGPT- of Claude-abonnement kunnen je chats standaard worden gebruikt om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de melding.

## Meteen naar ChatGPT

Met een ChatGPT-abonnement kun je inloggen voor The Machine zelf, onder **Instellingen**, **Model**. Je verzoeken gaan dan rechtstreeks naar ChatGPT, zodat je sneller antwoord krijgt. Dat geldt voor antwoorden, vragen in Zoeken en Help en wijzigingen in een concept. Dit telt mee voor je ChatGPT-abonnement, net als voorheen. Dit werkt alleen met ChatGPT Go, Plus, Pro of Business, niet met een gratis abonnement.

Als je Machine al met je ChatGPT-abonnement werkt, kan er op **To-do's** een kaart verschijnen die je vraagt nog een keer in te loggen. Tot die tijd werkt alles zoals nu. Met **Later** verberg je de kaart een week lang, een paar keer. De knop blijft staan in **Instellingen**, **Model**.

Na het inloggen schakelt je Machine zelf over. Als je abonnement geen toegang heeft tot het model dat je hebt gekozen, of als iemand in je gezin vragen stelt aan je Machine, blijft alles zoals het was. Bij **Instellingen**, **Model** staat waarom.

Als ChatGPT je login ooit beëindigt, werkt je Machine weer zoals voorheen en vraagt hij je opnieuw in te loggen.

Bij **Ook voor werk dat hij zelf doet** kies je of controles, briefings en concepten ook deze login gebruiken.

Je vraag en de berichten die nodig zijn om die te beantwoorden, gaan naar OpenAI. Als deze optie aanstaat, gaan ook de gegevens die hij leest voor controles, briefings en concepten naar OpenAI. Een vraag van iemand in je gezin gebruikt deze login nooit.

Je logt in op de eigen pagina van ChatGPT. In de app van The Machine op je telefoon of computer, en op de computer waarop je Machine draait, ben je daarna vanzelf weer ingelogd. In een andere browser kopieer je één adres aan het einde: nadat je toestemming hebt gegeven, verschijnt er een pagina die niet opent. Kopieer het adres en plak het in **Instellingen**, **Model**.

De login wordt alleen bewaard op de computer of server waarop je Machine draait. Nergens anders. Als je bent ingelogd, kun je de login bekijken en op elk apparaat uitloggen.

Voor een ChatGPT Business-abonnement is eerst één instelling nodig: een globale beheerder opent [deze pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) en stelt **Use ChatGPT plan** in op **Allowed**. Tot dat is gebeurd, meldt ChatGPT dat je organisatie de toegang beperkt. Ben jij niet de beheerder? Met **Een notitie voor hen kopiëren** kopieer je de tekst om door te sturen. Log daarna opnieuw in.

Als je bent ingelogd, is **Ook voor werk dat hij zelf doet** een tweede optie. Die staat uit totdat je hem inschakelt. Het gaat om controles, briefings en concepten die hij voorbereidt. Ook de berichten daarvoor gaan naar OpenAI.

Met **Gebruik beheren** open je de instellingen van ChatGPT. Daar zie je wat je apps hebben gebruikt en kun je voor elke app een limiet instellen. Als er **Gebruiks limiet bereikt** staat, wachten die antwoorden totdat ChatGPT weer ruimte heeft.

Met **Uitloggen** beëindig je de login daar en op je computer. Je andere ChatGPT-login blijft ongewijzigd.

## Model en denktijd voor chats

Kies onder **Chats** het model en de denktijd voor je to-do-chats en Help. Je ziet alleen de modellen en niveaus die je login ondersteunt.

Als er een nieuwere versie uitkomt van een model in je lijst, kan je Machine die aan de keuzelijst toevoegen. Hij controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI heeft eigen modellen.

Met meer denktijd beantwoordt het model moeilijke vragen beter, maar het is trager en gebruikt meer van je abonnement. **Extra lange denktijd** schakelt hulpmodellen in voor de moeilijkste vragen en gebruikt het meest. Een nieuwe Machine begint met **Korte denktijd**. Dat geeft goede resultaten en gebruikt veel minder van je abonnement. Een wijziging geldt vanaf je volgende bericht.

Wil je dit voor één chat wijzigen? Tik dan op het model of de denktijd onder het invoervak. Kies de optie uit Instellingen opnieuw om de instelling te volgen.

Controles, je profiel en concepten die vooraf worden klaargezet, gebruiken hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten voor 5 uur en per week van een ChatGPT- of Claude-abonnement, zie je hoeveel er is gebruikt en wanneer elke limiet wordt gereset. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet voor 5 uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de wekelijkse limiet. Ander werk gebruikt ongeveer een zevende van het wekelijkse gebruik per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Als GPT Astra je hoofdmodel is, gebruikt werk op de achtergrond het nieuwste geschikte Sol-model in je lijst van dezelfde aanbieder. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra hij een geschikt model vindt. Tot die tijd, of als je het enige Sol-model verwijdert, blijft werk op de achtergrond je hoofdmodel gebruiken. Astra wordt niet als terugvalmodel op de achtergrond gebruikt. Je chats blijven het model gebruiken dat je hebt gekozen.

Met een ChatGPT-login en OpenClaw ouder dan 2026.11.10 gebruikt werk op de achtergrond GPT-6.1 Sol in plaats van GPT-6.2 Sol, als dat is toegestaan. In die versie gebruikt GPT-6.2 Sol de gecachte instructies niet opnieuw en verbruikt het meer van je abonnement.

Voordat een controle begint, haalt een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, aanbiedingen en appmeldingen eruit waarvoor duidelijk niets nodig is. Zo gebruikt de controle minder van je abonnement. Je kunt deze berichten nog steeds doorzoeken. Berichten van mensen, facturen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als er nog resets over zijn op je ChatGPT-abonnement, verschijnt er bij To-do's een korte melding zodra het werk op de achtergrond langzamer gaat. Dat gebeurt bij ongeveer 65% van de limiet voor 5 uur of 90% van de wekelijkse limiet. De melding toont hoeveel je hebt gebruikt en hoeveel resets er nog zijn. Met **Een reset gebruiken** begin je opnieuw aan de limieten, nadat je dit hebt bevestigd. Met × verberg je de melding totdat die limiet wordt gereset. Zonder resets verschijnt er geen nieuwe melding.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd staat er bij To-do's en Instellingen **Resets inschakelen**. Daarmee open je de Codex-stap op je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Als een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Als er resets beschikbaar zijn op je ChatGPT-abonnement, begin je met **Een reset gebruiken** opnieuw aan de limieten. Op een gehoste Machine zonder ingelogde Codex opent **Resets inschakelen** je installatiepagina. In andere gevallen opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet wordt bereikt voordat je voor het eerst kijkt, staat dat bij To-do's. De eerste controle begint vanzelf zodra de limiet wordt gereset. Als het tegoed op is van het account bij je API-sleutel, voeg je tegoed toe bij de aanbieder. De eerste controle begint dan binnen een paar minuten vanzelf. Een API-sleutel zonder uitleesbare gebruikslimieten, zoals een gratis Gemini-sleutel, telt als beperkt als de aanbieder hem blijft weigeren. Het werk wacht dan een halfuur tussen pogingen.

De limieten van een gratis accountsleutel zijn te laag voor je Machine. Wachten lost dat niet op. Als een sleutel voor een gratis account, of een Gemini-sleutel die niet één korte test aankan, de limiet bereikt, staat er bij **Wacht op jou**: "Je AI-sleutel bereikt steeds zijn limiet, zoals sleutels voor gratis accounts." Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over.

Als je AI niet op tijd antwoordt op de korte test of nog aan het opstarten is, staat er bij To-do's: "Je AI heeft nog niet geantwoord. Over een paar minuten probeert hij het opnieuw." Je hoeft niets te doen. De test wordt vanzelf opnieuw uitgevoerd.

Als je AI-aanbieder je API-sleutel of de facturering weigert voordat je voor het eerst kijkt, bijvoorbeeld omdat de sleutel is verwijderd, wacht de eerste controle. Bij **Wacht op jou** staat: "Je API-sleutel werkt niet meer. Controleer het tegoed, voeg een nieuwe sleutel toe of gebruik een andere AI."

Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel plakt. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel een korte test beantwoordt, begint de eerste controle vanzelf.

Voor andere limieten vraagt een gehoste Machine die Inbegrepen AI aanbiedt je dit zodra de limiet is bereikt: "Je ChatGPT-limiet is bereikt. Wil je Inbegrepen AI gebruiken totdat de limiet wordt gereset?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Bij **AI** staat ook: "Je login werkt. De limiet wordt om 16:30 gereset." Voor een limiet hoef je niet opnieuw in te loggen.

Nadat je opnieuw bent ingelogd bij ChatGPT of Claude, test **AI** de login met één korte vraag. Je ziet "Het werkt" of wat er mis is. Na het inloggen bij ChatGPT start je Machine eerst opnieuw op. Dat duurt ongeveer een minuut.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat: "Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset." Na de reset neemt je eigen model vanzelf weer over. Als je maandelijkse gebruik van Inbegrepen op is, geldt de limiet weer zoals voorheen.

Als Inbegrepen AI voor deze maand op is en je ook bij ChatGPT of Claude bent ingelogd, doet die AI het werk totdat de nieuwe maand begint. Bovenaan het dashboard staat dat, bijvoorbeeld: "Inbegrepen AI is op tot 1 jan. Je ChatGPT doet het werk tot die tijd." Daarna is Inbegrepen AI vanzelf weer beschikbaar. Een API-sleutel neemt het alleen over als die eerder je hoofdmodel gebruikte.

Met **ChatGPT niet meer gebruiken** beëindig je dit. Dat blijft ook in de volgende maanden zo. Je kunt dit weer inschakelen onder Instellingen, **Model**.

Als je geen eigen AI hebt, of die ook aan de limiet zit, wacht het werk. Bovenaan het dashboard staat dat, bijvoorbeeld: "De gebruikslimiet van Inbegrepen AI is bereikt. Wordt gereset op 1 jan." De melding kan een minuut of twee later verschijnen.

## Met een terugvalmodel

Als je Machine een terugvalmodel heeft op een ander abonnement of bij een andere aanbieder, neemt dat het over zodra een limiet wordt bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt. Je terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, wordt het werk weer gepauzeerd.

Als de AI-dienst voor een to-do overbelast is of even niet reageert, gaat de to-do verder met een werkend terugvalmodel dat je hebt ingesteld, zelfs als hij al hulpmiddelen gebruikt. Zonder een werkend terugvalmodel wacht de to-do en probeert hij het maximaal zes uur lang opnieuw. Nieuwe to-do's starten nog steeds met je gebruikelijke model.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt voor de rest van The Machine. Op een gehoste Machine wijzig je dit op je installatiepagina, onder Je AI, of met **Je AI wijzigen** onder het model. Lees op je eigen computer [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [modellenhandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
