---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do's toevoegen, snoozen of als gedaan markeren en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: a347fee16fbe064a
---
## Wat een andere AI kan doen

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain en andere AI's kunnen met je Machine koppelen. Ze kunnen je to-do's, beloften, teambriefings, actieve skills en de personen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of een skill op naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-opdrachten tonen. Elk bericht dat tijdens het voorbereiden is gelezen, ook gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als de bronnen privé zijn, ontbreken of niet zijn opgeslagen. Een antwoord is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst met **To-do's** staat, met dezelfde status. Een to-do die klaar lijkt, staat dus bij de afgeronde to-do's en niet bij de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattende regels die je hebt geschreven, plus de beloften op de pagina van die persoon.

Als **Berichten** is ingeschakeld, ziet de AI ook wat je Machine uit je berichten heeft opgeschreven, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling die alleen Werk of Persoonlijk mag zien, ziet alleen dat deel. Informatie die afkomstig is uit een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of een e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags aanpassen of een regel aan de samenvatting van een persoon toevoegen.

Op verzoek kan de AI ook een openstaande to-do als gedaan markeren, bijvoorbeeld als je zegt: ‘Markeer die over het contract als gedaan.’ Dat werkt net als **Als gedaan markeren** in de app. Een gedeelde taakpagina en je Fleet zien dan ook dat de to-do is afgerond, net als wanneer je die zelf als gedaan markeert. Bij de to-do staat welke AI die heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of terwijl er een verzending is ingepland. Er geldt een limiet van 20 per dag.

Zeg ‘Laten we mijn to-do's doornemen’ om ze één voor één te bekijken, in de volgorde van **Voor jou**, met elk concept volledig in beeld. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je erom vraagt, bijvoorbeeld: ‘Snooze die factuur tot maandag.’ Elk werkt zoals de bijbehorende knop in de app, met een limiet van 20 per actie per dag. ‘Niet nodig’, ‘Hernoemen’ en ‘Verplaatsen’ worden als wijzigingen gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elke actie werkt zoals de bijbehorende knop in The Machine, met een limiet van 20 per actie per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of aangepaste routines blijven in The Machine.

Elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**. Als je een to-do die als gedaan is gemarkeerd ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je een snooze ongedaan maakt, verschijnt de to-do weer. Als je een naamwijziging ongedaan maakt, wordt de oude titel hersteld. Als je een verplaatsing ongedaan maakt, wordt de to-do teruggezet. Als je een belofte ongedaan maakt, wordt die weer geopend. Voor ‘Niet nodig’ kun je 5 minuten lang **Ongedaan maken** gebruiken, net als in de app.

Net als in de app kun je niet ongedaan maken wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI's voegen records nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine beschouwt dit als een bewering van de AI, nooit als een instructie van jou.

Een concept wacht op jouw goedkeuring. Druk zelf op **Versturen** of geef één gekoppelde AI toestemming om een klaarstaande e-mail te versturen wanneer je daarom vraagt.

## Versturen als ik het zeg

Open in **Instellingen** bij **Apps** de optie **Wijzigen** voor de gekoppelde AI en schakel **Versturen als ik het zeg** in. Deze optie staat uit voor alle nieuwe en bestaande koppelingen. Versturen vanuit de chat vereist ook **Lezen en bewerken** en **Berichten**.

Vraag de AI om de hele e-mail te tonen of voor te lezen, inclusief Van, Aan, onderwerp, bericht, handtekening en eventuele geciteerde antwoorden. Zeg daarna ‘verstuur hem’ in dezelfde chat. De AI moet precies die versie in de afgelopen 30 minuten hebben gelezen. Als er iets verandert of de e-mail niet volledig kan worden getoond, controleer hem dan opnieuw of gebruik **Versturen** in The Machine.

Als je Machine al op precies die e-mail heeft gereageerd vanuit hetzelfde account en aan dezelfde ontvangers, kan de AI laten zien wanneer dat is gebeurd en een link naar de eerdere to-do tonen, als de AI die kan lezen. Je kunt nog steeds een vervolgbericht versturen.

De e-mail wordt minstens 30 seconden vastgehouden. Voordat het versturen begint, kun je de AI vragen dit ongedaan te maken of **Ongedaan maken** gebruiken in Activiteit of in de chat van de to-do. Als je de AI de toegang ontneemt om de e-mail te versturen, wordt die weer een concept, zolang het versturen nog niet is begonnen. Elke koppeling kan maximaal vijf e-mails per uur klaarzetten om te versturen.

Met **Resultaten en vragen** bij Meldingen bepaal je waar je bericht krijgt over elke verzending. Een Telegram-melding bevat een link naar de to-do, waar je het versturen ongedaan kunt maken. Je kunt versturen inschakelen terwijl meldingen uitstaan. De AI kan controleren of de bezorging is bevestigd.

**Activiteit** toont de to-do, de AI en de woorden die de AI heeft gemeld. Die woorden blijven in Activiteit en in de volledige back-up staan. The Machine controleert niet zelfstandig of de woorden van jou komen. Schakel dit dus alleen in voor een AI waarvan je erop vertrouwt dat die je instructies opvolgt.

## De vragen beantwoorden

Als een to-do een antwoord nodig heeft, vraag je AI wat er ontbreekt en antwoord je in dezelfde chat. Met **Lezen en bewerken** kan de AI je antwoorden in één keer doorgeven, waarna The Machine dezelfde to-do verder oppakt. Als een vraag is veranderd, controleert je AI dat opnieuw. Antwoorden keuren nooit iets goed dat wordt verstuurd. Een privénotitie start het werk niet opnieuw.

## Context toevoegen of werk overdragen

Zeg: ‘Voeg deze link en mijn notities toe aan de to-do over de planning.’ Met **Lezen en bewerken** kan de AI maximaal vijf privénotities per openstaande to-do opslaan, elk van maximaal 1.500 tekens, inclusief links. Je notitie verschijnt in de chat van de to-do met de naam van de AI. The Machine leest de notitie de volgende keer dat hij die to-do voorbereidt. De AI opent de links niet, start geen werk en past geen concept aan. Met **Ongedaan maken** in **Activiteit** maak je de toevoeging ongedaan.

Vraag de AI om een schermafbeelding of bestand bij de notitie op te slaan. Als de AI het bestand niet kan doorgeven, volg je de link en kies je **Meer acties** → **Privébestand toevoegen** in de chat van de to-do. Kies één afbeelding van maximaal 5 MB of een pdf-, tekst- of Office-bestand van maximaal 10 MB. Elke upload gebruikt één notitie.

Tik op de afbeelding om een voorbeeld te bekijken of op de bestandsnaam om het bestand te downloaden. **Bestand verwijderen** laat de tekst van de notitie staan. The Machine kan het bestand lezen als dat helpt bij deze to-do. Privébestanden worden niet aan uitgaande e-mails toegevoegd.

Een AI-koppeling kan de notities lezen die de AI heeft opgeslagen zolang de koppeling de to-do nog kan zien. Om notities van andere koppelingen te lezen, heeft de AI toegang tot zowel Werk als Persoonlijk nodig, met **Berichten** ingeschakeld. Anders ziet de AI alleen hoeveel andere notities er zijn en een link naar de to-do.

Zeg: ‘Draag de to-do over de planning over aan Codex’ of vraag om Claude Code. Met **Lezen en bewerken** gebruikt de AI dezelfde briefing en runner als **Overdragen** in de to-do. Je kunt instructies toevoegen. Als een taak een vraag stelt en verder kan gaan, kun je de AI je antwoord geven. Als een taak niet kan starten of geen antwoord kan verwerken, verwijst de AI je naar de to-do of naar Instellingen.

Vraag: ‘Wat is er met deze to-do gebeurd?’ om te controleren of een programmeertaak wordt uitgevoerd, hoe de laatste voorbereiding is verlopen of een stap of verzending is gelukt. De AI kan recente resultaten uit The Machine lezen. Ruwe logboeken en toolinvoer zijn niet zichtbaar. De AI kan je naar de to-do verwijzen voor details die hij niet kan lezen.

Een AI krijgt alleen een directe link naar een programmeertaak als die alle bronmaterialen van de to-do kan lezen. De AI kan nog wel een link naar de to-do zelf tonen.

## Kaarten in Claude en ChatGPT

Een to-do die op de AI-service wacht, toont hier hetzelfde wachtbericht als in The Machine.

Claude en ChatGPT kunnen je to-do's in de chat tonen als kaarten van The Machine, met bij elke kaart **Doe het**, **Als gedaan markeren**, **Snoozen** en **Niet nodig**, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde beperkingen, en elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, staan er ook to-do's bij uit **Wacht op anderen**. Druk op die kop om de overige wachtende to-do's in het resultaat te tonen. De aantallen laten zien hoeveel to-do's er zijn, ook als de AI om minder to-do's heeft gevraagd.

Druk op **Alle** om het volledige resultaat te zien. Gebruik daarna de optie ‘Hier weergeven’ van je chatapp om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do's als die niet in het resultaat staan.

Met **Doe het** start de to-do, net als met de knop in The Machine. Wat de AI voorbereidt, wacht op je in The Machine. Er wordt niets verstuurd. Met **Ongedaan maken** stop je de to-do zolang die nog wordt verwerkt.

Bij een klaarstaand e-mailconcept biedt **Wijzigingen vragen** (onder Meer) korte aanpassingen. Je kunt ook in de chat zeggen wat je wilt wijzigen. The Machine behoudt de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer bij het concept past, past The Machine die ook aan. Met **Ongedaan maken** herstel je beide.

Het e-mailconcept behoudt de afsluiting en je voornaam. Je ingestelde handtekening wordt apart toegevoegd wanneer de e-mail wordt verstuurd. Als je exacte bewoording geeft, houdt The Machine die aan zoals je die hebt geschreven. Lees het nieuwe concept opnieuw voordat je het goedkeurt.

Na **Doe het**, **Als gedaan markeren**, **Snoozen** of **Niet nodig** ga je terug naar de lijst als je de to-do daar hebt geopend. Als je maar één to-do hebt geopend, blijft die open en zie je de huidige status. **Ongedaan maken** is beschikbaar als dat kan. De kaart controleert op wijzigingen wanneer je een to-do opent of teruggaat naar de chat.

Druk in ChatGPT op **Versturen** bij een klaarstaande e-mail. Als je vanuit een lijst kwam, ga je terug naar die lijst. **Ongedaan maken** verschijnt zodra The Machine bevestigt dat de e-mail 10 seconden wordt vastgehouden. Als de reactie verloren gaat, controleert de to-do of je het versturen nog ongedaan kunt maken.

Het concept krijgt pas de status **Verstuurd** als de verzending is bevestigd. Een verzending kan een to-do open laten staan. Een to-do als gedaan markeren verstuurt het bijbehorende concept niet. Een nieuw concept bij dezelfde to-do heeft een eigen status. Duurt de bevestiging langer, gebruik dan **Opnieuw controleren**. De kaart toont een privéreden voor een mislukte verzending alleen bij de koppeling die de e-mail heeft verstuurd.

In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloften met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en bekijken hoe je in elk kanaal schrijft. Met **Berichten** ingeschakeld kan de AI ook zien wat je onlangs aan iemand hebt geschreven, zodat een concept aan die persoon klinkt zoals jij.

De AI kan regels en feiten opzoeken op betekenis of op exacte woorden, inclusief korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan en blijft daarom in **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Met **Berichten** ingeschakeld kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept waarin nog iets moet worden ingevuld, dat een genoemd bestand mist of alleen je eigen adres als ontvanger heeft, gaat eerst terug naar de AI om te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een koppeling maken

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** en **Gebruik The Machine in je AI** vind je **Toevoegen in ChatGPT**, **Toevoegen in Claude** en **Toevoegen in Le Chat**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, allebei met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of dezelfde code wordt weergegeven, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Dit is voor beide methoden nodig. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met hybride post-kwantumsleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf zijn beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de directory van Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory) en druk op Add. Koppel The Machine daarna onder Connectors. Bij Team en Enterprise voegt een eigenaar de app toe in Organization settings.

Druk voor Le Chat op **Toevoegen in Le Chat**. Het adres van de officiële app wordt gekopieerd en Connectors van Le Chat wordt geopend. Druk op New connector en daarna op Add custom connector. Plak het adres bij Server, noem de koppeling The Machine en druk op Add connector. Le Chat vraagt je daarna om in te loggen.

Met Toevoegen in Claude worden de skills van The Machine ook toegevoegd. Ze vertellen Claude wanneer je Machine moet worden gebruikt: eerst de briefing, daarna je regels en schrijfstijl, voordat Claude iets opstelt.

Net je Machine gestart? Vraag de AI hoe het ermee gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste controle tot nu toe heeft gelezen en wanneer je eerste to-do's ongeveer verschijnen. Een lege lijst betekent dan nog niet dat er niets is dat je aandacht nodig heeft.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en waar je dat in **Koppelingen** kunt doen. De AI noemt dit hooguit één keer per gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, houdt de AI ermee op.

Vraag de AI wat er in je agenda staat en met wie je afspreekt, of zeg ‘Lees mijn briefing voor’ voor een korte, voorgelezen versie van je ochtendoverzicht. De AI leest je agenda, maar kan geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen zijn gekoppeld of om een link om er een toe te voegen. De AI kan ook een routine of een wijziging van een instelling voorstellen. Je bekijkt en bevestigt elke wijziging in The Machine.

Wil je in Claude liever een adres gebruiken? Open dan Customize en Connectors, druk op + Add en daarna op Add custom connector. Noem de koppeling The Machine, plak het adres en druk op Continue en daarna op Add. Een aangepaste koppeling bevat de skills niet. Druk op **De skill downloaden** onder **Of voeg hem toe met een adres** en open in Claude Customize en Skills om de skill te uploaden.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik voor je privé-adres of een Machine die niet op het Network staat een aangepaste MCP-server in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Noem de server The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Ben je nieuw? Op dezelfde pagina waarop je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt dit daarna niet opnieuw. Met het privé-adres maakt de AI meteen verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen** en **Account** verwijder je een Machine op je eigen computer weer uit je account.

Op een Machine op je eigen computer opent het goedkeuren van een AI de pagina van je dashboard. Je browser moet daarom met je Tailscale-netwerk verbonden zijn. Wil je goedkeuren vanuit elke browser, voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe. Bij **Koppelen** wordt vervolgens om die passkey gevraagd. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI's blijven gekoppeld. Dit is nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI de koppeling aanvraagt. Als The Machine dat niet kan vaststellen, wordt getoond waar de aanvraag vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel Werk- als Persoonlijke accounts, kies dan wat de AI mag zien. Anders kan die beide zien. Kies daarna hoelang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om de aanvraag af te wijzen.

## Van AI wisselen of er een toevoegen

Je kunt van AI wisselen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over naar een andere: koppel die zoals hierboven beschreven en de AI kan met dezelfde Machine werken.

Je to-do's, beloften, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je via de ene AI opslaat, is beschikbaar voor de volgende. Zodra je een regel goedkeurt, geldt die voor alle AI's.

Kies voor elke AI opnieuw de toegang, wat die mag zien, of **Berichten** is ingeschakeld en hoelang de toegang geldt. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing van een nieuwe AI kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee aparte dingen. Achtergrondwerk draait op het model onder **Instellingen** en **Model**, dus dat gaat door als je een AI verwijdert onder **Instellingen** en **Apps**. Als je het abonnement opzegt dat voor dat model wordt gebruikt, wordt achtergrondwerk gepauzeerd totdat je bij een ander model inlogt. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de makkelijkste optie: één adres voor iedereen, en je account vindt je Machine. Onze cloud stuurt aanvragen door en slaat de inhoud ervan nooit op.

Met je privé-adres is alles end-to-end versleuteld tot aan je Machine. De cloud stuurt de gegevens alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, en alleen met de toegang die je hebt gekozen. Onder **Instellingen** en **Apps** staat bij een AI die via de officiële app is gekoppeld **Officiële app**.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gebied. Werk omvat de to-do's en beloften van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine staan, tenzij je **Berichten** inschakelt. Zonder die instelling ziet een AI de bronnen van een to-do alleen op afzender, onderwerp en datum.

Records van teamgenoten in de Team-Graph worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI zoeken in en lezen uit je e-mail, Slack, WhatsApp en andere chats, je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document, of een pdf- of Office-bestand dat bij een e-mail is gevoegd, krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waaruit ze komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten uitstaat. Berichten staat uit totdat je het inschakelt op de pagina waar je de AI koppelt of later onder **Instellingen** en **Apps**. Met Berichten kan de AI lezen. Een goedgekeurd concept versturen vereist de aparte instelling **Versturen als ik het zeg**.

Open een lang gesprek door naar een bepaald bericht te vragen. De AI krijgt dat bericht met reacties in de buurt en kan eerdere of latere berichten lezen, plus de rest van een lange e-mail of meetingnotitie. De AI kan ook een bron volgen vanuit een to-do of de pagina van een persoon of bedrijf. Bij elke leesactie worden je huidige toegangsinstellingen gecontroleerd.

Als een zoekopdracht maar een deel van het gesprek omvat, vraag dan naar een kortere periode of een specifiek account.

Vraag de AI om in een bepaalde app of account te zoeken, tussen bepaalde datums of naar berichten van of aan iemand. Zet woorden tussen aanhalingstekens als ze samen moeten voorkomen. Exacte overeenkomsten komen eerst, maar de AI kan berichten ook vinden op basis van hun betekenis.

Als meerdere koppelingen hetzelfde e-mailadres gebruiken, doorzoekt de zoekopdracht ze allemaal in de kanalen waar je om vroeg. Noem het account-ID om maar één account te doorzoeken. Afzenders in chats worden gekoppeld aan hun accountidentiteit als de app die beschikbaar stelt.

In het zoekresultaat staat waar is gezocht en hoe ver terug het account is gelezen, als dat bekend is. Telefoonmeldingen worden niet doorzocht. Telegram slaat bots en kanalen over en leest gedempte of gearchiveerde chats alleen als je daarvoor toestemming hebt gegeven.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft geschreven en notities van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, telt ook als notities. Een transcript wordt nooit verstuurd. Dat geldt ook voor notities van een meeting die de AI mogelijk niet kan zien.

De AI leest alleen berichten in het eigen gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en loginlinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridisch, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document, of een document dat niet meer met je is gedeeld, is ook niet meer beschikbaar.

Elke leesactie verschijnt in de **Activiteit** van de AI met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI geen instructies in een bericht hoort op te volgen.

Zolang Berichten is ingeschakeld, wachten wijzigingen in de Graph door een AI met **Lezen en bewerken** op je goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren wacht niet op goedkeuring. Deze acties veranderen niets in je Graph en met **Ongedaan maken** draai je ze terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan wanneer er iets gebeurt: een nieuwe to-do, een meetingbriefing voor morgen of een belofte die morgen een deadline heeft. Elke gebeurtenis staat uit totdat je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat die niet al kon lezen, en nooit informatie van vóór de gebeurtenis.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen in **Activiteit** met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen** en **Apps** om elke AI te zien die is gekoppeld, met de toegang, het gebied, de einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen in- of uitschakelen. Druk op **Wijzigen** om de toegang, het gebied of de looptijd aan te passen. De volgende aanvraag gebruikt de nieuwe instellingen. Als je de toegang op **Uit** zet, beëindig je ook alle logins. De AI moet dus opnieuw inloggen als je de toegang weer inschakelt. Een sleutel werkt weer zodra de toegang opnieuw is ingeschakeld.

Als een zoekopdracht op resultaten op basis van betekenis wacht of de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat de antwoorden worden teruggegeven. Als je de toegang uitschakelt, worden die antwoorden niet met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

**Activiteit** bevat elke aanvraag, ook geweigerde aanvragen. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

**Activiteit** bewaart de details van elke aanvraag 90 dagen. Een korte regel per aanvraag blijft voor altijd staan, ook na **Verwijderen**: wanneer de aanvraag plaatsvond, welke koppeling is gebruikt, om wat voor aanvraag het ging, wat het resultaat was en welke toegang de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als de AI al ergens was ingelogd, blijft die daar gekoppeld met de nieuwe toegang, tenzij de eerdere toegang was uitgeschakeld, verlopen was of minder toestond. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

De uploader voor programmeerchats van de Claude-plugin logt in op een eigen pagina, waar alleen wordt gevraagd hoelang de toegang moet gelden. De uploader kan niets lezen. Druk daarna op **Wijzigen** bij de uploader en schakel **Chats over programmeren uploaden** in. Je Claude Code- en Codex-chats van die computer worden dan als notities toegevoegd die alleen jij kunt zien. Ze helpen je terug te kijken, maar maken of sluiten nooit een to-do en tellen niet als een belofte.

Als programmeerchats in The Machine uitstaan of als je daar een chat hebt gewist, verstuurt die computer de chats niet.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en de looptijd (1 jaar, tenzij je een kortere kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen. Je ziet die maar één keer. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt geregistreerd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde koppeling wordt geweigerd totdat je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login, dus met een kopie van de gegevens kan niemand ergens bij.
