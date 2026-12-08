---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do's toevoegen, als gedaan markeren en wijzigingen maken die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 4b66213f942bb116
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen koppelen met je Machine. Ze kunnen je to-do's, beloftes, teambriefings en de personen en bedrijven in je Graph lezen.

Ze zien elke to-do op dezelfde plek als in je lijst **To-do's**, met dezelfde status. Een to-do die als gedaan wordt weergegeven, staat bijvoorbeeld tussen de afgeronde to-do's, niet tussen de openstaande.

Met **Lezen en bewerken** kunnen ze ook een to-do of een e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags aanpassen of een regel toevoegen aan de samenvatting van iemand.

Ze kunnen ook een openstaande to-do als gedaan markeren als je dat vraagt, bijvoorbeeld met ‘markeer die over het contract als gedaan’. Dat werkt net als **Als gedaan markeren** in de app: op een gedeelde taakpagina en in je Fleet staat de to-do dan ook als gedaan, net zoals wanneer je hem zelf als gedaan markeert. Bij de to-do staat welke AI hem als gedaan heeft gemarkeerd, zodat je ziet dat jij dat niet hebt gedaan. Ze kunnen een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een verzending gepland staat. Ze kunnen maximaal 20 to-do's per dag als gedaan markeren.

Elke wijziging verschijnt in **Activiteit**, met **Ongedaan maken**. Als je een to-do die als gedaan is gemarkeerd ongedaan maakt, wordt hij weer geopend. Dat werkt net als **Ongedaan maken** in de app. Net als in de app worden wijzigingen niet teruggedraaid die een gedeelde taakpagina of je Fleet al heeft gezien. AI's voegen nooit records samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt dit als een bewering van die AI, nooit als jouw instructie.

Een concept blijft staan tot je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit een to-do voor je uit.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes die binnenkort vervallen en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je om vraagt, kan hij een briefing over alleen dat onderwerp ophalen. Hij kan ook lezen wat er bij **Leren** staat: je regels, algemene feiten en hoe je in elk kanaal schrijft. Zo schrijft hij zoals jij.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat vastlegt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het eigen werk van je Machine aan, dus die blijft bij **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De manier waarop je schrijft verandert hierdoor nooit.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat het resultaat was. Als **Berichten** aanstaat, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met nog iets om in te vullen, een bestand waarnaar wordt verwezen maar dat niet is bijgevoegd, of alleen je eigen adres wordt eerst teruggestuurd naar de AI om aan te passen. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en vervolgens **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij elk adres staat **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of dezelfde code wordt weergegeven, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig.

Je Machine stelt daarna zelf zijn beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Koppelen. In Team- en Enterprise-abonnementen voegt een eigenaar de app toe via de organisatie-instellingen.

De skill van The Machine vertelt Claude wanneer hij je Machine moet gebruiken: eerst de briefing, en je regels en schrijfstijl voordat hij iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open vervolgens Customize en Skills in Claude en upload de skill.

Als je in Claude liever een adres gebruikt, open je Customize en Connectors. Druk op + Add en daarna op Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Plugin installeren. In Business- en Enterprise-abonnementen moet een beheerder dit mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Voor je privé-adres of een Machine die niet op het Network staat, voeg je in plaats daarvan een aangepaste MCP-server toe in ChatGPT. Open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of workspace moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de aanvraag goed op de eigen pagina van je Machine. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** haal je een Machine op je eigen computer weer van je account.

Je Machine laat zien welke AI verbinding probeert te maken. Als hij dat niet kan vaststellen, laat hij zien waar de aanvraag vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je zowel een werk- als een persoonlijk account hebt, kies je wat de AI mag zien. Kies daarna hoelang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar**. Druk op **Koppelen** of op **Annuleren** om de AI zonder toegang weg te sturen.

## Officiële app of privé-adres

De officiële app is de eenvoudigste manier: iedereen gebruikt hetzelfde adres en je account vindt je Machine. Onze cloud geeft aanvragen door en slaat nooit op wat erin staat.

Met je privé-adres is alles van begin tot eind versleuteld, tot aan je Machine. De cloud geeft de aanvraag alleen door en kan hem niet lezen.

Hoe dan ook neemt je Machine de beslissing. Alleen een AI die je op de pagina van je Machine hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. In **Instellingen**, **Apps** staat bij een AI die via de officiële app is gekoppeld **Officiële app**.

## Wat de AI kan zien

Een verbinding heeft alleen toegang tot het bijbehorende gebied. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine, tenzij je **Berichten** inschakelt. Als dit uitstaat, ziet een AI alleen de afzender, het onderwerp en de datum van de bronnen van een to-do.

Records uit de Team-Graph van je teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen. Deze instelling staat uit tot je die inschakelt op de pagina waar je de AI koppelt of later via **Instellingen**, **Apps**. De AI kan alleen lezen. Hij verstuurt niets, verwijdert niets en markeert niets.

De AI leest alleen berichten in het bijbehorende gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, berichten op een bord of project met **Alleen jij**, conversaties die The Machine als gevoelig heeft beoordeeld (deals, HR, juridische zaken, gezondheid, geld), conversaties die je privé hebt gehouden en verwijderde berichten.

Elke leesactie verschijnt in **Activiteit**, met het aantal berichten en de conversaties, maar nooit de tekst. Je Machine geeft de tekst door met de markering dat het om gegevens gaat. De AI hoort instructies in een bericht dus niet op te volgen.

Zolang Berichten aanstaat, wachten wijzigingen in de Graph door een AI met **Lezen en bewerken** op je goedkeuring. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**. Het markeren van een to-do als gedaan wacht niet op je goedkeuring: het verandert niets in je Graph en met **Ongedaan maken** wordt de to-do weer geopend.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT uit zichzelf aan de slag gaan wanneer er iets gebeurt: als er een nieuwe to-do is, als er een briefing voor een meeting van morgen nodig is of als er morgen een belofte vervalt. Elke gebeurtenis staat uit tot je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte toelichting, maar niets wat hij niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen in **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen** en vervolgens **Apps** om elke AI te zien die ooit verbinding heeft gemaakt, met de toegangsrechten, het gebied, de einddatum en het laatste gebruik. Je kunt **Berichten** daar in- en uitschakelen. Druk op **Wijzigen** om de toegangsrechten, het gebied of de duur aan te passen. De volgende aanvraag gebruikt de nieuwe instellingen. Als je de toegang **Uit** zet, worden ook alle inlogsessies beëindigd. De AI moet dus opnieuw inloggen als je de toegang weer inschakelt. Een sleutel werkt dan weer.

**Activiteit** toont elke aanvraag, ook geweigerde aanvragen. Met **Nu uitzetten** pauzeer je de AI: alle inlogsessies worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en zijn geschiedenis.

**Activiteit** bewaart de details van elke aanvraag 90 dagen. Een korte regel per aanvraag blijft altijd staan, ook nadat je de AI hebt **Verwijderen**: wanneer de aanvraag plaatsvond, welke verbinding is gebruikt, om wat voor aanvraag het ging, wat het resultaat was en welke toegangsrechten golden. De regel bevat niets wat de AI heeft gelezen of geschreven.

Wanneer je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft hij daar verbonden met de nieuwe toegangsrechten, tenzij de eerdere toegang uitgeschakeld was, verlopen was of minder rechten gaf. In dat geval wordt die inlogsessie beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegangsrechten en de duur en druk op **Sleutel maken**. Kopieer de sleutel meteen: je kunt hem maar één keer zien. De AI stuurt hem mee als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt geregistreerd, ook geweigerde aanvragen. Een verbinding waarvan de toegang is verlopen of uitgeschakeld, wordt geweigerd tot je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke inlogsessie, zodat een kopie van de gegevens niets opent.
