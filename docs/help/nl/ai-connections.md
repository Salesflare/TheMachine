---
title: Andere AI’s koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do’s en Graph lezen en met Lezen en bewerken wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: cf81ddf599c72107
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI’s kunnen koppelen met je Machine. Ze kunnen je to-do’s, beloftes, teambriefings en de mensen en bedrijven in je Graph lezen.

Ze zien elke to-do op dezelfde plek als in je lijst **To-do's**, met dezelfde status: wat als gedaan wordt weergegeven, staat bij de afgeronde to-do’s en niet bij de openstaande.

Met **Lezen en bewerken** kunnen ze ook een to-do of een e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags corrigeren of een regel toevoegen aan de samenvatting van iemand.

Elke wijziging verschijnt bij **Activiteit**, met **Ongedaan maken**. Ze voegen records nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, krijgt het label **AI:** met hun naam. Je Machine behandelt het als hun bewering, nooit als jouw instructie.

Een concept blijft staan tot je het zelf leest en op **Versturen** drukt. Een gekoppelde AI verstuurt nooit iets en handelt nooit namens jou.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels en wat er is veranderd sinds het vorige bezoek. De AI kan ook lezen wat er bij **Leren** staat: je regels, algemene feiten en hoe je in elk kanaal schrijft. Zo schrijft de AI zoals jij.

Met **Lezen en bewerken** kan de AI opslaan wat jullie in de chat hebben afgesproken. Een feit wordt meteen opgeslagen, met **Ongedaan maken** bij **Activiteit**. Een regel stuurt het werk van je Machine aan, dus die blijft bij **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De AI verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do tot stand is gekomen: waarom die is aangemaakt, hoe die is veranderd en wat eruit is voortgekomen. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog ingevuld moet worden, een bestand waarnaar wordt verwezen maar dat ontbreekt, of alleen jouw eigen adres gaat eerst terug naar de AI om het te laten aanpassen. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** vind je het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, beide met **Kopiëren**.

Gebruik je een Machine op je eigen computer? Druk dan eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt vanzelf gekoppeld, zonder opnieuw op te starten. Dit is voor beide manieren nodig.

Je Machine stelt daarna zelf zijn beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Connect. In Team en Enterprise voegt een eigenaar de app toe via Organization settings.

De skill van The Machine vertelt Claude wanneer die je Machine moet gebruiken: eerst de briefing, daarna je regels en schrijfstijl, voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize en Skills en upload de skill.

Wil je in plaats daarvan een adres gebruiken in Claude? Open dan Customize en Connectors, druk op + Add en daarna op Add custom connector. Geef de connector de naam The Machine, plak het adres en druk op Continue en daarna op Add.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. In Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Wil je je privé-adres gebruiken of een Machine die niet op het Network staat? Voeg dan in ChatGPT een aangepaste MCP-server toe: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meerdere hebt en keur het verzoek daarna goed op de eigen pagina van je Machine. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI’s op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** haal je een Machine op je eigen computer weer uit je account.

Je Machine laat zien welke AI het verzoek doet. Kan hij dat niet achterhalen, dan toont hij waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel een werkaccount als een persoonlijk account, kies dan wat de AI mag zien. Kies vervolgens hoelang de toegang duurt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar**. Druk op **Koppelen** of op **Annuleren** om de AI terug te sturen zonder toegang te geven.

## Officiële app of privé-adres

De officiële app is de makkelijkste manier: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat nooit op wat erin staat.

Met je privé-adres is alles tot aan je Machine versleuteld. De cloud geeft het alleen door en kan het niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. In **Instellingen**, **Apps** staat bij een AI die via de officiële app is gekoppeld **Officiële app**.

## Wat de AI kan zien

Een verbinding ziet alleen de bijbehorende omgeving. Werk omvat de to-do’s en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat al het andere. Berichtteksten blijven op je Machine, tenzij je **Berichten** inschakelt. Zonder die optie ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Records uit de Team-Graph van teamgenoten gaan nooit naar een externe AI.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen. Deze optie staat uit tot je die inschakelt op de pagina waar je de AI koppelt of later via **Instellingen**, **Apps**. De AI kan alleen lezen en verstuurt, verwijdert of markeert nooit iets.

De AI leest alleen berichten in de bijbehorende omgeving. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, berichten op een bord of in een project met de instelling **Alleen jij**, gesprekken die The Machine als gevoelig heeft aangemerkt (deals, HR, juridische zaken, gezondheid, geldzaken), gesprekken die je privé hebt gehouden en verwijderde berichten.

Elke leesactie verschijnt bij **Activiteit**, met het aantal berichten en de gesprekken, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI geen instructies hoort te volgen die in een bericht staan.

Zolang Berichten is ingeschakeld, moet je wijzigingen in de Graph van een AI met **Lezen en bewerken** eerst goedkeuren. Druk op **Toepassen** of **Afwijzen** bij de wijziging onder **Activiteit**.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan wanneer er iets gebeurt, bijvoorbeeld als er een nieuwe to-do is, als er een briefing voor de meeting van morgen nodig is of als een belofte morgen verloopt. Elke gebeurtenis staat uit tot je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat hij niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen bij **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om elke AI te zien die ooit is gekoppeld, met de toegang, omgeving, einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen in- of uitschakelen. Druk op **Wijzigen** om de toegang, omgeving of duur aan te passen. Bij het volgende verzoek gelden de nieuwe instellingen. Als je de toegang op **Uit** zet, worden alle inlogsessies beëindigd. De AI moet opnieuw inloggen nadat je de toegang weer inschakelt. Een sleutel werkt daarna weer.

**Activiteit** bevat elk verzoek, ook geweigerde verzoeken. Met **Nu uitzetten** pauzeer je de AI: alle inlogsessies worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** haal je de AI weg, inclusief de geschiedenis.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Een beknopte regel per verzoek blijft altijd bewaard, ook na **Verwijderen**: wanneer het was, welke verbinding, wat voor verzoek, het resultaat en welke toegang de AI had. Er staat niets in over wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft de sessie actief met de nieuwe toegang, behalve als de eerdere toegang uitgeschakeld of verlopen was, of minder rechten gaf. In dat geval wordt de sessie beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Is die 90 dagen niet gebruikt, dan moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Druk onder **Sleutel toevoegen** op de optie, geef de sleutel een naam, kies de toegang en de duur en druk op **Sleutel maken**. Kopieer de sleutel meteen, want je ziet hem maar één keer. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig gebruik

Elk verzoek wordt vastgelegd, ook geweigerde verzoeken. Verzoeken via een verlopen of uitgeschakelde verbinding worden geweigerd tot je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke inlogsessie, dus met een kopie van de gegevens kun je niets openen.
