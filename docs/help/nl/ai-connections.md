---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 625607db0a95d039
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen verbinding maken met je Machine. Ze kunnen je to-do's, beloftes, teambriefs en de mensen en bedrijven in je Graph lezen.

Ze zien elke to-do op dezelfde plek als in je lijst **To-do's**, met dezelfde status: een to-do die als gedaan wordt weergegeven, staat bij de afgeronde to-do's en niet bij de openstaande.

Met **Lezen en bewerken** kunnen ze ook een to-do of een e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags aanpassen of een regel toevoegen aan de samenvatting van iemand.

Ze kunnen ook een openstaande to-do als gedaan markeren als je dat vraagt, bijvoorbeeld: "markeer die over het contract als gedaan". Dit werkt net als **Als gedaan markeren** in de app: ook op een gedeelde taakpagina en in je Fleet staat de to-do dan als gedaan, net zoals wanneer je hem zelf als gedaan markeert. Bij de to-do staat welke AI hem heeft gemarkeerd, zodat je ziet dat jij het niet was. Een AI kan een to-do niet als gedaan markeren zolang je Machine eraan werkt of zolang er een gepland bericht voor klaarstaat. Er geldt ook een maximum van 20 per dag.

Hetzelfde geldt voor **Snoozen**, **Niet nodig** en **Hernoemen**, als je daarom vraagt, bijvoorbeeld: "snooze die factuur tot maandag". Elk werkt net als de bijbehorende knop in de app, met een maximum van 20 per dag. Bij Niet nodig en Hernoemen wordt de wijziging geregistreerd, zodat je AI-app je eerst om bevestiging kan vragen.

Elke wijziging staat bij **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je een snooze ongedaan maakt, wordt de to-do weer actief. Als je een hernoeming ongedaan maakt, krijgt de to-do de oude titel terug. Voor Niet nodig kun je de wijziging 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. AI's voegen gegevens nooit samen, verwijderen ze nooit en delen ze nooit. Wat ze opslaan, krijgt het label **AI:** met hun naam. Je Machine behandelt dat als informatie van de AI, nooit als een opdracht van jou.

Een concept wacht tot je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit het werk van een to-do voor je uit.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes die binnenkort moeten worden nagekomen en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je om hebt gevraagd, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook lezen wat er bij **Leren** staat: je regels, algemene feiten en hoe je in elk kanaal schrijft. Zo schrijft de AI zoals jij.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat besluit. Een feit wordt meteen opgeslagen, met **Ongedaan maken** bij **Activiteit**. Een regel heeft invloed op het werk van je Machine, dus die blijft bij **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De AI past nooit aan hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is aangemaakt, hoe die is veranderd en wat ervan terechtkwam. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept waarin nog iets moet worden ingevuld, een bestand waarnaar wordt verwezen maar dat ontbreekt, of een concept met alleen je eigen adres erop, wordt teruggestuurd naar de AI om eerst aan te passen. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** vind je **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het officiële appadres dat voor elke Machine hetzelfde is, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Je kunt ze allebei **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of de code hetzelfde is, bevestig en kies een naam. Je Machine wordt vanzelf gekoppeld, zonder opnieuw op te starten. Dit is voor beide manieren nodig.

Daarna stelt je Machine vanzelf het beveiligde adres in. Dit duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Connect. Bij Team en Enterprise voegt een eigenaar de app toe via Organization settings.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, daarna je regels en schrijfstijl, voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open vervolgens in Claude Customize, Skills en upload de skill.

Wil je in plaats daarvan een adres gebruiken in Claude? Open dan Customize, Connectors, druk op + Add en kies Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Wil je je privé-adres gebruiken, of een Machine die niet op het Network staat? Voeg dan in ChatGPT een eigen MCP-server toe: open chatgpt.com/plugins, druk op + en kies Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet eigen MCP-servers toestaan.

Via de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de aanvraag daarna goed op de eigen pagina van je Machine. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account**, verwijder je een Machine op je eigen computer weer uit je account.

Je Machine laat zien welke AI verbinding probeert te maken. Als dat niet duidelijk is, laat je Machine zien waar de aanvraag vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel een Werk- als een Persoonlijk account? Kies dan wat de AI mag zien. Kies daarna hoe lang de toegang geldig is: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar**. Druk op **Koppelen**, of op **Annuleren** om de AI zonder toegang terug te sturen.

## Officiële app of privé-adres

De officiële app is de eenvoudigste manier: iedereen gebruikt hetzelfde adres en je account vindt je Machine. Onze cloud stuurt aanvragen door en slaat nooit op wat ze bevatten.

Met je privé-adres is alles van begin tot eind versleuteld, tot aan je Machine. De cloud stuurt de gegevens alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de pagina van je Machine hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. Een AI die via de officiële app verbinding maakt, heeft in **Instellingen**, **Apps** het label **Officiële app**.

## Wat de AI kan zien

Een verbinding heeft alleen toegang tot het bijbehorende gedeelte. Werk omvat de to-do's en beloftes van je werkaccounts, mensen, bedrijven en projecten op je werk, en de teambrief van je Werk-Fleet. Persoonlijk omvat al het andere. Berichten blijven op je Machine, tenzij je **Berichten** inschakelt. Zonder die toegang ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Gegevens van teamgenoten in de Team-Graph worden nooit naar een externe AI gestuurd.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen. Deze optie staat uit totdat je die inschakelt, op de pagina waar je de AI koppelt of later via **Instellingen**, **Apps**. De AI kan alleen lezen: berichten versturen, verwijderen of markeren kan die niet.

De AI leest alleen berichten uit het eigen gedeelte. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, berichten van een bord of project met de instelling **Alleen jij**, gesprekken die The Machine als gevoelig heeft aangemerkt (deals, HR, juridisch, gezondheid, geld), gesprekken die je privé hebt gehouden en verwijderde berichten.

Elke leesactie staat bij **Activiteit**, met het aantal berichten en de gesprekken, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI geen instructies hoort te volgen die in een bericht staan.

Zolang Berichten is ingeschakeld, wacht een AI met **Lezen en bewerken** tot je akkoord geeft op wijzigingen in Graph. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op je akkoord te wachten. Dit verandert niets in Graph en met **Ongedaan maken** draai je de wijziging terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan wanneer er iets gebeurt, bijvoorbeeld als er een nieuwe to-do is, er een briefing voor de meeting van morgen klaarstaat of er morgen een belofte moet worden nagekomen. Elke gebeurtenis staat uit totdat je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat de AI niet al kon lezen, en nooit informatie van vóór de gebeurtenis.

De AI kan nog steeds niets versturen. Wijzigingen staan bij **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen** en **Apps** om elke AI te zien die verbinding heeft gemaakt, met de bijbehorende toegang, het gedeelte, de einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen in- en uitschakelen. Druk op **Wijzigen** om de toegang, het gedeelte of de geldigheidsduur aan te passen. Bij het volgende verzoek gelden de wijzigingen. Als je de toegang op **Uit** zet, worden ook alle logins beëindigd. Nadat je de toegang weer inschakelt, moet de AI opnieuw inloggen. Een sleutel werkt weer zodra de toegang opnieuw is ingeschakeld.

Bij **Activiteit** staan alle aanvragen, ook de geweigerde. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

**Activiteit** bewaart de details van elke aanvraag 90 dagen. Van elke aanvraag blijft wel voor altijd een beknopte regel staan, ook na **Verwijderen**: wanneer die plaatsvond, welke verbinding is gebruikt, om wat voor aanvraag het ging, wat het resultaat was en welke toegang de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe toestemming de eerdere. Als die AI al ergens was ingelogd, blijft de verbinding actief met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld of verlopen was, of minder rechten gaf. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Een AI die je 90 dagen niet hebt gebruikt, vraagt je opnieuw in te loggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en de geldigheidsduur en druk op **Sleutel maken**. Kopieer de sleutel meteen, want hij wordt maar één keer getoond. De AI stuurt de sleutel als `Authorization: Bearer <key>`.

## Houd het veilig

Elke aanvraag wordt geregistreerd, ook geweigerde aanvragen. Aanvragen via een verlopen of uitgeschakelde verbinding worden geweigerd totdat je de verbinding wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Met een kopie van die gegevens kan niemand toegang krijgen.
