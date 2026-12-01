---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze ook wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 535c8d1629b98d66
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen verbinding maken met je Machine. Ze kunnen je to-do's, beloftes, teamoverzichten en de mensen en bedrijven in je Graph lezen.

Ze zien elke to-do op dezelfde plek als in je lijst **To-do's**, met dezelfde status: een to-do die voltooid lijkt, staat bij de voltooide to-do's en niet bij de openstaande.

Met **Lezen en bewerken** kunnen ze ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags corrigeren of een regel toevoegen aan de samenvatting van iemand.

Elke wijziging verschijnt in **Activiteit**, met **Ongedaan maken**. Ze voegen gegevens nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, krijgt het label **AI:** met hun naam. Je Machine behandelt dat als hun bewering, nooit als jouw instructie.

Een concept wacht tot je het zelf leest en op **Versturen** drukt. Een gekoppelde AI verstuurt nooit iets en handelt nooit namens jou.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels en wat er sinds het vorige bezoek is veranderd. De AI kan ook lezen wat er bij **Leren** staat: je regels, algemene feiten en hoe je in elk kanaal schrijft. Zo schrijft hij zoals jij.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat vastlegt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel beïnvloedt het werk van je Machine zelf, dus die blijft bij **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat het resultaat was. Als **Berichten** aanstaat, kan hij vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog ingevuld moet worden, een bestand waarnaar het verwijst maar dat ontbreekt, of alleen je eigen adres als ontvanger, gaat eerst terug naar de AI om te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, allebei met **Kopiëren**.

Gebruik je een Machine op je eigen computer, druk dan eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw op te starten. Dit is voor beide manieren nodig.

Je Machine stelt daarna zelf zijn beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk daarna op Koppelen. Bij Team en Enterprise voegt een eigenaar de app toe via de instellingen van de organisatie.

De skill van The Machine vertelt Claude wanneer hij je Machine moet gebruiken: eerst de briefing, daarna je regels en schrijfstijl, voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize en Skills en upload de skill.

Wil je in plaats daarvan een adres gebruiken in Claude, open dan Customize en Connectors, druk op + Add en daarna op Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk daarna op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die zijn adres heeft.

Gebruik je een privé-adres of een Machine die niet op de Network staat, voeg dan in plaats daarvan een aangepaste MCP-server toe in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meerdere hebt en keur de aanvraag daarna goed op de eigen pagina van je Machine. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen** en **Account** haal je een Machine op je eigen computer weer van je account af.

Je Machine laat zien welke AI de aanvraag doet. Kan hij dat niet bepalen, dan laat hij zien waar de aanvraag vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel een Werk- als een Persoonlijk account, kies dan wat de AI mag zien. Kies daarna hoelang de toegang duurt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar**. Druk op **Koppelen**, of op **Annuleren** om de AI zonder toegang terug te sturen.

## Officiële app of privé-adres

De officiële app is de makkelijke optie: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft aanvragen door en slaat nooit op wat ze bevatten.

Met je privé-adres is alles van begin tot eind versleuteld, tot aan je Machine. De cloud geeft de gegevens alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de pagina van je Machine hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. In **Instellingen** en **Apps** staat bij een AI die via de officiële app is gekoppeld **Officiële app**.

## Wat de AI kan zien

Een verbinding heeft alleen toegang tot het eigen gebied. Werk omvat de to-do's en beloftes van je werkaccounts, mensen van je werk, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat al het andere. De inhoud van berichten blijft op je Machine, tenzij je **Berichten** aanzet. Zonder die instelling ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Gegevens uit de Team Graph van teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen. Deze instelling staat uit tot je die aanzet, op de pagina waar je de AI koppelt of later via **Instellingen** en **Apps**. De AI kan alleen lezen. Hij verstuurt of verwijdert nooit iets en markeert ook niets.

De AI leest alleen berichten binnen het eigen gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, berichten op een bord of project met de instelling **Alleen jij**, gesprekken die The Machine als gevoelig heeft aangemerkt (zakelijke deals, HR, juridische zaken, gezondheid en geld), gesprekken die je privé hebt gehouden en verwijderde berichten.

Elke leesactie verschijnt in **Activiteit**, met het aantal berichten en de gesprekken, maar nooit de inhoud. Je Machine geeft de inhoud door met het label data, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang Berichten aanstaat, wachten wijzigingen in de Graph van een AI met **Lezen en bewerken** op je goedkeuring. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan wanneer er iets gebeurt: een nieuwe to-do, een briefing voor een meeting van morgen of een belofte met deadline morgen. Elke gebeurtenis staat uit tot je die aanzet onder **Wijzigen**. De AI krijgt dan de titel en een korte toelichting, maar niets wat hij niet al kon lezen en nooit gegevens van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen in **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen** en **Apps** om alle AI's te zien die ooit verbinding hebben gemaakt, met hun toegang, gebied, einddatum en laatste gebruik. Je kunt **Berichten** daar meteen aan- en uitzetten. Druk op **Wijzigen** om de toegang, het gebied of de looptijd aan te passen. De wijziging geldt vanaf de volgende aanvraag. In **Activiteit** staan alle aanvragen, ook geweigerde. Met **Nu uitzetten** pauzeer je een AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** haal je de AI en zijn geschiedenis weg.

**Activiteit** bewaart de details van elke aanvraag 90 dagen. Een beknopte regel per aanvraag blijft altijd bewaard, ook na **Verwijderen**: wanneer de aanvraag plaatsvond, om welke verbinding het ging, het soort aanvraag, de uitkomst en de toegang die de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Op plekken waar die AI al was ingelogd, blijft hij met de nieuwe toegang gekoppeld. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Een AI die je 90 dagen niet hebt gebruikt, vraagt je opnieuw in te loggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en de looptijd en druk op **Sleutel maken**. Kopieer de sleutel meteen: je ziet hem maar één keer. De AI stuurt hem mee als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt geregistreerd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde verbinding wordt geweigerd tot je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login, dus met een kopie van de gegevens kun je niets openen.
