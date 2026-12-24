---
title: Model
area: settings
summary: Welke AI-modellen je werk doen, hoeveel denkwerk ze gebruiken en hoeveel van je abonnementslimieten al is verbruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: fe618d84acdbdb10
---
In **Instellingen**, bij **Model**, zie je welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT die aan je Machine is gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Bekijk [Wisselen tussen AI's of een AI toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als je gehoste account dit aanbiedt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: voor concepten wordt GPT-6.1 Terra gebruikt, voor al het andere GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Als Inbegrepen actief is, laat een balk zien hoeveel van het gebruik voor deze maand is verbruikt en wanneer het wordt gereset.

De balk is helemaal vol zodra er voor de rest van de maand te weinig gebruik over is voor de volgende aanvraag.

Met Inbegrepen worden minder to-do's alvast opgesteld. Het gebruik wordt zo verdeeld dat het maandelijkse limiet nooit opraakt.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. **Je eigen model koppelen** opent Je AI in je account, waar je kunt inloggen. Totdat je een eigen model hebt gekoppeld, blijft Inbegrepen werken. Is het gebruik van Inbegrepen voor deze maand op en heb je nog geen eigen AI, dan wordt **Je eigen model koppelen** daar ook weergegeven.

Als je na het bereiken van de limiet van je eigen abonnement overschakelt op Inbegrepen, kan je werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over nadat het een testbericht heeft beantwoord. Lukt dat niet, dan blijft Inbegrepen actief en staat bij **AI** waarom, bijvoorbeeld: "Je AI reageerde niet op tijd." of "Je AI heeft de gebruikslimiet bereikt." Met **Opnieuw proberen** vraag je het nog een keer aan je eigen model.

Heeft een gehoste Machine geen werkende AI, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, dan staat dat bovenaan bij **To-do's**. **Opnieuw inloggen** opent Je AI en met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop doorgaan.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het geeft sneller antwoord dan GPT-6.1 Sol voor dezelfde prijs.

Als je ChatGPT-login verloopt, zie je **Wacht op jou**. Tijdens je werkuren laat je Machine je dit ook één keer weten via een telefoonmelding, Telegram en e-mail, afhankelijk van je instellingen. Ben je drie dagen later nog steeds uitgelogd? Dan krijg je nog één e-mail met het aantal berichten dat wacht. Met **Opnieuw inloggen** gaat het werk op de achtergrond weer verder. Dezelfde melding geldt voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. Je login wordt op tijd vernieuwd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat dit niet werkt of steeds mislukt, dan blijft je login gewoon werken en krijgt het team daar bericht van.

Op een gehoste Machine is een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je **Wacht op jou** en krijg je één e-mail. Zodra de login is verlopen, krijg je één melding en ook die e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, wacht het werk op de achtergrond. Met **Opnieuw inloggen** los je dit in één stap op en wordt het werk meteen hervat.

Een persoonlijk ChatGPT- of Claude-abonnement kan standaard je chats gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de melding.

## Rechtstreeks naar ChatGPT

Op je eigen computer kan je Machine onder **Instellingen**, **Model** de optie **Doorgaan met ChatGPT** tonen (staat nu uit, `chatgpt_own_sign_in` in config.json). Wat je dan vraagt, gaat rechtstreeks naar ChatGPT, zodat je sneller antwoord krijgt. Dit geldt voor antwoorden, vragen in Zoeken en Hulp, en wijzigingen aan een concept. Net als voorheen telt dit mee voor je ChatGPT-abonnement.

Je vraag en de berichten die nodig zijn om die te beantwoorden, gaan naar OpenAI. Een vraag van iemand in je Family gebruikt deze login nooit.

Je logt in op de eigen website van ChatGPT. In de app van The Machine, op je telefoon of computer, en op de computer waarop je Machine draait, word je daarna automatisch weer ingelogd. In een andere browser kopieer je aan het einde één adres: nadat je akkoord hebt gegeven, verschijnt er een pagina die niet opent. Kopieer het adres en plak het in **Instellingen**, **Model**.

Je Machine bewaart de login alleen op zijn eigen computer. Zodra je bent ingelogd, kun je dit zien en vanaf elk apparaat uitloggen.

Voor een ChatGPT Business-abonnement is eerst een instelling nodig: een globale beheerder opent [deze pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) en zet **Use ChatGPT plan** op **Allowed**. Tot die tijd meldt ChatGPT dat je organisatie de toegang beperkt. Ben jij niet de beheerder? Met **Een notitie voor hen kopiëren** kopieer je een bericht om naar de beheerder te sturen. Druk daarna opnieuw op **Doorgaan met ChatGPT**.

Zodra je bent ingelogd, is **Ook voor werk dat hij zelf doet** een tweede optie. Die staat uit totdat je hem inschakelt. Het gaat om beoordelingen, briefings en concepten die je Machine voorbereidt. Ook de berichten daarvoor gaan naar OpenAI.

Met **Gebruik beheren** open je de instellingen van ChatGPT. Daar zie je wat je apps hebben gebruikt en kun je voor elke app een limiet instellen. Staat er **Gebruiks limiet bereikt**, dan wachten die antwoorden totdat ChatGPT weer ruimte heeft.

Met **Uitloggen** beëindig je de login daar en op je computer. Je andere ChatGPT-login blijft ongewijzigd.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Wanneer er een nieuwere versie uitkomt van een model dat al in je lijst staat, kan je Machine die aan de keuzelijst toevoegen. Hij controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI gebruikt eigen modellen.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar duurt langer en verbruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpen in voor de moeilijkste vragen en verbruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**. Dat geeft goede resultaten en verbruikt veel minder van je abonnement. Een wijziging geldt vanaf het volgende bericht.

Wil je dit alleen voor één chat wijzigen? Tik dan op het model of niveau van het denkwerk onder het berichtenveld. Kies opnieuw de optie Instellingen om de instellingen te volgen.

Controles, je profiel en concepten die alvast worden voorbereid, gebruiken hun eigen model.

## Limieten

Heeft je abonnement gebruikslimieten, zoals de limieten van ChatGPT of Claude per 5 uur en per week, dan zie je hoeveel er is verbruikt en wanneer elke limiet wordt gereset. Alleen rondkijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet voor 5 uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de weeklimiet per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Is GPT Astra je hoofdmodel, dan gebruikt werk op de achtergrond de nieuwste geschikte Sol in je lijst van dezelfde aanbieder. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra hij een geschikt model vindt. Tot die tijd, of als je de enige Sol verwijdert, blijft werk op de achtergrond je hoofdmodel gebruiken. Astra wordt niet als reservemodel voor achtergrondwerk gebruikt. Voor je chats blijft het model dat je hebt gekozen actief.

Met een ChatGPT-login en een OpenClaw-versie ouder dan 2026.11.10 gebruikt werk op de achtergrond GPT-6.1 Sol in plaats van GPT-6.2 Sol, als dat is toegestaan. In die versie hergebruikt GPT-6.2 Sol de instructies in de cache niet, waardoor het meer van je abonnement verbruikt.

Vóór een controle sorteert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, reclame en appmeldingen eruit die duidelijk geen aandacht nodig hebben. Zo verbruiken controles minder van je abonnement. De berichten blijven doorzoekbaar. Berichten van personen, rekeningen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Zijn er nog resets over voor je ChatGPT-abonnement, dan toont To-do's een korte melding zodra werk op de achtergrond vertraagt: bij ongeveer 65% van de limiet voor 5 uur of 90% van de weeklimiet. Je ziet hoeveel er is verbruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** worden de limieten opnieuw gestart nadat je dit hebt bevestigd. Met × verberg je de melding totdat die limiet wordt gereset. Zonder resets verschijnt er geen melding.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd met hetzelfde ChatGPT-account. Tot die tijd tonen To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap van je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets, dan start **Een reset gebruiken** de limieten opnieuw. Op een gehoste Machine zonder ingelogde Codex opent **Resets inschakelen** in plaats daarvan je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Wordt de limiet bereikt voordat je voor het eerst kijkt, dan meldt To-do's dit. De eerste controle start vanzelf zodra de limiet wordt gereset. Zijn de credits van een API-sleutel op, voeg dan credits toe via je aanbieder. De eerste controle start vervolgens binnen enkele minuten vanzelf. Een API-sleutel waarvan de gebruikslimieten niet kunnen worden uitgelezen, zoals een gratis Gemini-sleutel, wordt als beperkt beschouwd als de aanbieder hem blijft weigeren. Het werk wacht dan een halfuur tussen pogingen.

De limieten van een sleutel voor een gratis abonnement zijn te laag voor je Machine. Wachten lost dat niet op. Als een sleutel voor een gratis abonnement, of een Gemini-sleutel die een korte test niet aankan, de limiet bereikt, zie je **Wacht op jou** met de melding: "Je AI-sleutel loopt steeds tegen de limieten aan, zoals bij sleutels voor gratis abonnementen." Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over.

Als je AI niet op tijd antwoordt op de korte test, of OpenClaw nog opstart, meldt To-do's: "Je AI heeft nog niet geantwoord. Over een paar minuten probeert hij het opnieuw." Je hoeft niets te doen. De test wordt vanzelf opnieuw uitgevoerd.

Weigert je AI-aanbieder je API-sleutel of de facturering voordat je voor het eerst kijkt, bijvoorbeeld omdat de sleutel is verwijderd, dan wacht de eerste controle. Met **Wacht op jou** zie je: "Je API-sleutel werkt niet meer. Controleer je credits, voeg een nieuwe sleutel toe of gebruik een andere AI."

Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel kunt plakken. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel op een korte test reageert, start de eerste controle vanzelf.

Voor andere limieten vraagt een gehoste Machine met Inbegrepen AI je iets zodra de limiet is bereikt: "Je ChatGPT-limiet is bereikt. Wil je Inbegrepen AI gebruiken totdat de limiet wordt gereset?" Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat bij de AI-stap op je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat dan: "Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset." Na de reset neemt je eigen model het vanzelf weer over. Is het maandelijkse gebruik van Inbegrepen op, dan moet je zoals eerder wachten tot de limiet wordt gereset.

Als het gebruik van Inbegrepen AI voor deze maand op is en je ook bij ChatGPT of Claude bent ingelogd, doet die AI het werk tot de nieuwe maand begint. Bovenaan het dashboard staat bijvoorbeeld: "Inbegrepen AI is op tot 1 jan. Je ChatGPT doet het werk tot die tijd." Daarna is Inbegrepen AI vanzelf weer beschikbaar. Een API-sleutel neemt het alleen over als die eerder je hoofdmodel gebruikte.

Met **Stoppen met ChatGPT** zet je dit uit. Dat blijft ook in de volgende maanden zo. Schakel het opnieuw in bij **Instellingen**, **Model**.

Heb je geen eigen AI of heeft die ook zijn limiet bereikt, dan wacht het werk. Bovenaan het dashboard staat bijvoorbeeld: "De gebruikslimiet van Inbegrepen AI is bereikt. Resets op 1 jan."

## Met een reservemodel

Heeft je Machine een reservemodel bij een ander abonnement of een andere aanbieder, dan neemt dat het over zodra een limiet wordt bereikt en hoeft er niets te wachten. Bovenaan het dashboard staat: "ChatGPT-limiet bereikt, je reservemodel wordt gebruikt." Werkt het reservemodel niet meer, dan wordt het werk weer gepauzeerd.

Als de AI-dienst voor een to-do overbelast is of tijdelijk niet reageert, gaat de to-do verder met een werkend reservemodel dat je hebt ingesteld, ook als er al hulpmiddelen worden gebruikt. Zonder werkend reservemodel wacht de to-do en probeert hij het maximaal zes uur opnieuw. Nieuwe to-do's starten nog steeds met je gebruikelijke model.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt door de rest van The Machine. Op een gehoste Machine wijzig je het op je installatiepagina, bij Je AI, of met **Login wijzigen** onder **AI**. Gebruik je je eigen computer, bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [modellenhandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
