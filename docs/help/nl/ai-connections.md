---
title: Andere AI’s koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do’s en Graph lezen en met Lezen en bewerken wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 2914b39c7c6809b0
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI’s kunnen met je Machine koppelen. Ze kunnen je to-do’s, beloftes, teamoverzichten en de mensen en bedrijven in je Graph lezen.

Met **Lezen en bewerken** kunnen ze ook een to-do of een e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags corrigeren of een regel toevoegen aan de samenvatting van iemand.

Elke wijziging verschijnt in **Activiteit**, met **Ongedaan maken**. AI’s voegen nooit gegevens samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, krijgt het label **AI:** met hun naam. Je Machine behandelt dat als een bewering van de AI, nooit als een instructie van jou.

Een concept blijft staan totdat je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit iets en handelt nooit namens jou.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels en wat er is veranderd sinds het vorige bezoek. De AI kan ook lezen wat er bij **Leren** staat: je regels, algemene feiten en hoe je in elk kanaal schrijft. Zo schrijft de AI zoals jij.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat besluit. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan. Daarom blijft die in **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Met **Berichten** ingeschakeld kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept waarin nog iets moet worden ingevuld, een bestand waarnaar wordt verwezen maar dat ontbreekt, of een concept met alleen je eigen adres erin, gaat eerst terug naar de AI om te worden aangepast. Vraagt een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept, dan krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en daarna **Apps**. Onder **De apps van The Machine** vind je **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het officiële app-adres dat voor elke Machine hetzelfde is, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij beide staat **Kopiëren**.

Gebruik je een Machine op je eigen computer? Druk dan eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt vanzelf gekoppeld, zonder opnieuw opstarten. Beide manieren hebben dit nodig.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Voor Claude druk je op **Toevoegen in Claude** of open je [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk je op Connect. Voor Team- en Enterprise-abonnementen voegt een eigenaar de app toe via de instellingen van de organisatie.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, daarna je regels en schrijfstijl, voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize, Skills en upload de skill.

Wil je in Claude liever een adres gebruiken? Open dan Customize, Connectors, druk op + Add en daarna op Add custom connector. Geef de connector de naam The Machine, plak het adres en druk op Continue. Druk daarna op Add.

Voor ChatGPT druk je op **Toevoegen in ChatGPT** of open je [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk je op Install plugin. Voor Business- en Enterprise-abonnementen moet een beheerder de app soms eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik voor je privé-adres of een Machine die niet op de Network staat een aangepaste MCP-server in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Heb je meer dan één Machine, kies dan welke je wilt gebruiken en keur de AI goed op de eigen pagina van je Machine. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI’s op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account**, verwijder je een Machine op je eigen computer weer uit je account.

Je Machine laat zien welke AI toegang vraagt. Kan de Machine dat niet bepalen, dan toont hij waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel een Werk- als een persoonlijk account, kies dan wat de AI mag zien. Kies vervolgens hoelang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar**. Druk op **Koppelen**, of op **Annuleren** om de AI zonder toegang terug te sturen.

## Officiële app of privé-adres

De officiële app is de makkelijkste optie: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat nooit op wat erin staat.

Met je privé-adres is alles van begin tot eind versleuteld tot aan je Machine. De cloud geeft de gegevens alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, en alleen met de rechten die je hebt gekozen. Een AI die via de officiële app is gekoppeld, krijgt in **Instellingen**, **Apps** het label **Officiële app**.

## Wat de AI kan zien

Een verbinding heeft alleen toegang tot het bijbehorende gedeelte. Werk omvat de to-do’s en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en het teamoverzicht van je Werk-Fleet. Persoonlijk omvat al het andere. Berichttekst blijft op je Machine, tenzij je **Berichten** inschakelt. Zonder die instelling ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Gegevens uit de Team-Graph van teamgenoten gaan nooit naar een externe AI.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen. Deze optie staat uit totdat je die inschakelt op de pagina waar je de AI koppelt of later via **Instellingen**, **Apps**. De AI kan alleen lezen: hij verstuurt of verwijdert niets en markeert niets.

De AI leest alleen berichten binnen het eigen gedeelte. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, berichten van een bord of project met de instelling **Alleen jij**, gesprekken die The Machine als gevoelig heeft aangemerkt (deals, HR, juridische zaken, gezondheid, geld), gesprekken die je privé hebt gehouden en verwijderde berichten.

Elke leesactie verschijnt in **Activiteit**, met het aantal berichten en de gesprekken, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang Berichten is ingeschakeld, wachten wijzigingen van een AI met **Lezen en bewerken** aan je Graph op je goedkeuring. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan wanneer er iets gebeurt: een nieuwe to-do, een briefing voor een meeting van morgen of een belofte met een deadline van morgen. Elke gebeurtenis staat uit totdat je die inschakelt via **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, en niets wat hij niet al kon lezen. Ook krijgt hij nooit gegevens van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen in **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om elke AI te bekijken die ooit is gekoppeld, met de bijbehorende toegangsrechten, omgeving, einddatum en laatste gebruik. Je kunt **Berichten** daar in- en uitschakelen. Druk op **Wijzigen** om de toegangsrechten, omgeving of geldigheidsduur aan te passen. De wijziging geldt bij het volgende verzoek. **Activiteit** toont elk verzoek, ook geweigerde verzoeken. **Nu uitzetten** pauzeert de AI: alle sessies worden beëindigd, maar de geschiedenis blijft bewaard. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Van elk verzoek blijft altijd een korte regel bewaard, ook nadat je het hebt **Verwijderen**: wanneer het was, om welke verbinding en welk soort verzoek het ging, wat het resultaat was en welke toegangsrechten golden. Er staat niets in wat de AI heeft gelezen of geschreven.

Log je opnieuw in bij dezelfde AI, dan vervangt de nieuwe goedkeuring de eerdere. Is die AI al ergens ingelogd, dan blijft de verbinding bestaan met de nieuwe toegangsrechten. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Heb je een AI 90 dagen niet gebruikt, dan moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegangsrechten en geldigheidsduur en druk op **Sleutel maken**. Kopieer de sleutel meteen, want hij wordt maar één keer getoond. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elk verzoek wordt geregistreerd, ook geweigerde verzoeken. Een verbinding waarvan de toegang is verlopen of die is uitgeschakeld, wordt geweigerd totdat je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Met een kopie van de gegevens krijg je dus geen toegang.
