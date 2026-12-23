---
title: Model
area: settings
summary: Welke AI-modellen je werk doen, hoe intensief ze nadenken en hoeveel van je gebruikslimiet ze hebben verbruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: bb980f6589511ca1
---
**Instellingen**, **Model** laat zien welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT die aan je Machine is gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Bekijk [Wisselen van AI of een AI toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als je gehoste account dit aanbiedt, kun je met **AI** kiezen voor **Inbegrepen** of **Je eigen**. Je kunt op elk moment weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Deze optie gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: concepten worden gemaakt met GPT-6.1 Terra, al het andere met GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Zolang Inbegrepen actief is, laat een balk zien hoeveel van je maandelijkse gebruik is verbruikt en wanneer het wordt vernieuwd.

De balk is helemaal vol zodra er deze maand niet genoeg over is voor het volgende verzoek.

Met Inbegrepen worden minder to-do's alvast opgesteld. Het tempo is zo geregeld dat ze nooit je maandelijkse gebruik opmaken.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. **Je eigen model koppelen** opent Je AI in je account, waar je kunt inloggen. Totdat je een eigen model hebt gekoppeld, blijft Inbegrepen werken. Als je maandelijkse gebruik voor Inbegrepen op is, zie je daar ook **Je eigen model koppelen**. Als je na het bereiken van de limiet van je eigen abonnement overschakelt naar Inbegrepen, kan je werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over zodra het een testbericht beantwoordt. Lukt dat niet, dan blijft Inbegrepen werken en vertelt **AI** waarom, bijvoorbeeld: "Je AI heeft niet op tijd geantwoord." of "Je AI heeft de gebruikslimiet bereikt." Met **Opnieuw proberen** vraag je het nog een keer aan je eigen model.

Als een gehoste Machine geen werkende AI heeft, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, staat dat bovenaan bij **To-do's**. Met **Opnieuw inloggen** open je Je AI. Met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop doorgaan.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het antwoordt sneller dan GPT-6.1 Sol voor dezelfde prijs.

Als je ChatGPT-login verloopt, zie je **Wacht op jou**. Tijdens je werkuren laat je Machine je dit ook één keer weten via een telefoonmelding, Telegram en e-mail, afhankelijk van je instellingen. Ben je drie dagen later nog steeds uitgelogd? Dan krijg je nog één e-mail met het aantal berichten dat wacht. Met **Opnieuw inloggen** hervat het achtergrondwerk. Deze melding geldt ook voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. De login wordt vroeg vernieuwd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat dit niet werkt of steeds mislukt, dan blijft je login werken en krijgt het team hiervan bericht.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt deze ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je **Wacht op jou** en krijg je één e-mail. Zodra de login is verlopen, krijg je één melding en ook die e-mail als je die nog niet hebt ontvangen. Tot je opnieuw inlogt, wordt het achtergrondwerk onderbroken. Met **Opnieuw inloggen** los je dit in één stap op en het werk wordt meteen hervat.

Een persoonlijk ChatGPT- of Claude-abonnement kan standaard je chats gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Rechtstreeks naar ChatGPT

Op je eigen computer kan je Machine onder **Instellingen**, **Model** de optie **Doorgaan met ChatGPT** aanbieden. Deze staat voorlopig uit, `chatgpt_own_sign_in` in config.json. Wat je dan vraagt, gaat rechtstreeks naar ChatGPT, zodat je sneller antwoord krijgt. Dit geldt voor antwoorden, vragen in Zoeken en Hulp, en wijzigingen aan een concept. Zoals altijd telt dit mee voor je ChatGPT-abonnement.

Je vraag en de berichten die nodig zijn om die te beantwoorden, worden naar OpenAI gestuurd. Een vraag van iemand in je Family gebruikt deze login nooit.

Je logt in op de eigen pagina van ChatGPT. In de app van The Machine op je telefoon of computer, en op de computer waarop je Machine draait, word je vanzelf weer ingelogd. In een andere browser kopieer je aan het einde één adres. Nadat je akkoord bent gegaan, verschijnt er een pagina die niet wordt geopend. Kopieer het adres en plak het in **Instellingen**, **Model**.

Je Machine bewaart de login alleen op zijn eigen computer. Zodra je bent ingelogd, kun je die vanaf elk apparaat bekijken en uitloggen.

Voor een ChatGPT Business-abonnement is eerst één instelling nodig. Een globale beheerder opent [deze pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) en stelt **Use ChatGPT plan** in op **Allowed**. Tot die tijd meldt ChatGPT dat je organisatie de toegang beperkt. Ben jij niet de beheerder? Met **Een notitie voor hen kopiëren** kopieer je de tekst om door te sturen. Druk daarna opnieuw op **Doorgaan met ChatGPT**.

Zodra je bent ingelogd, is **Ook voor werk dat hij zelf doet** een tweede optie. Die staat uit totdat je hem inschakelt. Het gaat om reviews, briefings en concepten die je Machine voorbereidt. Ook de berichten daarvoor worden naar OpenAI gestuurd.

Met **Gebruik beheren** open je de instellingen van ChatGPT. Daar zie je wat je apps hebben gebruikt en kun je voor elke app een limiet instellen. Als **Gebruiks limiet bereikt** verschijnt, wachten die antwoorden totdat ChatGPT weer ruimte heeft.

Met **Uitloggen** beëindig je de login daar en op je computer. Je andere ChatGPT-login blijft ongewijzigd.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die bij je login beschikbaar zijn.

Als er een nieuwere versie uitkomt van een model in je lijst, kan je Machine die aan de keuzelijst toevoegen. Hij controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI houdt zijn eigen modellen.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar duurt langer en verbruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpen in voor de moeilijkste vragen en verbruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**. Dat levert goede resultaten op en verbruikt veel minder van je abonnement. Een wijziging geldt vanaf je volgende bericht.

Wil je dit voor één chat wijzigen? Tik dan op het model of niveau van het denkwerk onder het berichtveld. Kies opnieuw de optie Instellingen om de instelling te volgen.

Controles, je profiel en concepten die alvast worden voorbereid, houden hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van vijf uur en per week bij ChatGPT of Claude, zie je hoeveel er is verbruikt en wanneer elke limiet wordt vernieuwd. Alleen kijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondwerk laat ruimte over voor je eigen chats. Het wordt gepauzeerd als ongeveer 65% van de limiet voor vijf uur is verbruikt. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Als GPT Astra je hoofdmodel is, gebruikt achtergrondwerk het nieuwste geschikte Sol-model in je lijst van dezelfde aanbieder. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra hij een geschikt model vindt. Tot die tijd, of als je de enige Sol verwijdert, blijft achtergrondwerk je hoofdmodel gebruiken. Astra wordt niet als terugvalmodel voor achtergrondwerk gebruikt. Voor je chats blijft het model geselecteerd dat je hebt gekozen.

Als je bent ingelogd met ChatGPT en OpenClaw ouder is dan 2026.11.10, gebruikt achtergrondwerk GPT-6.1 Sol in plaats van GPT-6.2 Sol als dat is toegestaan. In die versie hergebruikt GPT-6.2 Sol zijn instructies uit de cache niet, waardoor het meer van je abonnement verbruikt.

Voordat een controle plaatsvindt, haalt een klein model nieuwsbrieven, reclame en appmeldingen eruit die duidelijk geen aandacht nodig hebben. Met ChatGPT is dat GPT-6 Luna en met Claude Haiku. Zo verbruiken controles minder van je abonnement. De berichten blijven doorzoekbaar. Berichten van personen, rekeningen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als je ChatGPT-abonnement nog resets heeft, toont To-do's een korte melding zodra achtergrondwerk langzamer gaat: bij ongeveer 65% van de limiet voor vijf uur of 90% van de weeklimiet. Je ziet hoeveel er is verbruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je na bevestiging opnieuw met de limieten. × verbergt de melding totdat die limiet wordt vernieuwd. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine kan je Machine resets zien en gebruiken zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd tonen To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap van je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Als een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt vernieuwd. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets, dan begin je met **Een reset gebruiken** opnieuw met de limieten. Op een gehoste Machine zonder ingelogde Codex opent **Resets inschakelen** in plaats daarvan je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet wordt bereikt voordat je voor het eerst hebt gekeken, meldt To-do's dit. Zodra de limiet wordt vernieuwd, begint die eerste controle vanzelf. Als het tegoed op de account van een API-sleutel op is, vul je het aan bij de aanbieder. De eerste controle begint dan binnen enkele minuten vanzelf. Een API-sleutel waarvan de gebruikslimieten niet kunnen worden uitgelezen, zoals een gratis Gemini-sleutel, wordt als beperkt behandeld als de aanbieder hem blijft weigeren. Het werk wacht dan een halfuur tussen pogingen.

De limieten van een gratis API-sleutel zijn te laag voor je Machine. Wachten helpt niet. Als een gratis API-sleutel, of een Gemini-sleutel die een korte test niet aankan, de limiet bereikt, meldt **Wacht op jou**: "Je AI-sleutel bereikt steeds zijn limieten, zoals gratis sleutels." Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over.

Als je AI niet op tijd antwoordt op de korte test, of als OpenClaw nog wordt gestart, meldt To-do's: "Je AI heeft nog niet geantwoord. Over een paar minuten wordt het opnieuw geprobeerd." Je hoeft niets te doen. De test wordt vanzelf opnieuw uitgevoerd.

Als je AI-aanbieder je API-sleutel of de bijbehorende facturering weigert voordat je voor het eerst hebt gekeken, bijvoorbeeld omdat de sleutel is verwijderd, wacht de eerste controle. **Wacht op jou** meldt: "Je API-sleutel werkt niet meer. Controleer het tegoed, voeg een nieuwe sleutel toe of gebruik een andere AI."

Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel kunt plakken. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel een korte test beantwoordt, begint de eerste controle vanzelf.

Voor andere limieten vraagt een gehoste Machine die Inbegrepen AI aanbiedt, zodra de limiet is bereikt: "Je ChatGPT-limiet is bereikt. Doorgaan met Inbegrepen AI totdat de limiet wordt vernieuwd?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat ook bij de AI-stap op je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat dan: "Inbegrepen AI gebruikt totdat je ChatGPT-limiet om 18:30 wordt vernieuwd." Na de reset neemt je eigen model het vanzelf weer over. Zodra je maandelijkse gebruik voor Inbegrepen op is, wordt het werk weer zoals voorheen onderbroken door de limiet.

Als Inbegrepen AI je hoofdmodel is en je maandelijkse gebruik op is, wacht het werk tot de nieuwe maand. Bovenaan het dashboard staat bijvoorbeeld: "De gebruikslimiet voor Inbegrepen AI is bereikt. Wordt op 1 jan vernieuwd." Schakel vóór die tijd via **Instellingen**, **Model** over op je eigen model om verder te gaan.

## Met een terugvalmodel

Als je Machine een terugvalmodel heeft bij een ander abonnement of een andere aanbieder, neemt dat het over zodra een limiet is bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, wordt het werk weer gepauzeerd.

Als de AI-service van een to-do overbelast is of tijdelijk niet reageert, gaat de to-do verder met een werkend terugvalmodel dat je hebt ingesteld, ook als er al hulpmiddelen worden gebruikt. Is er geen werkend terugvalmodel, dan wacht de to-do en probeert hij het maximaal zes uur opnieuw. Nieuwe to-do's starten nog steeds met je gebruikelijke model.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt door de rest van The Machine. Op een gehoste Machine wijzig je het op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Gebruik je je eigen computer? Bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
