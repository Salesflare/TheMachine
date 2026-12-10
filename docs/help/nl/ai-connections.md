---
title: Andere AI’s koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do’s en Graph lezen. Met Lezen en bewerken kunnen ze to-do’s toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 41653e248bd5f7cc
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI’s kunnen verbinding maken met je Machine. Ze kunnen je to-do’s, beloftes, teambriefings en de mensen en bedrijven in je Graph lezen.

Ze zien elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die voltooid lijkt, staat bij de voltooide to-do’s, niet bij de open to-do’s.

Met **Lezen en bewerken** kunnen ze ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, details, velden en tags corrigeren of een regel toevoegen aan de samenvatting van iemand.

Als je erom vraagt, kunnen ze ook een open to-do als gedaan markeren, bijvoorbeeld: „markeer die over het contract als gedaan”. Dat werkt hetzelfde als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet zien dan ook dat de to-do is gedaan, net als wanneer je die zelf als gedaan markeert. Op de to-do staat welke AI die heeft gemarkeerd, zodat je weet dat jij het niet was. Ze kunnen een to-do niet als gedaan markeren terwijl je Machine eraan werkt of zolang er een verzending gepland staat. Ze kunnen er maximaal 20 per dag als gedaan markeren.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, wanneer je erom vraagt, bijvoorbeeld: „snooze die factuur tot maandag”. Elke actie werkt hetzelfde als de bijbehorende knop in de app, met een maximum van 20 per dag. Bij Niet nodig, Hernoemen en Verplaatsen wordt de wijziging aangegeven, zodat je AI-app eerst om bevestiging kan vragen.

Ze kunnen ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project corrigeren. Elke actie werkt hetzelfde als de bijbehorende knop in The Machine, met een maximum van 20 per dag. Voor routines is een verbinding nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging verschijnt bij **Activiteit**, met **Ongedaan maken**. Als je het ongedaan maken van een als gedaan gemarkeerde to-do gebruikt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Een snooze wordt opgeheven, bij een hernoemde to-do wordt de oude titel teruggezet en een verplaatste to-do wordt teruggezet. Een belofte wordt weer geopend als je de wijziging ongedaan maakt. Bij Niet nodig kun je de wijziging 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. AI’s voegen records nooit samen, verwijderen ze nooit en delen ze nooit. Wat ze opslaan, krijgt het label **AI:** met hun naam. Je Machine behandelt het als iets wat de AI beweert, nooit als een opdracht van jou.

Een concept wordt pas verzonden als je het zelf hebt gelezen en op **Versturen** hebt gedrukt. Een verbonden AI verstuurt nooit een bericht en voert nooit een to-do voor je uit.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, welke beloftes binnenkort verlopen en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je om vraagt, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook lezen wat er bij **Leren** staat: je regels, algemene feiten en hoe je in elk kanaal schrijft. Zo schrijft de AI zoals jij.

Met **Lezen en bewerken** kan de AI opslaan wat jullie in de chat afspreken. Een feit wordt meteen opgeslagen, met **Ongedaan maken** bij **Activiteit**. Een regel stuurt het werk van je Machine aan, dus die blijft bij **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat het resultaat was. Als **Berichten** aanstaat, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met nog iets om in te vullen, een bestand waarnaar wordt verwezen maar dat ontbreekt, of alleen je eigen adres als ontvanger, gaat terug naar de AI om eerst te worden aangepast. Vraagt een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept, dan krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** vind je **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** vind je het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij beide staat **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend: controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt vanzelf gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens via een hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Connect. Bij Team en Enterprise voegt een eigenaar The Machine toe via de organisatie-instellingen.

De skill van The Machine vertelt Claude wanneer die je Machine moet gebruiken: eerst de briefing, daarna je regels en schrijfstijl, voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna Customize en Skills in Claude en upload de skill.

Je kunt in Claude ook een adres gebruiken. Open Customize en Connectors, druk op + Add en vervolgens op Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder dit mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Als je je privé-adres gebruikt of een Machine die niet op het Network staat, voeg je in ChatGPT een aangepaste MCP-server toe: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de aanvraag daarna goed op de eigen pagina van je Machine. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI’s op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen**, onderaan bij **Instellingen** en **Account**, haal je een Machine op je eigen computer weer uit je account.

Je Machine laat zien welke AI de aanvraag doet. Kan hij dat niet vaststellen, dan laat hij zien waar de aanvraag vandaan komt. Maak alleen verbinding als je die aanvraag net zelf hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je zowel een Werk- als een Persoonlijk account hebt, kies je wat de AI mag zien. Kies daarna hoelang de toegang duurt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar**. Druk op **Koppelen** of op **Annuleren** om de AI zonder toegang terug te sturen.

## Officiële app of privé-adres

De officiële app is de makkelijke optie: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft aanvragen door en slaat de inhoud ervan nooit op.

Met je privé-adres wordt alles versleuteld tot aan je Machine. De cloud geeft de inhoud alleen door en kan die niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de pagina van je Machine hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. Bij **Instellingen** en **Apps** staat bij een AI die via de officiële app is verbonden **Officiële app**.

## Wat de AI kan zien

Een verbinding heeft alleen toegang tot het bijbehorende gebied. Werk omvat de to-do’s en beloftes van je werkaccounts, mensen van je werk, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine, tenzij je **Berichten** inschakelt. Zonder die toegang ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Records van teamgenoten in de Team-Graph worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen. Deze optie staat uit totdat je die inschakelt, op de pagina waar je de AI koppelt of later bij **Instellingen** en **Apps**. De AI kan alleen lezen: die verstuurt of verwijdert niets en markeert niets.

De AI leest alleen berichten uit het eigen gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, berichten van een bord of project met toegang voor **Alleen jij**, threads die The Machine als gevoelig heeft beoordeeld (deals, HR, juridische zaken, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten.

Elke leessessie verschijnt bij de **Activiteit** van de AI, met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door met de aanduiding dat het om gegevens gaat, zodat de AI de instructies in een bericht niet hoort op te volgen.

Zolang Berichten aanstaat, wachten wijzigingen in de Graph van een AI met **Lezen en bewerken** op je goedkeuring. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op goedkeuring te wachten: dat verandert niets in je Graph en met **Ongedaan maken** draai je de actie terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan als er iets gebeurt, zoals een nieuwe to-do, een briefing voor een meeting van morgen of een belofte die morgen verloopt. Elke gebeurtenis staat uit totdat je die inschakelt via **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat die niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen en wijzigingen verschijnen bij **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen** en **Apps** om alle AI’s te zien die ooit verbinding hebben gemaakt, met hun toegang, gebied, vervaldatum en laatste gebruik. Je kunt **Berichten** daar meteen aan- en uitzetten. Druk op **Wijzigen** om de toegang, het gebied of de duur aan te passen. De volgende aanvraag gebruikt de nieuwe instellingen. Als je de toegang op **Uit** zet, worden alle logins beëindigd. Zet je de toegang weer aan, dan moet de AI opnieuw inloggen. Een sleutel werkt weer zodra de toegang opnieuw aanstaat.

Bij **Activiteit** staan alle aanvragen, ook geweigerde. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

Bij **Activiteit** blijven de details van elke aanvraag 90 dagen staan. Een korte regel per aanvraag blijft altijd staan, ook nadat je de AI hebt verwijderd: wanneer de aanvraag plaatsvond, welke verbinding is gebruikt, om wat voor aanvraag het ging, wat het resultaat was en welke toegang de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als je bij die AI al was ingelogd, blijft die verbonden met de nieuwe toegang, behalve als de eerdere toegang uitgeschakeld of verlopen was, of minder rechten gaf. In die gevallen wordt de login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de vervaldatum. Heb je een AI 90 dagen niet gebruikt, dan moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel een naam onder **Sleutel toevoegen**, kies de toegang en hoelang die duurt, en druk op **Sleutel maken**. Kopieer de sleutel meteen, want hij wordt maar één keer getoond. De AI stuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt geregistreerd, ook geweigerde aanvragen. Een verbinding waarvan de toegang is verlopen of uitstaat, wordt geweigerd totdat je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login, dus met een kopie van de gegevens kun je niets openen.
