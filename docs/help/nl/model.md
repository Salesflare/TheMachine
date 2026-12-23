---
title: Model
area: settings
summary: Welke AI-modellen voor je werken, hoeveel denkwerk ze doen en hoeveel van de limieten van je abonnement ze hebben verbruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: a7f5958c8b2930d4
---
Onder **Instellingen** > **Model** zie je welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT die aan je Machine is gekoppeld, staan hier los van. Als je er een toevoegt, wisselt of verwijdert, verandert er hier niets. Bekijk [Schakelen tussen AI's of er een toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen model

Als je gehoste account dit aanbiedt, kun je onder **AI** kiezen voor **Inbegrepen** of **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Deze optie gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: concepten gebruiken GPT-6.1 Terra, de rest GPT-6 Luna. Je eigen model gebruikt de krachtigere modellen van je abonnement. Zolang Inbegrepen actief is, laat een balk zien hoeveel van je gebruik voor deze maand op is en wanneer het wordt gereset.

De balk is vol zodra er voor de rest van de maand te weinig gebruik over is voor het volgende verzoek.

Met Inbegrepen worden er minder to-do's alvast uitgewerkt. Het tempo is zo afgestemd dat ze je maandlimiet nooit opgebruiken.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Je AI in je account, waar je inlogt. Totdat je een eigen model hebt gekoppeld, blijft Inbegrepen werken. Zodra je maandelijkse gebruik van Inbegrepen op is, zie je daar ook **Je eigen model koppelen**. Als je na het bereiken van de limiet van je eigen abonnement overschakelt naar Inbegrepen, kan je werk meteen doorgaan: de limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over nadat het een testbericht heeft beantwoord. Lukt dat niet, dan blijft Inbegrepen werken en staat er onder **AI** waarom, bijvoorbeeld: "Je AI heeft niet op tijd geantwoord." of "Je AI heeft de gebruikslimiet bereikt." Met **Opnieuw proberen** vraag je het nog eens aan je eigen model.

Als een gehoste Machine geen werkende AI heeft, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, staat dat bovenaan bij **To-do's**. Met **Opnieuw inloggen** open je Je AI. Met **Inbegrepen AI gebruiken** kan het werk met één klik weer doorgaan.

Op een gehoste Machine met een ChatGPT-login is het hoofdmodel GPT-6.2 Sol. Het geeft sneller antwoord dan GPT-6.1 Sol voor dezelfde prijs.

Als je ChatGPT-login verloopt, zie je **Wacht op jou**. Tijdens je werkuren laat je Machine je dit ook één keer weten via een telefoonmelding, Telegram en e-mail, afhankelijk van je instellingen. Met **Opnieuw inloggen** kan het achtergrondwerk weer doorgaan. Dezelfde melding geldt voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. Hij vernieuwt de login op tijd, op een rustig moment en nooit terwijl er iets actief is. Staat er dat het vernieuwen niet actief is of steeds mislukt, dan werkt je login nog wel en is het team op de hoogte.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt hij ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je **Wacht op jou** en krijg je één e-mail. Na het verlopen krijg je één melding en, als je die nog niet hebt ontvangen, ook die e-mail. Tot je opnieuw inlogt, wacht het achtergrondwerk. Met **Opnieuw inloggen** los je dit in één stap op, waarna het werk meteen weer doorgaat.

Een persoonlijk ChatGPT- of Claude-abonnement kan je chats standaard gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de melding.

## Meteen naar ChatGPT

Op je eigen computer kan je Machine onder **Instellingen** > **Model** **Doorgaan met ChatGPT** aanbieden. Deze optie staat voorlopig uit; schakel hem in met `chatgpt_own_sign_in` in config.json. Wat je dan vraagt, gaat rechtstreeks naar ChatGPT, zodat je sneller antwoord krijgt. Dit geldt voor antwoorden, vragen in Zoeken en Hulp, en wijzigingen in een concept. Zoals voorheen telt dit mee voor je ChatGPT-abonnement.

Log in via een browser op de computer waarop je Machine draait. Dat doe je op de website van ChatGPT zelf. Je Machine bewaart de login alleen op die computer.

Zodra je bent ingelogd, is **Ook voor werk dat hij zelf doet** een tweede optie. Die staat uit totdat je hem inschakelt. Dit geldt voor controles, briefings en concepten die je Machine voorbereidt.

Met **Gebruik beheren** open je de instellingen van ChatGPT. Daar zie je wat je apps hebben gebruikt en kun je voor elke app een limiet instellen. Als je **Gebruiks limiet bereikt** ziet, wachten de antwoorden totdat ChatGPT weer ruimte heeft.

Met **Uitloggen** beëindig je de login daar en op je computer. Je andere ChatGPT-login blijft ongewijzigd.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Als er een nieuwere versie uitkomt van een model dat al in je lijst staat, kan je Machine die aan de keuzelijst toevoegen. Hij controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI houdt zijn eigen modellen.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar duurt langer en gebruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpmodellen in voor de moeilijkste vragen en verbruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**: goede resultaten voor veel minder van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je het alleen voor één chat wijzigen? Tik dan onder het berichtenvak op het model of het niveau van het denkwerk. Kies opnieuw de optie Instellingen om de instelling te volgen.

Controles, je profiel en concepten die vooraf zijn voorbereid, houden hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van vijf uur en per week bij een ChatGPT- of Claude-abonnement, zie je hoeveel ervan is gebruikt en wanneer elke limiet wordt gereset. Alleen kijken gebruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondwerk laat ruimte over voor je eigen chats. Het pauzeert bij ongeveer 65% van de limiet van vijf uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Als GPT Astra je hoofdmodel is, gebruikt achtergrondwerk het nieuwste geschikte Sol-model in je lijst van dezelfde aanbieder. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra hij een geschikt model vindt. Tot die tijd, of als je het enige Sol-model verwijdert, blijft achtergrondwerk je hoofdmodel gebruiken. Astra wordt niet als terugvalmodel voor achtergrondwerk gebruikt. Voor je chats blijft het model geselecteerd dat je zelf hebt gekozen.

Met een ChatGPT-login en OpenClaw ouder dan 2026.11.10 gebruikt achtergrondwerk GPT-6.1 Sol in plaats van GPT-6.2 Sol, als dat mag. In die versie hergebruikt GPT-6.2 Sol de opgeslagen instructies niet en gebruikt het dus meer van je abonnement.

Voordat een controle begint, filtert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, reclame en appmeldingen eruit die duidelijk geen aandacht nodig hebben. Zo gebruiken controles minder van je abonnement. Deze berichten blijven doorzoekbaar. Berichten van personen, facturen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als je ChatGPT-abonnement nog resets heeft, verschijnt er bij To-do's een korte melding zodra achtergrondwerk langzamer gaat: bij ongeveer 65% van de limiet van vijf uur of 90% van de weeklimiet. De melding laat zien hoeveel is gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** worden de limieten opnieuw ingesteld nadat je dit hebt bevestigd. Met × verberg je de melding totdat die limiet wordt gereset. Zonder resets verschijnt er geen melding.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd zie je bij To-do's en Instellingen **Resets inschakelen**. Daarmee open je de Codex-stap op je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets, dan stelt **Een reset gebruiken** de limieten opnieuw in. Op een gehoste Machine waarop Codex niet is ingelogd, opent **Resets inschakelen** in plaats daarvan je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet al is bereikt voordat je voor het eerst kijkt, staat dat bij To-do's. De eerste controle begint vanzelf zodra de limiet wordt gereset. Zijn de tegoeden op van het account bij je API-sleutel, voeg dan tegoed toe bij je aanbieder. De eerste controle begint dan binnen enkele minuten vanzelf. Een API-sleutel zonder limieten die kunnen worden uitgelezen, zoals een gratis Gemini-sleutel, telt als beperkt als de aanbieder hem steeds weigert. Het werk wacht dan telkens een halfuur voordat het opnieuw wordt geprobeerd.

De limieten van een sleutel met een gratis abonnement zijn te laag voor je Machine. Wachten lost dat niet op. Als een sleutel met een gratis abonnement, of een Gemini-sleutel die een korte test niet kan uitvoeren, de limiet bereikt, zie je bij **Wacht op jou**: "Je AI-sleutel loopt steeds tegen de limieten aan, zoals bij sleutels met een gratis abonnement." Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI. Met **Inbegrepen AI gebruiken** schakel je met één klik over.

Als je AI niet op tijd antwoordt op de korte test, of OpenClaw nog aan het opstarten is, staat er bij To-do's: "Je AI heeft nog niet geantwoord. Over een paar minuten probeert hij het opnieuw." Je hoeft niets te doen. De test wordt vanzelf opnieuw uitgevoerd.

Als je AI-aanbieder je API-sleutel of facturering weigert voordat je voor het eerst kijkt, bijvoorbeeld omdat de sleutel is verwijderd, wacht de eerste controle. Bij **Wacht op jou** staat: "Je API-sleutel werkt niet meer. Controleer het tegoed, voeg een nieuwe sleutel toe of gebruik een andere AI."

Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel plakt. Met **Inbegrepen AI gebruiken** schakel je met één klik over. Zodra de nieuwe sleutel antwoord geeft op een korte test, begint de eerste controle vanzelf.

Voor andere limieten vraagt een gehoste Machine die Inbegrepen AI aanbiedt, zodra de limiet is bereikt: "Je ChatGPT-limiet is bereikt. Wil je Inbegrepen AI gebruiken totdat de limiet wordt gereset?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat bij de AI-stap op je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat dan: "Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset." Na de reset neemt je eigen model vanzelf weer over. Zodra je maandelijkse gebruik van Inbegrepen op is, moet je zoals voorheen wachten tot de limiet wordt gereset.

Als Inbegrepen AI je hoofdmodel is en je gebruik voor deze maand op is, wacht het werk tot de nieuwe maand. Bovenaan het dashboard staat dat, bijvoorbeeld: "Gebruiks limiet bereikt voor Inbegrepen AI. Wordt gereset op 1 jan." Schakel onder **Instellingen** > **Model** over naar je eigen model om eerder verder te gaan.

## Met een terugvalmodel

Heeft je Machine een terugvalmodel bij een ander abonnement of een andere aanbieder, dan neemt dat het over zodra een limiet is bereikt en hoeft niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt, terugvalmodel wordt gebruikt." Als het terugvalmodel niet meer werkt, worden de pauzes weer toegepast.

Als de AI-dienst voor een to-do overbelast is of tijdelijk niet reageert, gaat de to-do verder met een werkend terugvalmodel dat je hebt ingesteld, zelfs als hij al hulpmiddelen gebruikt. Is er geen werkend terugvalmodel, dan wacht de to-do en probeert hij het maximaal zes uur opnieuw. Nieuwe to-do's starten nog steeds met je gebruikelijke model.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt voor de rest van The Machine. Wijzig het op een gehoste Machine op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Gebruik je je eigen computer, bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
