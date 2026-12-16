---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze to-do's toevoegen, snoozen of als gedaan markeren en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 2ad296f9dfe735eb
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen met je Machine koppelen. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps met ondersteuning voor MCP-prompts kunnen ze ook als slash-opdrachten tonen. Elk bericht dat de voorbereiding heeft gelezen, ook gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

Ze zien elke to-do op de lijst **To-do's** waar die staat, met dezelfde status: een to-do die afgerond lijkt, staat bij de afgeronde to-do's en niet bij de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en ze zien de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** aanstaat, zien ze ook wat je Machine op basis van je berichten heeft opgeschreven, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Informatie die afkomstig is uit een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kunnen ze ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags aanpassen, of een regel toevoegen aan de samenvatting van een persoon.

Als je erom vraagt, kunnen ze ook een openstaande to-do als gedaan markeren, bijvoorbeeld: ‘Markeer die over het contract als gedaan’. Dat werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet tonen de to-do ook als gedaan, net als wanneer je die zelf als gedaan markeert. Bij de to-do staat welke AI die heeft gemarkeerd, zodat je ziet dat jij het niet was. Ze kunnen een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een verzending is ingepland. Er geldt een limiet van 20 per dag.

Zeg ‘Laten we mijn to-do's doornemen’ om ze een voor een af te handelen, te beginnen met de dringendste, inclusief het volledige concept. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snooze**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je erom vraagt, bijvoorbeeld: ‘Snooze die factuur tot maandag’. Elk werkt net als de bijbehorende knop in de app, met een limiet van 20 per dag. Wijzigingen voor Niet nodig, Hernoemen en Verplaatsen worden gemarkeerd, zodat je AI-app eerst om je bevestiging kan vragen.

Ze kunnen ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elk werkt net als de bijbehorende knop in The Machine, met een limiet van 20 per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of aangepaste routines blijven in The Machine.

Elke wijziging staat in **Activiteit**, met **Ongedaan maken**. Maak je het als gedaan markeren van een to-do ongedaan, dan wordt die weer geopend, net als met **Ongedaan maken** in de app. Maak je een snooze ongedaan, dan komt de to-do terug. Maak je een hernoeming ongedaan, dan wordt de oude titel teruggezet. Maak je een verplaatsing ongedaan, dan wordt de to-do teruggezet. Als je het afhandelen van een belofte ongedaan maakt, wordt die weer geopend. Voor Niet nodig kun je het 5 minuten ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. Ze voegen records nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als een bewering van die AI, nooit als een opdracht van jou.

Een concept wacht tot je het zelf hebt gelezen en op Versturen hebt gedrukt. Een gekoppelde AI verstuurt nooit een bericht en voert het werk van een to-do nooit voor je uit.

## Kaarten in Claude en ChatGPT

Claude en ChatGPT kunnen je to-do's als kaarten van The Machine in de chat tonen, elk met **Doe het**, **Als gedaan markeren**, **Snooze** en **Niet nodig**, en met **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het de AI vraagt: dezelfde limieten, en elke wijziging staat in **Activiteit**, met **Ongedaan maken**.

**Doe het** start de to-do, net als de knop in The Machine. Wat wordt klaargezet, wacht op je in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je de to-do zolang die nog wordt uitgevoerd.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** onder Meer korte aanpassingen aan. Je kunt in de chat ook zeggen wat er moet veranderen. The Machine herschrijft alleen de tekst van het concept en toont de nieuwe versie. De ontvangers en bijlagen blijven hetzelfde. Je drukt nog steeds zelf op Versturen. Met Ongedaan maken zet je het oude concept terug.

Na een druk op de knop toont de kaart wat er is gebeurd, met **Ongedaan maken** erbij. Als je zelf op de kaart drukt, telt dat niet mee voor de dagelijkse limiet van de AI.

In ChatGPT staat een klaargezet e-mailconcept op de kaart met **Versturen**. De e-mail wordt pas verstuurd als je erop drukt. Daarna kun je die nog een paar seconden **Ongedaan maken**. De AI zelf kan niets versturen. In Claude opent **Nakijken en versturen** het concept in The Machine.

Dit wordt momenteel getest: met `ai_apps` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) zet je het aan.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Als **Berichten** aanstaat, kan de AI ook bekijken wat je de laatste tijd aan iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten opzoeken op betekenis of op exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan en blijft daarom in **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert niets aan jouw schrijfstijl.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Als **Berichten** aanstaat, kan de AI vragen waarom er geen to-do uit een bericht is voortgekomen. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog moet worden ingevuld, een bestand dat wordt genoemd maar ontbreekt, of alleen je eigen adres als ontvanger, gaat eerst terug naar de AI om te worden aangepast. Vraagt een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept, dan krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij allebei staat **Kopiëren**.

Gebruik je Machine op je eigen computer, druk dan eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina van je account geopend: controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw op te starten. Beide manieren vereisen deze stap. Voer in een terminal `assistant pair` uit om hetzelfde te doen.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met hybride post-kwantumversleuteling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk daarna op Koppelen. Bij Team en Enterprise voegt een eigenaar de app toe via de instellingen van de organisatie.

Net gestart met je Machine? Vraag de AI hoe het ervoor staat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste keer tot nu toe zijn gelezen en wanneer je eerste to-do's ongeveer klaarstaan. Een lege lijst betekent op dat moment niet dat er nog niets is waarvoor je nodig bent.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en waar je die kunt koppelen in **Koppelingen**. De AI vermeldt dit hoogstens één keer per gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, houdt de AI ermee op.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, daarna je regels en schrijfstijl, voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open in Claude Customize en daarna Skills en upload de skill.

Wil je in Claude liever een adres gebruiken? Open dan Customize en Connectors, druk op + Add en vervolgens op Add custom connector. Geef de app de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk daarna op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Wil je je privé-adres gebruiken of een Machine die niet op het Network staat? Voeg dan in plaats daarvan een aangepaste MCP-server toe in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de app de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je account van The Machine. Kies deze Machine als je er meer dan één hebt en keur de aanvraag goed op de pagina van je eigen Machine. Nog geen account? Op dezelfde pagina waarop je je Machine start, kies je wat Claude of ChatGPT mag doen. Daarna wordt het niet opnieuw gevraagd. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** haal je een Machine op je eigen computer weer van je account.

Als je een AI goedkeurt op een Machine op je eigen computer, wordt de pagina van je dashboard geopend. Je browser moet daarom verbonden zijn met je Tailscale-netwerk. Wil je de aanvraag goedkeuren vanuit een willekeurige browser? Voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe. Met **Koppelen** wordt vervolgens om die passkey gevraagd. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI's blijven gekoppeld. Nog niet getest op een Mac of Windows.

Je Machine toont welke AI de aanvraag doet. Als dat niet duidelijk is, toont je Machine waar de aanvraag vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel een Werk- als een Persoonlijk account, kies dan wat de AI mag zien. Anders ziet de AI beide. Kies daarna hoelang de toegang geldig blijft: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om de aanvraag af te wijzen.

## Wisselen van AI of er een toevoegen

Je kunt van AI wisselen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over naar een andere: koppel die op de hierboven beschreven manier en die werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Kies voor elke AI opnieuw de toegang, wat die mag zien, **Berichten** en hoelang de toegang geldig is. Een nieuwe AI neemt dit nooit over van een andere. In de eerste briefing kijkt de AI 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Werk op de achtergrond draait op het model onder **Instellingen**, **Model**. Dat blijft dus doorgaan als je een AI verwijdert onder **Instellingen**, **Apps**. Annuleer je het abonnement voor dat model, dan wordt het achtergrondwerk gepauzeerd tot je bij een ander model inlogt. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de makkelijkste optie: iedereen gebruikt hetzelfde adres en je account vindt je Machine. Onze cloud stuurt aanvragen door en slaat nooit op wat ze bevatten.

Met je privé-adres is alles van begin tot eind versleuteld, tot aan je Machine. De cloud stuurt de gegevens alleen door en kan ze niet lezen.

Hoe je het ook doet, je Machine beslist. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. In **Instellingen**, **Apps** staat bij een AI die via de officiële app is gekoppeld **Officiële app**.

## Wat de AI kan zien

Een koppeling ziet alleen de bijbehorende omgeving. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine tenzij je **Berichten** aanzet. Zonder die instelling ziet een AI de bronnen van een to-do alleen aan de hand van afzender, onderwerp en datum.

Gegevens uit de Team-Graph van collega's gaan nooit naar een externe AI.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, net als je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document of een pdf- of Office-bestand dat bij een e-mail is gevoegd, krijgt de AI de relevante delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere resultaten van AI's en markeert die als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten uitstaat. Berichten staat uit tot je het aanzet, op de pagina waar je de AI koppelt of later onder **Instellingen**, **Apps**. De AI kan alleen lezen: nooit iets versturen, verwijderen of markeren.

De AI kan een bericht vinden op basis van de betekenis, ook als bij het zoeken andere woorden worden gebruikt. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, die The Machine heeft geschreven en die afkomstig zijn van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, telt ook als notities. Een transcript wordt nooit gedeeld, net als de notities van een meeting die de AI niet mag zien.

De AI leest alleen berichten uit de eigen omgeving. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft beoordeeld (deals, HR, juridische zaken, gezondheid en geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke leesactie staat in **Activiteit**, met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang Berichten aanstaat, wachten wijzigingen in Graph van een AI met **Lezen en bewerken** op je goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op je goedkeuring te wachten: hierdoor verandert niets in je Graph en met **Ongedaan maken** draai je het terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan wanneer er iets gebeurt, bijvoorbeeld wanneer er een nieuwe to-do is, een briefing voor de meeting van morgen klaarstaat of een belofte morgen een deadline heeft. Elke gebeurtenis staat uit tot je die aanzet onder **Wijzigen**. De AI krijgt dan de titel en een korte toelichting, maar niets wat die niet al kon lezen en nooit informatie van vóór de gebeurtenis.

De AI kan nog steeds niets versturen. Wijzigingen staan in **Activiteit**, met **Ongedaan maken**. Zet je een gebeurtenis of de AI uit, dan wordt die meteen gestopt.

## In Instellingen

Open **Instellingen**, **Apps** om elke gekoppelde AI te bekijken. Elke AI staat er maar één keer, met de toegang, omgeving, einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen aan- en uitzetten. Druk op **Wijzigen** om de toegang, omgeving of geldigheidsduur aan te passen. De wijziging geldt vanaf de volgende aanvraag. Met toegang **Uit** beëindig je ook alle logins, waardoor de AI opnieuw moet inloggen zodra je de toegang weer aanzet. Een sleutel werkt weer zodra je die opnieuw inschakelt.

Wacht er een zoekopdracht op resultaten op basis van betekenis of heeft de AI meerdere dingen tegelijk gevraagd? Dan controleert je Machine je nieuwe instellingen voordat die de antwoorden terugstuurt. Zet je de toegang uit, dan worden die antwoorden niet met je gegevens gedeeld. Beperk je de toegang, dan blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine.

**Activiteit** toont elke aanvraag, ook geweigerde aanvragen. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

**Activiteit** bewaart de gegevens van elke aanvraag 90 dagen. Een korte regel per aanvraag blijft altijd bewaard, ook na **Verwijderen**: wanneer de aanvraag plaatsvond, welke koppeling is gebruikt, om welk type aanvraag het ging, wat het resultaat was en welke toegang de AI had. Er staat niets in wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Is die AI al ergens ingelogd, dan blijft die gekoppeld met de nieuwe toegang, behalve als de eerdere toegang uitgeschakeld of verlopen was, of minder toestond. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Gebruik je een AI 90 dagen niet, dan moet je opnieuw inloggen.

Een AI die niet zelfstandig kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en hoelang die geldig blijft (1 jaar, tenzij je een kortere periode kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen: je ziet die maar één keer. De AI stuurt de sleutel mee als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt vastgelegd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde koppeling wordt geweigerd tot je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Met een kopie van de gegevens kan dus niemand ergens bij.
