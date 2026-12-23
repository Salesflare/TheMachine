---
title: Model
area: settings
summary: Welk AI-model je antwoorden geeft, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 5c77c64bb09123d6
---
**Instellingen**, **Model** laat zien welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT die aan je Machine zijn gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Lees [Wisselen of een AI toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als je gehoste account dit ondersteunt, kun je bij **AI** kiezen voor **Inbegrepen** of **Je eigen**. Je kunt altijd weer terugschakelen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: concepten gebruiken GPT-6.1 Terra, al het andere GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Terwijl Inbegrepen actief is, laat een balk zien hoeveel van je maandelijkse gebruik op is en wanneer het wordt gereset.

De balk is vol zodra er te weinig van de maand over is voor de volgende aanvraag.

Met Inbegrepen worden minder to-do's vooraf als concept klaargezet, zodat ze nooit je maandelijkse gebruik opmaken.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Je AI in je account, waar je kunt inloggen. Totdat je een eigen model koppelt, blijft Inbegrepen werken. Zodra je maandelijkse gebruik van Inbegrepen op is, verschijnt **Je eigen model koppelen** daar ook. Schakel je over naar Inbegrepen nadat de limiet van je eigen abonnement is bereikt, dan kan je werk meteen doorgaan: de limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over als het een testbericht beantwoordt. Lukt dat niet, dan blijft Inbegrepen werken en staat bij **AI** waarom, bijvoorbeeld: 'Je AI heeft niet op tijd geantwoord.' of 'Je AI heeft de gebruikslimiet bereikt.' Met **Opnieuw proberen** vraag je het nog eens aan je eigen model.

Als een gehoste Machine geen werkende AI heeft, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, staat dat bovenaan **To-do's**. Met **Opnieuw inloggen** open je Je AI en met **Inbegrepen AI gebruiken** kun je met één druk op de knop weer aan het werk.

Op een gehoste Machine met een ChatGPT-login is het hoofdmodel GPT-6.2 Sol. Dat geeft sneller antwoord dan GPT-6.1 Sol, voor dezelfde prijs.

Als je ChatGPT-login verloopt, zie je dat bij **Wacht op jou**. Tijdens je werkuren laat je Machine je dit ook één keer weten via een melding op je telefoon, Telegram en e-mail, afhankelijk van je instellingen. Ben je drie dagen later nog steeds uitgelogd? Dan krijg je nog één e-mail met het aantal berichten dat wacht. Met **Opnieuw inloggen** hervat het achtergrondwerk. Dezelfde melding geldt voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. Hij verlengt de login op tijd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat dit niet werkt of steeds mislukt, dan blijft je login gewoon werken en krijgt het team hiervan een melding.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je dit bij **Wacht op jou** en krijg je een e-mail. Als de login is verlopen, krijg je één melding en, als die nog niet is verstuurd, ook die e-mail. Tot je opnieuw inlogt, staat achtergrondwerk stil. Met **Opnieuw inloggen** los je dit in één stap op en wordt het werk meteen hervat.

Een persoonlijk ChatGPT- of Claude-abonnement kan je chats standaard gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Meteen naar ChatGPT

Op je eigen computer kan je Machine onder **Instellingen**, **Model** de optie **Doorgaan met ChatGPT** aanbieden (staat nu uit, `chatgpt_own_sign_in` in config.json). Wat je dan vraagt, gaat rechtstreeks naar ChatGPT, zodat je sneller antwoord krijgt. Dit geldt voor antwoorden, vragen in Zoeken en Hulp en wijzigingen aan een concept. Zoals altijd telt dit mee voor je ChatGPT-abonnement.

Je vraag en de berichten die nodig zijn om die te beantwoorden, gaan naar OpenAI. Een vraag van iemand in je Family gebruikt deze login nooit.

Je logt in op de eigen pagina van ChatGPT, in een browser op de computer waarop je Machine draait. De knop verschijnt alleen daar, niet op je telefoon of een andere computer. Je Machine bewaart de login alleen op die computer. Zodra je bent ingelogd, zie je de optie en kun je op elk apparaat uitloggen.

Voor een ChatGPT Business-abonnement is eerst één instelling nodig: een algemene beheerder opent [deze pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) en zet **Use ChatGPT plan** op **Allowed**. Tot die tijd meldt ChatGPT dat je organisatie de toegang beperkt. Ben je niet de beheerder? Met **Kopieer een notitie voor je beheerder** kopieer je de tekst om door te sturen. Druk daarna opnieuw op **Doorgaan met ChatGPT**.

Als je bent ingelogd, is **Ook voor werk dat hij zelf doet** een tweede optie. Die staat uit totdat je hem inschakelt en geldt voor controles, briefings en concepten die je Machine voorbereidt. Ook de berichten hiervoor gaan naar OpenAI.

Met **Gebruik beheren** open je de instellingen van ChatGPT. Daar zie je wat je apps hebben gebruikt en kun je voor elke app een limiet instellen. Bij **Gebruiks limiet bereikt** wachten die antwoorden totdat ChatGPT weer ruimte heeft.

Met **Uitloggen** beëindig je de login daar en op je computer. Je andere ChatGPT-login blijft zoals die is.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Wanneer er een nieuwere versie verschijnt van een model dat al in je lijst staat, kan je Machine die aan de keuzelijst toevoegen. Hij controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert blijft verwijderd. Inbegrepen AI houdt zijn eigen modellen.

Meer denkwerk geeft betere antwoorden op lastige vragen, maar duurt langer en gebruikt meer van je abonnement. **Ultra denkwerk** schakelt helpers in voor de lastigste vragen en gebruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**: goede resultaten voor veel minder van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je dit voor één chat aanpassen? Tik dan op het model of het niveau van het denkwerk onder het berichtvak. Kies de optie Instellingen opnieuw om de instellingen te volgen.

Controles, je profiel en concepten die vooraf worden klaargezet houden hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van 5 uur en per week bij een ChatGPT- of Claude-abonnement, zie je hoeveel er is gebruikt en wanneer elke limiet wordt gereset. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondwerk laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet van 5 uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Als GPT Astra je hoofdmodel is, gebruikt achtergrondwerk de nieuwste geschikte Sol in je lijst van dezelfde aanbieder. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra hij een geschikt model vindt. Tot die tijd, of als je de enige Sol verwijdert, blijft achtergrondwerk je hoofdmodel gebruiken. Astra wordt niet als alternatief voor achtergrondwerk gebruikt. Voor je chats blijft het model dat je hebt gekozen actief.

Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruikt achtergrondwerk GPT-6.1 Sol in plaats van GPT-6.2 Sol, als dat is toegestaan. In die versie hergebruikt GPT-6.2 Sol zijn gecachte instructies niet, waardoor het meer van je abonnement gebruikt.

Voor een controle haalt een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, reclame en appmeldingen eruit die duidelijk geen aandacht nodig hebben. Zo gebruikt de controle minder van je abonnement. De berichten blijven doorzoekbaar. Berichten van personen, facturen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als je ChatGPT-abonnement nog resets over heeft, verschijnt er in To-do's een korte melding zodra achtergrondwerk langzamer gaat: bij ongeveer 65% van de limiet van 5 uur of 90% van de weeklimiet. Je ziet hoeveel er is gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je de limieten opnieuw, nadat je dit hebt bevestigd. Met × verberg je de melding totdat die limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd zie je in To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap van je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Als een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder vanaf waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets, dan begint **Een reset gebruiken** de limieten opnieuw. Op een gehoste Machine zonder ingelogde Codex opent **Resets inschakelen** je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet al is bereikt voordat je voor het eerst kijkt, staat dat in To-do's. De eerste controle start vanzelf zodra de limiet is gereset. Heeft het account van een API-sleutel geen tegoed meer, voeg dan tegoed toe bij je aanbieder. De eerste controle start dan binnen enkele minuten vanzelf. Een API-sleutel zonder uitleesbare gebruikslimieten, zoals een gratis Gemini-sleutel, wordt als beperkt beschouwd als de aanbieder hem blijft weigeren. Het werk wacht dan een halfuur tussen pogingen.

De limieten van een sleutel met een gratis abonnement zijn te laag voor je Machine. Wachten helpt niet. Als een sleutel met een gratis abonnement, of een Gemini-sleutel die een korte test niet aankan, de limiet bereikt, staat bij **Wacht op jou**: 'Je AI-sleutel loopt steeds tegen de limieten aan, zoals dat bij sleutels met een gratis abonnement gebeurt.' Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI, en met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over.

Als je AI niet op tijd op de korte test reageert, of OpenClaw nog wordt gestart, staat er in To-do's: 'Je AI heeft nog niet geantwoord. Over een paar minuten probeert hij het opnieuw.' Je hoeft niets te doen: de test wordt vanzelf opnieuw uitgevoerd.

Als je AI-aanbieder je API-sleutel of facturering weigert voordat je voor het eerst kijkt, bijvoorbeeld omdat de sleutel is verwijderd, wacht de eerste controle. Bij **Wacht op jou** staat: 'Je API-sleutel werkt niet meer. Controleer het tegoed, voeg een nieuwe sleutel toe of gebruik een andere AI.'

Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel plakt. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel de korte test beantwoordt, start de eerste controle vanzelf.

Bij andere limieten vraagt een gehoste Machine die Inbegrepen AI aanbiedt, zodra de limiet is bereikt: 'Je ChatGPT-limiet is bereikt. Wil je Inbegrepen AI gebruiken totdat de limiet wordt gereset?' Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat ook bij de AI-stap op je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat dan: 'Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset.' Na de reset neemt je eigen model vanzelf weer over. Zodra het maandelijkse gebruik van Inbegrepen op is, moet je zoals voorheen wachten tot de limiet wordt gereset.

Als Inbegrepen AI je hoofdmodel is en het maandelijkse gebruik op is, wacht het werk tot de nieuwe maand. Bovenaan het dashboard staat dat ook, bijvoorbeeld: 'De gebruikslimiet van Inbegrepen AI is bereikt. Wordt op 1 jan. gereset.' Schakel vóór die tijd over naar je eigen model via **Instellingen**, **Model**.

## Met een alternatief

Heeft je Machine een alternatief model bij een ander abonnement of een andere aanbieder, dan neemt dat het over zodra een limiet is bereikt en hoeft er niets te wachten. Bovenaan het dashboard staat: 'ChatGPT-limiet bereikt. Het alternatief wordt gebruikt.' Als het alternatieve model niet meer werkt, worden de onderbrekingen hervat.

Als de AI-dienst voor een to-do overbelast is of even niet reageert, gaat de to-do verder met een werkend alternatief dat je hebt ingesteld, ook als hij al tools gebruikt. Zonder werkend alternatief wacht de to-do en probeert hij het tot zes uur lang opnieuw. Nieuwe to-do's starten nog steeds met het gebruikelijke model.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt door de rest van The Machine gebruikt. Op een gehoste Machine wijzig je dit op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Gebruik je je eigen computer, lees dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
