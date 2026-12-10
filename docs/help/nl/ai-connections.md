---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 2c7ef6b8baeb9ee2
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen verbinding maken met je Machine. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de personen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slashcommando's tonen. Elk bericht dat de voorbereiding heeft gelezen, inclusief gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de verbinding vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een reactie is privé als de thread is gekoppeld aan een project met **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan wordt weergegeven, staat bij de afgeronde to-do's en niet bij de openstaande.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags corrigeren, of een regel toevoegen aan iemands samenvatting.

De AI kan ook een openstaande to-do als gedaan markeren als je daarom vraagt, bijvoorbeeld: "markeer de contract-to-do als gedaan". Dat werkt net als **Als gedaan markeren** in de app: op een gedeelde taakpagina en in je Fleet staat de to-do dan ook als gedaan, net zoals wanneer je die zelf als gedaan markeert. Bij de to-do staat welke AI die als gedaan heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren zolang je Machine eraan werkt of als er een verzending gepland staat. Er geldt een maximum van 20 per dag.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je daarom vraagt, bijvoorbeeld: "snooze de factuur-to-do tot maandag". Elk werkt net als de bijbehorende knop in de app, met een maximum van 20 per dag. Niet nodig, Hernoemen en Verplaatsen worden als wijzigingen gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project corrigeren. Elk werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per dag. Voor routines is een verbinding nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging staat bij **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je een snooze ongedaan maakt, komt de to-do terug. Als je een naamswijziging ongedaan maakt, wordt de oude titel hersteld. Als je een verplaatsing ongedaan maakt, wordt de to-do teruggezet. Als je een belofte ongedaan maakt, wordt die weer geopend. Bij Niet nodig kun je een wijziging 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. AI's voegen records nooit samen, verwijderen ze nooit en delen ze nooit. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als hun bewering, nooit als jouw instructie.

Een concept blijft klaarstaan totdat je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit een to-do voor je uit.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, welke beloftes binnenkort hun deadline bereiken en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je om hebt gevraagd, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook lezen wat **Leren** bevat: je regels, algemene feiten en hoe je in elk kanaal schrijft. Zo schrijft de AI zoals jij.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** bij **Activiteit**. Een regel stuurt het werk van je Machine zelf aan, dus die blijft bij **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is gekomen. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog moet worden ingevuld, een bestand waarnaar het verwijst maar dat ontbreekt, of alleen je eigen adres wordt eerst teruggestuurd naar de AI om te corrigeren. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen**, **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij elk adres staat **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt vanzelf gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens via een hybride post-quantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Connect. Bij Team en Enterprise voegt een eigenaar de app toe via de instellingen van de organisatie.

De skill van The Machine vertelt Claude wanneer die je Machine moet gebruiken: eerst de briefing, daarna je regels en schrijfstijl, voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize, Skills en upload de skill.

Als je in plaats daarvan een adres in Claude wilt gebruiken, open je Customize, Connectors, druk je op + Add en daarna op Add custom connector. Geef de verbinding de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik voor je privé-adres of een Machine die niet op het Network zit in plaats daarvan een aangepaste MCP-server in ChatGPT. Open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de verbinding daarna goed op de eigen pagina van je Machine. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken met `/mcp` erachter. Met **Deze Machine ontkoppelen**, onderaan **Instellingen**, **Account**, haal je een Machine op je eigen computer weer uit je account.

Je Machine laat zien welke AI verbinding probeert te maken. Als dat niet duidelijk is, laat hij zien waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je zowel een Werk- als een Persoonlijk account hebt, kies je wat de AI mag zien. Kies daarna hoe lang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar**. Druk op **Koppelen**, of op **Annuleren** om de AI zonder toegang terug te sturen.

## Officiële app of privé-adres

De officiële app is de makkelijke optie: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat nooit op wat erin staat.

Met je privé-adres is alles versleuteld tot aan je Machine. De cloud geeft het alleen door en kan het niet lezen.

Hoe dan ook, je Machine beslist. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. Bij een AI die via de officiële app is gekoppeld, staat **Officiële app** bij **Instellingen**, **Apps**.

## Wat de AI kan zien

Een verbinding ziet alleen het eigen gebied. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichttekst blijft op je Machine, tenzij je **Berichten** inschakelt. Zonder die toegang ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Records uit de Team-Graph van teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen. De functie staat uit totdat je die inschakelt, op de pagina waar je de AI koppelt of later bij **Instellingen**, **Apps**. De AI kan alleen lezen: die verstuurt, verwijdert of markeert nooit iets.

De AI leest alleen berichten uit het eigen gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project met **Alleen jij**, threads die The Machine als gevoelig heeft ingeschat (deals, HR, juridische zaken, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten.

Elke keer dat de AI iets leest, staat dat bij **Activiteit**, met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door met de markering dat het om gegevens gaat, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang Berichten is ingeschakeld, wachten wijzigingen in de Graph van een AI met **Lezen en bewerken** op je goedkeuring. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet te wachten: dit verandert niets in je Graph en met **Ongedaan maken** draai je de wijziging terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan wanneer er iets gebeurt, bijvoorbeeld als er een nieuwe to-do is, als er voor morgen een meetingbriefing klaarstaat of als een belofte morgen de deadline bereikt. Elke gebeurtenis staat uit totdat je die inschakelt bij **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat die niet al kon lezen en nooit iets van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen staan bij **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om alle AI's te zien die ooit verbinding hebben gemaakt, met hun toegang, gebied, einddatum en laatste gebruik. Je kunt **Berichten** daar meteen aan- en uitzetten. Druk op **Wijzigen** om de toegang, het gebied of de geldigheidsduur aan te passen. Het volgende verzoek gebruikt de nieuwe instellingen. Als je toegang op **Uit** zet, worden ook alle inlogsessies beëindigd. De AI moet dus opnieuw inloggen als je de toegang weer inschakelt. Een sleutel werkt weer zodra de toegang opnieuw is ingeschakeld.

Bij **Activiteit** staan alle verzoeken, ook geweigerde. Met **Nu uitzetten** pauzeer je de toegang: alle inlogsessies worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** haal je de AI weg, inclusief de geschiedenis.

Bij **Activiteit** worden de details van elk verzoek 90 dagen bewaard. Een korte regel per verzoek blijft voor altijd staan, ook na **Verwijderen**. Die bevat wanneer het verzoek is gedaan, om welke verbinding het ging, het soort verzoek, de uitkomst en de toegang die de AI had. Er staat niets in wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft die ingelogd met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld was, is verlopen of minder rechten gaf. In dat geval wordt de inlogsessie beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en de geldigheidsduur en druk op **Sleutel maken**. Kopieer de sleutel meteen: je kunt hem maar één keer zien. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Beveiliging

Elk verzoek wordt vastgelegd, ook geweigerde verzoeken. Een verbinding waarvan de toegang is verlopen of uitgeschakeld, wordt geweigerd totdat je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke inlogsessie. Met een kopie van de gegevens kun je dus nergens inloggen.
