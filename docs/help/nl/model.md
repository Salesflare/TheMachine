---
title: Model
area: settings
summary: Welke AI voor je antwoordt, hoeveel denktijd hij gebruikt en hoeveel van de limieten van je abonnement al op zijn.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 7bedea13f4bd5d01
---
Onder **Instellingen** en **Model** zie je welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT die aan je Machine is gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Bekijk [Wisselen van AI of een AI toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als je gehoste account dit aanbiedt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: voor concepten GPT-6.1 Terra en voor de rest GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Terwijl Inbegrepen actief is, laat een balk zien hoeveel van het gebruik van deze maand op is en wanneer het wordt gereset.

De balk is vol zodra er voor de rest van de maand te weinig gebruik over is voor het volgende verzoek.

Met Inbegrepen worden minder to-do's vooraf opgesteld. Het tempo is zo ingesteld dat je maandelijkse gebruik niet opraakt.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. **Je eigen model koppelen** opent Je AI in je account, waar je kunt inloggen. Zolang je nog geen eigen AI hebt gekoppeld, staat dat bij **AI** en blijft Inbegrepen werken. Als je maandelijkse gebruik van Inbegrepen op is en je nog geen eigen AI hebt, verschijnt **Je eigen model koppelen** daar ook.

Als je na het bereiken van de limiet van je eigen abonnement overschakelt op Inbegrepen, kan je werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen AI neemt het pas over als hij antwoord geeft op een testbericht. Lukt dat niet, dan blijft Inbegrepen actief en staat bij **AI** waarom, bijvoorbeeld: "Je AI antwoordde niet op tijd." of "Je AI heeft de gebruikslimiet bereikt." Met **Opnieuw proberen** probeert je Machine het nog eens met je eigen AI.

Een gehoste Machine zonder werkende AI, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, laat dat bovenaan **To-do's** zien. **Opnieuw inloggen** opent Je AI en met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop doorgaan.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het antwoordt sneller dan GPT-6.1 Sol, voor dezelfde prijs.

Als je ChatGPT-login verloopt, laat **Wacht op jou** dat zien. Tijdens je werkuren laat je Machine het je ook één keer weten via een telefoonmelding, Telegram en e-mail, afhankelijk van je instellingen. Ben je drie dagen later nog steeds uitgelogd? Dan krijg je nog één e-mail, met het aantal berichten dat wacht. Met **Opnieuw inloggen** gaat het achtergrondwerk weer verder. Dit geldt ook voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. Hij vernieuwt je login op tijd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat het niet werkt of steeds mislukt, dan werkt je login nog wel en krijgt het team hiervan bericht.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt hij ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren laat **Wacht op jou** dat zien en krijg je één e-mail. Als de login is verlopen, krijg je één melding en, als die nog niet is verstuurd, ook die e-mail. Totdat je opnieuw inlogt, wacht het achtergrondwerk. Met **Opnieuw inloggen** los je dit in één stap op en gaat het werk meteen weer verder.

Een persoonlijk ChatGPT- of Claude-abonnement kan je chats standaard gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Rechtstreeks naar ChatGPT

Op je eigen computer kan je Machine onder **Instellingen** en **Model** de optie **Doorgaan met ChatGPT** aanbieden (staat nu uit, `chatgpt_own_sign_in` in config.json). Wat je dan vraagt, gaat rechtstreeks naar ChatGPT, zodat je sneller antwoord krijgt. Dit geldt voor antwoorden, vragen in Zoeken en Hulp en wijzigingen aan een concept. Zoals altijd telt het mee voor je ChatGPT-abonnement.

Je vraag en de berichten die nodig zijn om erop te antwoorden, gaan naar OpenAI. Een vraag van iemand in je Family gebruikt deze login nooit.

Je logt in op de eigen pagina van ChatGPT. In de app van The Machine op je telefoon of computer, en op de computer waarop je Machine draait, ben je daarna vanzelf weer ingelogd. In een andere browser kopieer je aan het einde één adres. Nadat je akkoord bent gegaan, verschijnt een pagina die niet opent. Kopieer het adres en plak het onder **Instellingen** en **Model**.

Je Machine bewaart de login alleen op zijn eigen computer. Als je bent ingelogd, kun je dit op elk apparaat zien en uitloggen.

Voor een ChatGPT Business-abonnement is eerst één instelling nodig. Een globale beheerder opent [deze pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) en stelt **Use ChatGPT plan** in op **Allowed**. Tot die tijd geeft ChatGPT aan dat je organisatie de toegang beperkt. Ben je niet de beheerder? Met **Een notitie voor hen kopiëren** kopieer je de tekst om naar diegene te sturen. Druk daarna opnieuw op **Doorgaan met ChatGPT**.

Als je bent ingelogd, is **Ook voor werk dat hij zelf doet** een tweede optie. Die staat uit totdat je hem inschakelt. Het gaat om controles, briefings en concepten die je Machine voorbereidt. Ook de berichten hiervoor gaan naar OpenAI.

Met **Gebruik beheren** open je de instellingen van ChatGPT. Daar zie je wat je apps hebben gebruikt en kun je voor elke app een limiet instellen. Als er **Gebruiks limiet bereikt** staat, wachten die antwoorden tot ChatGPT weer ruimte heeft.

Met **Uitloggen** beëindig je de login daar en op je computer. Je andere ChatGPT-login blijft ongewijzigd.

## Model en denktijd voor chats

Kies onder **Chats** het model en de denktijd voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Als er een nieuwere versie verschijnt van een model dat al in je lijst staat, kan je Machine die aan de keuzelijst toevoegen. Hij controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI gebruikt eigen modellen.

Met meer denktijd beantwoordt je Machine lastige vragen beter, maar hij is trager en gebruikt meer van je abonnement. **Ultra-denktijd** schakelt hulpen in voor de lastigste vragen en gebruikt het meest. Een nieuwe Machine begint met **Lage denktijd**. Dat geeft goede resultaten en gebruikt veel minder van je abonnement. Een wijziging geldt vanaf je volgende bericht.

Wil je dit voor één chat wijzigen? Tik dan onder het berichtveld op het model of de denktijd. Kies de instelling opnieuw om de voorkeuren onder Instellingen te volgen.

Controles, je profiel en concepten die vooraf worden voorbereid, houden hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van ChatGPT of Claude voor vijf uur en een week, zie je hoeveel er is gebruikt en wanneer elke limiet wordt gereset. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondwerk laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet voor vijf uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Als GPT Astra je hoofdmodel is, gebruikt achtergrondwerk het nieuwste geschikte Sol-model in je lijst van dezelfde aanbieder. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra hij een geschikt model vindt. Tot die tijd, of als je het enige Sol-model verwijdert, blijft achtergrondwerk je hoofdmodel gebruiken. Astra wordt niet als reserve voor achtergrondwerk gebruikt. Voor je chats blijft het model dat je hebt gekozen actief.

Als je bent ingelogd bij ChatGPT en OpenClaw ouder is dan 2026.11.10, gebruikt achtergrondwerk GPT-6.1 Sol in plaats van GPT-6.2 Sol, als dat is toegestaan. In die versie hergebruikt GPT-6.2 Sol de gecachte instructies niet en gebruikt hij daardoor meer van je abonnement.

Vóór een controle filtert een klein model nieuwsbrieven, promoties en appmeldingen eruit die duidelijk niets nodig hebben. Zo gebruiken controles minder van je abonnement. De berichten blijven doorzoekbaar. Berichten van een persoon, een rekening, een beveiligingswaarschuwing of een inlogcode worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als er nog resets over zijn voor je ChatGPT-abonnement, verschijnt er in To-do's een korte melding zodra achtergrondwerk trager wordt: bij ongeveer 65% van de limiet voor vijf uur of 90% van de weeklimiet. Je ziet hoeveel er is gebruikt en hoeveel resets er nog zijn. Met **Een reset gebruiken** begin je opnieuw aan de limieten, nadat je dit hebt bevestigd. Met × verberg je de melding totdat die limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd zie je in To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap van je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Als een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Als je ChatGPT-abonnement resets heeft, begint **Een reset gebruiken** opnieuw aan de limieten. Op een gehoste Machine zonder ingelogde Codex opent **Resets inschakelen** in plaats daarvan je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet wordt bereikt voordat je voor het eerst kijkt, staat dat in To-do's. De eerste controle start vanzelf zodra de limiet wordt gereset. Als het tegoed van een account met een API-sleutel op is, voeg je tegoed toe bij je aanbieder. De eerste controle start dan binnen enkele minuten vanzelf. Een API-sleutel waarvoor geen gebruikslimieten beschikbaar zijn, zoals een gratis Gemini-sleutel, geldt als beperkt als de aanbieder de sleutel blijft weigeren. Het werk wacht dan een halfuur tussen pogingen.

De limieten van een sleutel voor een gratis abonnement zijn te laag voor je Machine. Wachten lost dat niet op. Als zo'n sleutel, of een Gemini-sleutel die niet eens één korte test aankan, de limiet bereikt, laat **Wacht op jou** dit zien: "Je AI-sleutel blijft tegen limieten aanlopen, zoals dat bij gratis sleutels gebeurt." Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI en schakel je met **Inbegrepen AI gebruiken** met één druk op de knop over.

Als je AI niet op tijd antwoordt op de korte test of nog wordt opgestart, staat er in To-do's: "Je AI heeft nog niet geantwoord. Over een paar minuten probeert hij het opnieuw." Je hoeft niets te doen. De test wordt vanzelf opnieuw uitgevoerd.

Als je AI-aanbieder je API-sleutel of facturering weigert voordat je voor het eerst kijkt, bijvoorbeeld omdat de sleutel is verwijderd, wacht de eerste controle. **Wacht op jou** laat dan zien: "Je API-sleutel werkt niet meer. Controleer het tegoed, voeg een nieuwe sleutel toe of gebruik een andere AI."

Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel kunt plakken. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel antwoord geeft op een korte test, start de eerste controle vanzelf.

Voor andere limieten vraagt een gehoste Machine met Inbegrepen AI je na het bereiken van de limiet één keer: "Je ChatGPT-limiet is bereikt. Wil je Inbegrepen AI gebruiken totdat de limiet wordt gereset?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat bij de AI-stap op je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat dan: "Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset." Na de reset neemt je eigen model vanzelf weer over. Als het maandelijkse gebruik van Inbegrepen op is, geldt de limiet weer zoals daarvoor.

Als het maandelijkse gebruik van Inbegrepen op is en je ook bent ingelogd bij ChatGPT of Claude, doet die AI het werk tot de nieuwe maand begint. Bovenaan het dashboard staat bijvoorbeeld: "Inbegrepen AI is op tot 1 jan. Je ChatGPT doet het werk tot die tijd." Daarna is Inbegrepen AI vanzelf weer beschikbaar. Een API-sleutel neemt het alleen over als die eerder je hoofdmodel gebruikte.

Met **Stoppen met ChatGPT** schakel je dit uit. Dat blijft ook in volgende maanden zo. Je kunt het weer inschakelen onder Instellingen, **Model**.

Als je geen eigen AI hebt, of die ook de limiet heeft bereikt, wacht het werk. Bovenaan het dashboard staat bijvoorbeeld: "De gebruikslimiet voor Inbegrepen AI is bereikt. Wordt gereset op 1 jan."

## Met een reserve

Als je Machine een reservemodel heeft op een ander abonnement of bij een andere aanbieder, neemt dat het over zodra een limiet is bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt, je reserve wordt gebruikt." Als de reserve niet meer werkt, worden de pauzes weer ingeschakeld.

Als de AI-service voor een to-do overbelast is of even niet reageert, gaat de to-do verder met een werkende reserve die je hebt ingesteld, zelfs als de to-do al hulpmiddelen gebruikt. Zonder werkende reserve wacht de to-do en probeert hij het maximaal zes uur opnieuw. Nieuwe to-do's starten nog steeds met het model dat je normaal gebruikt.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt voor de rest van The Machine. Op een gehoste Machine wijzig je het op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Bekijk op je eigen computer [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
