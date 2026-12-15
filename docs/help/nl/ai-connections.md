---
title: Andere AI’s koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do’s en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do’s toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 630f9099602c1512
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI’s kunnen met je Machine worden gekoppeld. Ze kunnen je to-do’s, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een bij naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-opdrachten tonen. Elk bericht dat tijdens de voorbereiding is gelezen, ook gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan lijkt, staat bij de afgeronde to-do’s en niet bij de openstaande.

Vraag wie je nog iets schuldig is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** is ingeschakeld, ziet de AI ook wat je Machine uit je berichten heeft geschreven, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Informatie die is gebaseerd op een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags corrigeren of een regel aan de samenvatting van iemand toevoegen.

Als je erom vraagt, kan de AI ook een openstaande to-do als gedaan markeren, bijvoorbeeld met ‘markeer die over het contract als gedaan’. Dit werkt hetzelfde als **Als gedaan markeren** in de app: op een gedeelde taakpagina en in je Fleet staat de to-do dan ook als gedaan, net als wanneer je die zelf als gedaan markeert. Bij de to-do staat welke AI die heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of er een geplande verzending aan gekoppeld is. Er geldt een maximum van 20 per dag.

Zeg ‘laten we mijn to-do’s doornemen’ om ze één voor één te bekijken, van meest dringend naar minst dringend, met het volledige concept erbij. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je daarom vraagt, bijvoorbeeld: ‘snooze die factuur tot maandag’. Dit werkt telkens hetzelfde als de knop in de app, met een maximum van 20 keer per actie per dag. ‘Niet nodig’, ‘Hernoemen’ en ‘Verplaatsen’ worden als wijzigingen gemarkeerd, zodat je AI-app eerst om bevestiging kan vragen.

De AI kan ook een belofte als afgerond of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Dit werkt telkens hetzelfde als de knop in The Machine, met een maximum van 20 keer per actie per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of aangepaste routines blijven in The Machine.

Elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je een snooze ongedaan maakt, wordt de to-do weer actief. Bij een hernoeming wordt de oude titel teruggezet en bij een verplaatsing wordt de to-do teruggezet. Als je een belofte ongedaan maakt, wordt die weer geopend. Je kunt een markering als niet nodig 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt ‘Ongedaan maken’ niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI’s voegen nooit gegevens samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als een bewering van de AI, nooit als een opdracht van jou.

Een concept blijft staan tot je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit het werk voor een to-do voor je uit.

## Kaarten in Claude en ChatGPT

Claude en ChatGPT kunnen je to-do’s als kaarten van The Machine in de chat tonen, met **Doe het**, **Als gedaan markeren**, **Snoozen** en **Niet nodig** op elke kaart, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde beperkingen, en elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**.

Met **Doe het** start de to-do, net als met de knop in The Machine. Wat wordt voorbereid, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met ‘Ongedaan maken’ stop je de voorbereiding zolang die nog bezig is.

Na een druk op de knop laat de kaart zien wat er is gebeurd, met **Ongedaan maken** erbij. Wat je zelf op de kaart indrukt, telt niet mee voor de dagelijkse limiet van de AI.

In ChatGPT staat een klaar e-mailbericht op de kaart met **Versturen**. Het wordt pas verstuurd als je erop drukt. Daarna kun je het nog een paar seconden **Ongedaan maken**. De AI zelf kan niets versturen. In Claude opent **Nakijken en versturen** het concept in The Machine.

Dit wordt uitgeprobeerd: met `ai_apps` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) schakel je dit in.

## Wat de AI van je leert

Als een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je naar vraagt, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken bij **Leren** en lezen hoe je in elk kanaal schrijft.

De AI kan regels en feiten opzoeken op basis van betekenis of exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel bepaalt hoe je Machine zelf werkt. Daarom blijft die bij **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat ervan terecht is gekomen. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept waarin nog iets moet worden ingevuld, een bestand waarnaar wordt verwezen maar dat niet beschikbaar is, of een concept met alleen je eigen adres erin, wordt teruggestuurd naar de AI om eerst aan te passen. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, allebei met **Kopiëren** erbij.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens via hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dit duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk daarna op Connect. Bij Team- en Enterprise-accounts voegt een eigenaar de app toe via de organisatie-instellingen.

Je Machine net gestart? Vraag de AI hoe het ermee staat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste scan tot nu toe heeft gelezen en wanneer je eerste to-do’s ongeveer klaarstaan. Een lege lijst betekent dan niet dat er nog niets is dat je aandacht nodig heeft.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat ook en weet die waar je die bij **Koppelingen** kunt koppelen. De AI noemt dit hoogstens één keer in een gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, houdt de AI ermee op.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, en vóór het opstellen van iets je regels en schrijfstijl. Druk naast **Claude-skill** op **Downloaden**. Open daarna Customize en Skills in Claude en upload de skill.

Wil je in Claude liever een adres gebruiken? Open dan Customize en Connectors, druk op + Add en vervolgens op Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk daarna op Install plugin. Bij Business- en Enterprise-accounts moet een beheerder dit mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik voor je privé-adres of een Machine die niet op het Network staat liever een aangepaste MCP-server in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nieuw bij The Machine? Op dezelfde pagina waar je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt dit niet opnieuw. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI’s op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken met `/mcp` erachter. Met **Deze Machine ontkoppelen** onderaan **Instellingen** en **Account** haal je een Machine op je eigen computer weer uit je account.

Je Machine laat zien welke AI de aanvraag doet. Als dat niet duidelijk is, laat je Machine zien waar de aanvraag vandaan komt. Koppel de AI alleen als je dit net zelf hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel een Werk- als Persoonlijk account, kies dan wat de AI mag zien. Kies daarna hoe lang de koppeling duurt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om de aanvraag af te wijzen.

## Wisselen van AI of er een toevoegen

Je kunt van AI veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI’s tegelijk of stap over naar een andere: koppel die zoals hierboven beschreven en die werkt met dezelfde Machine.

Je to-do’s, beloftes, Graph, routines, bronnen en alles bij **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is ook beschikbaar voor de volgende. Een regel geldt voor alle AI’s zodra je die goedkeurt.

Voor elke AI kies je opnieuw de toegang, wat die mag zien, of **Berichten** is ingeschakeld en hoelang de koppeling duurt. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. In de eerste briefing kijkt de AI 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee aparte dingen. Achtergrondwerk wordt uitgevoerd op het model onder **Instellingen** en **Model**, dus het gaat door als je een AI verwijdert onder **Instellingen** en **Apps**. Als je het abonnement voor dat model opzegt, wordt achtergrondwerk gepauzeerd tot je bij een ander model inlogt. Bekijk [Model](model.md).

## Officiële app of privé-adres

De officiële app is de eenvoudige optie: één adres voor iedereen en je account vindt je Machine. Onze cloud stuurt aanvragen door en slaat de inhoud ervan nooit op.

Met je privé-adres is alles versleuteld tot aan je Machine. De cloud stuurt de aanvragen alleen door en kan ze niet lezen.

In beide gevallen bepaalt je Machine wat er gebeurt. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. In **Instellingen** en **Apps** staat bij een AI die via de officiële app is gekoppeld **Officiële app**.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gebied. Werk omvat de to-do’s en beloftes van je werkaccounts, mensen van je werk, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine tenzij je **Berichten** inschakelt. Zonder die instelling ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Gegevens van teamgenoten in de Team-Graph worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, evenals de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf’s en Notion-pagina’s).

Bij een document, pdf of Office-bestand dat bij een e-mail is gevoegd, krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

De AI kan je Obsidian-notities ook lezen als **Berichten** is uitgeschakeld. **Berichten** staat uit tot je het inschakelt op de pagina waar je de AI koppelt of later via **Instellingen** en **Apps**. De AI kan alleen lezen: die verstuurt of verwijdert niets en markeert niets.

De AI kan een bericht vinden op basis van de betekenis, ook als er andere woorden worden gebruikt. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

De AI leest alleen berichten binnen het eigen gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en loginlinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridische zaken, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke leesactie verschijnt in **Activiteit**, met het aantal berichten en de threads, maar nooit de tekst zelf. Je Machine geeft de tekst door met de markering dat het om gegevens gaat. De AI hoort instructies in een bericht dus niet op te volgen.

Zolang **Berichten** is ingeschakeld, worden wijzigingen die een AI met **Lezen en bewerken** in je Graph aanbrengt, eerst op jouw goedkeuring gewacht. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren wordt niet uitgesteld: dit verandert niets in je Graph en met **Ongedaan maken** draai je de wijziging terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan wanneer er iets gebeurt, bijvoorbeeld als er een nieuwe to-do is, een briefing voor een meeting van morgen nodig is of een belofte morgen een deadline heeft. Elke gebeurtenis staat uit tot je die inschakelt via **Wijzigen**. De AI krijgt dan de titel en een korte toelichting, en niets wat die niet al kon lezen. De AI krijgt nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen in **Activiteit** met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen** en **Apps** om elke AI te zien die verbinding heeft gemaakt, één keer per AI, met de toegang, het gebied, de einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen in- of uitschakelen. Druk op **Wijzigen** om de toegang, het gebied of de duur aan te passen. Bij het volgende verzoek gelden de nieuwe instellingen. Als je de toegang op **Uit** zet, beëindig je ook alle logins. De AI moet dus opnieuw inloggen als je de toegang weer inschakelt. Een sleutel werkt weer zodra je de toegang opnieuw inschakelt.

Als er zoekresultaten op betekenis worden afgewacht of de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine de nieuwe instellingen voordat de antwoorden worden teruggestuurd. Als je de toegang uitschakelt, worden die antwoorden niet met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine.

**Activiteit** toont elk verzoek, ook geweigerde verzoeken. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de geschiedenis.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Een korte regel per verzoek blijft altijd bewaard, ook nadat je de AI hebt **Verwijderen**: wanneer het gebeurde, welke koppeling werd gebruikt, om wat voor verzoek het ging, wat het resultaat was en welke toegang de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft die verbonden met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld of verlopen was, of minder toestond. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Kies bij **Sleutel toevoegen** een naam, de toegang en hoelang die geldig is (1 jaar, tenzij je een kortere periode kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen: die wordt maar één keer getoond. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elk verzoek wordt geregistreerd, ook geweigerde verzoeken. Een verlopen of uitgeschakelde koppeling wordt geweigerd totdat je die aanpast. Je Machine bewaart alleen een vingerafdruk van elke login. Een kopie van de gegevens geeft dus geen toegang.
