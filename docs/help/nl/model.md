---
title: Model
area: settings
summary: Welk AI-model je antwoorden geeft, hoeveel denkwerk het doet en hoeveel van de limieten van je abonnement het heeft gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 8eaef1e8ef13437c
---
**Instellingen**, **Model** laat zien welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT dat aan je Machine is gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Bekijk [Wisselen van AI of een AI toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als je gehoste account dit aanbiedt, kun je met **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: concepten gebruiken GPT-6.1 Terra, de rest GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Zolang Inbegrepen actief is, laat een balk zien hoeveel van het gebruik voor deze maand op is en wanneer het wordt gereset.

De balk is vol zodra er voor de rest van de maand te weinig gebruik over is voor het volgende verzoek.

Met Inbegrepen worden minder to-do's vooraf klaargezet, zodat ze nooit het gebruik voor de maand opmaken.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Je AI in je account, waar je kunt inloggen. Zolang je niets van jezelf hebt gekoppeld, staat dat bij **AI** en blijft Inbegrepen werken. Is het gebruik voor deze maand op en heb je nog geen eigen AI, dan zie je daar ook **Je eigen model koppelen**.

Als je overschakelt naar Inbegrepen nadat de limiet van je eigen abonnement is bereikt, kan het werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen AI neemt het pas over als hij een testbericht beantwoordt. Lukt dat niet, dan blijft Inbegrepen actief en staat bij **AI** waarom, bijvoorbeeld: "Je AI antwoordde niet op tijd." of "Je AI heeft de gebruikslimiet bereikt." Met **Opnieuw proberen** vraag je het nog eens aan je eigen AI.

Als een gehoste Machine geen werkende AI heeft, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, staat dat bovenaan bij **To-do's**: met **Opnieuw inloggen** open je Je AI en met **Inbegrepen AI gebruiken** kan het werk meteen doorgaan.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het antwoordt sneller dan GPT-6.1 Sol voor dezelfde prijs.

Als je ChatGPT-login verloopt, zie je dat bij **Wacht op jou**. Tijdens werkuren laat je Machine je daarover ook één keer iets weten via een telefoonmelding, Telegram en e-mail, afhankelijk van je instellingen. Ben je drie dagen later nog steeds uitgelogd? Dan krijg je nog één e-mail met het aantal berichten dat wacht. Met **Opnieuw inloggen** kan het werk op de achtergrond weer doorgaan. Dit geldt ook voor logins van andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat dat bij **Ingelogd gehouden door The Machine**. Hij vernieuwt de login op tijd, op een rustig moment en nooit terwijl er iets actief is. Staat er dat dit niet lukt of blijft mislukken, dan werkt je login nog steeds en krijgt het team hiervan een melding.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt hij ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je dit bij **Wacht op jou** en krijg je één e-mail. Is de login verlopen, dan krijg je één melding en, als je die nog niet had ontvangen, die e-mail. Het werk op de achtergrond wacht totdat je opnieuw inlogt. Met **Opnieuw inloggen** los je dit in één stap op en gaat het werk meteen weer verder.

Een persoonlijk ChatGPT- of Claude-abonnement kan je chats standaard gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Rechtstreeks naar ChatGPT

Op je eigen computer kan je Machine onder **Instellingen**, **Model** de optie **Doorgaan met ChatGPT** aanbieden (staat voorlopig uit, `chatgpt_own_sign_in` in config.json). Wat je dan vraagt, gaat rechtstreeks naar ChatGPT. Zo krijg je sneller antwoord op berichten, vragen in Zoeken en Help, en wijzigingen aan een concept. Net als eerder telt dit mee voor je ChatGPT-abonnement.

Je vraag en de berichten die nodig zijn om die te beantwoorden, gaan naar OpenAI. Een vraag van iemand in je Family gebruikt deze login nooit.

Je logt in op de eigen pagina van ChatGPT. In de app van The Machine op je telefoon of computer en op de computer waarop je Machine draait, word je vanzelf weer ingelogd. In een andere browser kopieer je op het einde één adres: nadat je akkoord bent gegaan, verschijnt er een pagina die niet opent. Kopieer het adres en plak het in **Instellingen**, **Model**.

Je Machine bewaart de login alleen op zijn eigen computer. Zodra je bent ingelogd, kun je dat zien en je op elk apparaat afmelden.

Voor een ChatGPT Business-abonnement moet eerst één instelling worden aangepast: een globale beheerder opent [deze pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) en zet **ChatGPT-abonnement gebruiken** op **Toegestaan**. Tot die tijd meldt ChatGPT dat je organisatie de toegang beperkt. Ben je niet de beheerder? Met **Een notitie voor hen kopiëren** kopieer je de tekst om naar hen te sturen. Druk daarna opnieuw op **Doorgaan met ChatGPT**.

Als je bent ingelogd, is **Ook voor werk dat hij zelf doet** een tweede optie. Die staat uit totdat je hem inschakelt. Het gaat om controles, briefings en concepten die je Machine voorbereidt. Ook de berichten daarvoor gaan naar OpenAI.

Met **Gebruik beheren** open je de instellingen van ChatGPT. Daar zie je wat je apps hebben gebruikt en kun je voor elke app een limiet instellen. Bij **Gebruiks limiet bereikt** wachten de antwoorden totdat ChatGPT weer ruimte heeft.

Met **Uitloggen** beëindig je de login hier en op je computer. Je andere ChatGPT-login blijft ongewijzigd.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Help. Je ziet alleen de modellen en niveaus die bij je login beschikbaar zijn.

Als er een nieuwere versie uitkomt van een model in je lijst, kan je Machine die aan de keuzelijst toevoegen. Hij controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI houdt zijn eigen modellen.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar gaat langzamer en gebruikt meer van je abonnement. **Ultra denkwerk** schakelt helpers in voor de moeilijkste vragen en gebruikt het meeste. Een nieuwe Machine begint met **Weinig denkwerk**: goede resultaten voor veel minder van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je dit alleen voor één chat wijzigen? Tik dan op het model of het niveau van het denkwerk onder het berichtenveld. Kies opnieuw de instelling uit Instellingen om de voorkeuren van Instellingen te volgen.

Controles, je profiel en concepten die vooraf worden klaargezet, houden hun eigen model.

## Limieten

Heeft je abonnement gebruikslimieten, zoals de limieten van vijf uur en per week bij een ChatGPT- of Claude-abonnement? Dan zie je hoeveel er is gebruikt en wanneer elke limiet wordt gereset. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet voor vijf uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de wekelijkse limiet. Ander werk gebruikt ongeveer een zevende van de wekelijkse limiet per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Als GPT Astra je hoofdmodel is, gebruikt werk op de achtergrond het nieuwste geschikte Sol-model in je lijst van dezelfde aanbieder. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra hij een geschikt model vindt. Tot die tijd, of als je het enige Sol-model verwijdert, blijft werk op de achtergrond je hoofdmodel gebruiken. Astra wordt niet als reserve voor achtergrondwerk gebruikt. Voor je chats blijft het model staan dat je hebt gekozen.

Met een ChatGPT-login en OpenClaw ouder dan 2026.11.10 gebruikt werk op de achtergrond GPT-6.1 Sol in plaats van GPT-6.2 Sol als dat is toegestaan. In die versie hergebruikt GPT-6.2 Sol de gecachte instructies niet en gebruikt het dus meer van je abonnement.

Voor een controle filtert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, aanbiedingen en appmeldingen eruit die duidelijk niets vereisen. Zo gebruiken controles minder van je abonnement. De berichten blijven doorzoekbaar. Berichten van mensen, rekeningen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Zijn er nog resets over voor je ChatGPT-abonnement? Dan toont To-do's een korte melding zodra werk op de achtergrond langzamer gaat: bij ongeveer 65% van de limiet voor vijf uur of 90% van de wekelijkse limiet. Je ziet hoeveel er is gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** reset je de limieten nadat je dit hebt bevestigd. Met × verberg je de melding totdat die limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine kan je Machine resets zien en gebruiken zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd zie je in To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap van je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Als een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets? Met **Een reset gebruiken** reset je de limieten. Op een gehoste Machine waarop Codex niet is ingelogd, opent **Resets inschakelen** in plaats daarvan je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Wordt de limiet bereikt voordat je voor het eerst kijkt? Dan staat dat in To-do's en begint de eerste controle vanzelf zodra de limiet is gereset. Zijn de tegoeden van een API-account op, voeg dan tegoed toe bij je aanbieder. De eerste controle begint binnen enkele minuten vanzelf. Een API-sleutel waarvoor geen gebruikslimieten kunnen worden uitgelezen, zoals een gratis Gemini-sleutel, geldt als beperkt als de aanbieder hem blijft weigeren. Het werk wacht dan telkens een half uur voordat het opnieuw probeert.

De limieten van een sleutel met een gratis abonnement zijn te laag voor je Machine. Wachten helpt niet. Als een sleutel met een gratis abonnement, of een Gemini-sleutel die een korte test niet aankan, de limiet bereikt, staat bij **Wacht op jou**: "Je AI-sleutel bereikt steeds de limiet, zoals bij sleutels met een gratis abonnement." Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI en kun je met **Inbegrepen AI gebruiken** meteen overschakelen.

Als je AI de korte test niet op tijd beantwoordt of OpenClaw nog aan het opstarten is, staat in To-do's: "Je AI heeft nog niet geantwoord. Over een paar minuten probeert hij het opnieuw." Je hoeft niets te doen. De test wordt vanzelf opnieuw uitgevoerd.

Als je AI-aanbieder je API-sleutel of betaling weigert voordat je voor het eerst kijkt, bijvoorbeeld omdat de sleutel is verwijderd, wacht de eerste controle. Bij **Wacht op jou** staat: "Je API-sleutel werkt niet meer. Controleer het tegoed, voeg een nieuwe sleutel toe of gebruik een andere AI."

Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel kunt plakken. Met **Inbegrepen AI gebruiken** schakel je meteen over. Zodra de nieuwe sleutel een korte test beantwoordt, begint de eerste controle vanzelf.

Voor andere limieten vraagt een gehoste Machine met Inbegrepen AI je om een keuze te maken zodra de limiet is bereikt: "Je ChatGPT-limiet is bereikt. Doorgaan met Inbegrepen AI totdat de limiet wordt gereset?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat bij de AI-stap op je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat dan: "Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset." Na de reset neemt je eigen model het vanzelf weer over. Zodra het gebruik van Inbegrepen voor deze maand op is, geldt de limiet weer zoals voorheen.

Is het gebruik van Inbegrepen AI voor deze maand op en ben je ook ingelogd bij ChatGPT of Claude? Dan doet die AI het werk tot de nieuwe maand. Bovenaan het dashboard staat dat, bijvoorbeeld: "Inbegrepen AI is op tot 1 jan. Je ChatGPT doet het werk tot die tijd." Daarna is Inbegrepen AI vanzelf weer beschikbaar. Een API-sleutel neemt het alleen over als die eerder je hoofdmodel gebruikte.

Met **Stoppen met ChatGPT** beëindig je dit. Dat blijft ook in de volgende maanden zo. Schakel het weer in via Instellingen, **Model**.

Heb je geen eigen AI of heeft die ook de limiet bereikt? Dan wacht het werk. Bovenaan het dashboard staat dat, bijvoorbeeld: "De gebruikslimiet van Inbegrepen AI is bereikt. Wordt gereset op 1 jan."

## Met een reserve

Heeft je Machine een reserve-model bij een ander abonnement of een andere aanbieder? Dan neemt dat model het over zodra een limiet is bereikt en hoeft er niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt, je reserve wordt gebruikt." Als het reserve-model niet meer werkt, wordt het werk weer gepauzeerd.

Als de AI-dienst voor een to-do overbelast is of even niet reageert, gaat de to-do verder met een werkende reserve die je hebt ingesteld, zelfs als hij al tools gebruikt. Zonder werkende reserve wacht de to-do en probeert hij het tot zes uur lang opnieuw. Nieuwe to-do's starten nog steeds met je gebruikelijke model.

## Het hoofdmodel wijzigen

Het hoofdmodel is het model dat de rest van The Machine gebruikt. Op een gehoste Machine wijzig je het op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Gebruik je je eigen computer? Bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
