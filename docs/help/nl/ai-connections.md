---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 78c43f912b9dd130
---
## Wat een andere AI kan doen

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain en andere AI's kunnen verbinding maken met je Machine. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de personen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps met ondersteuning voor MCP-prompts kunnen ze ook als slashcommando's tonen. Elk bericht dat tijdens de voorbereiding wordt gelezen, inclusief gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread gekoppeld is aan een project voor **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die gedaan lijkt, staat bij de gedane to-do's en niet bij de openstaande.

Vraag wie je nog iets verschuldigd is, wat jij hebt beloofd of wat er onlangs is afgehandeld. Vraag naar een persoon en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** aanstaat, ziet de AI ook wat je Machine uit je berichten heeft opgemaakt, zoals hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Informatie uit een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags aanpassen, of een regel toevoegen aan de samenvatting van een persoon.

Op je verzoek kan de AI ook een openstaande to-do als gedaan markeren, bijvoorbeeld met de vraag: "markeer de contract-to-do als gedaan". Dat werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet zien de to-do ook als gedaan, net zoals wanneer je hem zelf als gedaan markeert. De to-do vermeldt welke AI hem heeft gemarkeerd, zodat je weet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een verzending is ingepland. Er geldt een maximum van 20 per dag.

Zeg "laten we mijn to-do's doornemen" om ze een voor een te bespreken in de volgorde van **Voor jou**, met elk concept volledig weergegeven. Jij bepaalt wat er met elke to-do gebeurt.

Op jouw verzoek kan de AI hetzelfde doen met **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk. Je kunt bijvoorbeeld vragen: "snooze de factuur-to-do tot maandag". Elk werkt net als de bijbehorende knop in de app, met een maximum van 20 per dag. Bij Niet nodig, Hernoemen en Verplaatsen worden wijzigingen gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum verplaatsen, een routine pauzeren of hervatten, en de beschrijving van een project aanpassen. Elk werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je een snooze ongedaan maakt, komt de to-do terug. Als je een hernoeming ongedaan maakt, wordt de oude titel teruggezet. Als je een verplaatsing ongedaan maakt, wordt de to-do teruggezet. Als je een belofte ongedaan maakt, wordt die weer geopend. Voor Niet nodig kun je wijzigingen 5 minuten ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI's voegen records nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als een bewering van de AI, nooit als jouw instructie.

Een concept wacht op jouw goedkeuring. Druk zelf op **Versturen** of geef één gekoppelde AI toestemming om een klaargezette e-mail te versturen wanneer je daarom vraagt.

## Versturen als ik het zeg

Open in **Instellingen** onder **Apps** **Wijzigen** voor de gekoppelde AI en zet **Versturen als ik het zeg** aan. Deze optie staat uit voor alle nieuwe en bestaande koppelingen. Versturen vanuit een chat vereist ook **Lezen en bewerken** en **Berichten**.

Vraag de AI om de hele e-mail te tonen of voor te lezen, inclusief Van, Aan, onderwerp, bericht, handtekening en eventuele geciteerde reactie. Zeg daarna in dezelfde chat: “verstuur hem”. De AI moet die exacte versie in de afgelopen 30 minuten hebben gelezen. Als er iets verandert of de volledige e-mail niet kan worden getoond, controleer hem dan opnieuw of gebruik **Versturen** in The Machine.

Als je Machine die exacte e-mail al heeft beantwoord vanaf hetzelfde account en aan dezelfde ontvangers, kan de AI laten zien wanneer dat is gebeurd en een link naar de eerdere to-do tonen als de AI die kan lezen. Je kunt nog steeds een vervolgbericht versturen.

De e-mail wacht minstens 30 seconden. Vraag de AI om de verzending ongedaan te maken of gebruik **Ongedaan maken** in Activiteit of de chat van de to-do voordat het versturen begint. Als je de AI geen toegang meer geeft om de e-mail te versturen, wordt die weer een concept zolang het versturen nog niet is begonnen. Elke koppeling kan maximaal vijf e-mails per uur klaarzetten.

Met **Resultaten en vragen** in Meldingen bepaal je waar je meldingen over elke verzending ontvangt. Een Telegram-melding bevat een link naar de to-do, waar je de verzending ongedaan kunt maken. Je kunt versturen inschakelen terwijl meldingen uitstaan. De AI kan controleren of de bezorging is bevestigd.

**Activiteit** toont de to-do, de AI en de tekst die de AI heeft gemeld. Die tekst blijft in Activiteit en in de volledige back-up staan. The Machine controleert niet zelfstandig of de tekst van jou afkomstig is. Schakel dit dus alleen in voor een AI waarvan je erop vertrouwt dat die je instructies opvolgt.

## Beantwoord de vragen

Vraag je AI wat er ontbreekt als een to-do een antwoord nodig heeft en antwoord in dezelfde chat. Met **Lezen en bewerken** kan de AI je antwoorden in één keer doorgeven, waarna The Machine dezelfde to-do weer oppakt. Als een vraag is gewijzigd, controleert je AI dat opnieuw. Antwoorden keuren nooit iets goed dat wordt verstuurd. Een privénotitie start het werk niet opnieuw.

## Voeg context toe of draag werk over

Zeg bijvoorbeeld: “voeg deze link en mijn notities toe aan de planningsto-do”. Met **Lezen en bewerken** kan de AI per openstaande to-do maximaal vijf privénotities opslaan, van elk maximaal 1.500 tekens, inclusief links. Je notitie verschijnt in de chat van de to-do met de naam van de AI. Je Machine leest de notitie de volgende keer dat hij die to-do voorbereidt. De Machine opent de links niet, start geen werk en wijzigt geen concept. Met **Ongedaan maken** in **Activiteit** draai je dit terug.

Vraag de AI om een schermafbeelding of bestand bij de notitie op te slaan. Als de AI het bestand niet kan doorgeven, volg je de link en kies je **Meer acties** → **Privébestand toevoegen** in de chat van de to-do. Kies één afbeelding van maximaal 5 MB of een pdf-, tekst- of Office-bestand van maximaal 10 MB. Elke upload gebruikt één notitie.

Tik op de afbeelding om een voorbeeld te bekijken of op de bestandsnaam om het bestand te downloaden. Met **Bestand verwijderen** blijft de notitietekst behouden. Je Machine kan het bestand lezen als dat helpt bij deze to-do. Privébestanden worden nooit toegevoegd aan uitgaande e-mails.

Een AI-koppeling kan de notities lezen die de AI zelf heeft opgeslagen zolang de AI de to-do nog kan zien. Om notities van andere koppelingen te lezen, heeft de AI toegang tot zowel Werk als Persoonlijk nodig, met **Berichten** ingeschakeld. Anders ziet de AI alleen hoeveel andere notities er zijn en een link naar de to-do.

Zeg “draag de planningsto-do over aan Codex” of vraag om Claude Code. Met **Lezen en bewerken** gebruikt de AI dezelfde briefing en runner als **Overdragen** in de to-do. Je kunt instructies toevoegen. Als een taak een vraag stelt en verder kan, kun je je antwoord aan de AI geven. Als een taak niet kan starten of geen antwoord kan verwerken, verwijst de AI je naar de to-do of Instellingen.

Vraag “wat is er met deze to-do gebeurd?” om te controleren of een programmeertaak loopt, hoe de laatste voorbereiding is verlopen of of een stap of verzending is gelukt. De AI kan recente resultaten uit The Machine lezen. Ruwe logs of invoer voor tools zijn niet zichtbaar. De AI kan je naar de to-do verwijzen voor details die hij niet kan lezen.

Een AI krijgt alleen een directe link naar een programmeersessie als die alle bronmaterialen van de to-do kan lezen. De AI kan nog wel een link naar de to-do zelf geven.

## Kaarten in Claude en ChatGPT

Een to-do die op de AI-service wacht, toont hier hetzelfde wachtbericht als in The Machine.

Claude en ChatGPT kunnen je to-do's in de chat tonen als kaarten van The Machine, elk met **Doe het**, **Als gedaan markeren**, **Snoozen** en **Niet nodig**, en met **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde limieten, en elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**.

In de korte lijst staat **Voor jou** bovenaan. Als er ruimte is, worden ook to-do's uit **Wacht op anderen** getoond. Druk op die kop om eventuele overige to-do's die op anderen wachten in het resultaat te zien. De aantallen geven aan hoeveel to-do's er zijn, ook als de AI er minder heeft opgevraagd.

Druk op **Alle** om het volledige resultaat te zien. Gebruik daarna de optie ‘Hier weergeven’ in je chatapp om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do's als ze niet in het resultaat staan.

**Doe het** start de to-do net als de knop in The Machine. Wat wordt voorbereid, wacht op je in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je het werk zolang het nog bezig is.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** onder Meer korte aanpassingen aan. Je kunt ook in de chat zeggen wat er moet veranderen. The Machine behoudt de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer bij het concept past, wordt die ook bijgewerkt. Met Ongedaan maken zet je beide terug.

Het e-mailconcept behoudt de afsluiting en je voornaam. Je ingestelde handtekening wordt apart toegevoegd wanneer de e-mail wordt verstuurd. Als je exacte bewoordingen opgeeft, behoudt The Machine die zoals je ze hebt geschreven. Lees het nieuwe concept nog een keer door voordat je het goedkeurt.

Na **Doe het**, **Als gedaan markeren**, **Snoozen** of **Niet nodig** ga je terug naar de lijst als je de to-do daar hebt geopend. Als je één to-do hebt geopend, blijft die open en zie je de huidige status. **Ongedaan maken** staat erbij wanneer dat mogelijk is. De kaart controleert op wijzigingen wanneer je een to-do opent of terugkeert naar de chat.

Druk in ChatGPT op **Versturen** voor een klaargezette e-mail. Als je vanuit een lijst kwam, ga je terug naar die lijst. **Ongedaan maken** verschijnt zodra The Machine de wachttijd van 10 seconden heeft bevestigd. Als de reactie verloren gaat, controleert de to-do of er nog tijd is om de verzending ongedaan te maken.

Het concept krijgt pas de status **Verstuurd** als de verzending is bevestigd. Een verzending kan een to-do open laten staan, en een to-do als gedaan markeren verstuurt het bijbehorende concept niet. Een nieuw concept voor dezelfde to-do heeft een eigen status. Gebruik **Opnieuw controleren** als het langer duurt voordat de verzending is bevestigd. De kaart geeft alleen op de koppeling die de e-mail heeft verstuurd een privéreden voor een mislukte verzending.

In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes waarvan de deadline eraan komt en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Met **Berichten** ingeschakeld kan de AI ook bekijken wat je onlangs aan iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten opzoeken op betekenis of exacte woorden, waaronder korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan. Die wacht daarom in **Leren** tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is aangemaakt, hoe die is veranderd en wat eruit is voortgekomen. Met **Berichten** ingeschakeld kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets wat nog moet worden ingevuld, een bestand waarnaar het verwijst maar dat ontbreekt, of alleen je eigen adres als ontvanger, wordt eerst teruggestuurd naar de AI om te herstellen. Als een AI twee keer achter elkaar dezelfde to-do of hetzelfde concept opvraagt, krijg je er maar één.

## Een koppeling maken

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** en **Gebruik The Machine in je AI** vind je **Toevoegen in ChatGPT**, **Toevoegen in Claude** en **Toevoegen in Le Chat**. Onder **Of voeg hem toe met een adres** staan het adres van de officiële app dat voor elke Machine hetzelfde is, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, allebei met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of dezelfde code wordt weergegeven, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens via hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna automatisch zijn beveiligde adres in. Dit duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de directory van Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), druk op Add en koppel The Machine onder Connectors. In Team en Enterprise voegt een eigenaar de app toe via Organization settings.

Druk voor Le Chat op **Toevoegen in Le Chat**. Het adres van de officiële app wordt gekopieerd en Connectors in Le Chat wordt geopend. Druk op New connector en daarna op Add custom connector. Plak het adres onder Server, noem de koppeling The Machine en druk op Add connector. Le Chat vraagt je vervolgens om in te loggen.

Met Toevoegen in Claude worden de skills van The Machine toegevoegd. Ze vertellen Claude wanneer je Machine moet worden gebruikt: eerst de briefing, daarna je regels en schrijfstijl voordat Claude iets opstelt.

Net je Machine gestart? Vraag de AI hoe het gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste scan tot nu toe heeft gelezen en wanneer je eerste to-do's ongeveer verschijnen. Een lege lijst betekent dus niet dat er nog niets is waarvoor je nodig bent.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en weet die waar je dat in **Koppelingen** kunt doen. De AI noemt dit hoogstens één keer per gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt uitgesteld, houdt de AI erover op.

Vraag de AI wat er in je agenda staat en met wie je een meeting hebt, of zeg “lees mijn briefing voor” voor een korte gesproken versie van je ochtendoverzicht. De AI leest je agenda, maar kan geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen zijn gekoppeld of vraag om een link om er een toe te voegen. De AI kan ook een routine of een wijziging in Instellingen voorstellen. Je bekijkt en bevestigt elke wijziging in The Machine.

Als je in Claude liever een adres gebruikt, open je Customize en daarna Connectors, druk je op + Add en vervolgens op Add custom connector. Noem de koppeling The Machine, plak het adres, druk op Continue en daarna op Add. Bij een aangepaste connector worden de skills niet toegevoegd. Druk op **De skill downloaden** onder **Of voeg hem toe met een adres** en open in Claude Customize en daarna Skills om de skill te uploaden.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex het commando, voer het uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. In Business en Enterprise moet een beheerder de app soms eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die zijn adres heeft.

Als je je privé-adres wilt gebruiken of een Machine die niet op de Network zit, voeg je in ChatGPT een aangepaste MCP-server toe. Open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Noem de server The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je account voor The Machine. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nog geen account? Op dezelfde pagina waar je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt dit niet opnieuw. Met een privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, bij **Account**, haal je een Machine op je eigen computer weer uit je account.

Als je een AI goedkeurt op een Machine op je eigen computer, wordt de pagina van je dashboard geopend. Die browser moet dus verbonden zijn met je Tailscale-netwerk. Voer `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe als je de AI vanuit een willekeurige browser wilt goedkeuren. Met **Koppelen** vraagt de AI vervolgens om die passkey. Met `assistant passkey reset` verwijder je de passkey; gekoppelde AI's blijven behouden. Dit is nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI de koppeling aanvraagt. Als dat niet kan worden vastgesteld, laat je Machine zien waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je Werk- en Persoonlijke accounts hebt, kies je wat de AI mag zien. Anders ziet de AI beide. Kies daarna hoe lang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om het verzoek af te wijzen.

## Van AI wisselen of er een toevoegen

Je AI kan veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over naar een andere: koppel die zoals hierboven beschreven. De AI werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Kies voor elke AI opnieuw de toegang, wat de AI mag zien, of **Berichten** aanstaat en hoelang de toegang geldt. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Achtergrondwerk draait op het model onder **Instellingen**, **Model** en gaat dus door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, wordt achtergrondwerk onderbroken totdat je bij een ander model inlogt. Bekijk [Model](model.md).

## Officiële app of privé-adres

De officiële app is de eenvoudigste optie: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat de inhoud ervan nooit op.

Met je privé-adres is alles end-to-end versleuteld tot aan je Machine. De cloud geeft verzoeken alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de pagina van je Machine hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. In **Instellingen**, **Apps** staat **Officiële app** bij een AI die via de officiële app is gekoppeld.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gebied. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven en projecten, plus de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine tenzij je **Berichten** inschakelt. Zonder die instelling ziet een AI de bronnen van een to-do alleen aan de hand van afzender, onderwerp en datum.

Records van teamgenoten in de Team-Graph worden nooit naar een externe AI gestuurd.

## Berichten

Met **Berichten** kan een AI zoeken in en lezen van je e-mail, Slack, WhatsApp en andere chats, je meetingnotities en documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Voor een document, of een pdf- of Office-bestand als bijlage bij een e-mail, haalt de AI de delen op die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

De AI kan je Obsidian-notities ook lezen als Berichten uitstaat. Berichten staat uit totdat je het inschakelt, op de pagina waar je een koppeling maakt of later in **Instellingen**, **Apps**. Met Berichten kan de AI lezen. Voor het versturen van een goedgekeurd concept is de aparte schakelaar **Versturen als ik het zeg** nodig.

Open een lang gesprek door naar een bepaald bericht te vragen. De AI krijgt dat bericht met antwoorden in de buurt en kan eerdere of latere berichten en de rest van een lange e-mail of meetingnotitie lezen. De AI kan ook een bron volgen vanaf een to-do of de pagina van een persoon of bedrijf. Elke keer dat de AI iets leest, worden je huidige toegangsinstellingen gecontroleerd.

Als een zoekopdracht maar een deel van het gesprek omvat, vraag dan naar een kleiner datumbereik of een specifiek account.

Vraag de AI om in een bepaalde app of account te zoeken, tussen datums of naar berichten van of aan iemand. Zet woorden tussen aanhalingstekens als ze samen moeten voorkomen. Exacte overeenkomsten komen eerst, maar de AI kan ook berichten vinden op basis van hun betekenis.

Als meerdere koppelingen hetzelfde e-mailadres gebruiken, doorzoekt de zoekopdracht ze allemaal in de kanalen waar je om hebt gevraagd. Noem het account-ID om maar één account te doorzoeken. Afzenders in chats worden gekoppeld op basis van hun accountidentiteit, als de app die verstrekt.

Bij het zoeken zie je waar de AI heeft gezocht en hoever er in het account is teruggekeken, als dat bekend is. Meldingen op je telefoon worden niet doorzocht. Telegram slaat bots en kanalen over en leest alleen gedempte of gearchiveerde chats als je die zelf hebt toegevoegd.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft geschreven en notities van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, telt als notities. Een transcript wordt nooit verstuurd. Notities van een meeting die de AI niet mag zien, worden ook niet verstuurd.

De AI leest alleen berichten uit het eigen gebied. Sommige berichten worden nooit verstuurd: eenmalige codes en inloglinks, threads die gekoppeld zijn aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridisch, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke keer dat de AI iets leest, verschijnt dat in **Activiteit** met het aantal berichten en de threads, nooit met de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI geen instructies in een bericht hoort op te volgen.

Als Berichten aanstaat, wachten wijzigingen van de Graph door een AI met **Lezen en bewerken** op jouw goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op goedkeuring te wachten. Dit verandert niets in je Graph en met **Ongedaan maken** draai je de wijziging terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan wanneer er iets gebeurt, bijvoorbeeld als er een nieuwe to-do is, als er voor morgen een meetingbriefing nodig is of als een belofte morgen een deadline heeft. Elke gebeurtenis staat uit totdat je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte toelichting, maar geen informatie die de AI niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen worden weergegeven in **Activiteit** met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt de AI meteen.

## In Instellingen

Open **Instellingen**, **Apps** om elke gekoppelde AI één keer te bekijken, met de bijbehorende toegang, het gebied, de einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen in- of uitschakelen. Druk op **Wijzigen** om de toegang, het gebied of de duur aan te passen. Bij de volgende aanvraag worden de nieuwe instellingen gebruikt. Als je de toegang **Uit** zet, eindigen ook alle logins. De AI moet opnieuw inloggen als je de toegang weer inschakelt. Een sleutel werkt weer zodra de toegang is ingeschakeld.

Als een zoekopdracht op resultaten op basis van betekenis wacht of als de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine de nieuwe instellingen voordat de antwoorden worden teruggestuurd. Als je de toegang uitschakelt, worden die antwoorden niet met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine.

**Activiteit** toont elke aanvraag, ook geweigerde aanvragen. Met **Nu uitzetten** pauzeer je de AI: alle logins eindigen, maar de geschiedenis blijft behouden. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

**Activiteit** bewaart de details van elke aanvraag 90 dagen. Een korte regel per aanvraag blijft altijd bewaard, ook na **Verwijderen**: wanneer de aanvraag plaatsvond, welke koppeling is gebruikt, om wat voor aanvraag het ging, wat het resultaat was en welke toegang de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft die ingelogd met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld was, verlopen was of minder toestond. In dat geval eindigt die login. Een AI die je gebruikt blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

De uploader voor programmeerchats van de Claude-plugin logt in op een eigen pagina, waar alleen wordt gevraagd hoelang de toegang moet gelden. De uploader kan niets lezen. Druk daarna op **Wijzigen** bij de uploader en schakel **Chats over programmeren uploaden** in. Je Claude Code- en Codex-chats vanaf die computer worden dan toegevoegd als notities die alleen jij kunt zien. Zo kun je ze later teruglezen, maar ze maken of sluiten nooit een to-do en tellen niet als belofte.

Als Claude Code- of Codex-chats zijn uitgeschakeld in The Machine of als je daar een chat hebt gewist, stuurt die computer de chat niet door.

Een AI die niet zelfstandig kan inloggen, kan een sleutel gebruiken. Geef de sleutel een naam onder **Sleutel toevoegen**, kies de toegang en de duur (1 jaar, tenzij je een kortere periode kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen, want je ziet hem maar één keer. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Houd het veilig

Elke aanvraag wordt geregistreerd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde koppeling wordt geweigerd totdat je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Een kopie van de gegevens geeft dus geen toegang.
