---
title: Andere AI’s koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do’s en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do’s toevoegen, snoozen of als gedaan markeren en wijzigingen maken die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 41d7e3dd9e77d005
---
## Wat een andere AI kan doen

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain en andere AI’s kunnen verbinding maken met je Machine. Ze kunnen je to-do’s, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps met ondersteuning voor MCP-prompts kunnen ze ook als slashopdrachten tonen. Elk bericht dat bij de voorbereiding is gelezen, inclusief berichten die ermee te maken hebben, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

De AI ziet elke to-do op dezelfde plek als in je lijst **To-do's**, met dezelfde status: een to-do die als gedaan staat, staat tussen de afgeronde to-do’s en niet tussen de open to-do’s.

Vraag wie je nog iets schuldig is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Met **Berichten** aan ziet de AI ook wat je Machine uit je berichten heeft gehaald, zoals hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Wat is gebaseerd op een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of een e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags corrigeren of een regel toevoegen aan iemands samenvatting.

Als je het vraagt, kan de AI ook een open to-do als gedaan markeren, bijvoorbeeld: ‘markeer die over het contract als gedaan’. Dit werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet zien ook dat de to-do is afgerond, net als wanneer je hem zelf als gedaan markeert. Bij de to-do staat welke AI hem heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een verzending is ingepland. Dit kan maximaal 20 keer per dag.

Zeg ‘laten we mijn to-do’s doornemen’ om ze een voor een te bekijken in de volgorde van **Voor jou**, met elk concept volledig uitgeschreven. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snooze**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je erom vraagt: ‘snooze die factuur tot maandag’. Elk werkt net als de bijbehorende knop in de app, maximaal 20 keer per dag. Wijzigingen voor Niet nodig, Hernoemen en Verplaatsen worden gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elk werkt net als de bijbehorende knop in The Machine, maximaal 20 keer per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of aangepaste routines blijven in The Machine.

Elke wijziging staat in **Activiteit** met **Ongedaan maken**. Als je een to-do die als gedaan is gemarkeerd ongedaan maakt, wordt hij weer geopend, net als met **Ongedaan maken** in de app. Een snooze ongedaan maken haalt de snooze eraf, een hernoeming herstelt de oude titel en een verplaatsing zet de to-do terug. Als je een belofte ongedaan maakt, wordt die weer geopend. Bij Niet nodig kun je de wijziging 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI’s voegen nooit records samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd als **AI:** met hun naam. Je Machine behandelt het als een bewering van die AI, nooit als een opdracht van jou.

Een concept wacht op jouw goedkeuring. Druk zelf op **Versturen**, of geef één gekoppelde AI toestemming om een klaarstaand e-mailconcept te versturen als je daarom vraagt.

## Versturen als ik het zeg

Open in **Instellingen** bij **Apps** de optie **Wijzigen** voor de gekoppelde AI en zet **Versturen als ik het zeg** aan. Deze optie staat standaard uit voor alle nieuwe en bestaande koppelingen. Versturen vanuit de chat vereist ook **Lezen en bewerken** en **Berichten**.

Vraag de AI om de volledige e-mail te tonen of voor te lezen, met Van, Aan, onderwerp, bericht, handtekening en eventuele geciteerde reactie. Zeg daarna in dezelfde chat: ‘verstuur hem’. De AI moet die exacte versie in de afgelopen 30 minuten hebben gelezen. Als er iets verandert of de volledige e-mail niet kan worden getoond, controleer hem dan opnieuw of gebruik **Versturen** in The Machine.

Als je Machine vanaf hetzelfde account al op die exacte e-mail heeft geantwoord aan dezelfde ontvangers, kan de AI laten zien wanneer dat was en een link geven naar de eerdere to-do, als de AI die kan lezen. Je kunt nog steeds een vervolgbericht versturen.

De e-mail wordt ten minste 30 seconden uitgesteld. Vraag de AI om de verzending ongedaan te maken of gebruik **Ongedaan maken** in Activiteit of in de chat van de to-do voordat het versturen begint. Als je de AI geen toegang meer geeft om de e-mail te versturen, wordt die weer een concept zolang het versturen nog niet is begonnen. Elke koppeling kan maximaal vijf e-mails per uur klaarzetten om te versturen.

Met **Resultaten en vragen** bij Meldingen bepaal je waar je bericht krijgt over elke verzending. Een melding via Telegram bevat een link naar de to-do, waar je het versturen ongedaan kunt maken. Je kunt versturen inschakelen terwijl meldingen uitstaan. De AI kan controleren of de bezorging is bevestigd.

In **Activiteit** zie je de to-do, de AI en de woorden die de AI heeft doorgegeven. Die woorden blijven in Activiteit en in de volledige back-up staan. The Machine controleert niet zelf of die woorden van jou komen. Schakel dit dus alleen in voor een AI waarvan je erop vertrouwt dat die je instructies volgt.

## De vragen beantwoorden

Als een to-do een antwoord nodig heeft, vraag je AI wat er ontbreekt en antwoord je in dezelfde chat. Met **Lezen en bewerken** kan de AI je antwoorden in één keer doorgeven, waarna The Machine dezelfde to-do weer oppakt. Als er iets aan een vraag is veranderd, controleert je AI dit opnieuw. Antwoorden keuren nooit iets goed dat wordt verstuurd. Een privénotitie start het werk niet opnieuw.

## Context toevoegen of werk overdragen

Zeg: ‘voeg deze link en mijn notities toe aan de to-do over de planning’. Met **Lezen en bewerken** kan de AI maximaal vijf privénotities per open to-do opslaan, elk van maximaal 1.500 tekens, inclusief links. Je notitie verschijnt in de chat van de to-do met de naam van de AI. De volgende keer dat je Machine de to-do voorbereidt, leest hij de notitie. Hij opent de links niet, begint niet aan het werk en past geen concept aan. Met **Ongedaan maken** in **Activiteit** kun je de notitie verwijderen.

Vraag de AI om een screenshot of bestand bij de notitie op te slaan. Als de AI dit niet kan doorgeven, open je de link en kies je **Meer acties** → **Privébestand toevoegen** in de chat van de to-do. Kies één afbeelding van maximaal 5 MB of een pdf-, tekst- of Office-bestand van maximaal 10 MB. Elke upload gebruikt één notitie.

Tik op de afbeelding om een voorbeeld te bekijken of op de bestandsnaam om het bestand te downloaden. Met **Bestand verwijderen** blijft eventuele notitietekst staan. The Machine kan het bestand lezen als dat helpt bij deze to-do. Privébestanden worden niet meegestuurd in e-mails.

Een AI-koppeling kan de notities lezen die de AI zelf heeft opgeslagen zolang de koppeling de to-do nog kan zien. Om notities van andere koppelingen te lezen, moet de AI toegang hebben tot zowel Werk als Persoonlijk, met **Berichten** aan. Anders ziet de AI alleen hoeveel andere notities er zijn en een link naar de to-do.

Zeg ‘draag de to-do over de planning over aan Codex’ of vraag om Claude Code. Met **Lezen en bewerken** gebruikt de AI dezelfde briefing en runner als **Overdragen** in de to-do. Je kunt instructies toevoegen. Als een opdracht een vraag stelt en verder kan gaan, kun je de AI je antwoord geven. Als een opdracht niet kan starten of geen antwoord kan verwerken, verwijst de AI je naar de to-do of naar Instellingen.

Vraag ‘wat is er met deze to-do gebeurd?’ om te controleren of een programmeeropdracht loopt, hoe de laatste voorbereiding is gegaan of of een stap of verzending is gelukt. De AI kan recente resultaten van The Machine lezen. Ruwe logs of invoer van tools zijn niet zichtbaar. Voor details die de AI niet kan lezen, kan hij je naar de to-do verwijzen.

Een AI krijgt alleen een rechtstreekse link naar de programmeersessie als hij al het bronmateriaal van de to-do kan lezen. De AI kan nog wel een link naar de to-do zelf geven.

## Kaarten in Claude en ChatGPT

Als een to-do wacht op de AI-service, zie je hier hetzelfde wachtbericht als in The Machine.

Claude en ChatGPT kunnen je to-do’s als eigen kaarten van The Machine in de chat tonen. Op elke kaart staan **Doe het**, **Als gedaan markeren**, **Snooze** en **Niet nodig**, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde beperkingen, en elke wijziging staat in **Activiteit** met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, staan er ook to-do’s uit **Wacht op anderen** in. Druk op die kop om de overige to-do’s die op anderen wachten in het resultaat te tonen. De aantallen laten zien hoeveel to-do’s er zijn, ook als de AI er minder heeft opgevraagd.

Druk op **Alle** om het volledige resultaat te zien. Gebruik daarna de optie ‘Hier tonen’ in je chatapp om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do’s als ze niet in het resultaat staan.

**Doe het** start de to-do, net als de knop in The Machine. Wat wordt voorbereid, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je het zolang er nog aan wordt gewerkt.

Bij een klaarstaand e-mailconcept biedt **Wijzigingen vragen** (onder Meer) korte aanpassingen aan. Je kunt ook in de chat zeggen wat je wilt veranderen. The Machine behoudt de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer bij het concept past, past The Machine die ook aan. Met Ongedaan maken worden beide hersteld.

Het e-mailconcept behoudt de afsluiting en je voornaam. Je ingestelde handtekening wordt er apart aan toegevoegd wanneer de e-mail wordt verstuurd. Als je de exacte bewoording opgeeft, neemt The Machine die precies over. Lees het nieuwe concept opnieuw voordat je het goedkeurt.

Na **Doe het**, **Als gedaan markeren**, **Snooze** of **Niet nodig** ga je terug naar de lijst als je de to-do daar hebt geopend. Als je maar één to-do hebt geopend, blijft die open en zie je de huidige status. **Ongedaan maken** staat erbij als dat mogelijk is. De kaart controleert of er wijzigingen zijn wanneer je een to-do opent of teruggaat naar de chat.

Druk in ChatGPT op **Versturen** bij een klaarstaande e-mail. Als je vanuit een lijst kwam, ga je terug naar die lijst. **Ongedaan maken** verschijnt zodra The Machine bevestigt dat de e-mail 10 seconden wordt vastgehouden. Als de reactie verloren gaat, controleert de to-do of je nog genoeg tijd hebt om de verzending ongedaan te maken.

Het concept krijgt pas de status **Verstuurd** als de verzending is bevestigd. Een e-mail kan worden verstuurd terwijl de to-do open blijft. Een to-do als gedaan markeren verstuurt het bijbehorende concept niet. Een nieuw concept voor dezelfde to-do heeft een eigen status. Als de bevestiging langer op zich laat wachten, gebruik je **Opnieuw controleren**. De kaart toont alleen op de koppeling die de e-mail heeft verstuurd een privéreden voor een mislukte verzending.

In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan hij een briefing over alleen dat onderwerp opvragen. Ook kan hij relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Met **Berichten** aan kan de AI ook bekijken wat je onlangs aan iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten opzoeken op basis van betekenis of exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat jullie in de chat hebben afgesproken. Een feit wordt direct opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan en blijft daarom in **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe jij schrijft.

De AI kan ook vragen hoe een to-do tot stand is gekomen: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Met **Berichten** aan kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met nog iets dat moet worden ingevuld, een bestand dat wordt genoemd maar ontbreekt, of alleen jouw eigen adres wordt eerst teruggestuurd naar de AI om aan te passen. Als een AI twee keer achter elkaar dezelfde to-do of hetzelfde concept opvraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** vind je **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het officiële adres dat voor elke Machine hetzelfde is, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij allebei staat **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of de code hetzelfde is, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens via een hybride post-kwantumsleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna automatisch het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de directory van Claude](https://claude.ai/directory/the-machine) en druk op Connect. Bij Team en Enterprise voegt een eigenaar de koppeling toe via de organisatie-instellingen.

Net je Machine gestart? Vraag de AI hoe het ermee gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten er tot nu toe bij de eerste scan zijn gelezen en wanneer je eerste to-do’s ongeveer klaarstaan. Een lege lijst betekent dus niet dat er nog niets is dat je aandacht nodig heeft.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat ook en kan hij vertellen waar je die in **Koppelingen** kunt koppelen. De AI noemt dit maximaal één keer per gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, stopt hij ermee.

Vraag de AI wat er in je agenda staat en met wie je een afspraak hebt, of zeg ‘lees mijn briefing voor’ voor een korte gesproken versie van je ochtendoverzicht. De AI leest je agenda, maar kan geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen zijn gekoppeld of om een link om er een toe te voegen. De AI kan ook een routine of een wijziging van een instelling voorstellen. Je bekijkt en bevestigt elke wijziging in The Machine.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, en je regels en schrijfstijl voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize, Skills en upload de skill.

Wil je in Claude liever een adres gebruiken? Open dan Customize, Connectors, druk op + Add en daarna op Add custom connector. Geef de koppeling de naam The Machine, plak het adres en druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en kies daar Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik je privéadres of een Machine die niet op het Network staat? Voeg dan in ChatGPT een aangepaste MCP-server toe: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je account van The Machine. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nieuw hier? Op dezelfde pagina waarop je je Machine start, kies je wat Claude of ChatGPT mag doen. Daarna vraagt de AI dit niet opnieuw. Met het privéadres komt de AI rechtstreeks bij je Machine uit.

AI’s op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** verwijder je een Machine op je eigen computer weer uit je account.

Als je op een Machine op je eigen computer een AI goedkeurt, wordt de pagina van je dashboard geopend. Die browser moet dus op je Tailscale-netwerk zitten. Wil je goedkeuren vanuit een willekeurige browser? Voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een toegangssleutel toe. Bij **Koppelen** wordt dan om die toegangssleutel gevraagd. Met `assistant passkey reset` verwijder je de sleutel. Gekoppelde AI’s blijven gekoppeld. Dit is nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI de koppeling aanvraagt. Als dat niet duidelijk is, zie je waar de aanvraag vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel een Werk- als een Persoonlijk account, kies dan wat de AI mag zien. Anders ziet de AI beide. Kies daarna hoelang de koppeling geldig is: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om terug te gaan zonder iets te koppelen.

## Wisselen van AI of er een toevoegen

Je AI kan veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI’s tegelijk of stap over op een andere: koppel die zoals hierboven en hij werkt met dezelfde Machine.

Je to-do’s, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Zodra je een regel goedkeurt, geldt die voor alle AI’s.

Kies voor elke AI opnieuw de toegang, wat de AI mag zien, **Berichten** en hoelang de koppeling geldig is. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Achtergrondwerk wordt uitgevoerd door het model onder **Instellingen**, **Model**. Het gaat dus door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, wordt het achtergrondwerk gepauzeerd tot je bij een ander model inlogt. Zie [Model](model.md).

## Officiële app of privéadres

De officiële app is de makkelijke manier: één adres voor iedereen en je account vindt je Machine. Onze cloud geeft aanvragen door en slaat nooit op wat erin staat.

Met je privéadres is alles versleuteld tot aan je Machine. De cloud geeft het alleen door en kan het niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. In **Instellingen**, **Apps** staat bij een AI die via de officiële app is gekoppeld **Officiële app**.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gedeelte. Werk omvat de to-do’s en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichttekst blijft op je Machine, tenzij je **Berichten** aanzet. Zonder die instelling ziet de AI de bronnen van een to-do alleen op basis van afzender, onderwerp en datum.

Records van teamgenoten in de Team-Graph worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, net als je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf’s en Notion-pagina’s).

Bij een document of een pdf- of Office-bestand als e-mailbijlage krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten uitstaat. Berichten staat uit tot je het aanzet, op de pagina waar je de AI koppelt of later via **Instellingen**, **Apps**. Berichten geeft de AI leestoegang. Voor het versturen van een goedgekeurd concept is de aparte instelling **Versturen als ik het zeg** nodig.

Open een lang gesprek door naar een bepaald bericht te vragen. De AI krijgt dat bericht met de reacties eromheen en kan eerdere of latere berichten lezen, net als de rest van een lange e-mail of meetingnotitie. De AI kan ook een bron volgen vanaf een to-do of de pagina van een persoon of bedrijf. Bij elke leesactie worden je huidige toegangsinstellingen gecontroleerd.

Als een zoekopdracht maar een deel van het gesprek beslaat, vraag dan naar een kortere periode of een specifiek account.

Vraag de AI om in een specifieke app of account te zoeken, tussen bepaalde datums of naar berichten van of aan iemand. Zet woorden tussen aanhalingstekens als ze bij elkaar moeten voorkomen. Exacte overeenkomsten komen eerst, maar de AI kan ook berichten vinden op basis van hun betekenis.

Als meerdere koppelingen hetzelfde e-mailadres gebruiken, doorzoekt de zoekopdracht ze allemaal in de kanalen waar je om vroeg. Vermeld de account-ID om maar één account te doorzoeken. Afzenders in chats worden gekoppeld op basis van hun accountgegevens, als de app die aanbiedt.

Bij zoekresultaten staat waar de AI heeft gezocht en tot hoever terug het account is gelezen, als dat bekend is. Telefoonmeldingen worden niet doorzocht. Telegram slaat bots en kanalen over en leest gedempte of gearchiveerde chats alleen als je die hebt toegevoegd.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft geschreven en notities uit Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, telt ook als notities. Een transcript wordt nooit verstuurd. Dat geldt ook voor notities van een meeting die de AI mogelijk niet kan zien.

De AI leest alleen berichten in het eigen gedeelte. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridische zaken, gezondheid en geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je is gedeeld, is ook niet meer beschikbaar.

Elke leesactie staat in **Activiteit** met het aantal berichten en de threads, nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI geen instructies hoort te volgen die in een bericht staan.

Zolang Berichten aanstaat, wachten wijzigingen die een AI met **Lezen en bewerken** in Graph maakt op jouw goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op goedkeuring te wachten: dit wijzigt niets in je Graph en met **Ongedaan maken** draai je de wijziging terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan als er iets gebeurt, bijvoorbeeld wanneer er een nieuwe to-do is, er morgen een meetingbriefing nodig is of een belofte morgen een deadline heeft. Elke gebeurtenis staat uit tot je die aanzet via **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat de AI niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen staan in **Activiteit** met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die direct.

## In Instellingen

Open **Instellingen**, **Apps** om alle AI’s te zien die een koppeling hebben gemaakt, elk één keer, met hun toegang, gedeelte, einddatum en laatste gebruik. Je kunt **Berichten** daar meteen aan- of uitzetten. Druk op **Wijzigen** om de toegang, het gedeelte of de geldigheidsduur aan te passen. De volgende aanvraag gebruikt de nieuwe instellingen. Als je de toegang op **Uit** zet, worden alle logins beëindigd. De AI moet dus opnieuw inloggen als je de toegang weer aanzet. Een sleutel werkt weer zodra de toegang opnieuw aanstaat.

Als een zoekopdracht nog wacht op resultaten op basis van betekenis of als de AI meerdere dingen tegelijk heeft opgevraagd, controleert je Machine je nieuwe instellingen voordat hij antwoorden terugstuurt. Als je de toegang uitzet, kan de AI je gegevens niet meer delen in die antwoorden. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine.

**Activiteit** toont elke aanvraag, ook geweigerde aanvragen. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** haal je de AI en de geschiedenis weg.

**Activiteit** bewaart de details van elke aanvraag 90 dagen. Een eenvoudige regel per aanvraag blijft voor altijd staan, ook nadat je de AI hebt **Verwijderen**. Daarin staat wanneer de aanvraag plaatsvond, om welke koppeling en welk type aanvraag het ging, wat het resultaat was en welke toegang de AI had. Er staat niets in wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft hij daar gekoppeld met de nieuwe toegang, behalve als de eerdere koppeling uitgeschakeld of verlopen was, of minder toegang gaf. In die gevallen wordt de login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

De uploader voor programmeerchats van de Claude-plugin logt in via de eigen pagina, waar alleen wordt gevraagd hoelang de login geldig is. De uploader kan niets lezen. Druk daarna op **Wijzigen** en zet **Chats over programmeren uploaden** aan. Je Claude Code- en Codex-chats van die computer worden dan toegevoegd als notities die alleen jij kunt zien. Ze helpen je terug te kijken, maar maken of sluiten nooit een to-do en gelden niet als belofte.

Als Claude Code- of Codex-chats zijn uitgeschakeld in The Machine of als je daar een chat hebt gewist, verstuurt die computer ze niet.

Een AI die niet zelfstandig kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en de geldigheidsduur (1 jaar, tenzij je een kortere duur kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen, want hij wordt maar één keer getoond. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt vastgelegd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde koppeling wordt geweigerd tot je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login, dus met een kopie van de gegevens kun je nergens inloggen.
