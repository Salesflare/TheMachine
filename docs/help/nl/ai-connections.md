---
title: Andere AI’s koppelen
area: connections
summary: Geef Claude, ChatGPT, Cursor, Codex of GBrain toegang tot je to-do’s en Graph. Met Lezen en bewerken kunnen ze ook to-do’s toevoegen, als gedaan markeren en wijzigingen maken die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 8e6102f03d24eac0
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI’s kunnen verbinding maken met je Machine. Ze kunnen je to-do’s, beloftes, teambriefs en de mensen en bedrijven in je Graph lezen.

Ze zien elke to-do op dezelfde plek als in je lijst **To-do's**, met dezelfde status: een to-do die als gedaan staat, staat tussen de afgeronde to-do’s en niet tussen de openstaande.

Met **Lezen en bewerken** kunnen ze ook een to-do of een e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags corrigeren of een regel toevoegen aan de samenvatting van iemand.

Ze kunnen ook een openstaande to-do als gedaan markeren als je dat vraagt, bijvoorbeeld: ‘markeer die over het contract als gedaan’. Dat werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet zien ook dat de to-do gedaan is, net als wanneer je hem zelf als gedaan markeert. Bij de to-do staat welke AI hem heeft gemarkeerd, zodat je ziet dat jij het niet was. Ze kunnen een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een geplande verzending voor klaarstaat. Ze kunnen dit maximaal 20 keer per dag doen.

Elke wijziging verschijnt bij **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt hij weer geopend, net als met **Ongedaan maken** in de app. Net als in de app maakt dit niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. Ze voegen records nooit samen, verwijderen ze niet en delen ze niet. Alles wat ze opslaan, krijgt het label **AI:** met hun naam. Je Machine behandelt dit als hun bewering, nooit als jouw instructie.

Een concept blijft staan tot je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit een to-do voor je uit.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels en wat er is veranderd sinds het vorige bezoek. De AI kan ook lezen wat er bij **Leren** staat: je regels, algemene feiten en hoe je schrijft in elk kanaal. Zo schrijft de AI zoals jij.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat hebt vastgesteld. Een feit wordt meteen opgeslagen, met **Ongedaan maken** bij **Activiteit**. Een regel is van invloed op het werk van je Machine, dus die blijft bij **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De AI verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is gekomen. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met een ontbrekend veld, een bestand waarnaar het verwijst maar dat niet beschikbaar is, of alleen je eigen adres als ontvanger, gaat terug naar de AI om eerst te worden aangepast. Vraagt een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept, dan krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** vind je het officiële appadres dat voor elke Machine hetzelfde is, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij beide staat **Kopiëren**.

Gebruik je een Machine op je eigen computer? Druk dan eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt vanzelf gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Connect. In Team- en Enterprise-abonnementen voegt een eigenaar de app toe via de instellingen van de organisatie.

De skill van The Machine vertelt Claude wanneer hij je Machine moet gebruiken: eerst de briefing, daarna je regels en schrijfstijl, voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize, Skills en upload de skill.

Wil je liever een adres in Claude gebruiken? Open dan Customize, Connectors, druk op + Add en daarna op Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business- en Enterprise-abonnementen moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik voor je privé-adres of een Machine die niet op het Network staat liever een aangepaste MCP-server in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je account voor The Machine. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI’s op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen** > **Account** haal je een Machine op je eigen computer weer uit je account.

Je Machine laat zien welke AI verbinding probeert te maken. Als hij dat niet kan vaststellen, toont hij waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel een werk- als een persoonlijk account? Kies dan wat de AI mag zien. Kies daarna hoe lang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar**. Druk op **Koppelen** of op **Annuleren** om de aanvraag af te wijzen.

## Officiële app of privé-adres

De officiële app is de eenvoudigste manier: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat nooit op wat erin staat.

Met je privé-adres wordt alles volledig versleuteld naar je Machine gestuurd. De cloud geeft de gegevens alleen door en kan ze niet lezen.

Hoe dan ook, je Machine bepaalt. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. Een AI die via de officiële app is verbonden, staat in **Instellingen** > **Apps** met het label **Officiële app**.

## Wat de AI kan zien

Een koppeling heeft alleen toegang tot het bijbehorende account. Werk omvat de to-do’s en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambrief van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine, tenzij je **Berichten** inschakelt. Zonder die optie ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Records uit de Team-Graph van teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen. Deze optie staat uit tot je hem inschakelt, op de pagina waar je de AI koppelt of later via **Instellingen** > **Apps**. De AI kan alleen lezen: hij verstuurt of verwijdert niets en markeert niets.

De AI leest alleen berichten uit het bijbehorende account. Bepaalde berichten worden nooit gedeeld: eenmalige codes en inloglinks, berichten van een bord of project met de instelling **Alleen jij**, gesprekken die The Machine als gevoelig heeft aangemerkt (deals, HR, juridische zaken, gezondheid en geldzaken), gesprekken die je privé hebt gehouden en verwijderde berichten.

Elke leesactie verschijnt bij **Activiteit**, met het aantal berichten en de bijbehorende gesprekken, maar nooit de tekst. Je Machine geeft de tekst door met het label dat het om gegevens gaat, zodat de AI instructies in een bericht niet hoort op te volgen.

Als Berichten is ingeschakeld, wacht een **Lezen en bewerken**-AI op je goedkeuring voordat wijzigingen in de Graph worden doorgevoerd. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**. Een to-do als gedaan markeren hoeft niet te wachten: dat verandert niets in je Graph en met **Ongedaan maken** wordt de to-do weer geopend.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan als er iets gebeurt: er komt een nieuwe to-do bij, er wordt een briefing voor de meeting van morgen gemaakt of er is morgen een belofte met deadline. Elke gebeurtenis staat uit tot je die inschakelt via **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat hij niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen bij **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt de AI meteen.

## In Instellingen

Open **Instellingen** > **Apps** om elke AI te zien die verbinding heeft gemaakt, met de bijbehorende toegangsrechten, het account, de einddatum en het laatste gebruik. Je kunt **Berichten** daar direct in- en uitschakelen. Druk op **Wijzigen** om de toegangsrechten, het account of de geldigheidsduur aan te passen. De wijziging geldt vanaf het volgende verzoek. Als je de toegang op **Uit** zet, beëindig je ook alle logins. De AI moet dus opnieuw inloggen nadat je de toegang weer hebt ingeschakeld. Een sleutel werkt weer zodra je de toegang opnieuw inschakelt.

Bij **Activiteit** staan alle verzoeken, ook geweigerde. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de geschiedenis.

Bij **Activiteit** blijven de details van elk verzoek 90 dagen staan. Een korte regel per verzoek blijft altijd bewaard, ook nadat je de AI hebt **Verwijderen**: wanneer het was, om welke koppeling het ging, wat voor verzoek het was, de uitkomst en de toegangsrechten. Er staat niets in wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Is de AI al ergens ingelogd, dan blijft hij daar gekoppeld met de nieuwe toegangsrechten, tenzij de eerdere toegang uitgeschakeld was, verlopen was of minder rechten gaf. In dat geval wordt de login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegangsrechten en de geldigheidsduur en druk op **Sleutel maken**. Kopieer de sleutel meteen, want je ziet hem maar één keer. De AI stuurt de sleutel mee als `Authorization: Bearer <key>`.

## Veilig houden

Elk verzoek wordt vastgelegd, ook geweigerde verzoeken. Een koppeling waarvan de toegang is verlopen of uitgeschakeld, wordt geweigerd tot je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login, zodat een kopie van de gegevens nergens toegang toe geeft.
