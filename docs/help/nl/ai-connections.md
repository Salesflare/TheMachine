---
title: Andere AI’s koppelen
area: connections
summary: Geef Claude, ChatGPT, Cursor, Codex of GBrain toegang tot je to-do’s en Graph. Met Lezen en bewerken kunnen ze ook to-do’s toevoegen, snoozen of als gedaan markeren en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: a06100ced76f9fce
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI’s kunnen verbinding maken met je Machine. Ze kunnen je to-do’s, beloftes, teambriefings, actieve skills en de personen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op een rij te zetten of er een bij naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slashopdrachten weergeven. Elk bericht dat de voorbereiding heeft gelezen, inclusief gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de verbinding vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de bijbehorende thread is gekoppeld aan een project met de instelling **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die afgerond lijkt, staat bij de afgeronde to-do’s, niet bij de open to-do’s.

Met **Lezen en bewerken** kan de AI ook een to-do of een e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags corrigeren of een regel toevoegen aan iemands samenvatting.

De AI kan een open to-do ook als gedaan markeren als je daarom vraagt, bijvoorbeeld: ‘markeer die over het contract als gedaan’. Dat werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet zien ook dat de to-do is afgerond, net zoals wanneer je die zelf als gedaan markeert. Bij de to-do staat welke AI hem heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een verzending is ingepland. Er geldt ook een maximum van 20 per dag.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je daarom vraagt, bijvoorbeeld: ‘snooze die over de factuur tot maandag’. Elke actie werkt net als de bijbehorende knop in de app, met een maximum van 20 per soort per dag. Acties als Niet nodig, Hernoemen en Verplaatsen worden als wijzigingen gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project corrigeren. Elke actie werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per soort per dag. Voor routines is een verbinding nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of aangepaste routines blijven in The Machine.

Elke wijziging verschijnt bij **Activiteit**, met de optie **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je een snooze ongedaan maakt, komt de to-do weer terug. Als je een hernoeming ongedaan maakt, krijgt de to-do de oude titel terug. Als je een verplaatsing ongedaan maakt, wordt de to-do teruggezet. Als je een belofte ongedaan maakt, wordt die weer geopend. Bij Niet nodig kun je de actie 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI’s voegen records nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als een bewering van de AI, nooit als een opdracht van jou.

Een concept blijft klaarstaan totdat je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit een to-do voor je uit.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je om vraagt, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft.

De AI kan regels en feiten opzoeken op basis van hun betekenis of exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** bij **Activiteit**. Een regel stuurt het werk van je Machine aan en blijft daarom bij **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat het resultaat was. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept dat nog iets nodig heeft, een bestand waarnaar het verwijst maar dat ontbreekt, of een concept met alleen je eigen adres als ontvanger, wordt teruggestuurd naar de AI om eerst te corrigeren. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en daarna **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, elk met de knop **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt vanzelf gekoppeld, zonder opnieuw opstarten. Beide manieren vereisen dit.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens via een hybride post-kwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de directory van Claude](https://claude.ai/directory/the-machine) en druk daarna op Connect. Bij Team- en Enterprise-abonnementen voegt een eigenaar The Machine toe via Organization settings.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, daarna je regels en schrijfstijl voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize, Skills en upload de skill.

Wil je in Claude liever een adres gebruiken? Open dan Customize, Connectors, druk op + Add en daarna op Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk daarna op Install plugin. Bij Business- en Enterprise-abonnementen moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik voor je privéadres of een Machine die niet op het Network staat in plaats daarvan een aangepaste MCP-server in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je account voor The Machine. Kies deze Machine als je er meer dan één hebt en keur de aanvraag goed op de eigen pagina van je Machine. Met het privéadres maakt de AI rechtstreeks verbinding met je Machine.

AI’s op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account**, haal je een Machine op je eigen computer weer uit je account.

Je Machine laat zien welke AI de aanvraag doet. Als dat niet duidelijk is, toont je Machine waar de aanvraag vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je zowel Werk- als Persoonlijke accounts hebt, kies dan wat de AI mag zien. Kies vervolgens hoelang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar**. Druk op **Koppelen**, of op **Annuleren** om de AI zonder toegang terug te sturen.

## Officiële app of privéadres

De officiële app is de eenvoudige optie: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft aanvragen door en slaat de inhoud ervan nooit op.

Met je privéadres is alles versleuteld tot aan je Machine. De cloud geeft de gegevens alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, en alleen tot wat jij hebt gekozen. Bij een AI die via de officiële app is gekoppeld, staat **Officiële app** onder **Instellingen**, **Apps**.

## Wat de AI kan zien

Een verbinding ziet alleen de eigen omgeving. Werk omvat de to-do’s en beloftes van je werkaccounts, werkrelaties, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine, tenzij je **Berichten** inschakelt. Zonder die instelling ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

De Team-Graph-records van teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, evenals de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf’s en Notion-pagina’s).

Bij een document, pdf of Office-bestand dat aan een e-mail is toegevoegd, krijgt de AI de onderdelen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere resultaten van AI’s en markeert die als zodanig.

De AI kan je Obsidian-notities ook lezen als Berichten is uitgeschakeld. Berichten staat uit totdat je het inschakelt, op de pagina waar je de AI koppelt of later onder **Instellingen**, **Apps**. De AI kan alleen lezen. Berichten worden nooit verstuurd of verwijderd en er wordt niets gemarkeerd.

De AI kan een bericht vinden op basis van de betekenis, ook als de zoekopdracht andere woorden gebruikt. De AI zoekt op trefwoorden als zoeken op betekenis niet beschikbaar is of te lang duurt.

De AI leest alleen berichten in de eigen omgeving. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project met de instelling **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridisch, gezondheid en geldzaken), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document, of een document dat niet langer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke leessessie verschijnt bij **Activiteit**, met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI de instructies in een bericht niet hoort op te volgen.

Zolang Berichten is ingeschakeld, wachten wijzigingen in de Graph door een AI met **Lezen en bewerken** op je goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op goedkeuring te wachten: deze acties wijzigen niets in je Graph en je kunt ze met **Ongedaan maken** terugdraaien.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT uit zichzelf aan de slag gaan wanneer er iets gebeurt: een nieuwe to-do, een briefing voor een meeting van morgen of een belofte met een deadline van morgen. Elke gebeurtenis staat uit totdat je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte toelichting, en niets wat die niet al kon lezen. De AI krijgt nooit gegevens van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen bij **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen** en daarna **Apps** om elke AI te zien die verbinding heeft gemaakt, met de toegangsrechten, omgeving, einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen in- of uitschakelen. Druk op **Wijzigen** om de toegangsrechten, de omgeving of de geldigheidsduur aan te passen. De volgende aanvraag gebruikt de nieuwe instellingen. Als je de toegang op **Uit** zet, worden ook alle logins beëindigd. De AI moet opnieuw inloggen nadat je de toegang weer hebt ingeschakeld. Een sleutel werkt daarna weer.

Als een zoekopdracht wacht op resultaten op basis van betekenis of als de AI meerdere dingen tegelijk heeft opgevraagd, controleert je Machine je nieuwe instellingen voordat die de antwoorden terugstuurt. Als je de toegang uitschakelt, worden die antwoorden niet met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine.

**Activiteit** toont elke aanvraag, ook geweigerde aanvragen. Met **Nu uitzetten** pauzeer je de toegang: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de geschiedenis ervan.

**Activiteit** bewaart de details van elke aanvraag 90 dagen. Een beknopte regel per aanvraag blijft altijd staan, ook nadat je de AI hebt **Verwijderen**: wanneer de aanvraag plaatsvond, om welke verbinding het ging, het soort aanvraag, de uitkomst en de toegangsrechten. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft de verbinding actief met de nieuwe toegangsrechten, tenzij de eerdere toegang uitgeschakeld of verlopen was, of minder toestond. In die gevallen wordt de login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegangsrechten en de geldigheidsduur en druk op **Sleutel maken**. Kopieer de sleutel meteen, want je ziet hem maar één keer. De AI stuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt geregistreerd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde verbinding wordt geweigerd totdat je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Een kopie van de gegevens geeft dus geen toegang.
