---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen en met Lezen en bewerken to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 3d3365c32d8a65f9
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen verbinding maken met je Machine. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slashopdrachten tonen. Elk bericht dat bij de voorbereiding is gelezen, ook gerelateerde berichten, moet binnen de Work- of Personal-toegang van de verbinding vallen.

Skills blijven op je Machine als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project **Alleen jij**.

Ze zien elke to-do op de plek waar je lijst **To-do's** die toont, met dezelfde status: een to-do die als gedaan is gemarkeerd staat tussen de afgeronde, niet tussen de openstaande.

Met **Lezen en bewerken** kunnen ze ook een to-do of een e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags corrigeren of een regel toevoegen aan de samenvatting van iemand.

Ze kunnen ook een open to-do als gedaan markeren als je dat vraagt, bijvoorbeeld: "markeer die over het contract als gedaan". Dat werkt net als **Als gedaan markeren** in de app: ook op een gedeelde taakpagina en in je Fleet staat de to-do als gedaan, net als wanneer je hem zelf als gedaan markeert. Op de to-do staat welke AI hem heeft gemarkeerd, zodat je ziet dat jij het niet was. Ze kunnen een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een verzending gepland staat. Dit kan maximaal 20 keer per dag.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Work en Personal, als je daarom vraagt. Bijvoorbeeld: "snooze die factuur tot maandag". Elk werkt net als de bijbehorende knop in de app, maximaal 20 keer per dag. Bij Niet nodig, Hernoemen en Verplaatsen wordt de wijziging geregistreerd, zodat je AI-app je eerst om bevestiging kan vragen.

Ze kunnen ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elk werkt net als de bijbehorende knop in The Machine, maximaal 20 keer per dag. Voor routines is een verbinding nodig die zowel Work als Personal kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging verschijnt in **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je een snooze ongedaan maakt, komt de to-do weer tevoorschijn. Bij een hernoeming wordt de oude titel teruggezet en bij een verplaatsing wordt de to-do teruggezet. Als je een belofte ongedaan maakt, wordt die weer geopend. Bij Niet nodig kun je de wijziging 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. Ze voegen records nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als een bewering van de AI, nooit als een opdracht van jou.

Een concept wacht tot je het zelf leest en op Versturen drukt. Een verbonden AI verstuurt nooit een bericht en voert nooit het werk van een to-do voor je uit.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je om hebt gevraagd, kan die alleen over dat onderwerp een briefing opvragen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft.

De AI kan regels en feiten opzoeken op basis van betekenis of exacte woorden, waaronder korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan. Daarom wacht die in **Leren** tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Als **Berichten** aanstaat, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept waarin nog iets moet worden ingevuld, een bestand waarnaar wordt verwezen maar dat ontbreekt, of een concept met alleen je eigen adres gaat eerst terug naar de AI om te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen**, **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** vind je het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, beide met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt vanzelf gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens via een hybride post-kwantumsleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk daarna op Connect. Bij Team en Enterprise voegt een eigenaar de app toe via de organisatie-instellingen.

Ben je net met je Machine begonnen? Vraag de AI hoe het gaat. De AI vertelt wat er is verbonden, hoeveel berichten de eerste scan tot nu toe heeft gelezen en ongeveer wanneer je eerste to-do's klaarstaan. Een lege lijst betekent dan niet dat er nog niets is dat je aandacht nodig heeft.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, daarna je regels en schrijfstijl, voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open vervolgens Claude en upload de skill via Customize, Skills.

Wil je in plaats daarvan een adres gebruiken in Claude? Open dan Customize, Connectors, druk op + Add en daarna op Add custom connector. Geef de verbinding de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk daarna op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Voeg voor je privé-adres of een Machine die niet op het Network staat in plaats daarvan een aangepaste MCP-server toe in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meerdere hebt en keur de verbinding vervolgens goed op de eigen pagina van je Machine. Nog niet eerder ingelogd? Op dezelfde pagina waar je je Machine start, kies je wat Claude of ChatGPT mag doen. Daarna wordt dit niet opnieuw gevraagd. Met het privé-adres komt de AI rechtstreeks bij je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** verwijder je een Machine op je eigen computer weer uit je account.

Je Machine laat zien welke AI een verzoek doet. Als dat niet duidelijk is, toont hij waar het verzoek vandaan komt. Maak alleen verbinding als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je zowel Work als Personal hebt, kies dan wat de AI mag zien. Kies daarna hoelang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen**, of op **Annuleren** om de AI zonder toegang terug te sturen.

## Wisselen van AI of er een toevoegen

Je kunt van AI veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over op een andere: koppel die zoals hierboven beschreven en de AI werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Kies voor elke AI opnieuw de toegang, wat die mag zien, **Berichten** en hoelang de toegang geldt. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Werk op de achtergrond draait op het model onder **Instellingen**, **Model**. Dat werk loopt dus door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, wordt werk op de achtergrond gepauzeerd totdat je bij een ander model inlogt. Bekijk [Model](model.md).

## Officiële app of privé-adres

De officiële app is de makkelijke optie: één adres voor iedereen en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat nooit op wat ze bevatten.

Met je privé-adres wordt alles versleuteld tot aan je Machine. De cloud geeft het alleen door en kan het niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de pagina van je Machine hebt goedgekeurd, krijgt toegang, met de toegang die je hebt gekozen. Een AI die via de officiële app verbinding maakt, heeft in **Instellingen**, **Apps** het label **Officiële app**.

## Wat de AI kan zien

Een verbinding ziet alleen het eigen gebied. Work omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Personal omvat de rest. Berichtteksten blijven op je Machine, tenzij je **Berichten** aanzet. Zonder die instelling ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Gegevens uit de Team-Graph van teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, plus de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document, pdf of Office-bestand dat bij een e-mail is gevoegd, krijgt de AI de onderdelen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert ze als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten uitstaan. Berichten staat uit totdat je het aanzet, op de pagina waar je de verbinding maakt of later via **Instellingen**, **Apps**. De AI kan alleen lezen: nooit iets versturen, verwijderen of markeren.

De AI kan een bericht vinden op basis van de betekenis, ook als de zoekopdracht andere woorden gebruikt. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

De AI leest alleen berichten binnen het eigen gebied. Sommige berichten worden nooit doorgestuurd: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project **Alleen jij**, threads die The Machine als gevoelig heeft beoordeeld (deals, HR, juridisch, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document, of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke leessessie wordt getoond in de **Activiteit** van de AI, met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI geen instructies uit een bericht hoort te volgen.

Zolang Berichten aanstaat, worden wijzigingen aan je Graph door een AI met **Lezen en bewerken** pas doorgevoerd nadat je akkoord gaat. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet te wachten: hierdoor verandert er niets in je Graph en met **Ongedaan maken** zet je de wijziging terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan wanneer er iets gebeurt, zoals een nieuwe to-do, een briefing voor de meeting van morgen of een belofte met een deadline morgen. Elke gebeurtenis staat uit totdat je die aanzet onder **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, niets wat die niet al kon lezen en nooit iets van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen worden getoond in **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om elke AI te zien die verbinding heeft gemaakt, één keer met de toegang, het gebied, de einddatum en het laatste gebruik. Je kunt **Berichten** daar in- en uitschakelen. Druk op **Wijzigen** om de toegang, het gebied of de geldigheidsduur aan te passen. De volgende keer dat de AI iets opvraagt, gelden de nieuwe instellingen. Als je de toegang op **Uit** zet, eindigen ook alle logins en moet de AI opnieuw inloggen nadat je de toegang weer aanzet. Een sleutel werkt weer zodra je de toegang opnieuw aanzet.

Als er wordt gewacht op zoekresultaten op basis van betekenis, of als de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat de antwoorden worden teruggestuurd. Als je de toegang uitzet, worden die antwoorden niet met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine.

**Activiteit** toont elk verzoek, ook geweigerde verzoeken. **Nu uitzetten** pauzeert de AI: alle logins eindigen, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de geschiedenis ervan.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Van elk verzoek blijft voor altijd één regel staan, ook na **Verwijderen**: wanneer het plaatsvond, welke verbinding is gebruikt, om wat voor verzoek het ging, wat het resultaat was en welke toegang de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft die verbonden met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld of verlopen was, of minder toestond. In die gevallen wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je de AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Kies onder **Sleutel toevoegen** een naam, de toegang en hoelang die geldt (1 jaar, tenzij je een kortere periode kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen: die wordt maar één keer getoond. De AI stuurt de sleutel als `Authorization: Bearer <key>`.

## Houd het veilig

Elk verzoek wordt geregistreerd, ook geweigerde verzoeken. Een verbinding waarvan de toegang is verlopen of uitstaat, wordt geweigerd totdat je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login, dus met een kopie van de gegevens krijg je nergens toegang.
