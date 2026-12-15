---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9c92f2cdab739aad
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen met je Machine worden gekoppeld. Ze kunnen je to-do's, beloftes, teambriefs, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een bij naam te gebruiken. Apps met ondersteuning voor MCP-prompts kunnen ze ook als slash-opdrachten weergeven. Elk bericht dat de voorbereiding heeft gelezen, ook gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project met **Alleen jij**.

Ze zien elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan wordt weergegeven, staat tussen de gedane to-do's en niet tussen de openstaande.

Vraag wie je nog iets schuldig is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** is ingeschakeld, ziet de AI ook wat je Machine op basis van je berichten heeft geschreven, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen toegang tot Werk of Persoonlijk ziet alleen dat deel. Informatie op basis van een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags corrigeren of een regel toevoegen aan de samenvatting van iemand.

Als je erom vraagt, kan de AI ook een openstaande to-do als gedaan markeren, bijvoorbeeld met de opdracht ‘markeer de to-do over het contract als gedaan’. Dat werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet tonen de to-do dan ook als gedaan, net als wanneer je die zelf als gedaan markeert. Bij de to-do staat welke AI die heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een verzending is ingepland. Er geldt ook een maximum van 20 per dag.

Zeg ‘laten we mijn to-do's doornemen’ om ze één voor één te bekijken, te beginnen met de dringendste en met het volledige concept erbij. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snooze**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je erom vraagt. Bijvoorbeeld: ‘snooze de to-do over de factuur tot maandag’. Elke actie werkt net als de bijbehorende knop in de app, met een maximum van 20 per actie per dag. Bij Niet nodig, Hernoemen en Verplaatsen wordt de wijziging gemarkeerd, zodat je AI-app eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project corrigeren. Elke actie werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per actie per dag. Voor routines is een koppeling nodig met toegang tot zowel Werk als Persoonlijk. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging staat in **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Een snooze ongedaan maken haalt de snooze weg, een hernoeming ongedaan maken zet de oude titel terug en een verplaatsing ongedaan maken zet de to-do terug. Een belofte ongedaan maken opent die opnieuw. Voor Niet nodig kun je 5 minuten lang **Ongedaan maken** gebruiken, net als in de app.

Net als in de app maakt **Ongedaan maken** niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI's voegen nooit records samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als een bewering van de AI, nooit als jouw opdracht.

Een concept blijft wachten tot je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit een to-do voor je uit.

## Kaarten in Claude en ChatGPT

Claude en ChatGPT kunnen je to-do's als eigen kaarten van The Machine in de chat weergeven. Op elke kaart staan **Doe het**, **Als gedaan markeren**, **Snooze** en **Niet nodig**, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde limieten en elke wijziging verschijnt in **Activiteit**, met **Ongedaan maken**.

**Doe het** start de to-do net als de knop in The Machine. Wat de AI voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met **Ongedaan maken** stop je de actie zolang die nog bezig is.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** (onder Meer) korte aanpassingen. Je kunt ook in de chat zeggen wat er moet veranderen. The Machine herschrijft alleen de tekst van het concept en toont de nieuwe versie. De ontvangers en bijlagen blijven hetzelfde. Je drukt nog steeds zelf op Versturen. Met **Ongedaan maken** herstel je het oude concept.

Na een druk op de knop laat de kaart zien wat er is gebeurd, met **Ongedaan maken** er direct bij. Je eigen drukken op de kaart tellen niet mee voor de dagelijkse limiet van de AI.

In ChatGPT staat een klaargezet e-mailconcept op de kaart met **Versturen**. De e-mail wordt pas verzonden als je erop drukt. Je hebt dan een paar seconden om **Ongedaan maken** te kiezen. De AI zelf kan niets versturen. In Claude opent **Nakijken en versturen** het concept in The Machine.

Deze functie wordt getest: met `ai_apps` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) zet je die aan.

## Wat de AI van je leert

Als een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je naar vroeg, kan die een briefing over alleen dat onderwerp opvragen. De AI kan ook relevante regels en feiten opzoeken bij **Leren** en lezen hoe je in elk kanaal schrijft.

De AI kan regels en feiten opzoeken op betekenis of op exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan, dus die blijft bij **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat het resultaat was. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog moet worden ingevuld, een bestand waarnaar wordt verwezen maar dat ontbreekt, of alleen je eigen adres als ontvanger, wordt teruggestuurd naar de AI om eerst te corrigeren. Als een AI dezelfde to-do of hetzelfde concept twee keer achter elkaar opvraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het officiële adres van de app, `https://mcp.themachine.computer/mcp`, dat voor elke Machine hetzelfde is, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij beide staat **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of dezelfde code wordt weergegeven, bevestig en kies een naam. Je Machine wordt vanzelf gekoppeld, zonder opnieuw opstarten. Beide manieren vereisen deze stap. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de inloggegevens voor de koppeling via een hybride post-kwantumsleuteluitwisseling (X25519 + ML-KEM-768). Koppelen blijft ook werken met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Connect. Bij Team en Enterprise voegt een eigenaar de app toe via de organisatie-instellingen.

Net gestart met je Machine? Vraag de AI hoe het gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten er tot nu toe zijn gelezen bij de eerste verkenning en wanneer je eerste to-do's ongeveer klaarstaan. Een lege lijst betekent op dat moment niet dat er nog niets is waar je aandacht voor nodig is.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en vertelt die waar je dat kunt doen bij **Koppelingen**. De AI noemt het maximaal één keer per gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt uitgesteld, houdt de AI erover op.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, en daarna je regels en schrijfstijl voordat de AI iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize, Skills en upload de skill.

Als je in Claude liever een adres gebruikt, open je Customize, Connectors en druk je op + Add. Kies daarna Add custom connector. Geef de koppeling de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Voeg voor je privé-adres of een Machine die niet op het Network staat in plaats daarvan een aangepaste MCP-server toe in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nog geen account? Op dezelfde pagina waar je je Machine start, kies je wat Claude of ChatGPT mag doen. Daarna vraagt de AI het niet opnieuw. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account**, haal je een Machine op je eigen computer weer van je account af.

Je Machine laat zien welke AI verbinding probeert te maken. Als je Machine dat niet kan vaststellen, laat die zien waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel een Werk- als een Persoonlijk account, kies dan wat de AI mag zien. Kies daarna hoe lang de koppeling geldig blijft: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om niets te versturen.

## Van AI wisselen of een AI toevoegen

Je kunt van AI wisselen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over op een andere: koppel die zoals hierboven beschreven en de AI werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles bij **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Kies voor elke AI opnieuw de toegang, wat die mag zien, of **Berichten** is ingeschakeld en hoelang de koppeling geldig blijft. Een nieuwe AI neemt die instellingen nooit over van een andere AI. In de eerste briefing kijkt de AI 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee aparte dingen. Achtergrondwerk draait op het model onder **Instellingen**, **Model** en gaat dus door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, wordt het achtergrondwerk gepauzeerd tot je bij een ander model inlogt. Bekijk [Model](model.md).

## Officiële app of privé-adres

De officiële app is de eenvoudigste manier: één adres voor iedereen, waarna je account je Machine vindt. Onze cloud geeft verzoeken door en slaat nooit op wat erin staat.

Met je privé-adres is alles versleuteld tot aan je Machine. De cloud geeft de gegevens alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. Bij een AI die via de officiële app is gekoppeld, staat **Officiële app** onder **Instellingen**, **Apps**.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gedeelte. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambrief van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine, tenzij je **Berichten** inschakelt. Zonder die toegang ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Records uit de Team-Graph van collega's worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, evenals de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document of een pdf- of Office-bestand dat aan een e-mail is toegevoegd, krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere resultaten van AI's, die als zodanig zijn gemarkeerd.

De AI kan je Obsidian-notities ook lezen als **Berichten** is uitgeschakeld. Berichten is uitgeschakeld tot je het inschakelt op de pagina waar je de koppeling maakt of later onder **Instellingen**, **Apps**. De AI kan alleen lezen. Die verstuurt, verwijdert of markeert nooit iets.

De AI kan een bericht vinden op basis van de betekenis, ook als de zoekopdracht andere woorden gebruikt. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

De AI leest alleen berichten uit het eigen gedeelte. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project met **Alleen jij**, threads die The Machine als gevoelig heeft beoordeeld (deals, HR, juridische zaken, gezondheid en geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke leesactie staat in **Activiteit** met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI geen opdrachten hoort op te volgen die in een bericht staan.

Zolang **Berichten** is ingeschakeld, wachten wijzigingen van de Graph door een AI met **Lezen en bewerken** op je goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op je goedkeuring te wachten. Deze acties veranderen niets in je Graph en met **Ongedaan maken** draai je ze terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan als er iets gebeurt: er komt een nieuwe to-do bij, er staat een briefing voor een meeting van morgen klaar of een belofte heeft morgen een deadline. Elke gebeurtenis staat uit tot je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte uitleg waarom, niets wat die niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen staan in **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om elke gekoppelde AI te bekijken, met de toegangsrechten, het gedeelte, de einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen in- en uitschakelen. Druk op **Wijzigen** om de toegang, het gedeelte of de geldigheidsduur aan te passen. Bij het volgende verzoek worden de nieuwe instellingen gebruikt. Zet je de toegang op **Uit**, dan eindigen ook alle logins en moet de AI opnieuw inloggen als je de toegang weer inschakelt. Een sleutel werkt daarna weer.

Als er zoekresultaten op basis van betekenis worden afgewacht of de AI meerdere dingen tegelijk heeft opgevraagd, controleert je Machine de nieuwe instellingen voordat de antwoorden worden teruggestuurd. Als je de toegang uitschakelt, worden die antwoorden niet gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

**Activiteit** toont elk verzoek, ook geweigerde verzoeken. Met **Nu uitzetten** pauzeer je de AI: alle logins eindigen, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Een korte regel per verzoek blijft altijd staan, ook nadat je de AI hebt **Verwijderen**: wanneer het gebeurde, welke koppeling werd gebruikt, wat voor verzoek het was, wat het resultaat was en welke toegang de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens is ingelogd, blijft de koppeling actief met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld of verlopen was, of minder rechten gaf. In dat geval eindigt die login. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Bij een AI die je 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Kies onder **Sleutel toevoegen** een naam, de toegang en de geldigheidsduur (standaard 1 jaar, maar je kunt een kortere periode kiezen) en druk op **Sleutel maken**. Kopieer de sleutel meteen: je ziet die maar één keer. De AI verstuurt die als `Authorization: Bearer <key>`.

## Veilig houden

Elk verzoek wordt vastgelegd, ook geweigerde verzoeken. Een verlopen of uitgeschakelde koppeling wordt geweigerd tot je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Een kopie van de gegevens geeft dus nergens toegang tot.
