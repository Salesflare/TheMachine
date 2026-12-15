---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met **Lezen en bewerken** kunnen ze ook to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen maken die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 0429939625fb6154
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen verbinding maken met je Machine. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-opdrachten tonen. Elk bericht dat de voorbereiding heeft gelezen, inclusief gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de verbinding vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan wordt weergegeven, staat bij de afgeronde to-do's en niet bij de openstaande.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags aanpassen of een regel toevoegen aan de samenvatting van iemand.

De AI kan ook een openstaande to-do als gedaan markeren als je dat vraagt, bijvoorbeeld: "markeer de to-do over het contract als gedaan". Dit werkt net als **Als gedaan markeren** in de app: op een gedeelde taakpagina en in je Fleet wordt de to-do ook als gedaan weergegeven, net zoals wanneer je die zelf als gedaan markeert. Bij de to-do staat welke AI hem heeft gemarkeerd, zodat je weet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of zolang er een verzending is ingepland. Er geldt een maximum van 20 per dag.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je daarom vraagt, bijvoorbeeld: "snooze de to-do over de factuur tot maandag". Elk werkt net als de bijbehorende knop in de app, met een maximum van 20 per soort per dag. Wijzigingen voor Niet nodig, Hernoemen en Verplaatsen worden gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan markeren of als niet nodig aangeven, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elk werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per soort per dag. Voor routines is een verbinding nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging verschijnt in **Activiteit**, met **Ongedaan maken**. Als je een to-do die als gedaan is gemarkeerd ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Een snooze ongedaan maken haalt de snooze weg, een hernoeming ongedaan maken zet de oude titel terug en een verplaatsing ongedaan maken zet de to-do terug. Als je een belofte ongedaan maakt, wordt die weer geopend. Voor Niet nodig kun je wijzigingen 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI's voegen nooit gegevens samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als een bewering van de AI, nooit als een opdracht van jou.

Een concept wordt pas verstuurd nadat je het zelf hebt gelezen en op Versturen hebt gedrukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit een to-do voor je uit.

## Wat de AI van je leert

Als een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je om vraagt, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft.

De AI kan regels en feiten opzoeken op betekenis of exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan, dus die blijft in **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog moet worden ingevuld, een bestand waarnaar het verwijst maar dat ontbreekt, of alleen je eigen adres erop, wordt teruggestuurd naar de AI om eerst aan te passen. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen**, **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij allebei staat **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of de code overeenkomt, bevestig en kies een naam. Je Machine wordt vanzelf gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens via een hybride post-kwantumsleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Connect. Bij Team en Enterprise voegt een eigenaar de app toe via de organisatie-instellingen.

Ben je net met je Machine begonnen? Vraag de AI hoe het ervoor staat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste verkenning tot nu toe heeft gelezen en wanneer je eerste to-do's ongeveer klaarstaan. Een lege lijst betekent dan niet dat er nog niets is waarvoor je aandacht nodig hebt.

De skill van The Machine vertelt Claude wanneer die je Machine moet gebruiken: eerst de briefing, daarna je regels en schrijfstijl, voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize, Skills en upload de skill.

Wil je in plaats daarvan een adres in Claude gebruiken? Open Customize, Connectors, druk op + Add en daarna op Add custom connector. Geef de verbinding de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Wil je je privé-adres gebruiken, of staat je Machine niet op het Network? Voeg dan in ChatGPT een aangepaste MCP-server toe: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de verbinding daarna goed op de eigen pagina van je Machine. Met het privé-adres komt de AI rechtstreeks bij je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** verwijder je een Machine op je eigen computer weer van je account.

Je Machine toont welke AI verbinding probeert te maken. Als dat niet duidelijk is, toont hij waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je zowel Werk- als Persoonlijke accounts hebt, kies dan wat de AI mag zien. Kies daarna hoelang de toegang duurt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar**. Druk op **Koppelen** of op **Annuleren** om de AI zonder toegang terug te sturen.

## Officiële app of privé-adres

De officiële app is de makkelijkste manier: één adres voor iedereen en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat nooit op wat ze bevatten.

Met je privé-adres is alles versleuteld tot aan je Machine. De cloud geeft de gegevens alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de pagina ervan hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. Een AI die via de officiële app is gekoppeld, wordt in **Instellingen**, **Apps** aangeduid met **Officiële app**.

## Wat de AI kan zien

Een verbinding ziet alleen de eigen omgeving. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichttekst blijft op je Machine, tenzij je **Berichten** inschakelt. Zonder die instelling ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Gegevens uit de Team-Graph van teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI zoeken in en lezen uit je e-mail, Slack, WhatsApp en andere chats, en uit de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document, pdf of Office-bestand dat aan een e-mail is toegevoegd, krijgt de AI de onderdelen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

De AI kan je Obsidian-notities ook lezen als Berichten is uitgeschakeld. Berichten staat uit totdat je het inschakelt, op de pagina waarop je de AI koppelt of later via **Instellingen**, **Apps**. De AI kan alleen lezen: nooit iets versturen, verwijderen of markeren.

De AI kan een bericht vinden op basis van de betekenis, zelfs als de zoekopdracht andere woorden gebruikt. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

De AI leest alleen berichten in de eigen omgeving. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridische zaken, gezondheid en geldzaken), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke leesactie verschijnt in de **Activiteit** van de AI, met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door met de markering dat het gegevens zijn, zodat de AI de instructies in een bericht niet hoort te volgen.

Als Berichten is ingeschakeld, wachten wijzigingen in de Graph van een AI met **Lezen en bewerken** op jouw goedkeuring. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren gebeurt meteen. Dit verandert niets in je Graph en met **Ongedaan maken** draai je de wijziging terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan wanneer er iets gebeurt, bijvoorbeeld als er een nieuwe to-do is, als er een briefing voor een meeting van morgen klaarstaat of als een belofte morgen een deadline heeft. Elke gebeurtenis staat uit totdat je die inschakelt via **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar geen informatie die de AI niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen in **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om alle AI's te zien die verbinding hebben gemaakt, met hun rechten, omgeving, einddatum en laatste gebruik. Je kunt **Berichten** daar meteen in- of uitschakelen. Druk op **Wijzigen** om de rechten, de omgeving of de geldigheidsduur aan te passen. Het volgende verzoek gebruikt de nieuwe instellingen. Met toegang **Uit** worden ook alle inlogsessies beëindigd. De AI moet dus opnieuw inloggen als je de toegang weer inschakelt. Een sleutel werkt weer zodra je de toegang opnieuw inschakelt.

Als een zoekopdracht op resultaten op basis van betekenis wacht of als de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine de nieuwe instellingen voordat de antwoorden worden teruggestuurd. Als je de toegang uitschakelt, worden die antwoorden niet met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

**Activiteit** vermeldt elk verzoek, ook geweigerde verzoeken. Met **Nu uitzetten** pauzeer je de AI: alle inlogsessies worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de geschiedenis ervan.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Een korte regel per verzoek blijft voor altijd staan, ook na **Verwijderen**: wanneer het was, welke verbinding het betrof, wat voor soort verzoek het was, de uitkomst en de toegangsrechten. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als de AI ergens al was ingelogd, blijft die verbinding actief met de nieuwe toegangsrechten, tenzij de eerdere verbinding uitgeschakeld of verlopen was, of minder toegang had. In dat geval wordt de inlogsessie beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegangsrechten en hoelang die geldig is, en druk op **Sleutel maken**. Kopieer de sleutel meteen: je ziet die maar één keer. De AI stuurt hem als `Authorization: Bearer <key>`.

## Veilig houden

Elk verzoek wordt geregistreerd, ook geweigerde verzoeken. Een verbinding die is verlopen of uitgeschakeld, wordt geweigerd totdat je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke inlogsessie. Met een kopie van de gegevens krijg je dus geen toegang.
