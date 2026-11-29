---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze ook wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: b4c59a0202e04857
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen verbinding maken met je Machine. Ze kunnen je to-do's, beloftes, teambriefs en de personen en bedrijven in je Graph lezen.

Met **Lezen en bewerken** kunnen ze ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags corrigeren of een regel toevoegen aan de samenvatting van een persoon.

Elke wijziging verschijnt in **Activiteit**, met **Ongedaan maken**. Ze voegen nooit gegevens samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, krijgt het label **AI:** met hun naam. Je Machine behandelt dit als hun bewering, nooit als jouw opdracht.

Een concept wacht tot je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit iets en handelt nooit namens jou.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels en wat er sinds het vorige bezoek is veranderd. De AI kan ook lezen wat er bij **Leren** staat: je regels, algemene feiten en hoe je in elk kanaal schrijft. Zo schrijft de AI zoals jij.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat vastlegt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel bepaalt hoe je Machine zelf werkt, dus die blijft bij **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

Een concept waarin nog iets ingevuld moet worden, waarin een bestand wordt genoemd dat de AI niet heeft, of waarop alleen jouw eigen adres staat, gaat eerst terug naar de AI om te worden aangepast. Vraagt een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept, dan krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en kies **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** vind je het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij allebei staat **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er opent een pagina in je account. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw op te starten. Beide manieren vereisen dit.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Connect. Bij Team- en Enterprise-abonnementen moet een eigenaar de app toevoegen via de instellingen van de organisatie.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, daarna je regels en schrijfstijl, voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open vervolgens in Claude Customize, Skills en upload de skill.

Wil je in plaats daarvan een adres in Claude gebruiken? Open dan Customize, Connectors, druk op + Add en kies Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business- en Enterprise-abonnementen moet een beheerder de app soms eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik voor je privé-adres of een Machine die niet op de Network staat een aangepaste MCP-server in ChatGPT: open chatgpt.com/plugins, druk op + en kies Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling goed op de eigen pagina van je Machine. Met het privé-adres komt de AI rechtstreeks bij je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** haal je een Machine op je eigen computer weer uit je account.

Je Machine laat zien welke AI verbinding probeert te maken. Kan hij dat niet vaststellen, dan laat hij zien waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je zowel een Werk- als een Persoonlijk account hebt, kies je wat de AI mag zien. Kies daarna hoelang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar**. Druk op **Koppelen** of op **Annuleren** om de AI zonder toegang terug te sturen.

## Officiële app of privé-adres

De officiële app is de eenvoudigste optie: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat nooit op wat erin staat.

Met je privé-adres wordt alles versleuteld tot aan je Machine. De cloud geeft het alleen door en kan het niet lezen.

Hoe dan ook beslist je Machine. Alleen een AI die je op de pagina van je Machine hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. In **Instellingen**, **Apps** staat bij een AI die via de officiële app is gekoppeld **Officiële app**.

## Wat de AI kan zien

Een verbinding heeft alleen toegang tot het bijbehorende gebied. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambrief van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine, tenzij je **Berichten** inschakelt. Zonder die instelling ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Gegevens uit de Team-Graph van je teamgenoten gaan nooit naar een externe AI.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen. Deze instelling staat uit totdat je hem inschakelt op de pagina waar je de AI koppelt, of later via **Instellingen**, **Apps**. De AI kan alleen lezen: hij verstuurt niets, verwijdert niets en markeert niets.

De AI leest alleen berichten in het bijbehorende gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, berichten van een bord of project met **Alleen jij**, gesprekken die The Machine als gevoelig heeft aangemerkt (deals, HR, juridisch, gezondheid, geld), gesprekken die je privé hebt gehouden en verwijderde berichten.

Elke leessessie verschijnt in de **Activiteit** van de AI, met het aantal berichten en de gesprekken, maar nooit de tekst. Je Machine geeft de tekst door met het label dat het om gegevens gaat. De AI hoort instructies in een bericht dus niet op te volgen.

Zolang Berichten is ingeschakeld, wachten wijzigingen in de Graph van een AI met **Lezen en bewerken** op jouw toestemming. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT uit zichzelf aan de slag gaan zodra er iets gebeurt: er komt een nieuwe to-do binnen, er wordt een meetingbriefing voor morgen gemaakt of morgen verloopt de deadline van een belofte. Elke gebeurtenis staat uit totdat je die inschakelt via **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat hij niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen in **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen** en kies **Apps** om elke gekoppelde AI één keer te bekijken, met de toegangsrechten, het gebied, de einddatum en het laatste gebruik. Je kunt **Berichten** daar in- en uitschakelen. Druk op **Wijzigen** om de toegangsrechten, het gebied of de duur aan te passen. De volgende keer dat de AI verbinding maakt, gelden de nieuwe instellingen. In **Activiteit** staan alle verzoeken, ook geweigerde. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** haal je de AI met geschiedenis en al weg.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Per verzoek blijft er voor altijd een korte regel staan, ook nadat je de AI hebt **Verwijderen**: wanneer het verzoek plaatsvond, om welke verbinding het ging, wat voor verzoek het was, wat de uitkomst was en welke toegangsrechten de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe toestemming de eerdere. Is die AI al ergens ingelogd, dan blijft hij daar gekoppeld met de nieuwe toegangsrechten. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Een AI die je 90 dagen niet gebruikt, vraagt je opnieuw in te loggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegangsrechten en de duur en druk op **Sleutel maken**. Kopieer de sleutel meteen, want hij wordt maar één keer getoond. De AI verstuurt hem als `Authorization: Bearer <key>`.

## Veilig houden

Elk verzoek wordt geregistreerd, ook geweigerde verzoeken. Een verlopen of uitgeschakelde verbinding wordt geweigerd totdat je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Met een kopie van de gegevens kan niemand ergens inloggen.
