---
title: Model
area: settings
summary: Welk AI-model je werk doet, hoeveel denktijd hij gebruikt en hoeveel van je abonnementslimiet al op is.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 46f7ee2cb87c6b50
---
**Instellingen**, **Model** laat zien welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT die aan je Machine is gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Lees [Wisselen van AI of een AI toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als je gehoste account dit aanbiedt, kun je bij **AI** kiezen voor **Inbegrepen** of **Je eigen**. Je kunt op elk moment weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: voor concepten GPT-6.1 Terra en voor al het andere GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Bij **AI** zie je welk model het werk doet. Als Inbegrepen actief is, laat een balk zien hoeveel van deze maand al is verbruikt en wanneer de teller wordt gereset.

De balk staat vol als er deze maand niet genoeg over is voor het volgende verzoek.

Met Inbegrepen worden er minder to-do's alvast klaargezet. Zo wordt de maandlimiet nooit overschreden.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Je AI in je account. Daar log je in. Tot je een eigen model hebt gekoppeld, staat dat bij **AI** en blijft Inbegrepen werken. Als het gebruik van Inbegrepen voor deze maand op is en je nog geen eigen AI hebt, staat **Je eigen model koppelen** daar ook.

Als de limiet van je eigen abonnement is bereikt, kun je meteen verder werken door over te schakelen op Inbegrepen. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen AI neemt het pas over als hij een testbericht beantwoordt. Lukt dat niet, dan blijft Inbegrepen werken en vertelt **AI** waarom, bijvoorbeeld: 'Je AI heeft niet op tijd geantwoord.' of 'Je AI heeft de gebruikslimiet bereikt.' Met **Opnieuw proberen** vraag je het nog eens aan je eigen AI.

Als een gehoste Machine geen werkende AI heeft, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, staat dat bovenaan **To-do's**. Met **Opnieuw inloggen** log je meteen daar in. Met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop verder.

Op een gehoste Machine is GPT-6.2 Sol het hoofdmodel als je bent ingelogd bij ChatGPT. Het geeft sneller antwoord dan GPT-6.1 Sol voor dezelfde prijs.

Als je ChatGPT-login verloopt, zie je dat bij **Wacht op jou**. Als je eerder Inbegrepen AI hebt gebruikt op deze Machine, doet die het werk totdat je opnieuw inlogt.

Tijdens je werkuren krijg je hierover één melding via een telefoonmelding, Telegram en e-mail, volgens je instellingen. Ben je drie dagen later nog steeds uitgelogd? Dan krijg je nog één e-mail met het aantal berichten dat wacht. Met **Opnieuw inloggen** open je het dashboard, waar je meteen kunt inloggen. Daarna gaat het werk op de achtergrond weer verder. Dit geldt ook voor logins bij andere modellen.

Als The Machine je ChatGPT-login automatisch vernieuwt, staat dat bij **Ingelogd gehouden door The Machine**. The Machine vernieuwt de login op tijd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Als er staat dat het niet werkt of steeds mislukt, blijft je login gewoon werken en krijgt het team daar bericht van.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je hebt ingelogd. Drie dagen van tevoren zie je dat bij **Wacht op jou** en krijg je één e-mail. Als de login is verlopen, krijg je één melding en ook die e-mail als die nog niet is verstuurd. Tot je opnieuw inlogt, ligt het werk op de achtergrond stil.

Bij **Opnieuw inloggen** volg je de stappen één voor één: **Claude openen** en daarna de getoonde code plakken. Je Machine stelt Claude een korte vraag en laat weten of het werkt. Als je halverwege stopt of de code wordt geweigerd, blijft je eerdere login intact.

Bij een persoonlijk ChatGPT- of Claude-abonnement kan je chatgeschiedenis standaard worden gebruikt om AI te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de melding.

## Rechtstreeks naar ChatGPT

Met een ChatGPT-abonnement kun je voor The Machine zelf inloggen via **Instellingen**, **Model**. Wat je daarna vraagt, gaat rechtstreeks naar ChatGPT. Daardoor krijg je sneller antwoord op berichten, vragen in Zoeken en Help en wijzigingen aan een concept. Het telt zoals voorheen mee voor je ChatGPT-abonnement. Dit werkt alleen met ChatGPT Go, Plus, Pro of Business, niet met een gratis abonnement.

Als je Machine al met je ChatGPT-abonnement werkt, kan er een kaart op **To-do's** verschijnen die je vraagt nog een keer in te loggen. Tot die tijd werkt alles zoals nu. Met **Later** verberg je de kaart een week. Dat kan een paar keer. De knop blijft staan bij **Instellingen**, **Model**.

Na het inloggen schakelt je Machine vanzelf over. Als je abonnement het gekozen model niet bevat, of als iemand in je Family je Machine vragen stelt, blijft alles zoals het was. Bij **Instellingen**, **Model** lees je waarom.

Als je ChatGPT-login ooit verloopt, gaat je Machine terug naar de eerdere werkwijze en vraagt hij je opnieuw in te loggen.

Bij **Ook voor werk dat hij zelf doet** kies je of deze login ook wordt gebruikt voor reviews, briefings en concepten.

Je vraag en de berichten die nodig zijn om die te beantwoorden, gaan naar OpenAI. Als je dit inschakelt, gaan ook de gegevens die hij leest voor reviews, briefings en concepten naar OpenAI. Een vraag van iemand in je Family gebruikt deze login nooit.

Je logt in op de website van ChatGPT. In de app van The Machine op je telefoon of computer, en op de computer waarop je Machine draait, word je vanzelf weer ingelogd. In een andere browser kopieer je aan het einde één adres: nadat je toestemming hebt gegeven, verschijnt er een pagina die niet opent. Kopieer het adres en plak het in het venster dat erop wacht. Heb je dat venster gesloten? Met **Tonen** bij **Instellingen**, **Model** open je het opnieuw.

De login wordt bewaard op de computer of server waarop je Machine draait, en nergens anders. Zodra je bent ingelogd, kun je dat zien en vanaf elk apparaat uitloggen.

Voor een ChatGPT Business-abonnement moet je eerst één instelling wijzigen: een globale beheerder opent [deze pagina](https://admin.openai.com/external-access?app=dynamic_agent&view=scopes) en zet **Use ChatGPT plan** op **Allowed**. Tot die tijd meldt ChatGPT dat je organisatie de toegang beperkt. Ben je niet de beheerder? Met **Een notitie voor hen kopiëren** kopieer je een bericht om door te sturen. Log daarna opnieuw in.

Als je bent ingelogd, is **Ook voor werk dat hij zelf doet** een tweede keuze die standaard uitstaat. Zet die aan om ook de reviews, briefings en concepten die je Machine voorbereidt te laten uitvoeren met deze login. Ook de daarvoor benodigde berichten gaan naar OpenAI.

Met **Gebruik beheren** open je de instellingen van ChatGPT. Daar zie je wat je apps hebben gebruikt en kun je per app een limiet instellen. Als **Gebruiks limiet bereikt** verschijnt, wachten antwoorden totdat ChatGPT weer ruimte heeft.

Met **Uitloggen** beëindig je de login daar en op je computer. Je andere ChatGPT-login blijft ongewijzigd.

## Model en denktijd voor chats

Kies bij **Chats** het model en de denktijd voor je to-do-chats en Help. Je ziet alleen de modellen en denktijdopties die bij je login beschikbaar zijn.

Als er een nieuwere versie uitkomt van een model in je lijst, kan je Machine die toevoegen aan de keuzelijst. Hij controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI heeft eigen modellen.

Met meer denktijd krijgt je model betere antwoorden op moeilijke vragen, maar het werkt langzamer en gebruikt meer van je abonnement. **Ultradenktijd** schakelt helpers in voor de moeilijkste vragen en gebruikt het meest. Een nieuwe Machine begint met **Weinig denktijd**: goede resultaten en veel minder verbruik van je abonnement. Een wijziging gaat in vanaf het volgende bericht.

Wil je dit voor één chat wijzigen? Tik dan op het model of de denktijd onder het berichtvak. Kies opnieuw de Instellingen-optie om de instelling van Instellingen te volgen.

Controles, je profiel en concepten die alvast worden voorbereid, gebruiken hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van ChatGPT of Claude per 5 uur en per week, zie je hoeveel er is verbruikt en wanneer elke limiet wordt gereset. Alleen kijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het wordt gepauzeerd als ongeveer 65% van de 5-uurslimiet is verbruikt. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Als GPT Astra je hoofdmodel is, gebruikt werk op de achtergrond de nieuwste geschikte Sol in je lijst van dezelfde aanbieder. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra hij een geschikt model vindt. Tot die tijd, of als je de enige Sol verwijdert, blijft werk op de achtergrond je hoofdmodel gebruiken. Astra wordt niet als terugvalmodel op de achtergrond gebruikt. Voor je chats blijft het model dat je hebt gekozen actief.

Als je bent ingelogd bij ChatGPT en OpenClaw ouder is dan 2026.11.10, gebruikt werk op de achtergrond GPT-6.1 Sol in plaats van GPT-6.2 Sol, als dat is toegestaan. In die versie gebruikt GPT-6.2 Sol de opgeslagen instructies niet opnieuw en verbruikt hij dus meer van je abonnement.

Voor een controle filtert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, aanbiedingen en appmeldingen eruit die duidelijk niets nodig hebben. Zo verbruikt een controle minder van je abonnement. De berichten blijven doorzoekbaar. Berichten van mensen, een rekening, een beveiligingsmelding of een inlogcode worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als je ChatGPT-abonnement nog resets heeft, toont To-do's een korte melding zodra werk op de achtergrond langzamer gaat, bij ongeveer 65% van de 5-uurslimiet of 90% van de weeklimiet. Je ziet hoeveel er is verbruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** worden de limieten opnieuw gestart nadat je dit hebt bevestigd. Met × verberg je de melding totdat de limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine kan je Machine resets zien en gebruiken zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd tonen To-do's en Instellingen **Resets inschakelen**. Daarmee log je met een code in bij Codex, net als bij ChatGPT.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Het werk wacht en gaat daarna verder waar het gebleven was. Er gaat niets verloren. Als je ChatGPT-abonnement resets heeft, start **Een reset gebruiken** de limieten opnieuw. Op een gehoste Machine waar Codex niet is ingelogd, logt **Resets inschakelen** je eerst in bij Codex. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet is bereikt voordat je voor het eerst hebt gekeken, staat dat bij To-do's. De eerste controle start vanzelf zodra de limiet wordt gereset. Als het tegoed van je API-account op is, voeg je tegoed toe bij je aanbieder. De eerste controle start dan binnen enkele minuten vanzelf. Een API-sleutel zonder uitleesbare gebruikslimieten, zoals een gratis Gemini-sleutel, wordt als beperkt beschouwd als de aanbieder hem blijft weigeren. Het werk wacht dan telkens een halfuur voordat het opnieuw probeert.

De limieten van een sleutel met een gratis abonnement zijn te laag voor je Machine. Wachten helpt niet. Als een sleutel met een gratis abonnement, of een Gemini-sleutel die een korte test niet aankan, de limiet bereikt, meldt **Wacht op jou**: 'Je AI-sleutel loopt steeds tegen de limieten aan, zoals sleutels met een gratis abonnement.' Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over.

Als je AI niet op tijd antwoordt op de korte test, of nog aan het opstarten is, staat er bij To-do's: 'Je AI heeft nog niet geantwoord. Hij probeert het over een paar minuten opnieuw.' Je hoeft niets te doen. De test wordt vanzelf opnieuw uitgevoerd.

Als je AI-aanbieder je API-sleutel of betaling weigert voordat je voor het eerst hebt gekeken, bijvoorbeeld omdat de sleutel is verwijderd, wacht de eerste controle. Bij **Wacht op jou** staat: 'Je API-sleutel werkt niet meer. Controleer het tegoed, voeg een nieuwe sleutel toe of gebruik een andere AI.'

Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel plakt. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel een korte test beantwoordt, start de eerste controle vanzelf.

Voor andere limieten vraagt een gehoste Machine met Inbegrepen AI je eenmalig wanneer de limiet is bereikt: 'Je ChatGPT-limiet is bereikt. Wil je verdergaan met Inbegrepen AI totdat de limiet wordt gereset?' Met **Inbegrepen AI gebruiken** kan je werk meteen verder. Bij **AI** staat ook: 'Je login werkt. De limiet wordt om 16:30 gereset.' Voor een limiet hoef je niet opnieuw in te loggen.

Nadat je opnieuw bent ingelogd bij ChatGPT of Claude, test **AI** de login met één korte vraag. Je ziet 'Het werkt' of wat er mis is. Na een ChatGPT-login start je Machine eerst opnieuw op. Dat duurt ongeveer een minuut.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat dan: 'Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset.' Na de reset neemt je eigen model het vanzelf weer over. Als het maandelijkse gebruik van Inbegrepen op is, wacht je zoals eerder.

Als het maandelijkse gebruik van Inbegrepen op is en je ook bent ingelogd bij ChatGPT of Claude, doet die AI het werk tot de nieuwe maand begint. Bovenaan het dashboard staat dat bijvoorbeeld zo: 'Inbegrepen AI is opgebruikt tot 1 jan. Je ChatGPT doet het werk tot die tijd.' Daarna is Inbegrepen AI vanzelf weer beschikbaar. Een API-sleutel neemt het alleen over als die eerder je hoofdmodel gebruikte.

Met **ChatGPT niet meer gebruiken** beëindig je dit, ook voor de komende maanden. Zet het weer aan via **Instellingen**, **Model**.

Als je geen eigen AI hebt, of die ook aan zijn limiet zit, wacht het werk. Bovenaan het dashboard staat bijvoorbeeld: 'De gebruikslimiet van Inbegrepen AI is bereikt. Resets op 1 jan.' De melding kan een minuut of twee later verschijnen.

## Met een terugvalmodel

Als je Machine een terugvalmodel heeft bij een ander abonnement of een andere aanbieder, neemt dat het over wanneer een limiet is bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat: 'ChatGPT-limiet bereikt, je terugvalmodel wordt gebruikt.' Als het terugvalmodel niet meer werkt, wordt het werk weer gepauzeerd.

Als de AI-dienst voor een to-do overbelast is of even niet reageert, gaat de to-do verder met een werkend terugvalmodel dat je hebt ingesteld, zelfs als er al hulpmiddelen worden gebruikt. Zonder werkend terugvalmodel wacht de to-do en probeert hij het maximaal zes uur opnieuw. Nieuwe to-do's starten nog steeds met je gebruikelijke model.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt door de rest van The Machine. Op een gehoste Machine wijzig je het op je installatiepagina, onder Je AI, of met **Je AI wijzigen** onder het model. Gebruik je je eigen computer? Lees dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
