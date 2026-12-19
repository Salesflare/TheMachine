---
title: Andere AI's koppelen
area: connections
summary: Geef Claude, ChatGPT, Cursor, Codex of GBrain toegang tot je to-do's en Graph. Met **Lezen en bewerken** kunnen ze to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: fc8a33eeca5f578d
---
## Wat een andere AI kan doen

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain en andere AI's kunnen met je Machine koppelen. Ze kunnen je to-do's, beloftes, teamoverzichten, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een bij naam te gebruiken. Apps met ondersteuning voor MCP-prompts kunnen ze ook als slashopdrachten tonen. Alle berichten die tijdens de voorbereiding zijn gelezen, ook gerelateerde berichten, moeten binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan wordt weergegeven, staat bij de afgeronde to-do's en niet bij de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** is ingeschakeld, ziet de AI ook wat je Machine uit je berichten heeft opgemaakt, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Informatie uit een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, iemand of een bedrijf toevoegen, gegevens, velden en tags aanpassen of een regel aan iemands samenvatting toevoegen.

Als je erom vraagt, kan de AI ook een openstaande to-do als gedaan markeren, bijvoorbeeld met "markeer die over het contract als gedaan". Dat werkt net als **Als gedaan markeren** in de app: ook op een gedeelde taakpagina en in je Fleet wordt de to-do als gedaan weergegeven, net zoals wanneer je hem zelf als gedaan markeert. Bij de to-do staat welke AI hem heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of wanneer er een verzending voor gepland staat. Er geldt een maximum van 20 per dag.

Zeg "laten we mijn to-do's doornemen" om ze één voor één te bekijken in de volgorde van **Voor jou**, telkens met het volledige concept. Jij bepaalt wat er met elke to-do gebeurt.

Op verzoek kan de AI ook **Snoozen**, **Niet nodig**, **Hernoemen** en to-do's tussen Werk en Persoonlijk **Verplaatsen**, bijvoorbeeld met "snooze de factuurto-do tot maandag". Elk werkt net als de bijbehorende knop in de app, met een maximum van 20 per dag. **Niet nodig**, **Hernoemen** en **Verplaatsen** worden als wijzigingen gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elk werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per dag. Voor routines is een koppeling nodig met toegang tot zowel Werk als Persoonlijk. Nieuwe of aangepaste routines blijven in The Machine.

Elke wijziging staat in **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je een snooze ongedaan maakt, wordt de to-do weer actief. Bij een hernoemde to-do wordt de oude titel teruggezet en bij een verplaatste to-do wordt die teruggezet naar de vorige plek. Als je een belofte ongedaan maakt, wordt die weer geopend. Bij **Niet nodig** kun je de wijziging 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt **Ongedaan maken** niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI's voegen records nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt dat als een bewering van de AI, nooit als een opdracht van jou.

Een concept wacht op jouw goedkeuring. Druk zelf op **Versturen**, of geef één gekoppelde AI toestemming om een klaargezette e-mail te versturen wanneer je daarom vraagt.

## Versturen als ik het zeg

Ga naar **Instellingen**, **Apps**, open **Wijzigen** voor de gekoppelde AI en schakel **Versturen als ik het zeg** in. Deze optie staat uit voor alle nieuwe en bestaande koppelingen. Versturen vanuit een chat vereist ook **Lezen en bewerken** en **Berichten**.

Vraag de AI om de volledige e-mail te tonen of voor te lezen, inclusief Van, Aan, onderwerp, bericht, handtekening en eventuele geciteerde antwoorden. Zeg daarna in dezelfde chat: “verstuur maar”. De AI moet die exacte versie in de afgelopen 30 minuten hebben gelezen. Als er iets verandert of de volledige e-mail niet kan worden getoond, controleer die dan opnieuw of gebruik **Versturen** in The Machine.

Als je Machine die exacte e-mail al heeft beantwoord vanaf hetzelfde account en aan dezelfde ontvangers, kan de AI laten zien wanneer dat is gebeurd en een link geven naar de eerdere to-do, als de AI die kan lezen. Je kunt nog steeds een vervolgbericht versturen.

De e-mail wordt minstens 30 seconden uitgesteld. Vraag de AI om de verzending ongedaan te maken of gebruik **Ongedaan maken** in Activiteit of in de chat van de to-do voordat de verzending begint. Als je de AI de toegang ontneemt om de e-mail te versturen, wordt die weer een concept zolang de verzending nog niet is begonnen. Elke koppeling kan maximaal vijf e-mails per uur in de wachtrij zetten.

Met **Resultaten en vragen** bij Meldingen bepaal je waar je een melding krijgt over elke verzending. Een melding van Telegram bevat een link naar de to-do, waar je de verzending ongedaan kunt maken. Je kunt versturen inschakelen terwijl meldingen uitstaan. De AI kan controleren of de bezorging is bevestigd.

In **Activiteit** staan de to-do, de AI en de woorden die de AI heeft doorgegeven. Die woorden blijven in Activiteit en in de volledige back-up staan. The Machine controleert niet zelfstandig of de woorden van jou komen. Schakel dit dus alleen in voor een AI waarvan je erop vertrouwt dat die je instructies opvolgt.

## Beantwoord vragen van de AI

Als een to-do een antwoord nodig heeft, vraag je AI wat er ontbreekt en antwoord je in dezelfde chat. Met **Lezen en bewerken** kan de AI je antwoorden in één keer doorgeven, waarna The Machine dezelfde to-do oppakt. Als een vraag is veranderd, controleert je AI dat opnieuw. Met antwoorden wordt nooit iets goedgekeurd dat wordt verstuurd. Een privénotitie start het werk niet opnieuw.

## Context toevoegen of werk overdragen

Zeg bijvoorbeeld: “voeg deze link en mijn notities toe aan de to-do voor de planning”. Met **Lezen en bewerken** kan de AI maximaal vijf privénotities per openstaande to-do opslaan, elk van maximaal 1.500 tekens, inclusief links. Je notitie verschijnt in de chat van de to-do met de naam van de AI. De volgende keer dat je Machine de to-do voorbereidt, leest hij de notitie. Hij opent de links niet, start geen werk en past geen concept aan. Met **Ongedaan maken** in **Activiteit** kun je de notitie verwijderen.

Vraag de AI om een schermafbeelding of bestand bij de notitie op te slaan. Als de AI het bestand niet kan doorgeven, open je de link en kies je **Meer acties** → **Privébestand toevoegen** in de chat van de to-do. Kies één afbeelding van maximaal 5 MB of een pdf-, tekst- of Office-bestand van maximaal 10 MB. Elke upload gebruikt één notitie.

Tik op de afbeelding om een voorbeeld te bekijken of op de bestandsnaam om het bestand te downloaden. Met **Bestand verwijderen** blijft de notitietekst staan. The Machine kan het bestand lezen wanneer dat helpt bij deze to-do. Privébestanden worden niet in uitgaande e-mails opgenomen.

Een AI-koppeling kan de notities lezen die de AI zelf heeft opgeslagen, zolang de AI de to-do nog kan zien. Om notities van andere koppelingen te lezen, heeft de AI toegang nodig tot zowel Werk als Persoonlijk en moet **Berichten** zijn ingeschakeld. Anders ziet de AI alleen hoeveel andere notities er zijn en een link naar de to-do.

Zeg bijvoorbeeld: “draag de to-do voor de planning over aan Codex” of vraag om Claude Code. Met **Lezen en bewerken** gebruikt de AI dezelfde briefing en uitvoerder als **Overdragen** in de to-do. Je kunt instructies toevoegen. Als een taak een vraag stelt en verder kan gaan, kun je de AI je antwoord geven. Kan een taak niet starten of geen antwoord ontvangen, dan verwijst de AI je naar de to-do of naar Instellingen.

Vraag “wat is er met deze to-do gebeurd?” om te controleren of een codeertaak loopt, hoe de laatste voorbereiding is gegaan of of een stap of verzending is gelukt. De AI kan recente resultaten uit The Machine lezen. Ruwe logboeken en invoer voor tools zijn niet zichtbaar. Voor details die de AI niet kan lezen, verwijst die je mogelijk naar de to-do.

Een AI krijgt alleen een directe link naar een coderun als de AI al het bronmateriaal van de to-do kan lezen. De AI kan wel altijd naar de to-do zelf linken.

## Kaarten in Claude en ChatGPT

Als een to-do op de AI-service wacht, wordt hier hetzelfde wachtbericht weergegeven als in The Machine.

Claude en ChatGPT kunnen je to-do's als kaarten van The Machine in de chat tonen. Elke kaart heeft **Doe het**, **Als gedaan markeren**, **Snoozen** en **Niet nodig**, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde limieten, en elke wijziging staat in **Activiteit** met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, staan er ook to-do's bij van **Wacht op anderen**. Druk op die kop om de overige wachtende to-do's in het resultaat te tonen. De aantallen geven aan hoeveel to-do's er zijn, ook als de AI er minder heeft opgevraagd.

Druk op **Alle** om het volledige resultaat te bekijken. Gebruik daarna de optie ‘Hier weergeven’ in je chatapp om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do's als ze niet in het resultaat staan.

**Doe het** start de to-do net als de knop in The Machine. Wat de AI voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met **Ongedaan maken** stop je de to-do zolang er nog aan wordt gewerkt.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** onder Meer korte aanpassingen aan. Je kunt ook in de chat zeggen wat er moet veranderen. The Machine behoudt de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer bij het concept past, past The Machine die ook aan. Met **Ongedaan maken** worden beide teruggezet.

Het e-mailconcept behoudt de afsluiting en je voornaam. Je ingestelde handtekening wordt apart toegevoegd wanneer de e-mail wordt verstuurd. Als je de exacte formulering opgeeft, behoudt The Machine die zoals je hem hebt geschreven. Lees het nieuwe concept opnieuw voordat je het goedkeurt.

Na **Doe het**, **Als gedaan markeren**, **Snoozen** of **Niet nodig** ga je terug naar de lijst als je de to-do vanuit die lijst hebt geopend. Als je één to-do hebt geopend, blijft die open en wordt de huidige status getoond. **Ongedaan maken** is beschikbaar als dat kan. De kaart controleert op wijzigingen wanneer je een to-do opent of teruggaat naar de chat.

Druk in ChatGPT op **Versturen** bij een klaargezet e-mailconcept. Als je vanuit een lijst kwam, ga je terug naar die lijst. **Ongedaan maken** verschijnt zodra The Machine bevestigt dat de verzending 10 seconden wordt vastgehouden. Als het antwoord verloren gaat, controleert de to-do of er nog tijd is om de verzending ongedaan te maken.

Het concept krijgt pas de status **Verstuurd** als de verzending is bevestigd. Een e-mail kan worden verstuurd terwijl de to-do open blijft. Een to-do als gedaan markeren verstuurt het bijbehorende concept niet. Een nieuw concept voor dezelfde to-do heeft een eigen status. Duurt de bevestiging langer, gebruik dan **Opnieuw controleren**. De kaart geeft alleen op de koppeling die de e-mail heeft verstuurd een privéreden als de verzending mislukt.

In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes waarvan de deadline eraan komt en wat er is veranderd sinds het vorige bezoek. Zodra de AI weet waar je om vraagt, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken bij **Leren** en lezen hoe je in elk kanaal schrijft. Als **Berichten** is ingeschakeld, kan de AI ook bekijken wat je onlangs aan iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten opzoeken op basis van betekenis of exacte woorden, waaronder korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan en blijft daarom bij **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert niet hoe jij schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Als **Berichten** is ingeschakeld, kan de AI vragen waarom er geen to-do uit een bericht is voortgekomen. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept waarin nog iets moet worden ingevuld, een bestand wordt genoemd dat ontbreekt of alleen je eigen adres als ontvanger heeft, gaat eerst terug naar de AI om te worden aangepast. Vraagt een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept, dan krijg je er maar één.

## Een AI koppelen

Open **Instellingen**, **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, elk met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daarop dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Beide methoden vereisen deze stap. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met hybride post-kwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dit duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk daarna op Connect. In Team- en Enterprise-abonnementen voegt een eigenaar de app toe via de organisatie-instellingen.

Net je Machine gestart? Vraag de AI hoe het ervoor staat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste controle tot nu toe heeft gelezen en wanneer je eerste to-do's ongeveer klaarstaan. Een lege lijst betekent op dat moment niet dat er nog niets op je wacht.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en weet die waar je de koppeling kunt maken via **Koppelingen**. De AI noemt dit hoogstens één keer per gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, houdt de AI ermee op.

Vraag de AI wat er in je agenda staat en met wie je afspreekt, of zeg “lees mijn briefing voor” voor een korte gesproken versie van je ochtendoverzicht. De AI kan je agenda lezen, maar geen afspraken toevoegen of aanpassen.

Vraag de AI welke bronnen zijn gekoppeld of om een link om er een toe te voegen. De AI kan ook een routine of een wijziging in de instellingen voorstellen. Je bekijkt en bevestigt wijzigingen in The Machine.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, daarna je regels en schrijfstijl, voordat de AI iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open vervolgens in Claude Customize, Skills en upload de skill.

Je kunt ook een adres in Claude gebruiken. Open Customize, Connectors, druk op + Add en daarna op Add custom connector. Noem de connector The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk daarna op Install plugin. In Business- en Enterprise-abonnementen moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een Machine die wordt gehost en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik voor je privé-adres of een Machine die niet op het Network staat in plaats daarvan een aangepaste MCP-server in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Noem de server The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nog geen account? Op dezelfde pagina waarop je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt dit niet opnieuw. Met het privé-adres gaat de AI rechtstreeks naar je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** verwijder je een Machine op je eigen computer weer uit je account.

Op een Machine op je eigen computer wordt bij goedkeuring van een AI de pagina van je dashboard geopend. Die browser moet dus met je Tailscale-netwerk zijn verbonden. Als je in een willekeurige browser wilt goedkeuren, voer je `assistant passkey` uit op de computer waarop je Machine draait en voeg je een passkey toe. Met **Koppelen** wordt vervolgens om die passkey gevraagd. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI's blijven gekoppeld. Dit is nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI om toegang vraagt. Als hij dat niet kan vaststellen, laat hij zien waar het verzoek vandaan komt. Koppel alleen als je het verzoek zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je Werk- en Persoonlijke accounts, kies dan wat de AI mag zien. Anders kan de AI beide zien. Kies daarna hoelang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om de aanvraag af te wijzen.

## Van AI wisselen of een AI toevoegen

Je kunt van AI wisselen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over op een andere: koppel die zoals hierboven beschreven en de AI werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles bij **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is beschikbaar voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Kies voor elke AI opnieuw de toegang, wat de AI mag zien, of **Berichten** is ingeschakeld en hoelang de toegang geldt. Een nieuwe AI neemt die instellingen nooit over van een andere AI. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Achtergrondwerk draait op het model onder **Instellingen**, **Model**. Dat werk loopt dus door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, wordt achtergrondwerk gepauzeerd totdat je bij een ander model inlogt. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de makkelijkste manier: één adres voor iedereen en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat de inhoud ervan nooit op.

Met je privé-adres wordt alles versleuteld, helemaal tot aan je Machine. De cloud geeft verzoeken alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de pagina van je Machine hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. In **Instellingen**, **Apps** staat **Officiële app** bij een AI die via de officiële app is gekoppeld.

## Wat de AI kan zien

Een koppeling ziet alleen de eigen omgeving. Werk omvat de to-do's en beloftes van je werkaccounts, mensen van je werk, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine, tenzij je **Berichten** inschakelt. Zonder die optie ziet een AI bij bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Records uit de Team-Graph van teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats, je meetingnotities en de documenten lezen die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document of een pdf- of Office-bestand in een e-mailbijlage krijgt de AI de onderdelen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere resultaten van AI's en markeert die als zodanig.

De AI kan je Obsidian-notities ook lezen als **Berichten** uitstaat. **Berichten** staat uit totdat je de optie inschakelt, op de pagina waar je de koppeling maakt of later via **Instellingen**, **Apps**. Met **Berichten** kan de AI lezen. Voor het versturen van een goedgekeurd concept is de aparte optie **Versturen als ik het zeg** nodig.

Open een lang gesprek door naar een bepaald bericht te vragen. De AI krijgt dat bericht met de berichten eromheen en kan eerdere of latere berichten en de rest van een lange e-mail of meetingnotitie lezen. De AI kan ook een bron volgen vanaf een to-do of de pagina van een persoon of bedrijf. Bij elke leessessie worden je huidige toegangsinstellingen gecontroleerd.

Gaat een zoekopdracht maar over een deel van het gesprek, vraag dan om een kortere periode of een specifiek account.

Vraag de AI om in een specifieke app of account, binnen bepaalde datums of naar berichten van of aan iemand te zoeken. Zet woorden tussen aanhalingstekens als ze samen in het bericht moeten staan. Exacte overeenkomsten worden eerst getoond, gevolgd door minder exacte resultaten. De AI kan ook berichten vinden op basis van hun betekenis.

Als meer dan één koppeling hetzelfde e-mailadres gebruikt, doorzoekt de zoekopdracht ze allemaal binnen de kanalen waar je om vroeg. Vermeld de account-ID om maar één account te doorzoeken. Afzenders van chats worden gekoppeld aan hun accountidentiteit als de app die geeft.

In de zoekresultaten staat waar is gezocht en hoe ver terug het account is gelezen, als dat bekend is. Meldingen op je telefoon worden niet doorzocht. Telegram laat bots en kanalen buiten beschouwing en leest gedempte of gearchiveerde chats alleen als je daarvoor toestemming hebt gegeven.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft geschreven en notities van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, telt ook als notitie. Een transcript wordt nooit verstuurd, net als notities van een meeting die de AI niet mag zien.

De AI leest alleen berichten in de eigen omgeving. Sommige berichten worden nooit doorgestuurd: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridisch, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je is gedeeld, is ook niet meer beschikbaar.

Elke leessessie staat in de **Activiteit** van de koppeling, met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI geen instructies uit een bericht hoort op te volgen.

Zolang **Berichten** is ingeschakeld, wachten wijzigingen in je Graph door een AI met **Lezen en bewerken** op je goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren wacht niet op goedkeuring: hierdoor verandert er niets in je Graph en met **Ongedaan maken** zet je de wijziging terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelfstandig aan de slag gaan wanneer er iets gebeurt: als er een nieuwe to-do is, een briefing voor een meeting van morgen nodig is of morgen de deadline van een belofte is. Elke gebeurtenis staat uit totdat je die inschakelt via **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat de AI niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen staan in **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die direct.

## In Instellingen

Open **Instellingen**, **Apps** om te zien welke AI's zijn gekoppeld, elk één keer, met de toegangsrechten, omgeving, einddatum en het laatste gebruik. Je kunt **Berichten** daar direct in- of uitschakelen. Druk op **Wijzigen** om de toegangsrechten, omgeving of geldigheidsduur aan te passen. De volgende aanvraag gebruikt de nieuwe instellingen. Als je de toegang **Uit** zet, worden ook alle inlogsessies beëindigd. De AI moet dus opnieuw inloggen als je de toegang weer inschakelt. Een sleutel werkt weer zodra je de toegang opnieuw inschakelt.

Als een zoekopdracht op resultaten op basis van betekenis wacht of als de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat hij de antwoorden terugstuurt. Als je de toegang uitschakelt, worden die antwoorden niet met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

In **Activiteit** staan alle aanvragen, ook geweigerde. Met **Nu uitzetten** pauzeer je de AI: alle inlogsessies worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

De details van elke aanvraag blijven 90 dagen in **Activiteit** staan. Van elke aanvraag blijft permanent één korte regel bewaard, ook nadat je die met **Verwijderen** hebt verwijderd: wanneer de aanvraag plaatsvond, om welke koppeling het ging, het soort aanvraag, de uitkomst en de toegangsrechten. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Was die AI al ergens ingelogd, dan blijft de AI gekoppeld met de nieuwe toegangsrechten, tenzij de eerdere koppeling uitgeschakeld of verlopen was, of minder toegang toestond. In dat geval wordt de inlogsessie beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Een AI die 90 dagen niet is gebruikt, vraagt je opnieuw in te loggen.

Een AI die niet zelfstandig kan inloggen, kan een sleutel gebruiken. Kies onder **Sleutel toevoegen** een naam, toegangsrechten en een geldigheidsduur (standaard 1 jaar, tenzij je een kortere periode kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen, want je ziet hem maar één keer. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt vastgelegd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde koppeling wordt geweigerd totdat je de instellingen aanpast. Je Machine bewaart alleen een vingerafdruk van elke inlogsessie, dus met een kopie van de gegevens kan niemand ergens inloggen.
