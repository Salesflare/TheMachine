---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do's toevoegen, snoozen of als gedaan markeren en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: d486f1023aaa4903
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen verbinding maken met je Machine. Ze kunnen je to-do's, beloftes, teambriefs, actieve skills en de personen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slashopdrachten tonen. Elk bericht dat tijdens de voorbereiding is gelezen, ook gerelateerde berichten, moet binnen de Work- of Personal-toegang van de verbinding vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project met de status **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan wordt weergegeven, staat bij de afgeronde to-do's en niet bij de openstaande.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags corrigeren of een regel toevoegen aan de samenvatting van iemand.

De AI kan ook een openstaande to-do als gedaan markeren als je dat vraagt, bijvoorbeeld: "markeer die over het contract als gedaan". Dit werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet zien dan ook dat de to-do gedaan is, net als wanneer je die zelf als gedaan markeert. Op de to-do staat welke AI die als gedaan heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of terwijl er een verzending gepland staat. Er geldt een maximum van 20 per dag.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Work en Personal, als je daarom vraagt: "snooze die over de factuur tot maandag". Elk werkt net als de bijbehorende knop in de app, met een maximum van 20 per dag. Wijzigingen met **Niet nodig**, **Hernoemen** en **Verplaatsen** worden gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan wijzigen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elk werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per dag. Voor routines is een verbinding nodig die zowel Work als Personal kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging staat in **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Een snooze ongedaan maken haalt de to-do uit de snooze, een hernoeming ongedaan maken herstelt de oude titel en een verplaatsing ongedaan maken zet de to-do terug. Een belofte ongedaan maken, opent die opnieuw. Voor **Niet nodig** kun je de wijziging 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt **Ongedaan maken** niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI's voegen records nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt dit als hun bewering, nooit als jouw instructie.

Een concept blijft staan totdat je het zelf leest en op **Versturen** drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit het werk van een to-do voor je uit.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes die binnenkort aflopen en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft.

De AI kan regels en feiten opzoeken op betekenis of exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat besluit. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het eigen werk van je Machine aan. Daarom blijft die in **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat het resultaat was. Als **Berichten** aanstaat, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog moet worden ingevuld, een bestand waarnaar wordt verwezen maar dat ontbreekt, of alleen je eigen adres, wordt eerst teruggestuurd naar de AI om aan te passen. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het officiële appadres, dat voor elke Machine hetzelfde is, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, elk met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend: controleer of dezelfde code erop staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met behulp van een hybride postkwantumsleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna automatisch het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op **Koppelen**. In Team- en Enterprise-abonnementen voegt een eigenaar de app toe via de organisatie-instellingen.

Ben je net met je Machine begonnen? Vraag de AI hoe het gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten er tot nu toe zijn gelezen bij de eerste keer kijken en wanneer je eerste to-do's ongeveer klaarstaan. Een lege lijst betekent dan niet dat er nog niets is waarvoor je nodig bent.

De skill van The Machine vertelt Claude wanneer de Machine moet worden gebruikt: eerst de briefing, en je regels en schrijfstijl voordat de AI iets opstelt. Druk naast **Claude-skill** op **Downloaden** en open in Claude **Customize**, **Skills** en upload de skill.

Wil je in Claude liever een adres gebruiken? Open **Customize**, **Connectors**, druk op **+ Add** en daarna op **Add custom connector**. Geef de verbinding de naam The Machine, plak het adres, druk op **Continue** en daarna op **Add**.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op **Install plugin**. In Business- en Enterprise-abonnementen moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Voeg voor je privé-adres of een Machine die niet op het Network staat een aangepaste MCP-server toe in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op **Add custom MCP server**. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op **Create as a plugin**. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je account van The Machine. Kies deze Machine als je er meer dan één hebt en keur de koppeling goed op de eigen pagina van je Machine. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** haal je een Machine op je eigen computer weer uit je account.

Je Machine laat zien welke AI verbinding probeert te maken. Als dat niet duidelijk is, laat de Machine zien waar het verzoek vandaan komt: koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je zowel Work- als Personal-accounts hebt, kies je wat de AI mag zien. Kies daarna hoelang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar**. Druk op **Koppelen**, of op **Annuleren** om de AI zonder toegang terug te sturen.

## Van AI wisselen of er een toevoegen

Je kunt van AI veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over naar een andere: koppel die zoals hierboven beschreven en de AI werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Kies voor elke AI opnieuw de toegang, wat die mag zien, **Berichten** en hoelang de toegang geldt. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee aparte dingen. Werk op de achtergrond draait op het model onder **Instellingen**, **Model**, dus dat gaat door wanneer je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, wordt achtergrondwerk gepauzeerd totdat je bij een ander model inlogt. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de makkelijkste manier: iedereen gebruikt hetzelfde adres en je account vindt je Machine. Onze cloud stuurt verzoeken door en slaat nooit op wat ze bevatten.

Met je privé-adres is alles versleuteld tot aan je Machine. De cloud stuurt de gegevens alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de pagina ervan hebt goedgekeurd, krijgt toegang, met de toegang die je hebt gekozen. In **Instellingen**, **Apps** staat bij een AI die via de officiële app is gekoppeld **Officiële app**.

## Wat de AI kan zien

Een verbinding ziet alleen gegevens uit het eigen gebied. Work omvat de to-do's en beloftes uit je werkaccounts, mensen en bedrijven op het werk, projecten en de teambrief van je Werk-Fleet. Personal omvat de rest. Berichtteksten blijven op je Machine staan, tenzij je **Berichten** aanzet. Zonder deze instelling ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Records van Team Graph van teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI zoeken in en lezen uit je e-mail, Slack, WhatsApp en andere chats, en in de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document of een pdf- of Office-bestand dat aan een e-mail is toegevoegd, krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere resultaten van AI's en markeert ze als zodanig.

De AI kan je Obsidian-notities ook lezen als **Berichten** uitstaat. **Berichten** staat uit totdat je het aanzet op de pagina waar je de AI koppelt of later via **Instellingen**, **Apps**. De AI kan alleen lezen: berichten worden nooit verstuurd of verwijderd en niets wordt gemarkeerd.

De AI kan een bericht vinden op basis van de betekenis, ook als de zoekopdracht andere woorden gebruikt. De AI zoekt op trefwoorden als zoeken op betekenis niet beschikbaar is of te lang duurt.

De AI leest alleen berichten uit het eigen gebied. Bepaalde berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project met de status **Alleen jij**, threads die The Machine als gevoelig heeft beoordeeld (deals, HR, juridisch, gezondheid en geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet langer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke keer dat de AI iets leest, wordt dit in **Activiteit** weergegeven met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang **Berichten** aanstaat, wachten wijzigingen die een AI met **Lezen en bewerken** in Graph aanbrengt op je goedkeuring. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren wacht niet op je goedkeuring: dit verandert niets in je Graph en met **Ongedaan maken** draai je de wijziging terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT uit zichzelf aan de slag wanneer er iets gebeurt: er komt een nieuwe to-do binnen, er wordt een meetingbriefing voor morgen gemaakt of er loopt morgen een belofte af. Elke gebeurtenis staat uit totdat je die aanzet via **Wijzigen**. De AI krijgt dan de titel en een korte uitleg waarom, maar niets wat die niet al kon lezen, en nooit gegevens van vóór dat moment.

De AI kan nog steeds niets versturen en wijzigingen worden weergegeven in **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om alle AI's te zien die verbinding hebben gemaakt. Elke AI staat er één keer, met de toegang, het gebied, de einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen aan- en uitzetten. Druk op **Wijzigen** om de toegang, het gebied of de geldigheidsduur aan te passen. De volgende keer dat de AI verbinding maakt, gelden de nieuwe instellingen. Met toegang **Uit** worden ook alle logins beëindigd, dus moet de AI opnieuw inloggen nadat je de toegang weer aanzet. Een sleutel werkt weer zodra de toegang aanstaat.

Als een zoekopdracht nog op resultaten op basis van betekenis wacht, of als de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine de nieuwe instellingen voordat de antwoorden worden teruggestuurd. Als je de toegang uitzet, worden die antwoorden niet met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

**Activiteit** bevat elk verzoek, ook geweigerde verzoeken. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de geschiedenis ervan.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Een korte regel per verzoek blijft altijd staan, ook na **Verwijderen**: wanneer het gebeurde, om welke verbinding het ging, wat voor verzoek het was, het resultaat en welke toegang de AI had. Er staat niets in over wat de AI heeft gelezen of geschreven.

Wanneer je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft die ingelogd met de nieuwe toegang, tenzij de eerdere toegang uit stond, verlopen was of minder toestond. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelfstandig kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en hoelang die geldt en druk op **Sleutel maken**. Kopieer de sleutel meteen: je ziet die maar één keer. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elk verzoek wordt vastgelegd, ook geweigerde verzoeken. Een verbinding waarvan de toegang is verlopen of uitstaat, wordt geweigerd totdat je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login, dus met een kopie van de gegevens kun je niets openen.
