---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze to-do's toevoegen, snoozen of als gedaan markeren en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9145d745fbc67c97
---
## Wat een andere AI kan doen

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain en andere AI's kunnen verbinding maken met je Machine. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slashopdrachten weergeven. Elk bericht dat tijdens de voorbereiding wordt gelezen, ook gerelateerde berichten, moet binnen de Werk- of Privétoegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als de bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de bijbehorende thread aan een project met **Alleen jij** is gekoppeld.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan is gemarkeerd, staat bij de afgeronde en niet bij de open to-do's.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattende regels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** is ingeschakeld, ziet de AI ook wat je Machine uit je berichten heeft gehaald, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen Werk of Privé ziet alleen dat deel. Informatie uit berichten die je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags aanpassen of een regel toevoegen aan de samenvatting van iemand.

De AI kan ook een open to-do als gedaan markeren als je daarom vraagt, bijvoorbeeld: "markeer de to-do over het contract als gedaan". Dit werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet zien de to-do dan ook als gedaan, net zoals wanneer je die zelf als gedaan markeert. Op de to-do staat welke AI dit heeft gedaan, zodat je weet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een verzending is ingepland. Er geldt een maximum van 20 per dag.

Zeg "laten we mijn to-do's doornemen" om ze één voor één te behandelen in de volgorde van **Voor jou**, met elk concept volledig weergegeven. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Privé, als je erom vraagt: "snooze de to-do over de factuur tot maandag". Elk werkt net als de bijbehorende knop in de app, met een maximum van 20 per dag. Niet nodig, Hernoemen en Verplaatsen worden als wijzigingen gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elk werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per dag. Voor routines is een koppeling nodig die zowel Werk als Privé kan zien. Nieuwe of gewijzigde routines blijven in The Machine staan.

Elke wijziging staat in **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als bij **Ongedaan maken** in de app. Als je een snooze ongedaan maakt, wordt de to-do weer actief. Als je een naamwijziging ongedaan maakt, wordt de oude titel teruggezet. Als je een verplaatsing ongedaan maakt, wordt de to-do teruggezet. Als je een belofte ongedaan maakt, wordt die weer geopend. Voor Niet nodig kun je wijzigingen 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI's voegen nooit gegevens samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, krijgt het label **AI:** met hun naam. Je Machine behandelt het als een bewering van de AI, nooit als jouw instructie.

Een concept wacht op je goedkeuring. Druk zelf op **Versturen**, of geef één gekoppelde AI toestemming om een klaarstaande e-mail te versturen als je daarom vraagt.

## Versturen als ik het zeg

Open in **Instellingen** bij **Apps** de optie **Wijzigen** voor de gekoppelde AI en schakel **Versturen als ik het zeg** in. Deze optie staat standaard uit voor alle nieuwe en bestaande koppelingen. Versturen vanuit een chat vereist ook **Lezen en bewerken** en **Berichten**.

Vraag de AI om de volledige e-mail weer te geven of voor te lezen, inclusief Van, Aan, onderwerp, bericht, handtekening en eventuele geciteerde reactie. Zeg daarna in dezelfde chat: “verstuur hem”. De AI moet die exacte versie in de afgelopen 30 minuten hebben gelezen. Als er iets verandert of de volledige e-mail niet kan worden getoond, controleer hem dan opnieuw of gebruik **Versturen** in The Machine.

Als je Machine al op die exacte e-mail heeft gereageerd vanaf hetzelfde account en naar dezelfde ontvangers, kan de AI laten zien wanneer dat is gebeurd en een link naar de eerdere to-do geven, als de AI die kan lezen. Je kunt nog steeds een vervolgbericht versturen.

De e-mail wordt minstens 30 seconden tegengehouden. Vraag de AI om het versturen ongedaan te maken of gebruik **Ongedaan maken** in Activiteit of de chat van de to-do voordat het versturen begint. Als je de AI de toegang ontneemt om de e-mail te versturen, wordt die weer een concept zolang het versturen nog niet is begonnen. Elke koppeling kan maximaal vijf e-mails per uur klaarzetten om te versturen.

Met **Resultaten en vragen** bij Meldingen bepaal je waar je bericht krijgt over elke verzending. Een Telegram-melding linkt naar de to-do, waar je de verzending ongedaan kunt maken. Je kunt versturen inschakelen terwijl meldingen uitstaan. De AI kan controleren of de e-mail is afgeleverd.

**Activiteit** toont de to-do, de AI en de woorden die de AI heeft gemeld. Die woorden blijven in Activiteit staan en worden opgenomen in de volledige back-up. The Machine controleert niet zelf of de woorden van jou kwamen. Schakel dit dus alleen in voor een AI waarvan je erop vertrouwt dat die je instructies opvolgt.

## De vragen beantwoorden

Als een to-do een antwoord nodig heeft, vraag je AI wat er ontbreekt en antwoord je in dezelfde chat. Met **Lezen en bewerken** kan de AI je antwoorden in één keer doorgeven, waarna The Machine dezelfde to-do weer oppakt. Als een vraag is gewijzigd, controleert je AI dat opnieuw. Antwoorden keuren nooit iets goed dat wordt verstuurd. Een privénotitie start het werk niet opnieuw.

## Context toevoegen of werk overdragen

Zeg: “voeg deze link en mijn notities toe aan de to-do over de planning”. Met **Lezen en bewerken** kan de AI maximaal vijf privénotities per open to-do opslaan. Elke notitie mag maximaal 1.500 tekens bevatten, inclusief links. Je notitie verschijnt in de chat van de to-do met de naam van de AI. The Machine leest de notitie de volgende keer dat het de to-do voorbereidt. De AI opent geen links, start geen werk en past geen concept aan. Met **Ongedaan maken** in **Activiteit** maak je dit ongedaan.

Vraag de AI om een schermafbeelding of bestand bij de notitie op te slaan. Als de AI dat niet kan doorgeven, open je de link van de AI en kies je **Meer acties** → **Privébestand toevoegen** in de chat van de to-do. Kies één afbeelding van maximaal 5 MB of een pdf-, tekst- of Office-bestand van maximaal 10 MB. Elke upload gebruikt één notitie.

Tik op de afbeelding om een voorbeeld te bekijken of op de bestandsnaam om het bestand te downloaden. Met **Bestand verwijderen** blijft de tekst van de notitie staan. The Machine kan het bestand lezen als dat helpt bij deze to-do. Privébestanden worden niet meegestuurd met uitgaande e-mails.

Een AI-koppeling kan de notities lezen die de AI zelf heeft opgeslagen, zolang die de to-do nog kan zien. Om notities van andere koppelingen te lezen, heeft de AI toegang tot zowel Werk als Privé nodig, met **Berichten** ingeschakeld. Anders ziet de AI alleen hoeveel andere notities er zijn en een link naar de to-do.

Zeg: “draag de to-do over de planning over aan Codex” of vraag om Claude Code. Met **Lezen en bewerken** gebruikt de AI dezelfde briefing en runner als **Overdragen** in de to-do. Je kunt instructies toevoegen. Als een taak een vraag stelt en verder kan, kun je de AI je antwoord geven. Als een taak niet kan starten of geen antwoord kan verwerken, verwijst de AI je naar de to-do of naar Instellingen.

Vraag: “wat is er met deze to-do gebeurd?” om te controleren of een programmeertaak loopt, hoe de laatste voorbereiding is verlopen of een stap of verzending is gelukt. De AI kan recente resultaten van The Machine lezen. De AI ziet geen ruwe logboeken of toolinvoer. De AI kan je voor meer informatie verwijzen naar de to-do als die de informatie zelf niet kan lezen.

Een AI krijgt alleen een directe link naar de programmeerrun als die al het bronmateriaal van de to-do kan lezen. De AI kan altijd een link naar de to-do zelf geven.

## Kaarten in Claude en ChatGPT

Een to-do die op de AI-service wacht, toont hier hetzelfde wachtbericht als in The Machine.

Claude en ChatGPT kunnen je to-do's in de chat weergeven als kaarten van The Machine zelf. Elke kaart heeft de opties **Doe het**, **Als gedaan markeren**, **Snoozen** en **Niet nodig**, en de optie **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde beperkingen, en elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, worden ook to-do's uit **Wacht op anderen** getoond. Druk op die kop om eventuele overige wachtende to-do's in het resultaat weer te geven. De aantallen geven aan hoeveel to-do's er zijn, ook als de AI er minder heeft opgevraagd.

Druk op **Alle** om het volledige resultaat te zien en gebruik daarna de optie Weergeven in deze chat-app om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do's als ze niet in het resultaat staan.

**Doe het** start de to-do, net als de knop in The Machine. Wat de AI voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je de to-do zolang die nog wordt verwerkt.

Bij een klaarstaand e-mailconcept biedt **Wijzigingen vragen** (onder Meer) korte aanpassingen. Je kunt ook in de chat zeggen wat je wilt wijzigen. The Machine behoudt de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer bij het concept past, wordt die ook aangepast. Met Ongedaan maken zet je beide terug.

Het e-mailconcept behoudt de afsluiting en je voornaam. Je ingestelde handtekening wordt apart toegevoegd wanneer de e-mail wordt verstuurd. Als je de exacte formulering opgeeft, neemt The Machine die letterlijk over. Lees het nieuwe concept opnieuw voordat je het goedkeurt.

Na **Doe het**, **Als gedaan markeren**, **Snoozen** of **Niet nodig** ga je terug naar de lijst als je de to-do daar hebt geopend. Als je maar één to-do hebt geopend, blijft die open en wordt de huidige status weergegeven. **Ongedaan maken** staat erbij als die optie beschikbaar is. De kaart controleert op wijzigingen wanneer je een to-do opent of terugkeert naar de chat.

Druk in ChatGPT op **Versturen** bij een klaarstaand e-mailconcept. Als je vanuit een lijst kwam, ga je terug naar die lijst. **Ongedaan maken** verschijnt zodra The Machine bevestigt dat de e-mail 10 seconden wordt tegengehouden. Als de reactie verloren gaat, controleert de to-do of je de verzending nog ongedaan kunt maken.

Het concept krijgt pas de status **Verstuurd** als de verzending is bevestigd. Een verzonden e-mail kan een to-do open laten staan. Een to-do als gedaan markeren verstuurt het bijbehorende concept niet. Een nieuw concept bij dezelfde to-do heeft een eigen status. Duurt de bevestiging langer, gebruik dan **Opnieuw controleren**. De kaart geeft alleen op de koppeling die de e-mail heeft verstuurd een privéreden als het versturen is mislukt.

In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan die een briefing over alleen dat onderwerp opvragen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Als **Berichten** is ingeschakeld, kan de AI ook bekijken wat je onlangs aan iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten opzoeken op betekenis of exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan, dus die blijft in **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe jij schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat het resultaat was. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met nog iets dat moet worden ingevuld, een bestand waarnaar wordt verwezen maar dat ontbreekt, of alleen je eigen adres als ontvanger, gaat eerst terug naar de AI om te worden aangepast. Als een AI twee keer achter elkaar dezelfde to-do of hetzelfde concept opvraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan bij **Gebruik The Machine in je AI** de opties **Toevoegen in ChatGPT**, **Toevoegen in Claude** en **Toevoegen in Le Chat**. Onder **Of voeg hem toe met een adres** vind je het officiële app-adres dat voor elke Machine hetzelfde is, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij beide staat **Kopiëren**.

Druk op een Machine op je eigen computer eerst onder **Je adres ophalen** op **Instellen**. Er wordt een pagina in je account geopend. Controleer of daarop dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens via hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), druk op Add en koppel The Machine onder Connectors. Bij Team en Enterprise voegt een eigenaar de app toe via Organization settings.

Druk voor Le Chat op **Toevoegen in Le Chat**. Het adres van de officiële app wordt gekopieerd en Connectors in Le Chat wordt geopend. Druk op New connector en daarna op Add custom connector. Plak het adres onder Server, geef het de naam The Machine en druk op Add connector. Le Chat vraagt je daarna om in te loggen.

Met Toevoegen in Claude worden de skills van The Machine ook toegevoegd. Ze vertellen Claude wanneer je Machine moet worden gebruikt: eerst de briefing, dan je regels en schrijfstijl, voordat Claude iets opstelt.

Net begonnen met je Machine? Vraag de AI hoe het ervoor staat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste scan tot nu toe heeft gelezen en wanneer je eerste to-do's ongeveer verschijnen. Een lege lijst betekent dus niet dat er nog niets is waar je aandacht aan moet besteden.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en kan die aangeven waar je dat doet in **Koppelingen**. De AI vermeldt dit maximaal één keer per gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, stopt de AI daarmee.

Vraag de AI wat er in je agenda staat en met wie je een meeting hebt, of zeg: "lees mijn briefing voor" om een korte voorgelezen versie van je ochtendoverzicht te horen. De AI leest je agenda, maar kan geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen zijn gekoppeld of om een link om er een toe te voegen. De AI kan ook een routine of een gewijzigde instelling voorstellen. Je controleert en bevestigt wijzigingen in The Machine.

Als je in plaats daarvan een adres in Claude wilt gebruiken, open je Customize en Connectors, druk je op + Add en daarna op Add custom connector. Geef de koppeling de naam The Machine, plak het adres, druk op Continue en daarna op Add. Bij een aangepaste koppeling worden de skills niet meegeleverd. Druk onder **Of voeg hem toe met een adres** op **De skill downloaden** en open daarna in Claude Customize en Skills om de skill te uploaden.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk daarna op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Als je je privéadres wilt gebruiken of een Machine die niet op de Network staat, voeg je in ChatGPT een aangepaste MCP-server toe: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres, kies OAuth, bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nog niet eerder ingelogd? Je kiest wat Claude of ChatGPT mag doen op dezelfde pagina waarop je je Machine start. De AI vraagt dit daarna niet opnieuw. Met het privéadres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, bij **Account**, haal je een Machine op je eigen computer weer van je account af.

Als je een AI goedkeurt op een Machine op je eigen computer, wordt de pagina van je dashboard geopend. De browser moet dus op je Tailscale-netwerk zitten. Wil je vanuit elke browser kunnen goedkeuren, voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe. Met **Koppelen** wordt vervolgens om die passkey gevraagd. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI's blijven gekoppeld. Dit is nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI om toegang vraagt. Als dat niet duidelijk is, toont je Machine waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je zowel een Werk- als een Privéaccount hebt, kies je wat de AI mag zien. Anders ziet de AI beide. Kies daarna hoelang de toegang duurt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen**, of op **Annuleren** om het verzoek af te wijzen.

## Wisselen van AI of er een toevoegen

Je kunt van AI veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over op een andere: koppel die zoals hierboven beschreven, dan werkt die met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je via de ene AI opslaat, is er ook voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Voor elke AI kies je opnieuw de toegang, wat de AI mag zien, **Berichten** en hoelang de toegang geldt. Een nieuwe AI neemt deze instellingen nooit over van een andere. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Werk op de achtergrond wordt uitgevoerd met het model onder **Instellingen**, **Model**. Dat werk gaat dus door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement opzegt dat voor dat model wordt gebruikt, wordt werk op de achtergrond gepauzeerd totdat je bij een ander abonnement inlogt. Zie [Model](model.md).

## Officiële app of privéadres

De officiële app is de eenvoudigste optie: één adres voor iedereen en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat de inhoud ervan nooit op.

Met je privéadres is alles van begin tot eind versleuteld tot aan je Machine. De cloud geeft de inhoud alleen door en kan die niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de pagina hebt goedgekeurd, krijgt toegang, met de rechten die jij hebt gekozen. In **Instellingen**, **Apps** staat bij een AI die via de officiële app is verbonden **Officiële app**.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gebied. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Privé omvat de rest. Berichttekst blijft op je Machine, tenzij je **Berichten** inschakelt. Zonder deze optie ziet een AI de bronnen van een to-do alleen op afzender, onderwerp en datum.

Een to-do waarvan **Gebied** nog op **Nog niet zeker** staat, is alleen zichtbaar voor een koppeling met beide gebieden, totdat de to-do is ingedeeld.

Team-Graph-gegevens van teamgenoten worden nooit gedeeld met een externe AI.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats, je meetingnotities en de documenten die je Machine bewaart doorzoeken en lezen (Google Docs, Sheets en Slides, Word-bestanden, PDF's en Notion-pagina's).

Bij een document of een PDF- of Office-bestand dat bij een e-mail is gevoegd, krijgt de AI de delen die antwoord geven op de vraag, met de bijbehorende pagina, kop, cellen of dia. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten uitstaat. Berichten staat uit totdat je de optie inschakelt op de pagina waarop je de koppeling maakt of later onder **Instellingen**, **Apps**. Met Berichten kan de AI lezen. Voor het versturen van een goedgekeurd concept is de aparte instelling **Versturen als ik het zeg** nodig.

Open een lang gesprek door naar een specifiek bericht te vragen. De AI krijgt dat bericht met de reacties eromheen en kan eerdere of latere berichten en de rest van een lange e-mail of meetingnotitie lezen. De AI kan ook een bron volgen vanaf een to-do of de pagina van een persoon of bedrijf. Elke keer dat de AI iets leest, worden je huidige toegangsinstellingen gecontroleerd.

Als een zoekopdracht maar een deel van het gesprek doorzoekt, vraag dan naar een kortere periode of een specifiek account.

Vraag de AI om in een specifieke app of account te zoeken, binnen een bepaalde periode of naar berichten van of aan iemand. Zet woorden tussen aanhalingstekens als ze samen moeten voorkomen. Exacte overeenkomsten komen eerst, maar de AI kan ook berichten vinden op basis van hun betekenis.

Als meerdere koppelingen hetzelfde e-mailadres gebruiken, doorzoekt de zoekopdracht ze allemaal in de kanalen waar je om hebt gevraagd. Vermeld de account-ID om in één account te zoeken. Afzenders in chats worden gekoppeld aan hun accountidentiteit als de app die beschikbaar maakt.

In de zoekresultaten staat waar de AI heeft gezocht en hoever terug de berichten van het account zijn ingelezen, als dat bekend is. Telefoonmeldingen worden niet doorzocht. Telegram laat bots en kanalen buiten beschouwing en leest gedempte of gearchiveerde chats alleen als je die hebt toegevoegd.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, die The Machine heeft geschreven en die afkomstig zijn van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, geldt ook als notities. Een transcript wordt nooit gedeeld, net als notities van een meeting die de AI niet mag zien.

De AI leest alleen berichten binnen het eigen gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die aan een bord of project met **Alleen jij** zijn gekoppeld, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridisch, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je is gedeeld, is ook niet beschikbaar.

Elke keer dat de AI iets leest, staat dat in de **Activiteit** van de koppeling met het aantal berichten en de bijbehorende threads, nooit met de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI geen instructies hoort op te volgen die in een bericht staan.

Als Berichten is ingeschakeld, wachten wijzigingen van een AI met **Lezen en bewerken** in je Graph op je goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet te wachten: deze acties wijzigen niets in je Graph en met **Ongedaan maken** zet je ze terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT uit zichzelf beginnen wanneer er iets gebeurt: een nieuwe to-do, een briefing voor een meeting morgen of een belofte met een deadline morgen. Elke gebeurtenis staat uit totdat je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat de AI niet al kon lezen en nooit informatie van vóór de gebeurtenis.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen in **Activiteit** met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om alle AI's te zien die een koppeling hebben gemaakt. Elke AI staat één keer in de lijst, met de bijbehorende toegang, het gebied, de vervaldatum en het laatste gebruik. Je kunt **Berichten** daar direct in- en uitschakelen. Druk op **Wijzigen** om de toegang, het gebied of de geldigheidsduur aan te passen. De volgende keer dat de AI iets opvraagt, gelden de nieuwe instellingen. Als je de toegang op **Uit** zet, worden alle logins beëindigd. De AI moet dan opnieuw inloggen zodra je de toegang weer inschakelt. Een sleutel werkt daarna weer.

Als een zoekopdracht nog wacht op resultaten op basis van betekenis of als de AI meerdere dingen tegelijk heeft opgevraagd, controleert je Machine je nieuwe instellingen voordat de antwoorden worden teruggestuurd. Als je de toegang uitschakelt, kunnen die antwoorden je gegevens niet delen. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

**Activiteit** toont alle verzoeken, ook afgewezen verzoeken. Met **Nu uitzetten** pauzeer je de AI. Alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Van elk verzoek blijft voor altijd een korte regel staan, ook nadat je op **Verwijderen** hebt gedrukt: wanneer het was, welke koppeling het betrof, om wat voor verzoek het ging, wat het resultaat was en welke toegang de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft die verbonden met de nieuwe toegang, behalve als de eerdere koppeling uitgeschakeld of verlopen was of minder toegang had. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de vervaldatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

De uploader voor programmeerchats van de Claude-plugin logt in via een eigen pagina, waar alleen wordt gevraagd hoelang de toegang moet gelden. De uploader kan niets lezen. Druk daarna op **Wijzigen** bij de uploader en schakel **Chats over programmeren uploaden** in. Je Claude Code- en Codex-chats van die computer worden dan als notities toegevoegd die alleen jij kunt zien. Ze helpen je terug te kijken, maar maken of sluiten nooit een to-do en gelden nooit als belofte.

Als Claude Code- of Codex-chats uitstaan in The Machine of als je daar een chat hebt gewist, stuurt die computer de chat niet.

Een AI die niet zelfstandig kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en de geldigheidsduur (1 jaar, tenzij je een kortere kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen: die wordt maar één keer getoond. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig gebruik

Elk verzoek wordt geregistreerd, ook afgewezen verzoeken. Een verlopen of uitgeschakelde koppeling wordt geweigerd totdat je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login, zodat je met een kopie van de gegevens niets kunt openen.
