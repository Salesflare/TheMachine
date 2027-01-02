---
title: Model
area: settings
summary: Welk AI-model je antwoorden geeft, hoeveel denktijd het gebruikt en hoeveel van je abonnementslimieten al op is.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: c357b2e294980c62
---
**Instellingen**, **Model** laat zien welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet. Als je ChatGPT- of Claude-abonnement het gekozen model niet bevat, doet het eerstvolgende kleinere model van je abonnement het werk. Daarbij staat welk model dat is.

Voor Claude Opus 5.6 moet Anthropic je gegevens [minstens 30 dagen bewaren](https://support.claude.com/en/articles/15425695). Als je organisatie dat niet toestaat, doet Claude Opus 5.5 het werk.

De AI's waarmee je chat, zoals Claude of ChatGPT dat aan je Machine is gekoppeld, staan hier los van. Een AI toevoegen, wijzigen of verwijderen heeft hier geen invloed op. Lees [Een AI wisselen of toevoegen](ai-connections.md#switch-or-add-an-ai).

## Kies je AI

Op een gehoste Machine kies je je AI in één venster. **Kies je AI**, **Je AI wijzigen** en **Je eigen model koppelen** openen dit venster.

- **Inbegrepen AI**: kleinere modellen, inloggen is niet nodig. Druk op **Gebruiken**.
- **ChatGPT** of **Claude**: druk op **Inloggen** en volg de stappen. Ben je al ingelogd? Druk dan op **Gebruiken**.
- **Een API-sleutel gebruiken**: kies de dienst, plak de sleutel en druk op **Koppelen**.

Je Machine stelt de nieuwe AI eerst een korte vraag. Je huidige AI blijft werken totdat de nieuwe antwoord geeft. Krijg je geen antwoord? Dan verandert er niets en staat in het venster waarom. Je kunt het venster ondertussen sluiten: de wijziging wordt vanzelf doorgevoerd.

## Inbegrepen AI of je eigen AI

Als je gehoste account deze optie aanbiedt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt op elk moment weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: concepten worden gemaakt met GPT-6.1 Terra, al het andere met GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Bij **AI** zie je welk model het werk doet. Zolang Inbegrepen actief is, geeft een balk aan hoeveel van deze maandelijkse gebruikslimiet op is en wanneer die wordt gereset.

De balk is vol zodra er deze maand niet genoeg gebruik over is voor het volgende verzoek.

Met Inbegrepen worden er minder to-do's vooraf klaargezet, zodat het maandelijkse gebruik niet opraakt.

**Je eigen** gebruikt je login bij ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** kun je meteen inloggen of een API-sleutel plakken. Zolang je niets van jezelf hebt gekoppeld, staat dat bij **AI** en blijft Inbegrepen werken. Is het maandelijkse gebruik van Inbegrepen op en heb je nog geen eigen AI, dan staat **Je eigen model koppelen** daar ook.

Als je na het bereiken van de limiet van je eigen abonnement overschakelt naar Inbegrepen, kan het werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over als het een testbericht beantwoordt. Lukt dat niet, dan blijft Inbegrepen werken en staat bij **AI** waarom, bijvoorbeeld: "Je AI heeft niet op tijd geantwoord." of "Je AI heeft de gebruikslimiet bereikt." Met **Opnieuw proberen** probeer je het nog eens met je eigen model.

Een gehoste Machine zonder werkende AI, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, geeft dat bovenaan **To-do's** aan. Met **Opnieuw inloggen** log je daar meteen in. Met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop doorgaan.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het antwoordt sneller dan GPT-6.1 Sol voor dezelfde prijs.

Als je ChatGPT-login verloopt, krijg je dat te zien met **Wacht op jou**. Als je eerder Inbegrepen AI op deze Machine hebt gebruikt, doet die het werk totdat je opnieuw inlogt.

Tijdens je werkuren laat je Machine je ook één keer iets weten via een telefoonmelding, Telegram en e-mail, afhankelijk van je instellingen. Ben je drie dagen later nog steeds uitgelogd? Dan krijg je nog één e-mail met het aantal berichten dat wacht. Met **Opnieuw inloggen** open je het dashboard, waar je meteen kunt inloggen. Daarna gaat het werk op de achtergrond weer verder. Deze melding geldt ook voor logins bij andere modellen.

Als The Machine je ChatGPT-login automatisch actief houdt, staat er **Ingelogd gehouden door The Machine**. Hij vernieuwt de login ruim op tijd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat dit niet lukt of steeds mislukt, dan werkt je login nog steeds en krijgt het team hiervan bericht.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar actief. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren krijg je dat te zien met **Wacht op jou** en ontvang je één e-mail. Na het verlopen krijg je één melding en, als die nog niet was verstuurd, ook die e-mail. Tot je opnieuw inlogt, wacht het werk op de achtergrond.

**Opnieuw inloggen** bestaat uit één stap tegelijk: **Claude openen** en daarna de getoonde code plakken. Je Machine stelt Claude een korte vraag en laat weten of het werkt. Als je halverwege stopt of de code wordt geweigerd, blijft je eerdere login ongewijzigd.

Een persoonlijk ChatGPT- of Claude-abonnement kan standaard je chats gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de melding.

## Als OpenClaw een deel van het werk doet

Dit wordt getest op sommige Machines die mensen zelf beheren. Het werkt dus misschien nog niet op die van jou. Als OpenClaw aanstaat, doet The Machine zijn eigen werk en helpt OpenClaw mee. Als een soort werk, zoals routines of nieuwe berichten lezen, twee keer achter elkaar mislukt, neemt OpenClaw dat een dag over. Bij **Instellingen**, **Model** zie je dan om welk werk het gaat en wanneer The Machine het weer zelf probeert: na een dag of bij de volgende update.

Een gebruikslimiet, een verlopen login, geen internetverbinding of je eigen **Stoppen** telt niet als mislukking. Als je `own_loop` zelf hebt in- of uitgeschakeld in `config.json`, blijft dat zo ingesteld. Lees [Werken zonder OpenClaw](without-openclaw.md).

## Rechtstreeks naar ChatGPT

Met een ChatGPT-abonnement kun je bij **Instellingen**, **Model** inloggen voor The Machine zelf. Je verzoeken gaan dan rechtstreeks naar ChatGPT, zodat je sneller antwoord krijgt. Dit geldt voor antwoorden, vragen in Zoeken en Hulp, en wijzigingen aan een concept. Het telt zoals voorheen mee voor je ChatGPT-abonnement. Dit werkt alleen met ChatGPT Go, Plus, Pro of Business, niet met een gratis abonnement.

Als je Machine al met je ChatGPT-abonnement werkt, kan er op **To-do's** een kaart verschijnen met het verzoek om nog een keer in te loggen. Tot je dat doet, werkt alles zoals nu. Met **Later** verberg je de kaart een week. Dat kan een paar keer. De knop blijft beschikbaar bij **Instellingen**, **Model**.

Na het inloggen schakelt je Machine vanzelf over. Als je abonnement een gekozen model niet bevat, of als iemand in je gezin je Machine vragen stelt, blijft alles zoals het was. Bij **Instellingen**, **Model** staat waarom.

Als je ChatGPT-login ooit verloopt, gaat je Machine terug naar de manier waarop hij eerder werkte en vraagt hij je opnieuw in te loggen.

Je vraag en de berichten die nodig zijn om die te beantwoorden, gaan naar OpenAI. Als **Ook voor werk dat hij zelf doet** aanstaat, gaan ook de berichten die The Machine leest voor controles, briefings en concepten naar OpenAI. Een vraag van iemand in je gezin gebruikt deze login nooit.

Inloggen gebeurt op de eigen pagina van ChatGPT. In de app van The Machine, op je telefoon of computer, en op de computer waarop je Machine draait, ben je daarna automatisch ingelogd.

Open in een andere browser **Openen in de app van The Machine** en log daar in. Zonder de app log je meteen daar in. Nadat je akkoord bent gegaan, verschijnt er een pagina die niet vanzelf opent. Kopieer het adres en plak het binnen 30 minuten in het venster dat erop wacht. Duurt het langer? Log dan opnieuw in voor een nieuwe link. Opent de app niet, dan toont het venster deze stappen vanzelf.

Venster gesloten? Met **Tonen** onder **Instellingen**, **Model** open je het weer.

Je login wordt alleen bewaard op de computer of server waarop je Machine draait. Nergens anders. Als je eenmaal bent ingelogd, kun je het op elk apparaat zien en uitloggen.

Voor een ChatGPT Business-abonnement is eerst één instelling nodig. Een globale beheerder opent [deze pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) en stelt **Use ChatGPT plan** in op **Allowed**. Tot die tijd geeft ChatGPT aan dat je organisatie de toegang beperkt. Ben je niet de beheerder? Met **Een notitie voor hen kopiëren** kopieer je de tekst om door te sturen. Log daarna opnieuw in.

Zodra je bent ingelogd, is **Ook voor werk dat hij zelf doet** een tweede optie. Die staat uit totdat je hem inschakelt. Het gaat om beoordelingen, briefings en concepten die je Machine klaarmaakt. Ook de berichten hiervoor gaan naar OpenAI.

Met **Gebruik beheren** open je de instellingen van ChatGPT. Daar zie je wat je apps hebben gebruikt en kun je voor elke app een limiet instellen. Als **Gebruikslimiet bereikt** verschijnt, wachten de antwoorden totdat ChatGPT weer ruimte heeft.

Met **Uitloggen** beëindig je de login daar en op je computer. Je andere ChatGPT-login blijft ongewijzigd.

## Model en denktijd voor chats

Kies bij **Chats** het model en de denktijd voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Als er een nieuwere versie uitkomt van een model in je lijst, kan je Machine die aan de keuzelijst toevoegen. Hij controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI heeft eigen modellen.

Met meer denktijd worden moeilijke vragen beter beantwoord, maar het duurt langer en er gaat meer van je abonnement op. **Ultra thinking** schakelt hulpmodellen in voor de moeilijkste vragen en gebruikt het meeste. Een nieuwe Machine begint met **Low thinking**. Dat geeft goede resultaten en gebruikt veel minder van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je dit alleen voor één chat wijzigen? Tik dan op het model of de denktijd onder het berichtvenster. Kies de optie Instellingen opnieuw om de instellingen te volgen.

Controles, je profiel en vooraf klaargezette concepten houden hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van vijf uur en per week bij ChatGPT- of Claude-abonnementen, zie je hoeveel er is gebruikt en wanneer elke limiet wordt gereset. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het pauzeert bij ongeveer 65% van de limiet van vijf uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, pauzeert nooit.

Als GPT Astra je hoofdmodel is, gebruikt werk op de achtergrond de nieuwste geschikte Sol van dezelfde aanbieder in je lijst. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra hij een geschikt model vindt. Tot die tijd, of als je de enige Sol verwijdert, blijft werk op de achtergrond je hoofdmodel gebruiken. Astra wordt niet als terugvalmodel op de achtergrond gebruikt. Je chats blijven het model gebruiken dat je hebt gekozen.

Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruikt werk op de achtergrond GPT-6.1 Sol in plaats van GPT-6.2 Sol, als dat is toegestaan. In die versie hergebruikt GPT-6.2 Sol de opgeslagen instructies niet en gebruikt het daarom meer van je abonnement.

Voor een controle filtert een klein model, GPT-6 Luna met ChatGPT of Haiku met Claude, nieuwsbrieven, reclame en appmeldingen eruit die duidelijk niets nodig hebben. Zo gebruiken controles minder van je abonnement. Deze berichten blijven doorzoekbaar. Berichten van personen, rekeningen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als er nog resets over zijn op je ChatGPT-abonnement, toont To-do's een korte melding zodra het werk op de achtergrond trager wordt: bij ongeveer 65% van de limiet van vijf uur of 90% van de weeklimiet. Je ziet hoeveel er is gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je de limieten opnieuw, nadat je dit hebt bevestigd. Met × verberg je de melding totdat die limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd tonen To-do's en Instellingen **Resets inschakelen**. Hiermee log je met een code in bij Codex, net als bij je ChatGPT-login.

## Als een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Als je ChatGPT-abonnement resets heeft, begin je met **Een reset gebruiken** opnieuw. Op een gehoste Machine waarop je niet bij Codex bent ingelogd, logt **Resets inschakelen** je eerst in bij Codex. In andere gevallen opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet al is bereikt voordat je voor het eerst kijkt, geeft To-do's dat aan. Zodra de limiet wordt gereset, begint de eerste controle vanzelf. Als het account van een API-sleutel geen tegoed meer heeft, voeg je tegoed toe bij je aanbieder. De eerste controle begint dan binnen enkele minuten vanzelf. Een API-sleutel zonder uitleesbare gebruikslimieten, zoals een gratis Gemini-sleutel, wordt als beperkt beschouwd als de aanbieder hem blijft weigeren. Het werk wacht dan een halfuur tussen pogingen.

De limieten van een gratis API-sleutel zijn te laag voor je Machine. Wachten helpt niet. Loopt een gratis API-sleutel, of een Gemini-sleutel die de korte test niet kan beantwoorden, tegen de limiet aan? Dan staat er bij **Wacht op jou**: “Je AI-sleutel loopt steeds tegen de limieten aan, zoals gratis API-sleutels doen.” Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine kun je met **Kies je AI** een andere AI kiezen. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over.

Als je AI niet op tijd antwoordt op de korte test of nog aan het opstarten is, geeft To-do's aan: "Je AI heeft nog niet geantwoord. Over een paar minuten probeert hij het opnieuw." Je hoeft niets te doen. De test wordt vanzelf opnieuw uitgevoerd.

Als je AI-aanbieder je API-sleutel of de bijbehorende facturering weigert voordat je voor het eerst kijkt, bijvoorbeeld omdat de sleutel is verwijderd, wacht de eerste controle. **Wacht op jou** toont: "Je API-sleutel werkt niet meer. Controleer het tegoed, voeg een nieuwe sleutel toe of gebruik een andere AI."

Als je sleutel werkt maar het hoofdmodel niet kan gebruiken, probeert The Machine eerst een ander model dat je sleutel wel kan gebruiken. De eerste controle begint dan met dat model. Is er geen ander model, dan geeft **Wacht op jou** aan welk model je moet toestaan, bijvoorbeeld: “Je OpenAI-sleutel kan GPT-6.1 Sol niet gebruiken. Sta dit toe in je OpenAI-project of gebruik een andere AI.”

Op een gehoste Machine kun je met **Kies je AI** een nieuwe sleutel plakken. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel een korte test beantwoordt, begint de eerste controle vanzelf.

Bij andere limieten vraagt een gehoste Machine die Inbegrepen AI aanbiedt, zodra de limiet is bereikt: "Je ChatGPT-limiet is bereikt. Doorgaan met Inbegrepen AI totdat de limiet wordt gereset?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Bij **AI** staat ook: "Je login werkt. De limiet wordt om 16:30 gereset." Je hoeft niet opnieuw in te loggen als je alleen een limiet hebt bereikt.

Nadat je opnieuw bent ingelogd bij ChatGPT of Claude, test **AI** dit met één korte vraag. Werkt het, dan sluit het venster vanzelf en staat er kort welk model het werk nu doet. Werkt het niet, dan blijft het venster open en staat er wat er mis is. Na een ChatGPT-login start je Machine eerst opnieuw op. Dat duurt ongeveer een minuut.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat: "Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset." Na de reset neemt je eigen model het vanzelf weer over. Zodra het maandelijkse gebruik van Inbegrepen op is, geldt de limiet weer zoals voorheen.

Als het maandelijkse gebruik van Inbegrepen op is en je ook bij ChatGPT of Claude bent ingelogd, doet die AI het werk tot de nieuwe maand. Bovenaan het dashboard staat bijvoorbeeld: "Inbegrepen AI is op tot 1 jan. Je ChatGPT doet het werk tot die tijd." Daarna is Inbegrepen AI vanzelf weer beschikbaar. Een API-sleutel neemt het alleen over als die eerder je hoofdmodel gebruikte.

Met **ChatGPT niet meer gebruiken** beëindig je dit. Dat blijft ook in de volgende maanden zo. Schakel het opnieuw in bij Instellingen, **Model**.

Als je geen eigen AI hebt, of die ook de limiet heeft bereikt, wacht het werk. Bovenaan het dashboard staat bijvoorbeeld: "De gebruikslimiet van Inbegrepen AI is bereikt. Wordt gereset op 1 jan." De melding kan een minuut of twee later verschijnen.

ChatGPT laat je Machine niet weten wanneer je abonnement weer ruimte heeft. Daarom staat er dan geen tijd bij de melding. Je verzoek blijft staan. Bij de to-do staat: "Je AI heeft de limiet bereikt. Ik ga verder zodra er weer ruimte is." Je Machine controleert dit ongeveer elk halfuur en gaat vanzelf verder.

Wil je eerder weer ruimte? Tik op **Doe het** bij een to-do of schrijf in de chat ervan. Die to-do wordt meteen opnieuw geprobeerd, hooguit één keer per minuut. Zodra dat lukt, gaat de rest ook weer verder.

Als je ChatGPT- of Claude-login verloopt, wacht een to-do op dezelfde manier en staat er bijvoorbeeld: "ChatGPT is uitgelogd. Log opnieuw in, dan ga ik verder." Er wordt niets van je verzoek verwijderd.

## Met een terugvalmodel

Als je Machine een terugvalmodel heeft bij een ander abonnement of een andere aanbieder, neemt dat het werk over zodra een limiet is bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt. Je terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, worden de pauzes weer ingeschakeld.

Als de AI-dienst van een to-do overbelast is of tijdelijk niet reageert, gaat de to-do verder met een werkend terugvalmodel dat je hebt ingesteld, zelfs als hij al hulpmiddelen gebruikt. Zonder werkend terugvalmodel wacht de to-do en probeert hij het maximaal zes uur opnieuw. Nieuwe to-do's beginnen nog steeds met je gebruikelijke model.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt voor de rest van The Machine. Op een gehoste Machine kies je een andere AI met **Je AI wijzigen** onder het model. Kies op je installatiepagina onder **Je AI** een ander model van dezelfde AI. Gebruik je je eigen computer? Lees dan over [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
