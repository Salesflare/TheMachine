---
title: Model
area: settings
summary: Welke AI-modellen je werk doen, hoe uitgebreid ze nadenken en hoeveel van de limieten van je abonnement ze hebben gebruikt.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: 348eef000b7ea857
---
In **Instellingen**, bij **Model**, zie je welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

De AI's waarmee je chat, zoals Claude of ChatGPT dat aan je Machine is gekoppeld, staan hier los van. Een AI toevoegen, wisselen of verwijderen verandert hier niets. Bekijk [Een AI wisselen of toevoegen](ai-connections.md#switch-or-add-an-ai).

## Inbegrepen AI of je eigen AI

Als je gehoste account dit aanbiedt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt op elk moment weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: concepten worden gemaakt met GPT-6.1 Terra, de rest met GPT-6 Luna. Je eigen AI gebruikt de krachtigere modellen van je abonnement. Zolang Inbegrepen actief is, zie je op een balk hoeveel van deze maand is verbruikt en wanneer de teller wordt gereset.

De balk is vol zodra er deze maand niet genoeg gebruik over is voor de volgende aanvraag.

Met Inbegrepen worden er minder to-do's alvast opgesteld. Het gebruik wordt zo verdeeld dat je maandlimiet nooit opraakt.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Je AI bij je account, waar je kunt inloggen. Tot je een eigen model koppelt, blijft Inbegrepen werken. Als je maandelijkse gebruik van Inbegrepen op is, verschijnt **Je eigen model koppelen** daar ook. Als je na het bereiken van de limiet van je eigen abonnement overschakelt naar Inbegrepen, kan het werk meteen doorgaan. De limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over nadat het een testbericht heeft beantwoord. Lukt dat niet, dan blijft Inbegrepen actief en geeft **AI** aan waarom, bijvoorbeeld: ‘Je AI heeft niet op tijd geantwoord.’ of ‘Je AI heeft de gebruikslimiet bereikt.’ Met **Opnieuw proberen** probeert je Machine het nog eens met je eigen model.

Als een gehoste Machine geen werkende AI heeft, bijvoorbeeld omdat inloggen bij ChatGPT of Claude niet is afgerond, staat dat bovenaan bij **To-do's**. Met **Opnieuw inloggen** open je Je AI. Met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop doorgaan.

Op een gehoste Machine met een ChatGPT-login is het hoofdmodel GPT-6.2 Sol. Dat geeft sneller antwoord dan GPT-6.1 Sol voor dezelfde prijs.

Als je ChatGPT-login verloopt, zie je dat bij **Wacht op jou**. Tijdens je werkuren laat je Machine het je ook één keer weten via een telefoonmelding, Telegram en e-mail, afhankelijk van je instellingen. Ben je drie dagen later nog steeds uitgelogd? Dan krijg je nog één e-mail met het aantal berichten dat klaarstaat. Met **Opnieuw inloggen** wordt achtergrondwerk hervat. Dezelfde melding geldt voor logins bij andere modellen.

Als The Machine je ChatGPT-login zelf vernieuwt, staat er **Ingelogd gehouden door The Machine**. Je login wordt vroegtijdig vernieuwd, op een rustig moment en nooit terwijl er iets wordt uitgevoerd. Staat er dat dit niet werkt of steeds mislukt, dan blijft je login gewoon werken en krijgt het team hiervan bericht.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt deze ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren verschijnt **Wacht op jou** en krijg je een e-mail. Zodra je login is verlopen, krijg je één melding en ook die e-mail als je die nog niet hebt ontvangen. Tot je opnieuw inlogt, ligt achtergrondwerk stil. Met **Opnieuw inloggen** los je dit in één stap op en wordt het werk meteen hervat.

Een persoonlijk ChatGPT- of Claude-abonnement kan je chats standaard gebruiken om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de regel.

## Meteen naar ChatGPT

Op een eigen computer kan je Machine onder **Instellingen**, **Model** de optie **Doorgaan met ChatGPT** aanbieden. Deze staat voorlopig uit, `chatgpt_own_sign_in` in config.json. Wat je dan vraagt, gaat rechtstreeks naar ChatGPT. Zo krijg je sneller antwoord op vragen, vragen in Zoeken en Hulp, en aanpassingen aan een concept. Net als voorheen telt dit mee voor je ChatGPT-abonnement.

Je vraag en de berichten die nodig zijn om deze te beantwoorden, worden naar OpenAI gestuurd. Een vraag van iemand in je Family gebruikt deze login nooit.

Log in met een browser op de computer waarop je Machine draait. Dit doe je op de eigen website van ChatGPT. Je Machine bewaart de login alleen op die computer.

Nadat je bent ingelogd, is **Ook voor werk dat hij zelf doet** een tweede optie. Deze staat uit totdat je hem inschakelt. Het gaat om beoordelingen, briefings en concepten die je Machine voor je voorbereidt. Ook de berichten daarvoor worden naar OpenAI gestuurd.

Met **Gebruik beheren** open je de instellingen van ChatGPT. Daar zie je wat je apps hebben gebruikt en kun je voor elke app een limiet instellen. Als er **Gebruiks limiet bereikt** staat, wachten die antwoorden tot ChatGPT weer ruimte heeft.

Met **Uitloggen** beëindig je de login daar en op je computer. Je andere ChatGPT-login blijft ongewijzigd.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die je login aanbiedt.

Als er een nieuwere versie verschijnt van een model dat al in je lijst staat, kan je Machine die toevoegen aan de keuzelijst. Je Machine controleert dit dagelijks en na een update of login. Je huidige model blijft geselecteerd en een model dat je verwijdert, blijft verwijderd. Inbegrepen AI gebruikt eigen modellen.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar duurt langer en verbruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpmodellen in voor de moeilijkste vragen en verbruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**: goede resultaten voor een veel kleiner deel van je abonnement. Een wijziging geldt vanaf je volgende bericht.

Wil je dit voor één chat aanpassen? Tik dan onder het berichtenveld op het model of het niveau van het denkwerk. Kies opnieuw de optie Instellingen om de instellingen te volgen.

Controles, je profiel en concepten die alvast worden voorbereid, houden hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van vijf uur en per week bij een ChatGPT- of Claude-abonnement, zie je hoeveel er is gebruikt en wanneer elke limiet wordt gereset. Alleen kijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Achtergrondwerk laat ruimte over voor je eigen chats. Het wordt gepauzeerd bij ongeveer 65% van de limiet van vijf uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, wordt nooit gepauzeerd.

Als GPT Astra je hoofdmodel is, gebruikt achtergrondwerk het nieuwste geschikte Sol-model in je lijst van dezelfde aanbieder. Staat er geen Sol in de lijst, dan voegt je Machine er een toe zodra hij een geschikt model vindt. Tot die tijd, of als je het enige Sol-model verwijdert, blijft achtergrondwerk je hoofdmodel gebruiken. Astra wordt niet als reserve voor achtergrondwerk gebruikt. Voor je chats blijft het model dat je hebt gekozen actief.

Met een ChatGPT-login en OpenClaw ouder dan 2026.11.10 gebruikt achtergrondwerk GPT-6.1 Sol in plaats van GPT-6.2 Sol, als dat is toegestaan. Op die versie hergebruikt GPT-6.2 Sol de gecachte instructies niet en verbruikt het dus meer van je abonnement.

Voor een controle sorteert een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, reclame en appmeldingen eruit die duidelijk nergens voor nodig zijn. Zo verbruiken controles minder van je abonnement. De berichten blijven doorzoekbaar. Berichten van mensen, facturen, beveiligingsmeldingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als er nog resets over zijn voor je ChatGPT-abonnement, verschijnt er bij To-do's een korte melding zodra achtergrondwerk wordt afgeremd: bij ongeveer 65% van de limiet van vijf uur of 90% van de weeklimiet. Je ziet hoeveel er is gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** begin je opnieuw aan de limieten, nadat je dit hebt bevestigd. Met × verberg je de melding tot die limiet wordt gereset. Zonder resets verschijnt er niets nieuws.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd bij hetzelfde ChatGPT-account. Tot die tijd zie je bij To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap van je installatiepagina, waar je met een code inlogt, net als bij je ChatGPT-login.

## Als een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer deze wordt gereset. Het werk wacht en gaat daarna verder waar het gebleven was. Er gaat niets verloren. Als er resets over zijn voor je ChatGPT-abonnement, begin je met **Een reset gebruiken** opnieuw aan de limieten. Op een gehoste Machine zonder ingelogde Codex opent **Resets inschakelen** in plaats daarvan je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet is bereikt voordat je voor het eerst hebt gekeken, staat dat bij To-do's. De eerste controle start vanzelf zodra de limiet is gereset. Heeft je API-sleutelaccount geen tegoed meer, voeg dan tegoed toe bij je aanbieder. De eerste controle start vervolgens binnen enkele minuten vanzelf. Een API-sleutel zonder uitleesbare gebruikslimieten, zoals een gratis Gemini-sleutel, wordt als beperkt beschouwd als de aanbieder aanvragen blijft weigeren. Het werk wacht dan telkens een halfuur voordat het opnieuw wordt geprobeerd.

De limieten van een sleutel voor een gratis abonnement zijn te laag voor je Machine. Wachten lost dat niet op. Als een sleutel voor een gratis abonnement, of een Gemini-sleutel die een korte test niet aankan, de limiet bereikt, staat er bij **Wacht op jou**: ‘Je AI-sleutel bereikt steeds de limieten, zoals dat bij sleutels voor gratis abonnementen gebeurt.’ Gebruik een sleutel waarvoor facturering is ingeschakeld. Op een gehoste Machine opent **Kies je AI** Je AI. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over.

Als je AI de korte test niet op tijd beantwoordt of OpenClaw nog wordt gestart, staat er bij To-do's: ‘Je AI heeft nog niet geantwoord. Over een paar minuten probeert hij het opnieuw.’ Je hoeft niets te doen. De test wordt vanzelf opnieuw uitgevoerd.

Als je AI-aanbieder je API-sleutel of facturering weigert voordat je voor het eerst hebt gekeken, bijvoorbeeld omdat de sleutel is verwijderd, wacht de eerste controle. Bij **Wacht op jou** staat: ‘Je API-sleutel werkt niet meer. Controleer het tegoed, voeg een nieuwe sleutel toe of gebruik een andere AI.’

Op een gehoste Machine opent **Kies je AI** Je AI, waar je een nieuwe sleutel kunt plakken. Met **Inbegrepen AI gebruiken** schakel je met één druk op de knop over. Zodra de nieuwe sleutel een korte test beantwoordt, start de eerste controle vanzelf.

Voor andere limieten vraagt een gehoste Machine die Inbegrepen AI aanbiedt, zodra de limiet is bereikt: ‘Je ChatGPT-limiet is bereikt. Doorgaan met Inbegrepen AI tot de limiet wordt gereset?’ Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat bij de AI-stap op je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Op het dashboard staat bijvoorbeeld: ‘Inbegrepen AI wordt gebruikt tot je ChatGPT-limiet om 18:30 wordt gereset.’ Na de reset neemt je eigen model het vanzelf weer over. Zodra je maandelijkse gebruik van Inbegrepen op is, wacht je weer tot de limiet wordt gereset.

Als Inbegrepen AI je hoofdmodel is en het gebruik voor deze maand op is, wacht het werk tot de nieuwe maand. Bovenaan het dashboard staat dat ook, bijvoorbeeld: ‘De gebruikslimiet voor Inbegrepen AI is bereikt. De limiet wordt op 1 jan. gereset.’ Schakel onder Instellingen, **Model**, over naar je eigen model om eerder verder te gaan.

## Met een reserve

Als je Machine een reservemodel heeft bij een ander abonnement of een andere aanbieder, neemt dat het over zodra een limiet is bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat: ‘ChatGPT-limiet bereikt, je reservemodel wordt gebruikt.’ Als het reservemodel niet meer werkt, wordt het werk weer gepauzeerd.

Als de AI-dienst voor een to-do overbelast is of tijdelijk niet reageert, gaat de to-do verder met een werkend reservemodel dat je hebt ingesteld, ook als de to-do al hulpmiddelen gebruikt. Zonder werkend reservemodel wacht de to-do en probeert hij het tot zes uur lang opnieuw. Nieuwe to-do's starten nog steeds met je gebruikelijke model.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt gebruikt voor de rest van The Machine. Op een gehoste Machine wijzig je het op je installatiepagina, onder Je AI, of met **Login wijzigen** onder **AI**. Gebruik je een eigen computer? Bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
