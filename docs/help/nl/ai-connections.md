---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 90cd5ab836dc1ad5
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen met je Machine koppelen. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps met ondersteuning voor MCP-prompts kunnen ze ook als slashopdrachten tonen. Elk bericht dat de voorbereiding heeft gelezen, ook gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

Ze zien elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan lijkt, staat tussen de afgeronde to-do's en niet tussen de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** aanstaat, ziet de AI ook wat je Machine op basis van je berichten heeft geschreven, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Informatie die gebaseerd is op een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, gegevens, velden en tags corrigeren of een regel toevoegen aan iemands samenvatting.

Als je erom vraagt, kan de AI ook een openstaande to-do als gedaan markeren, bijvoorbeeld met «markeer die over het contract als gedaan». Dat werkt net als **Als gedaan markeren** in de app: op een gedeelde taakpagina en in je Fleet staat de to-do ook als gedaan, net zoals wanneer je die zelf als gedaan markeert. Bij de to-do staat welke AI die heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of zolang er een verzending gepland staat. Dit kan maximaal 20 keer per dag.

Zeg «laten we mijn to-do's doornemen» om ze één voor één te bekijken, te beginnen met de meest urgente en met het volledige concept erbij. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je erom vraagt, bijvoorbeeld: «snooze die over de factuur tot maandag». Elke actie werkt net als de bijbehorende knop in de app en kan maximaal 20 keer per dag. Acties voor Niet nodig, Hernoemen en Verplaatsen worden als wijzigingen gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elke actie werkt net als de bijbehorende knop in The Machine en kan maximaal 20 keer per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging staat in **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Een snooze ongedaan maken haalt de snooze weg, een hernoeming ongedaan maken herstelt de oude titel en een verplaatsing ongedaan maken zet de to-do terug. Als je een belofte ongedaan maakt, wordt die weer geopend. Voor Niet nodig kun je de actie 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI's voegen nooit gegevens samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als hun bewering, nooit als jouw instructie.

Een concept wacht tot je het leest en zelf op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit het werk van een to-do voor je uit.

## Kaarten in Claude en ChatGPT

Claude en ChatGPT kunnen je to-do's in de chat tonen als eigen kaarten van The Machine, met **Doe het**, **Als gedaan markeren**, **Snoozen**, **Niet nodig** en **Openen in The Machine** op elke kaart. Een knop doet hetzelfde als wanneer je de AI erom vraagt: met dezelfde limieten, en elke wijziging staat in **Activiteit** met **Ongedaan maken**.

**Doe het** start de to-do net als de knop in The Machine. Wat de AI voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je de actie zolang die nog bezig is.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** onder Meer korte aanpassingen. Je kunt ook in de chat zeggen wat je wilt wijzigen. The Machine herschrijft alleen de tekst van het concept en toont de nieuwe versie. De ontvangers en bijlagen blijven hetzelfde. Je drukt nog steeds zelf op Versturen. Met Ongedaan maken herstel je het oude concept.

Na een druk op de knop toont de kaart wat er is gebeurd, met **Ongedaan maken** erbij. Wat je zelf op de kaart doet, telt niet mee voor de dagelijkse limiet van de AI.

In ChatGPT staat een klaargezet e-mailconcept op de kaart met **Versturen**. Het wordt pas verstuurd als je erop drukt. Je hebt daarna een paar seconden om de actie **Ongedaan maken**. De AI zelf kan niets versturen. In Claude opent **Nakijken en versturen** het concept in The Machine.

We testen dit nog: met `ai_apps` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) zet je het aan.

## Wat de AI van je leert

Als een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft.

De AI kan regels en feiten opzoeken op betekenis of op exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan. Daarom blijft die in **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is aangemaakt, hoe die is veranderd en wat eruit is voortgekomen. Als **Berichten** aanstaat, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met nog iets dat ingevuld moet worden, een bestand waarnaar het verwijst maar dat ontbreekt, of alleen je eigen adres als ontvanger, gaat eerst terug naar de AI om te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij elk adres staat **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met een hybride post-kwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de directory van Claude](https://claude.ai/directory/the-machine) en druk daarna op Connect. Bij Team en Enterprise voegt een eigenaar de app toe via de organisatie-instellingen.

Je Machine net gestart? Vraag de AI hoe het ermee gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste scan tot nu toe heeft gelezen en wanneer je eerste to-do's ongeveer klaarstaan. Een lege lijst betekent dan niet dat er nog niets is dat je aandacht nodig heeft.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en waar je die kunt koppelen bij **Koppelingen**. De AI vermeldt dit maximaal één keer per gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, stopt de melding.

De skill van The Machine vertelt Claude wanneer die je Machine moet gebruiken: eerst de briefing, daarna je regels en schrijfstijl, voordat de AI iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize en Skills en upload de skill.

Wil je in Claude liever een adres gebruiken? Open dan Customize en Connectors, druk op + Add en vervolgens op Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk daarna op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een Machine die in de cloud wordt gehost, en met een Machine op je eigen computer zodra die een adres heeft.

Wil je je privé-adres gebruiken of een Machine die niet op de Network staat? Voeg dan in ChatGPT een aangepaste MCP-server toe: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nog niet eerder gekoppeld? Op dezelfde pagina waar je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt dit daarna niet opnieuw. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen** en **Account** haal je een Machine op je eigen computer weer uit je account.

Als je op een Machine op je eigen computer een AI goedkeurt, opent de pagina van je dashboard. Die browser moet dus verbonden zijn met je Tailscale-netwerk. Wil je goedkeuren vanuit een willekeurige browser? Voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe. Bij **Koppelen** wordt dan om die passkey gevraagd. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI's blijven gekoppeld. Dit is nog niet getest op een Mac of Windows.

Je Machine toont welke AI om toegang vraagt. Als dat niet duidelijk is, toont je Machine waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel een Werk- als een Persoonlijk account? Kies dan wat de AI mag zien. Anders ziet de AI beide. Kies daarna hoelang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om het verzoek zonder wijzigingen terug te sturen.

## Van AI wisselen of een AI toevoegen

Je AI kan veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over naar een andere: koppel die zoals hierboven beschreven en de AI werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je via de ene AI opslaat, is er ook voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Je kiest voor elke AI opnieuw de toegang, wat die mag zien, of **Berichten** aanstaat en hoelang de toegang geldt. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Achtergrondwerk draait op het model onder **Instellingen** en **Model**. Dat werk gaat dus door als je een AI verwijdert onder **Instellingen** en **Apps**. Als je het abonnement voor dat model opzegt, wordt achtergrondwerk gepauzeerd totdat je bij een ander model inlogt. Bekijk [Model](model.md).

## Officiële app of privé-adres

De officiële app is de eenvoudigste manier: iedereen gebruikt hetzelfde adres en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat de inhoud ervan nooit op.

Met je privé-adres is alles versleuteld tot aan je Machine. De cloud geeft de inhoud alleen door en kan die niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. Een AI die via de officiële app is gekoppeld, staat in **Instellingen** en **Apps** met het label **Officiële app**.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gebied. Werk omvat de to-do's en beloftes uit je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine tenzij je **Berichten** aanzet. Zonder die instelling ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Team-Graph-gegevens van je teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, plus de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document of een pdf- of Office-bestand dat aan een e-mail is toegevoegd, krijgt de AI de onderdelen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere resultaten van AI's en markeert die als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten uitstaat. Berichten staat uit totdat je het aanzet, op de pagina waar je de AI koppelt of later via **Instellingen** en **Apps**. De AI kan alleen lezen en verstuurt, verwijdert of markeert nooit iets.

De AI kan een bericht vinden op basis van de betekenis, ook als de zoekopdracht andere woorden gebruikt. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

De AI leest alleen berichten binnen het eigen gebied. Sommige berichten worden nooit doorgestuurd: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridisch, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document, of een document dat niet meer met je is gedeeld, is ook niet meer beschikbaar.

Elke leessessie staat in **Activiteit**, met het aantal berichten en de threads, nooit de tekst zelf. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang Berichten aanstaat, wachten wijzigingen aan de Graph van een AI met **Lezen en bewerken** op je goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren wacht niet op goedkeuring. Die acties veranderen niets in je Graph en met **Ongedaan maken** maak je ze ongedaan.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan als er iets gebeurt: er komt een nieuwe to-do bij, er wordt een briefing voor een meeting van morgen gemaakt of er loopt morgen een belofte af. Elke gebeurtenis staat uit totdat je die aanzet via **Wijzigen**. De AI krijgt dan de titel en een korte toelichting, maar niets wat die niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen staan in **Activiteit** met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen** en **Apps** om elke AI te zien die is gekoppeld, één keer per AI, met de toegang, het gebied, de einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen aan- en uitzetten. Druk op **Wijzigen** om de toegang, het gebied of de looptijd aan te passen. De nieuwe instellingen gelden vanaf het volgende verzoek. Met toegang **Uit** eindigt ook elke login, dus moet de AI opnieuw inloggen nadat je de toegang weer aanzet. Een sleutel werkt weer zodra je de toegang opnieuw aanzet.

Als er een zoekopdracht op resultaten op basis van betekenis wacht of de AI meerdere dingen tegelijk heeft opgevraagd, controleert je Machine je nieuwe instellingen voordat die de antwoorden terugstuurt. Als je de toegang uitzet, worden die antwoorden niet meer met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

**Activiteit** toont elk verzoek, ook geweigerde verzoeken. Met **Nu uitzetten** pauzeer je de AI: alle logins eindigen, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Een korte regel per verzoek blijft voor altijd staan, ook na **Verwijderen**: wanneer het gebeurde, welke koppeling het betrof, om wat voor verzoek het ging, de uitkomst en de toegang die de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft die gekoppeld met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld of verlopen was, of minder rechten gaf. In dat geval eindigt die login. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Druk onder **Sleutel toevoegen** op **Sleutel maken**, geef de sleutel een naam en kies de toegang en hoelang die geldig is (1 jaar, tenzij je een kortere periode kiest). Kopieer de sleutel meteen, want je ziet die maar één keer. De AI stuurt de sleutel mee als `Authorization: Bearer <key>`.

## Houd het veilig

Elk verzoek wordt geregistreerd, ook geweigerde verzoeken. Een verlopen of uitgeschakelde koppeling wordt geweigerd totdat je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login, dus met een kopie van de gegevens kan niemand ergens in.
