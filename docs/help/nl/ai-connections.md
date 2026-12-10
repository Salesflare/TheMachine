---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do's toevoegen, snoozen of als gedaan markeren en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: cb9160e823a7114e
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen verbinding maken met je Machine. Ze kunnen je to-do's, beloften, teamoverzichten, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een bij naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-opdrachten tonen. Elk bericht dat de voorbereiding heeft gelezen, inclusief gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de verbinding vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project met het label **Alleen jij**.

Ze zien elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan wordt weergegeven, staat bij de afgeronde to-do's en niet bij de openstaande.

Met **Lezen en bewerken** kunnen ze ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags corrigeren of een regel toevoegen aan de samenvatting van een persoon.

Ze kunnen ook een openstaande to-do als gedaan markeren als je dat vraagt, bijvoorbeeld: "markeer de to-do over het contract als gedaan". Dat werkt hetzelfde als **Als gedaan markeren** in de app: op een gedeelde taakpagina en in je Fleet wordt de to-do ook als gedaan weergegeven, net als wanneer je hem zelf als gedaan markeert. Bij de to-do staat welke AI hem heeft gemarkeerd, zodat je ziet dat jij het niet was. Ze kunnen een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een geplande verzending aan gekoppeld is. Ze kunnen dit maximaal 20 keer per dag doen.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je daarom vraagt, bijvoorbeeld: "snooze de to-do over de factuur tot maandag". Elke actie werkt hetzelfde als de bijbehorende knop in de app en kan maximaal 20 keer per dag worden uitgevoerd. Bij Niet nodig, Hernoemen en Verplaatsen wordt de wijziging gemarkeerd, zodat je AI-app eerst om bevestiging kan vragen.

Ze kunnen ook een belofte als gedaan of niet nodig markeren, de datum ervan wijzigen, een routine pauzeren of hervatten en de beschrijving van een project corrigeren. Elke actie werkt hetzelfde als de bijbehorende knop in The Machine en kan maximaal 20 keer per dag worden uitgevoerd. Voor routines is een verbinding nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging verschijnt bij **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je snoozen ongedaan maakt, verschijnt de to-do weer. Als je een naamswijziging ongedaan maakt, wordt de oude titel teruggezet. Als je een verplaatsing ongedaan maakt, wordt de to-do teruggezet. Als je een belofte ongedaan maakt, wordt die weer geopend. Bij Niet nodig kun je een wijziging 5 minuten ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. Ze voegen records nooit samen, verwijderen ze nooit en delen ze nooit. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als een bewering van die AI, nooit als een opdracht van jou.

Een concept blijft klaarstaan tot je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit een to-do voor je uit.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloften met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je naar vraagt, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft.

De AI kan regels en feiten op betekenis of op exacte woorden opzoeken, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** bij **Activiteit**. Een regel stuurt het werk van je Machine aan. Daarom blijft die bij **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met nog een in te vullen onderdeel, een bestand waarnaar het verwijst maar dat ontbreekt, of alleen je eigen adres wordt eerst teruggestuurd naar de AI om te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en kies **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, elk met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of dezelfde code wordt weergegeven, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Beide manieren vereisen deze stap.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met een hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt vervolgens zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Connect. Bij Team en Enterprise voegt een eigenaar The Machine toe via de organisatie-instellingen.

De skill van The Machine vertelt Claude wanneer die je Machine moet gebruiken: eerst de briefing en je regels en schrijfstijl voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna Customize en Skills in Claude en upload de skill.

Je kunt in plaats daarvan ook een adres in Claude gebruiken. Open Customize en Connectors, druk op + Add en daarna op Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Voeg voor je privé-adres of een Machine die niet op het Network staat in plaats daarvan een aangepaste MCP-server toe in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken met `/mcp` erachter. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** haal je een Machine op je eigen computer weer uit je account.

Je Machine laat zien welke AI verbinding probeert te maken. Als dat niet duidelijk is, toont hij waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je zowel een Werk- als een Persoonlijk account hebt, kies je wat de AI mag zien. Kies daarna hoelang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar**. Druk op **Koppelen**, of op **Annuleren** om de AI terug te sturen zonder iets te doen.

## Officiële app of privé-adres

De officiële app is de makkelijkste optie: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat nooit op wat ze bevatten.

Met je privé-adres is alles van begin tot eind versleuteld, tot aan je Machine. De cloud geeft de gegevens alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, en alleen met de toegang die je hebt gekozen. Onder **Instellingen**, **Apps** staat bij een AI die via de officiële app is gekoppeld **Officiële app**.

## Wat de AI kan zien

Een verbinding ziet alleen de eigen omgeving. Werk omvat de to-do's en beloften van je werkaccounts, mensen, bedrijven en projecten op het werk, en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine, tenzij je **Berichten** inschakelt. Zonder die toegang ziet een AI alleen de afzender, het onderwerp en de datum van de bronnen van een to-do.

Team-Graph-records van teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen. De functie staat uit tot je die inschakelt, op de pagina waar je de AI koppelt of later onder **Instellingen**, **Apps**. De AI kan alleen lezen: nooit iets versturen, verwijderen of markeren.

De AI kan een bericht vinden op basis van de betekenis, ook als de zoekopdracht andere woorden gebruikt. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

De AI leest alleen berichten uit de eigen omgeving. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project met het label **Alleen jij**, threads die The Machine als gevoelig heeft beoordeeld (deals, HR, juridische zaken, gezondheid, geldzaken), threads die je privé hebt gehouden en verwijderde berichten.

Elke keer dat de AI iets leest, wordt dat weergegeven bij **Activiteit**, met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang Berichten is ingeschakeld, wachten wijzigingen die een AI met **Lezen en bewerken** aanbrengt in Graph op je goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging onder **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op goedkeuring te wachten: die acties veranderen niets in je Graph en met **Ongedaan maken** maak je ze ongedaan.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan wanneer er iets gebeurt, bijvoorbeeld als er een nieuwe to-do is, als er een briefing voor een meeting van morgen klaarstaat of als er morgen een belofte een deadline heeft. Elke gebeurtenis staat uit tot je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat die niet al kon lezen, en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen worden weergegeven bij **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om elke AI te bekijken die verbinding heeft gemaakt. Je ziet elke AI één keer, met de toegang, omgeving, einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen in- of uitschakelen. Druk op **Wijzigen** om de toegang, de omgeving of de geldigheidsduur aan te passen. De volgende keer dat de AI verbinding maakt, gelden de nieuwe instellingen. Als je de toegang op **Uit** zet, worden ook alle logins beëindigd. De AI moet dan opnieuw inloggen nadat je de toegang weer inschakelt. Een sleutel werkt weer zodra je de toegang opnieuw inschakelt.

Als een zoekopdracht op resultaten op basis van betekenis wacht, of als de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat hij de antwoorden terugstuurt. Als je de toegang uitschakelt, kan de AI die antwoorden niet meer met je gegevens delen. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine.

**Activiteit** toont elk verzoek, ook geweigerde verzoeken. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Een regel met alleen de basisgegevens van elk verzoek blijft altijd bewaard, ook nadat je de AI hebt verwijderd met **Verwijderen**: wanneer het verzoek plaatsvond, om welke verbinding het ging, het soort verzoek, de uitkomst en de toegang die de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als je al op die AI was ingelogd, blijft de verbinding actief met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld of verlopen was, of minder toestond. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Druk onder **Sleutel toevoegen** op de knop, geef de sleutel een naam, kies de toegang en de geldigheidsduur en druk op **Sleutel maken**. Kopieer de sleutel meteen: hij wordt maar één keer getoond. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elk verzoek wordt vastgelegd, ook geweigerde verzoeken. Een verlopen of uitgeschakelde verbinding wordt geweigerd tot je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Een kopie van de gegevens geeft dus geen toegang.
