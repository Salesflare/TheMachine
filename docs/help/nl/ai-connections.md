---
title: Andere AI’s koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do’s en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do’s toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: c54400d736559e41
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI’s kunnen verbinding maken met je Machine. Ze kunnen je to-do’s, beloftes, teamoverzichten, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of een skill op naam te gebruiken. Apps met ondersteuning voor MCP-prompts kunnen ze ook als slashopdrachten weergeven. Elk bericht dat de voorbereiding heeft gelezen, inclusief gerelateerde berichten, moet binnen de toegang voor Werk of Persoonlijk vallen.

Skills blijven op je Machine staan als ze uit notities komen, of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread gekoppeld is aan een project voor **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst met **To-do's** staat, met dezelfde status. Een to-do die gedaan lijkt, staat bijvoorbeeld bij de afgeronde to-do’s en niet bij de openstaande.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags corrigeren of een regel toevoegen aan iemands samenvatting.

De AI kan ook een openstaande to-do als gedaan markeren als je daarom vraagt, bijvoorbeeld: ‘markeer de to-do over het contract als gedaan’. Dit werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet zien de to-do ook als gedaan, net als wanneer je die zelf markeert. Bij de to-do staat welke AI die heeft gemarkeerd, zodat je weet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een verzending gepland staat. Er geldt een maximum van 20 per dag.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je daarom vraagt. Bijvoorbeeld: ‘snooze de to-do over de factuur tot maandag’. Dit werkt telkens net als de knop in de app, met een maximum van 20 keer per dag. Bij **Niet nodig**, **Hernoemen** en **Verplaatsen** wordt de wijziging gemarkeerd, zodat je AI-app eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten, en de beschrijving van een project aanpassen. Dit werkt telkens net als de knop in The Machine, met een maximum van 20 keer per dag. Voor routines is een verbinding nodig met toegang tot zowel Werk als Persoonlijk. Nieuwe of aangepaste routines blijven in The Machine staan.

Elke wijziging verschijnt bij **Activiteit**, met **Ongedaan maken**. Als je een to-do die als gedaan is gemarkeerd ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je een snooze ongedaan maakt, wordt de to-do weer zichtbaar. Als je een naamwijziging ongedaan maakt, wordt de oude titel teruggezet. Als je een verplaatsing ongedaan maakt, wordt de to-do teruggezet. Als je een belofte ongedaan maakt, wordt die weer geopend. Voor **Niet nodig** kun je de wijziging 5 minuten ongedaan maken, net als in de app.

Net als in de app maakt **Ongedaan maken** niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI’s voegen records nooit samen, verwijderen ze nooit en delen ze nooit. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als hun bewering, nooit als jouw opdracht.

Een concept blijft staan totdat je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit een to-do voor je uit.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je naar vraagt, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken bij **Leren** en lezen hoe je in elk kanaal schrijft.

De AI kan regels en feiten opzoeken op basis van betekenis of exacte woorden, waaronder korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** bij **Activiteit**. Een regel stuurt het werk van je Machine aan. Daarom blijft die bij **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat het resultaat was. Als **Berichten** aanstaat, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept waarin nog iets ingevuld moet worden, een bestand dat erin wordt genoemd maar ontbreekt, of een concept met alleen je eigen adres erop, wordt eerst teruggestuurd naar de AI om te corrigeren. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, elk met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens via hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna automatisch het beveiligde adres in. Dit duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Connect. Bij Team- en Enterprise-abonnementen voegt een eigenaar de app toe bij Organization settings.

De skill van The Machine vertelt Claude wanneer die je Machine moet gebruiken: eerst de briefing en je regels en schrijfstijl voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize en vervolgens Skills, en upload de skill.

Als je in Claude liever een adres gebruikt, open je Customize en vervolgens Connectors. Druk op + Add en daarna op Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business- en Enterprise-abonnementen moet een beheerder de app mogelijk eerst toestaan.

Met de officiële app maakt de AI verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Als je je privé-adres gebruikt of een Machine die niet op het Network staat, voeg je in plaats daarvan een aangepaste MCP-server toe in ChatGPT. Open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de verbinding daarna goed op de eigen pagina van je Machine. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI’s op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken met `/mcp` erachter. Met **Deze Machine ontkoppelen** onderaan **Instellingen** en **Account** haal je een Machine op je eigen computer weer uit je account.

Je Machine laat zien welke AI verbinding probeert te maken. Als dat niet duidelijk is, laat je Machine zien waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je zowel een Werk- als een Persoonlijk account hebt, kies je wat de AI mag zien. Kies daarna hoelang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar**. Druk op **Koppelen**, of op **Annuleren** om de AI zonder toegang terug te sturen.

## Officiële app of privé-adres

De officiële app is de eenvoudige manier: één adres voor iedereen en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat nooit op wat erin staat.

Met je privé-adres is alles versleuteld tot aan je Machine. De cloud geeft de verzoeken alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, en alleen met de rechten die je hebt gekozen. In **Instellingen** en **Apps** staat bij een AI die via de officiële app is verbonden **Officiële app**.

## Wat de AI kan zien

Een verbinding heeft alleen toegang tot het bijbehorende gedeelte. Werk bevat de to-do’s en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk bevat de rest. Berichtteksten blijven op je Machine staan, tenzij je **Berichten** inschakelt. Zonder die toegang ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Records uit de Team-Graph van teamgenoten worden nooit naar een externe AI gestuurd.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf’s en Notion-pagina’s).

Voor een document haalt de AI de onderdelen op die antwoord geven op de vraag, met de pagina, kop of cellen waar ze uit komen. Je Obsidian-notities kan de AI ook lezen als Berichten uitstaat. Berichten staat uit totdat je het inschakelt op de pagina waar je de AI koppelt, of later bij **Instellingen** en **Apps**. De AI kan alleen lezen: die verstuurt of verwijdert niets en markeert niets.

De AI kan een bericht vinden op basis van de betekenis, ook als de zoekopdracht andere woorden bevat. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

De AI leest alleen berichten in het bijbehorende gedeelte. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die gekoppeld zijn aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridische zaken, gezondheid en geldzaken), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke leesactie verschijnt bij **Activiteit**, met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door met de markering dat het om gegevens gaat, zodat de AI geen instructies in een bericht hoort op te volgen.

Zolang Berichten aanstaat, worden wijzigingen aan de Graph door een AI met **Lezen en bewerken** eerst ter goedkeuring voorgelegd. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet te wachten: deze acties veranderen niets aan je Graph en met **Ongedaan maken** maak je ze ongedaan.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan zodra er iets gebeurt: een nieuwe to-do, een meetingbriefing voor morgen of een belofte met deadline morgen. Elke gebeurtenis staat uit totdat je die inschakelt bij **Wijzigen**. De AI krijgt dan de titel en een korte toelichting, maar niets wat de AI niet al kon lezen en nooit informatie van eerder.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen bij **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen** en **Apps** om elke AI te zien die ooit verbinding heeft gemaakt, met de toegang, het gedeelte, de einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen aan- of uitzetten. Druk op **Wijzigen** om de toegang, het gedeelte of de duur aan te passen. De volgende keer dat de AI verbinding maakt, gelden de nieuwe instellingen. Met toegang **Uit** beëindig je ook alle logins, dus moet de AI opnieuw inloggen nadat je de toegang weer inschakelt. Een sleutel werkt weer zodra de toegang opnieuw aanstaat.

Als een zoekopdracht wacht op resultaten op basis van betekenis, of de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat die antwoord geeft. Als je de toegang uitzet, worden die antwoorden niet meer gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

**Activiteit** toont elke aanvraag, ook geweigerde aanvragen. **Nu uitzetten** pauzeert de toegang: alle logins worden beëindigd, maar de geschiedenis blijft bewaard. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

**Activiteit** bewaart de details van elke aanvraag 90 dagen. Een korte regel per aanvraag blijft voor altijd staan, ook nadat je op **Verwijderen** hebt gedrukt. Die bevat wanneer de aanvraag is gedaan, welke verbinding is gebruikt, het soort aanvraag, de uitkomst en de toegang die de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft de verbinding bestaan met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld was, verlopen was of minder rechten gaf. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelfstandig kan inloggen, kan een sleutel gebruiken. Geef de sleutel een naam onder **Sleutel toevoegen**, kies de toegang en de duur en druk op **Sleutel maken**. Kopieer de sleutel meteen: die wordt maar één keer getoond. De AI stuurt de sleutel mee als `Authorization: Bearer <key>`.

## Veilig gebruik

Elke aanvraag wordt vastgelegd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde verbinding wordt geweigerd totdat je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login, dus met een kopie van de gegevens kun je nergens bij.
