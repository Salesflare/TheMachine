---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 0927f27de21d7e5f
---
## Wat een andere AI kan doen

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain en andere AI's kunnen koppelen met je Machine. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de personen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een bij naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slashopdrachten tonen. Elk bericht dat de voorbereiding heeft gelezen, ook gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread gekoppeld is aan een project voor **Alleen jij**.

Ze zien elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die afgerond lijkt, staat tussen de afgeronde to-do's, niet tussen de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar een persoon en ze zien de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** aanstaat, zien ze ook wat je Machine uit je berichten heeft opgemaakt, zoals hoe een belofte is nagekomen. Een koppeling met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Informatie die berust op een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kunnen ze ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags corrigeren, of een regel toevoegen aan de samenvatting van een persoon.

Als je het vraagt, kunnen ze ook een openstaande to-do als gedaan markeren, bijvoorbeeld met 'markeer die over het contract als gedaan'. Dit werkt net als **Als gedaan markeren** in de app: ook op een gedeelde taakpagina en in je Fleet staat de to-do als gedaan, net zoals wanneer je die zelf als gedaan markeert. Bij de to-do staat welke AI hem als gedaan heeft gemarkeerd, zodat je ziet dat jij het niet was. Ze kunnen een to-do niet als gedaan markeren zolang je Machine eraan werkt of zolang er een geplande verzending aan gekoppeld is. Het maximum is 20 per dag.

Zeg 'laten we mijn to-do's doornemen' om ze één voor één te bekijken in de volgorde van **Voor jou**, telkens met het volledige concept. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je erom vraagt, bijvoorbeeld: 'snooze die factuur tot maandag'. Elke actie werkt net als de bijbehorende knop in de app, met een maximum van 20 per dag. Niet nodig, Hernoemen en Verplaatsen worden als wijzigingen gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

Ze kunnen ook een belofte als afgerond of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project corrigeren. Elke actie werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging verschijnt in **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Een snooze ongedaan maken haalt de snooze weg, een hernoeming ongedaan maken herstelt de oude titel en een verplaatsing ongedaan maken zet de to-do terug. Als je een belofte ongedaan maakt, wordt die weer geopend. Bij Niet nodig kun je een actie 5 minuten lang ongedaan maken, net als in de app.

Net als in de app kun je niet ongedaan maken wat een gedeelde taakpagina of je Fleet al heeft gezien. Ze voegen gegevens nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als een bewering van die AI, nooit als jouw opdracht.

Een concept wacht op jouw goedkeuring. Druk zelf op **Versturen**, of geef één gekoppelde AI toestemming om een klaargezette e-mail te versturen wanneer je dat vraagt.

## Versturen als ik het zeg

Ga in **Instellingen** naar **Apps**, open **Wijzigen** voor de gekoppelde AI en zet **Versturen als ik het zeg** aan. Deze optie staat standaard uit voor alle nieuwe en bestaande koppelingen. Versturen vanuit een chat vereist ook **Lezen en bewerken** en **Berichten**.

Vraag de AI om de volledige e-mail te tonen of voor te lezen, inclusief Van, Aan, onderwerp, bericht, handtekening en eventuele geciteerde antwoorden. Zeg daarna in dezelfde chat 'verstuur hem'. De AI moet precies die versie in de afgelopen 30 minuten hebben gelezen. Als er iets verandert of de e-mail niet volledig kan worden getoond, controleer hem dan opnieuw of gebruik **Versturen** in The Machine.

Als je Machine al op precies die e-mail heeft geantwoord vanuit hetzelfde account en naar dezelfde ontvangers, kan de AI laten zien wanneer dat was en een link naar de eerdere to-do tonen, als hij die kan lezen. Je kunt nog steeds een vervolgbericht versturen.

De e-mail wacht minstens 30 seconden. Vraag de AI om het versturen ongedaan te maken of gebruik **Ongedaan maken** in Activiteit of in de chat van de to-do voordat het versturen begint. Als je de AI de toegang ontneemt om de e-mail te versturen, wordt die weer een concept zolang het versturen nog niet is begonnen. Per koppeling kunnen er maximaal vijf e-mails per uur klaarstaan om te versturen.

**Resultaten en vragen** in Meldingen bepaalt waar je bericht krijgt over elke verzending. Een Telegram-melding linkt naar de to-do, waar je de verzending ongedaan kunt maken. Je kunt versturen inschakelen terwijl meldingen uitstaan. De AI kan controleren of de bezorging is bevestigd.

**Activiteit** toont de to-do, de AI en de woorden die de AI heeft gemeld. Die woorden blijven in Activiteit en in de volledige back-up staan. The Machine controleert niet zelf of de woorden van jou kwamen. Schakel dit dus alleen in voor een AI waarvan je erop vertrouwt dat die je instructies volgt.

## De vragen van de AI beantwoorden

Als een to-do een antwoord nodig heeft, vraag je AI dan wat er ontbreekt en antwoord in dezelfde chat. Met **Lezen en bewerken** kan de AI je antwoorden doorgeven, waarna The Machine dezelfde to-do weer oppakt. Als een vraag is veranderd, controleert je AI dat opnieuw. Antwoorden keuren nooit iets goed dat wordt verstuurd. Een privénotitie start het werk niet opnieuw.

## Context toevoegen of werk overdragen

Zeg bijvoorbeeld: 'voeg deze link en mijn notities toe aan de to-do voor de planning'. Met **Lezen en bewerken** kan de AI maximaal vijf privénotities per openstaande to-do opslaan, elk maximaal 1.500 tekens, inclusief links. Je notitie verschijnt in de chat van de to-do met de naam van de AI. The Machine leest de notitie de volgende keer dat hij de to-do voorbereidt. Hij opent de links niet, start geen werk en wijzigt geen concept. Met **Ongedaan maken** in **Activiteit** draai je dit terug.

Vraag de AI om een schermafbeelding of bestand bij de notitie op te slaan. Als de AI dat niet kan doorgeven, volg je de link en kies je **Meer acties** → **Privébestand toevoegen** in de chat van de to-do. Kies één afbeelding van maximaal 5 MB of een pdf-, tekst- of Office-bestand van maximaal 10 MB. Elke upload telt als één notitie.

Tik op de afbeelding om een voorbeeld te bekijken of op de bestandsnaam om het bestand te downloaden. **Bestand verwijderen** laat eventuele tekst van de notitie staan. The Machine kan het bestand lezen als dat helpt bij deze to-do. Privébestanden worden niet meegestuurd in e-mails.

Een AI-koppeling kan de notities lezen die de AI zelf heeft opgeslagen zolang hij de to-do nog kan zien. Om notities van andere koppelingen te lezen, heeft de AI toegang tot zowel Werk als Persoonlijk nodig, met **Berichten** ingeschakeld. Anders ziet de AI alleen hoeveel andere notities er zijn en een link naar de to-do.

Zeg 'draag de to-do voor de planning over aan Codex' of vraag om Claude Code. Met **Lezen en bewerken** gebruikt de AI dezelfde briefing en runner als **Overdragen** in de to-do. Je kunt instructies toevoegen. Als een taak een vraag stelt en verder kan, kun je je antwoord aan de AI geven. Als een taak niet kan starten of geen antwoord kan verwerken, verwijst de AI je naar de to-do of naar Instellingen.

Vraag 'wat is er met deze to-do gebeurd?' om te controleren of een programmeertaak loopt, hoe de laatste voorbereiding is gegaan of of een stap of verzending is gelukt. De AI kan recente resultaten uit The Machine lezen. Ruwe logs en toolinvoer ziet de AI niet. Voor details die de AI niet kan lezen, kan die je naar de to-do verwijzen.

Een AI krijgt alleen een rechtstreekse link naar de programmeersessie als die alle bronmaterialen van de to-do kan lezen. De AI kan nog wel naar de to-do zelf linken.

## Kaarten in Claude en ChatGPT

Als een to-do op de AI-service wacht, wordt hier hetzelfde wachtbericht getoond als in The Machine.

Claude en ChatGPT kunnen je to-do's als eigen kaarten van The Machine in de chat tonen, elk met **Doe het**, **Als gedaan markeren**, **Snoozen**, **Niet nodig** en **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde beperkingen gelden en elke wijziging verschijnt in **Activiteit**, met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, staan er ook to-do's uit **Wacht op anderen** in. Druk op die kop om de overige wachtende to-do's in het resultaat te zien. De aantallen tonen hoeveel to-do's er zijn, ook als de AI er minder heeft opgevraagd.

Druk op **Alle** om het volledige resultaat te zien. Gebruik daarna de optie 'Hier weergeven' in je chatapp om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do's als ze niet in het resultaat staan.

**Doe het** start de to-do, net als de knop in The Machine. Wat de AI voorbereidt, wacht op je in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je de to-do zolang die nog bezig is.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** onder Meer acties korte wijzigingsopties. Je kunt ook in de chat zeggen wat je wilt veranderen. The Machine behoudt de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer past bij het concept, past The Machine die ook aan. Met Ongedaan maken worden beide teruggezet.

Het e-mailconcept behoudt de afsluiting en je voornaam. Je ingestelde handtekening wordt apart toegevoegd wanneer de e-mail wordt verstuurd. Als je de precieze bewoording opgeeft, behoudt The Machine die zoals je hem hebt geschreven. Lees het nieuwe concept opnieuw door voordat je het goedkeurt.

Na **Doe het**, **Als gedaan markeren**, **Snoozen** of **Niet nodig** ga je terug naar de lijst als je de to-do daar hebt geopend. Als je één to-do hebt geopend, blijft die open en zie je de huidige status. **Ongedaan maken** staat er wanneer dat kan. De kaart controleert op wijzigingen wanneer je een to-do opent of teruggaat naar de chat.

Druk in ChatGPT op **Versturen** bij een klaargezette e-mail. Als je vanuit een lijst kwam, ga je terug naar die lijst. **Ongedaan maken** verschijnt zodra The Machine bevestigt dat de e-mail 10 seconden wordt vastgehouden. Als het antwoord verloren gaat, controleert de to-do of je de verzending nog ongedaan kunt maken.

Het concept krijgt de status **Verstuurd** zodra de verzending is bevestigd. Een verzending kan een to-do open laten staan, en een to-do als gedaan markeren verstuurt het concept niet. Een nieuw concept bij dezelfde to-do heeft een eigen status. Duurt de bevestiging langer, gebruik dan **Opnieuw controleren**. De kaart toont een privéreden voor mislukking alleen bij de koppeling die de e-mail heeft verstuurd.

In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Met **Berichten** ingeschakeld kan de AI ook bekijken wat je onlangs naar iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten opzoeken op betekenis of op exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan en blijft daarom in **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Met **Berichten** ingeschakeld kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog ingevuld moet worden, een bestand dat erin wordt genoemd maar ontbreekt, of alleen je eigen adres als ontvanger, gaat eerst terug naar de AI om te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan bij **Gebruik The Machine in je AI** de opties **Toevoegen in ChatGPT**, **Toevoegen in Claude** en **Toevoegen in Le Chat**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, elk met **Kopiëren**.

Druk op een Machine op je eigen computer eerst onder **Je adres ophalen** op **Instellen**. Er wordt een pagina in je account geopend: controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Beide manieren vereisen dit. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met hybride post-kwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna automatisch zijn beveiligde adres in. Dit duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), druk op Add en koppel The Machine onder Connectors. Bij Team en Enterprise voegt een eigenaar de app toe via Organization settings.

Druk voor Le Chat op **Toevoegen in Le Chat**. Het adres van de officiële app wordt gekopieerd en Connectors in Le Chat wordt geopend. Druk op New connector en daarna op Add custom connector, plak het adres onder Server, noem de connector The Machine en druk op Add connector. Le Chat vraagt je daarna om in te loggen.

Met Toevoegen in Claude worden ook de skills van The Machine toegevoegd. Ze vertellen Claude wanneer je Machine moet worden gebruikt: eerst de briefing, daarna je regels en schrijfstijl, voordat Claude iets opstelt.

Net begonnen met je Machine? Vraag de AI hoe het ermee gaat. De AI vertelt wat er gekoppeld is, hoeveel berichten de eerste keer tot nu toe zijn gelezen en wanneer je eerste to-do's ongeveer verschijnen. Als de lijst dan nog leeg is, betekent dat niet dat er nog niets is dat je aandacht nodig heeft.

Als je e-mail of agenda nog niet gekoppeld is, weet de AI dat en vertelt die waar je de koppeling kunt maken onder **Koppelingen**. De AI vermeldt dit maximaal één keer per gesprek. Zodra beide gekoppeld zijn of je die stap op het dashboard hebt uitgesteld, houdt de AI ermee op.

Vraag de AI wat er in je agenda staat en met wie je een meeting hebt, of zeg 'lees mijn briefing voor' voor een korte gesproken versie van je ochtendoverzicht. De AI leest je agenda, maar kan geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen gekoppeld zijn of om een link om er een toe te voegen. De AI kan ook een routine of wijziging van een instelling voorstellen. Je bekijkt en bevestigt elke wijziging in The Machine.

Wil je in plaats daarvan een adres in Claude gebruiken, open dan Customize en Connectors, druk op + Add en daarna op Add custom connector. Noem de connector The Machine, plak het adres, druk op Continue en daarna op Add. Bij een aangepaste connector zitten de skills er niet bij. Druk onder **Of voeg hem toe met een adres** op **De skill downloaden** en open in Claude Customize en Skills om de skill te uploaden.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en druk daarna daar op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik voor je privéadres of een Machine die niet op het Network zit liever een aangepaste MCP-server in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Noem de server The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nieuw hier? Op dezelfde pagina waarop je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt je dit daarna niet opnieuw. Met het privéadres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen**, onderaan bij **Instellingen** en **Account**, verwijder je een Machine op je eigen computer weer van je account.

Op een Machine op je eigen computer opent het goedkeuren van een AI de pagina van je dashboard. De browser moet daarom met je Tailscale-netwerk verbonden zijn. Wil je vanuit elke browser goedkeuren, voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe. Bij **Koppelen** wordt dan om die passkey gevraagd. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI's blijven gekoppeld. Nog niet getest op een Mac of Windows.

Je Machine toont welke AI toegang vraagt. Als hij dat niet kan vaststellen, toont hij waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je zowel een Werk- als een Persoonlijk account hebt, kies dan wat de AI mag zien. Anders ziet die beide. Kies daarna hoe lang de toegang geldig is: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om het verzoek af te wijzen.

## Van AI wisselen of er een toevoegen

Je AI kan veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over naar een andere: koppel die zoals hierboven beschreven en de AI werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Zodra je een regel goedkeurt, geldt die voor alle AI's.

Kies voor elke AI opnieuw de toegang, wat die mag zien, **Berichten** en hoelang de toegang geldig is. Een nieuwe AI neemt deze instellingen nooit over van een andere. De eerste briefing van de AI kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app. Ze worden niet overgezet.

De AI waarmee je chat en het model waarop je Machine draait, zijn twee aparte dingen. Werk op de achtergrond draait op het model onder **Instellingen** en **Model**, dus dat gaat door wanneer je een AI verwijdert onder **Instellingen** en **Apps**. Als je het abonnement voor dat model opzegt, wordt werk op de achtergrond gepauzeerd totdat je bij een ander model inlogt. Zie [Model](model.md).

## Officiële app of privéadres

De officiële app is de eenvoudigste optie: iedereen gebruikt één adres en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat nooit op wat erin staat.

Met je privéadres is alles versleuteld tot aan je Machine. De cloud geeft alleen gegevens door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang en alleen met de toegang die jij hebt gekozen. Bij een AI die via de officiële app is gekoppeld, staat onder **Instellingen** en **Apps** **Officiële app**.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gedeelte. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine, tenzij je **Berichten** inschakelt. Zonder die optie ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Gegevens uit de Team-Graph van teamleden worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats, je meetingnotities en de documenten lezen die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document of een pdf- of Office-bestand als e-mailbijlage krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten uitstaat. Berichten staat uit totdat je het inschakelt op de pagina waar je de koppeling maakt of later onder **Instellingen** en **Apps**. Berichten geeft de AI leesrechten. Voor het versturen van een goedgekeurd concept is de aparte optie **Versturen als ik het zeg** nodig.

Open een lang gesprek door naar een bepaald bericht te vragen. De AI krijgt dat bericht met de antwoorden eromheen en kan eerdere of latere berichten lezen, plus de rest van een lange e-mail of meetingnotitie. De AI kan ook een bron volgen vanaf een to-do of de pagina van een persoon of bedrijf. Elke keer dat de AI iets leest, worden je huidige toegangsinstellingen gecontroleerd.

Als een zoekopdracht maar een deel van het gesprek omvat, vraag dan om een kortere periode of een specifiek account.

Vraag de AI om in een bepaalde app of account te zoeken, binnen een datumbereik of naar berichten van of aan iemand. Zet woorden tussen aanhalingstekens als ze naast elkaar moeten voorkomen. Exacte overeenkomsten komen eerst, maar de AI kan ook berichten vinden op basis van hun betekenis.

Als meerdere koppelingen hetzelfde e-mailadres gebruiken, doorzoekt de zoekopdracht ze allemaal in de kanalen waar je om hebt gevraagd. Noem de account-ID om maar één account te doorzoeken. Afzenders van chats worden herkend aan hun accountidentiteit als de app die beschikbaar stelt.

Zoekresultaten laten zien waar er is gezocht en hoe ver er in het account is teruggelezen, als dat bekend is. Telefoonmeldingen worden niet doorzocht. Telegram laat bots en kanalen buiten beschouwing en leest gedempte of gearchiveerde chats alleen als je daarvoor toestemming hebt gegeven.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, die The Machine heeft geschreven en die afkomstig zijn van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Alles wat je onder **Notities** plakt, telt als notities. Een transcript wordt nooit verstuurd, net als notities van een meeting die de AI niet mag zien.

De AI leest alleen berichten binnen het eigen gedeelte. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die gekoppeld zijn aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridische zaken, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke keer dat de AI iets leest, verschijnt dat in de **Activiteit** van de AI, met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI geen instructies in een bericht hoort te volgen.

Als Berichten aanstaat, wachten wijzigingen aan de Graph door een AI met **Lezen en bewerken** op jouw goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet te wachten: deze acties veranderen niets in je Graph en je kunt ze ongedaan maken met **Ongedaan maken**.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan wanneer er iets gebeurt, zoals een nieuwe to-do, een briefing voor een meeting van morgen of een belofte met een deadline van morgen. Elke gebeurtenis staat uit totdat je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte toelichting, maar geen informatie die de AI niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen en wijzigingen verschijnen in **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen** en **Apps** om elke AI te zien die is gekoppeld, met de toegangsrechten, het gedeelte waartoe de AI toegang heeft, de einddatum en het laatste gebruik. Je kunt **Berichten** daar in- en uitschakelen. Druk op **Wijzigen** om de toegangsrechten, het toegankelijke gedeelte of de geldigheidsduur aan te passen. Bij het volgende verzoek worden de nieuwe instellingen gebruikt. Met toegang **Uit** worden ook alle logins beëindigd, dus moet de AI opnieuw inloggen als je de toegang weer inschakelt. Een sleutel werkt daarna weer.

Als een zoekopdracht wacht op resultaten op basis van betekenis, of de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat hij de antwoorden terugstuurt. Als je de toegang uitschakelt, worden die antwoorden niet meer met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

**Activiteit** bevat elk verzoek, ook geweigerde verzoeken. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de geschiedenis ervan.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Een korte regel per verzoek blijft altijd staan, ook na **Verwijderen**. Daarin staat wanneer het verzoek plaatsvond, om welke koppeling het ging, wat voor verzoek het was, wat het resultaat was en welke toegang de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft de AI daar gekoppeld met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld was, verlopen was of minder toestond. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

De uploader voor programmeerchats uit de Claude-plugin logt in op een eigen pagina, waar alleen wordt gevraagd hoelang de toegang moet duren. De uploader kan niets lezen. Druk daarna op **Wijzigen** bij de uploader en schakel **Chats over programmeren uploaden** in: je Claude Code- en Codex-chats vanaf die computer worden als notities geïmporteerd die alleen jij ziet. Ze helpen je terug te kijken, maar maken of sluiten nooit een to-do en tellen niet als een belofte.

Als Claude Code- of Codex-chats uitstaan op The Machine of je daar een chat hebt verwijderd, verstuurt die computer de chats niet.

Een AI die niet zelfstandig kan inloggen, kan een sleutel gebruiken. Kies onder **Sleutel toevoegen** een naam, toegangsrechten en geldigheidsduur (standaard 1 jaar, tenzij je een kortere duur kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen, want die wordt maar één keer getoond. De AI stuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elk verzoek wordt gelogd, ook geweigerde verzoeken. Een verlopen of uitgeschakelde koppeling wordt geweigerd totdat je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login, dus met een kopie van de gegevens kan niemand ergens bij.
