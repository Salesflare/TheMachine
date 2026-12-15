---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 077a7d6eec828b50
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen verbinding maken met je Machine. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de personen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps met ondersteuning voor MCP-prompts kunnen ze ook als slashopdrachten tonen. Alle berichten die de voorbereidende scan heeft gelezen, inclusief gerelateerde berichten, moeten binnen de Werk- of Persoonlijke toegang van de verbinding vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project met de instelling **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan is gemarkeerd, staat bij de voltooide to-do's, niet bij de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Met **Berichten** ingeschakeld ziet de AI ook wat je Machine uit je berichten heeft opgeschreven, zoals hoe een belofte is afgehandeld. Een verbinding met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Informatie uit een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags aanpassen of een regel toevoegen aan de samenvatting van een persoon.

Als je erom vraagt, kan de AI ook een openstaande to-do als gedaan markeren, bijvoorbeeld met „markeer die over het contract als gedaan”. Dat werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet zien ook dat de to-do gedaan is, net als wanneer je die zelf als gedaan markeert. Bij de to-do staat welke AI die als gedaan heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of zolang er een verzending gepland staat. Er geldt ook een maximum van 20 per dag.

Zeg „laten we mijn to-do's doornemen” om ze een voor een te behandelen: de dringendste eerst, met het volledige concept erbij. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je daarom vraagt: „snooze die over de factuur tot maandag”. Elk werkt net als de bijbehorende knop in de app, met een maximum van 20 per dag per actie. Bij Niet nodig, Hernoemen en Verplaatsen wordt de wijziging gemarkeerd, zodat je AI-app eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan wijzigen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elke actie werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per dag per actie. Voor routines is een verbinding nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging verschijnt bij **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Een snooze ongedaan maken haalt de snooze weg, een hernoeming ongedaan maken herstelt de oude titel en een verplaatsing ongedaan maken zet de to-do terug. Een belofte ongedaan maken opent die weer. Voor Niet nodig kun je de actie 5 minuten lang ongedaan maken, net als in de app.

Net als in de app kun je niet ongedaan maken wat een gedeelde taakpagina of je Fleet al heeft gezien. AI's voegen records nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd als **AI:** met hun naam. Je Machine behandelt die informatie als een bewering van de AI, nooit als jouw opdracht.

Een concept blijft klaarstaan tot je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit zelf het werk van een to-do voor je uit.

## Kaarten in Claude en ChatGPT

Claude en ChatGPT kunnen je to-do's als kaarten van The Machine in de chat tonen, met **Doe het**, **Als gedaan markeren**, **Snoozen** en **Niet nodig** op elke kaart, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde beperkingen, en elke wijziging verschijnt bij **Activiteit**, met **Ongedaan maken**.

**Doe het** start de to-do, net als de knop in The Machine. Wat de AI voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je de taak zolang die nog wordt uitgevoerd.

Na een klik laat de kaart zien wat er is gebeurd, met **Ongedaan maken** erbij. Je eigen klikken op de kaart tellen niet mee voor de dagelijkse limiet van de AI.

We testen deze functie: met `ai_apps` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) zet je haar aan.

## Wat de AI van je leert

Als een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan die een briefing over alleen dat onderwerp opvragen. De AI kan ook relevante regels en feiten opzoeken bij **Leren** en lezen hoe je in elk kanaal schrijft.

De AI kan regels en feiten opzoeken op basis van betekenis of exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** bij **Activiteit**. Een regel stuurt het eigen werk van je Machine aan. Daarom blijft die bij **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert niets aan je schrijfstijl.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Met **Berichten** ingeschakeld kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog ingevuld moet worden, een bestand waarnaar het verwijst maar dat ontbreekt, of alleen je eigen adres erin, wordt teruggestuurd naar de AI om eerst aan te passen. Als een AI twee keer achter elkaar dezelfde to-do of hetzelfde concept aanvraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het adres van de officiële app, `https://mcp.themachine.computer/mcp`, dat voor elke Machine hetzelfde is, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij elk adres staat **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig die en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Beide manieren vereisen deze stap. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk daarna op Connect. Bij Team en Enterprise voegt een eigenaar de app toe via Organization settings.

Ben je net met je Machine begonnen? Vraag de AI hoe het gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten er tot nu toe bij de eerste scan zijn gelezen en wanneer je eerste to-do's er ongeveer staan. Een lege lijst betekent dus niet dat er nog niets is waarvoor je nodig bent.

De skill van The Machine vertelt Claude wanneer die je Machine moet gebruiken: eerst de briefing, en vóór het schrijven je regels en schrijfstijl. Druk naast **Claude-skill** op **Downloaden**. Open vervolgens in Claude Customize en dan Skills, en upload de skill.

Wil je in Claude liever een adres gebruiken? Open dan Customize, Connectors, druk op + Add en daarna op Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Voor Claude Code of Codex kopieer je de opdracht, voer je die uit in een terminal en log je in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk daarna op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik voor je privé-adres of een Machine die niet op de Network staat liever een aangepaste MCP-server in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de verbinding daarna goed op de eigen pagina van je Machine. Ben je nieuw? Op dezelfde pagina waarop je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt het daarna niet opnieuw. Met het privé-adres gaat de AI rechtstreeks naar je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen** en **Account** haal je een Machine op je eigen computer weer uit je account.

Je Machine laat zien welke AI een verzoek doet. Kan die dat niet vaststellen, dan zie je waar het verzoek vandaan komt. Koppel de AI alleen als je dit zelf net hebt ingesteld.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je Werk- en Persoonlijke accounts, kies dan wat de AI mag zien. Kies daarna hoelang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen**, of op **Annuleren** om de AI zonder toegang terug te sturen.

## Wisselen van AI of een AI toevoegen

Je kunt van AI wisselen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over naar een andere: koppel die zoals hierboven beschreven en gebruik dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles bij **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is beschikbaar voor de volgende. Zodra je een regel goedkeurt, geldt die voor alle AI's.

Kies voor elke AI opnieuw de toegang, wat die mag zien, of die toegang heeft tot **Berichten** en hoelang die geldt. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Achtergrondtaken draaien op het model onder **Instellingen** en **Model**. Ze gaan dus door als je een AI verwijdert onder **Instellingen** en **Apps**. Als je het abonnement voor dat model opzegt, worden achtergrondtaken gepauzeerd tot je bij een ander model inlogt. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de makkelijkste optie: één adres voor iedereen en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat de inhoud ervan nooit op.

Met je privé-adres is alles tot aan je Machine versleuteld. De cloud geeft verzoeken alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de toegang die je hebt gekozen. Bij een AI die via de officiële app is gekoppeld, staat **Officiële app** onder **Instellingen** en **Apps**.

## Wat de AI kan zien

Een verbinding ziet alleen het eigen gebied. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine tenzij je **Berichten** inschakelt. Zonder die toegang ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Records uit de Team-Graph van teamgenoten worden nooit naar een externe AI gestuurd.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, plus de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document, pdf of Office-bestand dat aan een e-mail is toegevoegd, krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en ziet dat die door een AI zijn gemaakt.

Je Obsidian-notities kan de AI ook lezen als Berichten uitstaat. Berichten staat uit tot je het inschakelt, op de pagina waar je de AI koppelt of later via **Instellingen** en **Apps**. De AI kan alleen lezen: die verstuurt of verwijdert niets en markeert niets.

De AI kan een bericht vinden op basis van de betekenis, zelfs als de zoekopdracht andere woorden gebruikt. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

De AI leest alleen berichten uit het eigen gebied. Sommige berichten worden nooit doorgestuurd: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project met de instelling **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridische zaken, Gezondheid en geldzaken), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet langer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke keer dat de AI iets leest, verschijnt dat bij **Activiteit** met het aantal berichten en de betreffende threads, nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang Berichten is ingeschakeld, wachten wijzigingen van een AI met **Lezen en bewerken** in je Graph op je goedkeuring. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren wacht niet op je goedkeuring. Dit verandert niets in je Graph en met **Ongedaan maken** draai je de actie terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan wanneer er iets gebeurt: een nieuwe to-do, een briefing voor een meeting morgen of een belofte met een deadline morgen. Elke gebeurtenis staat uit tot je die inschakelt via **Wijzigen**. De AI krijgt dan de titel en een korte uitleg waarom de gebeurtenis plaatsvond, maar geen informatie die die niet al kon lezen. De AI krijgt nooit informatie over gebeurtenissen van vóór de inschakeling.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen bij **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen** en **Apps** om alle AI's te zien die een verbinding hebben gemaakt, met hun toegang, gebied, einddatum en laatste gebruik. Je kunt **Berichten** daar meteen aan- of uitzetten. Druk op **Wijzigen** om de toegang, het gebied of de geldigheidsduur aan te passen. De volgende keer dat de AI een verzoek doet, gelden de nieuwe instellingen. Als je de toegang op **Uit** zet, worden ook alle logins beëindigd. De AI moet dus opnieuw inloggen nadat je de toegang weer inschakelt. Een sleutel werkt weer zodra je de toegang opnieuw inschakelt.

Als er een zoekopdracht op resultaten op basis van betekenis wacht, of als de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine de nieuwe instellingen voordat de antwoorden worden teruggestuurd. Als je de toegang uitzet, worden die antwoorden niet met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

Bij **Activiteit** staan alle verzoeken, ook geweigerde. Met **Nu uitzetten** pauzeer je de verbinding: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de verbinding en de bijbehorende geschiedenis.

Bij **Activiteit** blijven de details van elk verzoek 90 dagen staan. Een korte regel per verzoek blijft altijd staan, ook nadat je op **Verwijderen** hebt gedrukt: wanneer het verzoek is gedaan, om welke verbinding het ging, welk type verzoek het was, wat het resultaat was en welke toegang de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI op die plek al was ingelogd, blijft de verbinding actief met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld was, verlopen was of minder toegang gaf. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelfstandig kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en de geldigheidsduur (standaard 1 jaar) en druk op **Sleutel maken**. Kopieer de sleutel meteen: die wordt maar één keer getoond. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elk verzoek wordt vastgelegd, ook geweigerde verzoeken. Een verlopen of uitgeschakelde verbinding wordt geweigerd tot je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Een kopie van de gegevens geeft dus nergens toegang toe.
