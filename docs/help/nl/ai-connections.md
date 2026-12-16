---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze to-do's toevoegen, snoozen of als gedaan markeren en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 1c232e5ba3faf1c8
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen met je Machine koppelen. Ze kunnen je to-do's, beloftes, teamoverzichten, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een bij naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-opdrachten tonen. Elk bericht dat de voorbereiding heeft gelezen, ook verwante berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine als ze uit notities komen of als de bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status. Een to-do die eruitziet als gedaan staat bij de voltooide to-do's, niet bij de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar een persoon en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** is ingeschakeld, ziet de AI ook wat je Machine op basis van je berichten heeft opgeschreven, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Informatie uit een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags corrigeren of een regel toevoegen aan de samenvatting van een persoon.

Als je erom vraagt, kan de AI ook een openstaande to-do als gedaan markeren, bijvoorbeeld met ‘markeer de to-do over het contract als gedaan’. Dit werkt net als **Als gedaan markeren** in de app. Een gedeelde taakpagina en je Fleet zien de to-do dan ook als gedaan, net zoals wanneer je die zelf als gedaan markeert. Bij de to-do staat welke AI die als gedaan heeft gemarkeerd, zodat je weet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een geplande verzending voor is. Er geldt een maximum van 20 per dag.

Zeg ‘laten we mijn to-do's doornemen’ om ze één voor één te bekijken, van meest urgent naar minst urgent, met het volledige concept erbij. Jij bepaalt wat er met elke to-do gebeurt.

Dit geldt ook voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je erom vraagt, bijvoorbeeld: ‘snooze de to-do over de factuur tot maandag’. Elke actie werkt net als de bijbehorende knop in de app, met een maximum van 20 per actie per dag. Bij Niet nodig, Hernoemen en Verplaatsen worden wijzigingen gemarkeerd, zodat je AI-app je eerst kan vragen om ze te bevestigen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elke actie werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per actie per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of aangepaste routines blijven in The Machine.

Elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**. Als je een to-do die als gedaan is gemarkeerd ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je een snooze ongedaan maakt, verschijnt de to-do weer. Als je een hernoeming ongedaan maakt, wordt de oude titel teruggezet. Als je een verplaatsing ongedaan maakt, wordt de to-do teruggezet. Als je een belofte ongedaan maakt, wordt die weer geopend. Voor Niet nodig kun je 5 minuten lang op **Ongedaan maken** drukken, net als in de app.

Net als in de app, maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI's voegen records nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als een bewering van de AI, nooit als een opdracht van jou.

Een concept blijft wachten tot je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit een to-do voor je uit.

## Kaarten in Claude en ChatGPT

Claude en ChatGPT kunnen je to-do's in de chat tonen als kaarten van The Machine zelf, met **Doe het**, **Als gedaan markeren**, **Snoozen**, **Niet nodig** en **Openen in The Machine** op elke kaart. Een knop doet hetzelfde als wanneer je de AI erom vraagt: dezelfde beperkingen, en elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**.

**Doe het** start de to-do, net als de knop in The Machine. Wat de Machine voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je de to-do zolang die nog wordt uitgevoerd.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** onder Meer korte aanpassingen. Je kunt in de chat ook zeggen wat je wilt wijzigen. The Machine herschrijft alleen de tekst van het concept en toont de nieuwe versie. De ontvangers en bijlagen blijven hetzelfde. Je drukt nog steeds zelf op Versturen. Met Ongedaan maken herstel je het oude concept.

Na een druk op de knop laat de kaart meteen zien wat er is gebeurd, met **Ongedaan maken** erbij. Wat je zelf op de kaart doet, telt niet mee voor de dagelijkse limiet van de AI.

In ChatGPT staat een klaargezet e-mailconcept op de kaart met **Versturen**. Het wordt pas verstuurd als je erop drukt. Je hebt daarna een paar seconden om op **Ongedaan maken** te drukken. De AI zelf kan niets versturen. In Claude opent **Nakijken en versturen** het concept in The Machine.

Dit wordt uitgeprobeerd: met `ai_apps` in de [configuratiegids](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) schakel je het in.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes waarvan de deadline nadert en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je om vraagt, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Als **Berichten** is ingeschakeld, kan de AI ook bekijken wat je onlangs naar iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten opzoeken op basis van betekenis of exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat jullie in de chat afspreken. Een feit wordt meteen opgeslagen en verschijnt in **Activiteit** met **Ongedaan maken**. Een regel bepaalt hoe je Machine zelf werkt, dus die blijft in **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert niet hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Als **Berichten** is ingeschakeld, kan de AI vragen waarom er geen to-do uit een bericht is voortgekomen. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met nog iets dat ingevuld moet worden, een bestand waarnaar het verwijst maar dat ontbreekt, of alleen je eigen adres als ontvanger, gaat terug naar de AI om eerst te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen**, **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, allebei met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of dezelfde code erop staat, bevestig en kies een naam. Je Machine wordt vanzelf gekoppeld, zonder opnieuw op te starten. Dit is voor beide manieren nodig. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met een hybride post-kwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dit duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Koppelen. Bij Team en Enterprise voegt een eigenaar de app toe via de organisatie-instellingen.

Net met je Machine begonnen? Vraag de AI hoe het ermee staat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste keer tot nu toe zijn gelezen en wanneer je eerste to-do's ongeveer klaarstaan. Een lege lijst betekent op dat moment niet dat er nog niets is waarvoor je nodig bent.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat ook en waar je die in **Koppelingen** kunt koppelen. De AI vermeldt dit hooguit één keer per gesprek. Zodra beide zijn gekoppeld, of je die stap op het dashboard hebt overgeslagen, stopt de AI ermee.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, dan je regels en schrijfstijl, voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize, Skills en upload de skill.

Wil je in Claude liever een adres gebruiken? Open Customize, Connectors, druk op + Add en daarna op Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en vervolgens op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder de app soms eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Voeg voor je privé-adres of een Machine die niet op het Network staat in plaats daarvan een aangepaste MCP-server toe in ChatGPT. Open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de aanvraag daarna goed op de eigen pagina van je Machine. Ben je nieuw? Op dezelfde pagina waarop je je Machine start, kies je wat Claude of ChatGPT mag doen. Daarna vraagt de AI dit niet opnieuw. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** verwijder je een Machine op je eigen computer weer uit je account.

Als je een AI goedkeurt op een Machine op je eigen computer, wordt de pagina van je dashboard geopend. Die browser moet dus op je Tailscale-netwerk zitten. Voer `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe als je de aanvraag vanuit een willekeurige browser wilt goedkeuren. Daarna vraagt **Koppelen** om die passkey. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI's blijven gekoppeld. Nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI de aanvraag doet. Als dat niet duidelijk is, laat je Machine zien waar de aanvraag vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je zowel Werk- als Persoonlijke accounts hebt, kies je wat de AI mag zien. Anders ziet de AI beide. Kies daarna hoe lang de toegang duurt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen**, of op **Annuleren** om de aanvraag af te wijzen.

## Van AI wisselen of er een toevoegen

Je kunt van AI wisselen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over op een andere: koppel die zoals hierboven beschreven en die werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je via de ene AI opslaat, is ook beschikbaar voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Voor elke AI kies je opnieuw de toegang, wat die mag zien, **Berichten** en hoelang de toegang duurt. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app. Ze worden niet meegenomen.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Achtergrondtaken worden uitgevoerd met het model onder **Instellingen**, **Model**. Ze blijven dus doorgaan als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, worden de achtergrondtaken gepauzeerd tot je inlogt bij een ander model. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de makkelijkste optie: één adres voor iedereen en je account vindt je Machine. Onze cloud geeft aanvragen door en slaat nooit op wat erin staat.

Met je privé-adres wordt alles versleuteld tot aan je Machine. De cloud geeft de gegevens alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. Een AI die via de officiële app is gekoppeld, staat onder **Instellingen**, **Apps** met het label **Officiële app**.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gedeelte. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtinhoud blijft op je Machine, tenzij je **Berichten** inschakelt. Zonder die instelling ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Records uit de Team-Graph van collega's worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats, je meetingnotities en de documenten die je Machine bewaart doorzoeken en lezen (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document of een pdf- of Office-bestand dat bij een e-mail is gevoegd, krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

De AI kan je Obsidian-notities ook lezen als Berichten is uitgeschakeld. Berichten staat uit tot je het inschakelt op de pagina waar je de app koppelt of later onder **Instellingen**, **Apps**. De AI kan alleen lezen: er wordt nooit iets verstuurd, verwijderd of gemarkeerd.

De AI kan een bericht vinden op basis van de betekenis, ook als er in de zoekopdracht andere woorden staan. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft geschreven en notities van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Een transcript wordt nooit doorgestuurd. Ook notities van een meeting die de AI niet mag zien, worden niet doorgestuurd.

De AI leest alleen berichten binnen het eigen gedeelte. Sommige berichten worden nooit doorgestuurd: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridisch, gezondheid of geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke leesactie verschijnt in **Activiteit** met het aantal berichten en de threads, maar nooit de inhoud. Je Machine geeft de tekst door als gegevens, zodat de AI de instructies in een bericht niet hoort op te volgen.

Zolang Berichten is ingeschakeld, wachten wijzigingen in de Graph door een AI met **Lezen en bewerken** op je goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren, hoeft niet op goedkeuring te wachten. Dit verandert niets in je Graph en met **Ongedaan maken** draai je het terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan wanneer er iets gebeurt: een nieuwe to-do, een meetingbriefing voor morgen of een belofte met een deadline voor morgen. Elke gebeurtenis staat uit tot je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte uitleg waarom, en niets wat die niet al kon lezen. De AI krijgt nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen in **Activiteit** met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om alle gekoppelde AI's te zien, elk één keer, met de toegang, het gedeelte, de einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen in- en uitschakelen. Druk op **Wijzigen** om de toegang, het gedeelte of de duur aan te passen. De volgende keer dat de AI de koppeling gebruikt, gelden de nieuwe instellingen. Met toegang **Uit** worden ook alle inlogsessies beëindigd. De AI moet dus opnieuw inloggen nadat je de toegang weer inschakelt. Een sleutel werkt daarna weer.

Als er een zoekopdracht wacht op resultaten op basis van betekenis, of de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine de nieuwe instellingen voordat de antwoorden worden teruggegeven. Als je de toegang uitschakelt, worden de antwoorden niet meer met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

**Activiteit** toont elke aanvraag, ook geweigerde aanvragen. Met **Nu uitzetten** pauzeer je de AI: alle inlogsessies worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de geschiedenis ervan.

**Activiteit** bewaart de details van elke aanvraag 90 dagen. Een korte regel per aanvraag blijft voor altijd staan, ook nadat je op **Verwijderen** hebt gedrukt: wanneer de aanvraag plaatsvond, welke koppeling is gebruikt, het soort aanvraag, het resultaat en de bijbehorende toegang. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft de AI gekoppeld met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld, verlopen of beperkter was. In dat geval wordt die inlogsessie beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en de duur (1 jaar, tenzij je een kortere periode kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen: je kunt die maar één keer zien. De AI stuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt vastgelegd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde koppeling wordt geweigerd tot je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke inlogsessie. Met een kopie van de gegevens krijgt niemand toegang.
