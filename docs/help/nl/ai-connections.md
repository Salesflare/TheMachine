---
title: Andere AI’s koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do’s en Graph lezen. Met Lezen en bewerken kunnen ze to-do’s toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9fb51eeff573057b
---
## Wat een andere AI kan doen

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain en andere AI’s kunnen verbinding maken met je Machine. Ze kunnen je to-do’s, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-opdrachten weergeven. Elk bericht dat de voorbereiding leest, inclusief gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project met **Alleen jij**.

De AI ziet elke to-do zoals die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan wordt weergegeven, staat bij de afgeronde to-do’s en niet bij de openstaande.

Vraag wie je nog iets schuldig is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** is ingeschakeld, ziet de AI ook wat je Machine uit je berichten heeft gehaald, zoals hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Informatie die is gebaseerd op een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags aanpassen, of een regel toevoegen aan de samenvatting van een persoon.

De AI kan ook een openstaande to-do als gedaan markeren wanneer je daarom vraagt, bijvoorbeeld: ‘markeer de to-do over het contract als gedaan’. Dat werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet zien dan ook dat de to-do is gedaan, net als wanneer je die zelf als gedaan markeert. Bij de to-do staat welke AI hem heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een verzending is ingepland. Er geldt een maximum van 20 per dag.

Zeg ‘laten we mijn to-do’s doornemen’ om ze één voor één te bekijken in de volgorde van **Voor jou**, met elk concept volledig weergegeven. Jij bepaalt wat er met elke to-do gebeurt.

Op jouw verzoek kan de AI ook **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk uitvoeren. Je kunt bijvoorbeeld zeggen: ‘snooze de to-do over de factuur tot maandag’. Elke actie werkt net als de bijbehorende knop in de app, met een maximum van 20 per soort per dag. Niet nodig, Hernoemen en Verplaatsen worden als wijzigingen gemarkeerd, zodat je AI-app eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elke actie werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per soort per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging staat in **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je een snooze ongedaan maakt, wordt de to-do weer zichtbaar. Bij een hernoemde to-do wordt de oude titel teruggezet en bij een verplaatste to-do wordt die teruggezet naar de vorige plek. Als je een belofte ongedaan maakt, wordt die weer geopend. Voor Niet nodig kun je 5 minuten lang **Ongedaan maken** gebruiken, net als in de app.

Net als in de app maakt **Ongedaan maken** niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. AI’s voegen gegevens nooit samen, verwijderen ze niet en delen ze niet. Alles wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als een bewering van de AI, nooit als een opdracht van jou.

Een concept wacht tot je het goedkeurt. Druk zelf op **Versturen**, of geef één gekoppelde AI toestemming om een klaarstaande e-mail te versturen wanneer je daarom vraagt.

## Praten in de Claude-app

Koppel The Machine en start een spraakchat in de Claude-app. Vraag bijvoorbeeld: “Wat vraagt vandaag mijn aandacht?” of “Waar gaat dat project over?”. Claude zoekt het op in je Machine en geeft hardop antwoord, met je eigen Claude-abonnement.

Als Claude wacht tot je ergens op tikt voordat hij iets opzoekt, stel je in de connectorinstellingen van Claude in dat de tools van The Machine altijd zijn toegestaan.

## Versturen als ik het zeg

Open in **Instellingen** bij **Apps** **Wijzigen** voor de gekoppelde AI en schakel **Versturen als ik het zeg** in. Deze optie staat uit voor alle nieuwe en bestaande koppelingen. Versturen vanuit een chat vereist ook **Lezen en bewerken** en **Berichten**.

Vraag de AI de volledige e-mail weer te geven of voor te lezen, inclusief Van, Aan, onderwerp, bericht, handtekening en eventuele geciteerde reactie. Zeg daarna in dezelfde chat ‘verstuur hem’. De AI moet die exacte versie in de afgelopen 30 minuten hebben gelezen. Als er iets verandert of de volledige e-mail niet kan worden weergegeven, controleer hem dan opnieuw of gebruik **Versturen** in The Machine.

Als je Machine vanuit hetzelfde account al op die exacte e-mail heeft gereageerd naar dezelfde ontvangers, kan de AI laten zien wanneer dat is gebeurd en een link naar de eerdere to-do geven, als die leesbaar is. Je kunt nog steeds een vervolgbericht versturen.

De e-mail wacht minstens 30 seconden. Vraag de AI om de verzending ongedaan te maken of gebruik **Ongedaan maken** in Activiteit of de chat van de to-do, zolang het versturen nog niet is begonnen. Als je de AI geen toegang meer geeft om de e-mail te versturen, wordt die weer een concept zolang het versturen nog niet is begonnen. Elke koppeling kan maximaal vijf e-mails per uur klaarzetten.

Met **Resultaten en vragen** bij Meldingen bepaal je waar je bericht krijgt over elke verzending. Een Telegram-melding bevat een link naar de to-do, waar je de verzending ongedaan kunt maken. Je kunt versturen inschakelen terwijl meldingen uitstaan. De AI kan controleren of de bezorging is bevestigd.

**Activiteit** toont de to-do, de AI en de woorden die de AI heeft gemeld. Die woorden blijven in Activiteit en in de volledige back-up staan. The Machine controleert niet zelfstandig of de woorden van jou afkomstig zijn. Schakel dit dus alleen in voor een AI waarvan je erop vertrouwt dat die je instructies volgt.

## De vragen beantwoorden

Als een to-do een antwoord nodig heeft, vraag je AI wat er ontbreekt en antwoord je in dezelfde chat. Met **Lezen en bewerken** kan de AI je antwoorden in één keer doorgeven, waarna The Machine verdergaat met dezelfde to-do. Als er iets aan een vraag is veranderd, controleert je AI dat opnieuw. Antwoorden keuren nooit iets goed dat wordt verstuurd. Een privénotitie start het werk niet opnieuw.

## Context toevoegen of werk overdragen

Zeg: ‘voeg deze link en mijn notities toe aan de to-do over de planning’. Met **Lezen en bewerken** kan de AI maximaal vijf privénotities per openstaande to-do opslaan, elk met maximaal 1.500 tekens, inclusief links. Je notitie verschijnt in de chat van de to-do met de naam van de AI. The Machine leest de notitie de volgende keer dat hij de to-do voorbereidt. Hij opent geen links, start geen werk en past geen concept aan. Met **Ongedaan maken** in **Activiteit** draai je dit terug.

Vraag de AI om een screenshot of bestand bij de notitie op te slaan. Als de AI dit niet kan doorgeven, open je de link en voeg je het bestand toe aan de chat van de to-do via **+** naast het berichtveld (op een computer via een paperclip): zie [Bestanden toevoegen](card-chat.md#add-files). Een bestand dat de AI zo opslaat, gebruikt één notitie.

Tik op de afbeelding om een voorbeeld te bekijken of op de bestandsnaam om het bestand te downloaden. Met **Bestand verwijderen** blijft de tekst van de notitie behouden. The Machine kan het bestand lezen als dat helpt bij deze to-do. Bestanden die je zo opslaat, worden niet meegestuurd in uitgaande e-mails.

Een AI-koppeling kan de notities lezen die hij zelf heeft opgeslagen zolang hij de to-do nog kan zien. Om notities van andere koppelingen te lezen, heeft de AI toegang tot zowel Werk als Persoonlijk nodig, met **Berichten** ingeschakeld. Anders ziet de AI alleen hoeveel andere notities er zijn en een link naar de to-do.

Zeg ‘draag de to-do over de planning over aan Codex’ of vraag om Claude Code. Met **Lezen en bewerken** gebruikt de AI dezelfde briefing en runner als **Overdragen** in de to-do. Je kunt instructies toevoegen. Als een taak een vraag stelt en daarna verder kan, kun je je antwoord aan de AI geven. Kan een taak niet starten of een antwoord niet verwerken, dan verwijst de AI je naar de to-do of naar Instellingen.

Vraag ‘wat is er met deze to-do gebeurd?’ om te controleren of een programmeertaak loopt, hoe de laatste voorbereiding is verlopen of of een stap of verzending is gelukt. De AI kan recente resultaten van The Machine lezen. Hij kan geen ruwe logboeken of toolinvoer zien. Voor details die de AI niet kan lezen, verwijst hij je mogelijk naar de to-do.

Een AI krijgt alleen een rechtstreekse link naar een programmeertaak als hij al het bronmateriaal van de to-do kan lezen. De AI kan nog steeds naar de to-do zelf linken.

## Kaarten in Claude en ChatGPT

Als een to-do wacht op de AI-service, wordt hier hetzelfde wachtbericht getoond als in The Machine.

Claude en ChatGPT kunnen je to-do’s als eigen kaarten van The Machine in de chat tonen. Elke kaart heeft **Doe het**, **Als gedaan markeren**, **Snoozen** en **Niet nodig**, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde beperkingen, en elke wijziging staat in **Activiteit** met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, staan er ook to-do’s uit **Wacht op anderen** in. Druk op die kop om de overige wachtende to-do’s in het resultaat te tonen. De aantallen laten zien hoeveel to-do’s er zijn, ook als de AI er minder heeft opgevraagd.

Druk op **Alle** om het volledige resultaat te zien en gebruik daarna de optie ‘Hier weergeven’ in je chat-app om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do’s als ze niet in het resultaat staan.

Met **Doe het** start je de to-do, net als met de knop in The Machine. Wat The Machine voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je het zolang er nog aan wordt gewerkt.

Bij een klaarstaand e-mailconcept biedt **Wijzigingen vragen** onder Meer korte aanpassingen aan. Je kunt ook in de chat zeggen wat er moet veranderen. The Machine behoudt de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer overeenkomt met het concept, wordt die ook bijgewerkt. Met Ongedaan maken zet je beide terug.

Het e-mailconcept behoudt de afsluiting en je voornaam. Je ingestelde handtekening wordt bij het versturen apart toegevoegd. Als je exacte bewoordingen opgeeft, behoudt The Machine die zoals je ze hebt geschreven. Lees het nieuwe concept opnieuw voordat je het goedkeurt.

Na **Doe het**, **Als gedaan markeren**, **Snoozen** of **Niet nodig** ga je terug naar de lijst als je de to-do daar hebt geopend. Als je alleen een to-do hebt geopend, blijft die open en zie je de huidige status. **Ongedaan maken** is beschikbaar als dat kan. De kaart controleert op wijzigingen wanneer je een to-do opent of teruggaat naar de chat.

Druk in ChatGPT op **Versturen** bij een klaarstaande e-mail. Als je vanuit een lijst kwam, ga je terug naar die lijst. **Ongedaan maken** verschijnt zodra The Machine de wachttijd van 10 seconden bevestigt. Als het antwoord verloren gaat, controleert de to-do of je nog tijd hebt om het versturen ongedaan te maken.

Het concept krijgt pas de status **Verstuurd** als de verzending is bevestigd. Een verzending kan een to-do open laten staan en een to-do als gedaan markeren verstuurt het bijbehorende concept niet. Een nieuw concept bij dezelfde to-do heeft een eigen status. Als het langer duurt voordat de verzending is bevestigd, gebruik je **Opnieuw controleren**. De kaart toont een privéreden voor een mislukte verzending alleen bij de koppeling die het bericht heeft verstuurd.

In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan hij een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken bij **Leren** en lezen hoe je in elk kanaal schrijft. Als **Berichten** is ingeschakeld, kan de AI ook bekijken wat je onlangs aan iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten op betekenis of exacte woorden opzoeken, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat jullie in de chat afspreken. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan, dus die blijft bij **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is aangemaakt, hoe die is veranderd en wat eruit is voortgekomen. Als **Berichten** is ingeschakeld, kan de AI ook vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog moet worden ingevuld, een ontbrekend bestand waarnaar wordt verwezen of alleen je eigen adres als ontvanger, wordt eerst teruggestuurd naar de AI om aan te passen. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan bij **Gebruik The Machine in je AI** de opties **Toevoegen in ChatGPT**, **Toevoegen in Claude** en **Toevoegen in Le Chat**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij elk adres staat **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina van je account geopend. Controleer of dezelfde code wordt weergegeven, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Beide methoden vereisen deze stap. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met een hybride post-kwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), druk op Add en koppel The Machine vervolgens onder Connectors. In Team- en Enterprise-abonnementen voegt een eigenaar de app toe via Organization settings.

Druk voor Le Chat op **Toevoegen in Le Chat**. Het adres van de officiële app wordt gekopieerd en Connectors in Le Chat wordt geopend. Druk op New connector en daarna op Add custom connector. Plak het adres onder Server, geef de koppeling de naam The Machine en druk op Add connector. Le Chat vraagt je daarna om in te loggen.

Met Toevoegen in Claude worden de skills van The Machine ook toegevoegd. Ze vertellen Claude wanneer je Machine moet worden gebruikt: eerst de briefing en daarna je regels en schrijfstijl, voordat Claude iets opstelt.

Net je Machine gestart? Vraag de AI hoe het gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste scan tot nu toe heeft gelezen en wanneer je eerste to-do’s ongeveer klaarstaan. Een lege lijst betekent dan niet dat er nog niets is waarvoor je aandacht nodig hebt.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en kan hij je vertellen waar je dat bij **Koppelingen** doet. De AI noemt dit hooguit één keer in een gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, stopt hij daarmee.

Vraag de AI wat er in je agenda staat en met wie je afspreekt, of zeg ‘lees mijn briefing voor’ voor een korte gesproken versie van je ochtendoverzicht. De AI leest je agenda, maar kan geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen zijn gekoppeld of om een link om er een toe te voegen. De AI kan ook een routine of een wijziging in de instellingen voorstellen. Je bekijkt en bevestigt elke wijziging in The Machine.

Wil je in Claude liever een adres gebruiken? Open dan Customize en Connectors, druk op + Add en daarna op Add custom connector. Geef de koppeling de naam The Machine, plak het adres, druk op Continue en daarna op Add. Een eigen connector bevat geen skills: druk op **De skill downloaden** onder **Of voeg hem toe met een adres**. Open daarna in Claude Customize en Skills en upload de skill.

Open op een computer **Claude Code, Codex, VS Code, OpenClaw**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en vervolgens op Install. Heb je OpenClaw? Kijk dan bij ‘Vanuit OpenClaw’ hieronder.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk daarna op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en ook met een Machine op je eigen computer zodra die een adres heeft.

Wil je je privé-adres gebruiken of een Machine die niet op het Network staat? Voeg dan in ChatGPT een eigen MCP-server toe. Open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet eigen MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nog niet eerder ingelogd? Op dezelfde pagina waar je je Machine start, kies je wat Claude of ChatGPT mag doen. Daarna wordt dit niet opnieuw gevraagd. Met een privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI’s op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account**, verwijder je een Machine op je eigen computer weer uit je account.

Op een Machine op je eigen computer wordt bij het goedkeuren van een AI de pagina van je dashboard geopend. Die browser moet dus verbonden zijn met je Tailscale-netwerk. Wil je vanuit elke browser goedkeuren? Voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe. Voor **Koppelen** is die passkey nodig. Met `assistant passkey reset` verwijder je hem. Gekoppelde AI’s blijven gekoppeld. Nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI om toegang vraagt. Als hij dat niet kan vaststellen, toont hij waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je Werk- en Persoonlijke accounts hebt, kies je wat de AI mag zien. Anders ziet de AI beide. Kies daarna hoelang de toegang geldig is: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen**, of op **Annuleren** om de aanvraag af te wijzen.

## Een AI wisselen of toevoegen

Je kunt van AI veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI’s tegelijk of stap over op een andere AI: koppel die zoals hierboven beschreven en hij werkt met dezelfde Machine.

Je to-do’s, beloftes, Graph, routines, bronnen en alles bij **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Zodra je een regel goedkeurt, geldt die voor alle AI’s.

Voor elke AI kies je opnieuw de toegang, wat hij mag zien, **Berichten** en hoelang de toegang geldig is. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee aparte dingen. Werk op de achtergrond draait op het model onder **Instellingen**, **Model**. Dat werk loopt dus door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, wordt werk op de achtergrond gepauzeerd tot je inlogt bij een ander model. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de eenvoudige optie: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat nooit op wat ze bevatten.

Met je privé-adres is alles versleuteld tot aan je Machine. De cloud geeft de gegevens alleen door en kan ze niet lezen.

In beide gevallen bepaalt je Machine wat er gebeurt. Alleen een AI die je op de pagina van je Machine hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. In **Instellingen**, **Apps** staat bij een AI die via de officiële app is gekoppeld **Officiële app**.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gebied. Werk omvat de to-do’s en beloftes van je werkaccounts, mensen op het werk, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichttekst blijft op je Machine staan, tenzij je **Berichten** inschakelt. Zonder die optie ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Een to-do met **Gebied** ingesteld op **Nog niet ingedeeld** is alleen zichtbaar voor een koppeling met toegang tot beide gebieden, totdat de to-do is ingedeeld.

Gegevens van teamgenoten in de Team-Graph worden nooit gedeeld met een externe AI.

## Een vraag stellen

Vraag je AI wat je maar wilt, bijvoorbeeld ‘hoe laat landt mijn broer?’ of ‘wat hebben we met Marta afgesproken?’. De AI kan je vraag doorgeven aan The Machine, die je berichten, mensen, beloftes, to-do’s en agenda samen doorzoekt en antwoord geeft met de bronnen erbij.

De AI gebruikt alleen informatie die hij mag zien. Als **Berichten** uitstaat, baseert het antwoord zich op je to-do’s, beloftes, agenda, mensen en Obsidian-notities. De AI vertelt dat erbij. Het antwoord wordt geschreven door het model dat je in The Machine hebt gekozen. De vragen tellen mee voor je abonnement of Inbegrepen AI, met een maximum van 100 vragen per dag per koppeling en 20 vragen per uur voor alle koppelingen samen.

## Wat je hebt gekocht en waarvoor je betaalt

Met **Berichten** ingeschakeld en [Administratie](admin.md) in je menu kun je je AI vragen stellen over je aankopen en rekeningen:

- ‘Wat kostte mijn telefoon en waar heb ik die gekocht?’
- ‘Wanneer komt mijn pakket aan?’
- ‘Wat kan ik nog terugsturen?’
- ‘Wat kosten mijn abonnementen per jaar?’
- ‘Zoek de factuur van mijn bureaustoel.’

Je AI krijgt dezelfde bedragen en datums als in Administratie, ziet welke bedragen je Machine heeft berekend en kan de bijbehorende e-mails openen. Een koppeling met alleen toegang tot Werk of Privé ziet alleen wat je in dat gebied betaalt. Je AI krijgt nooit afhaalcodes, bank- of kaartnummers of gegevens die je zelf hebt ingevuld. Je AI kan niets opzeggen, betalen of wijzigen. Dat doe je in Administratie.

## Berichten

Met **Berichten** kan een AI zoeken in en lezen uit je e-mail, Slack, WhatsApp en andere chats, je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf’s en Notion-pagina’s).

Bij een document, pdf of Office-bestand dat bij een e-mail is gevoegd, krijgt de AI de delen die antwoord geven op de vraag, inclusief de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten is uitgeschakeld. Berichten staat uit tot je het inschakelt, op de pagina waar je de AI koppelt of later via **Instellingen**, **Apps**. Met Berichten kan de AI lezen. Een goedgekeurd concept versturen vereist de aparte optie **Versturen als ik het zeg**.

Open een lang gesprek door naar een specifiek bericht te vragen. De AI krijgt dat bericht met antwoorden eromheen en kan eerdere of latere berichten lezen, evenals de rest van een lange e-mail of meetingnotitie. De AI kan ook een bron volgen vanaf een to-do of de pagina van een persoon of bedrijf. Bij elke keer lezen worden je huidige toegangsinstellingen gecontroleerd.

Als de zoekopdracht maar een deel van het gesprek omvat, vraag dan naar een kortere periode of een specifiek account.

Vraag de AI om in een bepaalde app of account te zoeken, tussen bepaalde datums of naar berichten van of aan iemand. Zet woorden tussen aanhalingstekens als ze bij elkaar moeten voorkomen. Exacte overeenkomsten komen eerst, maar de AI kan ook berichten vinden op basis van hun betekenis.

Als meerdere koppelingen hetzelfde e-mailadres gebruiken, doorzoekt de zoekopdracht ze allemaal in de kanalen waar je om hebt gevraagd. Noem de account-ID om maar één account te doorzoeken. Afzenders in chats worden gekoppeld op basis van hun accountidentiteit, als de app die beschikbaar stelt.

In de zoekresultaten staat waar er is gezocht en hoever terug het account is gelezen, als dat bekend is. Telefoonmeldingen worden niet doorzocht. Telegram laat bots en kanalen buiten beschouwing en leest gedempte of gearchiveerde chats alleen als je daarvoor toestemming hebt gegeven.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft gemaakt en notities van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, telt als notities. Een transcript wordt nooit gedeeld. Dat geldt ook voor notities van een meeting die de AI niet mag zien en van een opname die bij geen enkele afspraak in je agenda hoort.

De AI leest alleen berichten in zijn eigen gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project met **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridisch, gezondheid en geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet langer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke keer dat de AI iets leest, zie je dat in de **Activiteit**, met het aantal berichten en de betrokken threads, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang Berichten is ingeschakeld, wachten wijzigingen aan je Graph door een AI met **Lezen en bewerken** op je goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet te wachten. Het verandert niets aan je Graph en met **Ongedaan maken** draai je het terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan wanneer er iets gebeurt: er komt een nieuwe to-do bij, er staat een briefing voor een meeting van morgen klaar of er is morgen een belofte met een deadline. Elke gebeurtenis staat uit tot je die inschakelt via **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat hij niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen staan in **Activiteit** met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om elke AI te zien die verbinding heeft gemaakt, met de toegangsrechten, het gebied, de vervaldatum en het laatste gebruik. Je schakelt **Berichten** daar meteen in of uit. Druk op **Wijzigen** om de toegang, het gebied of de geldigheidsduur aan te passen. De volgende keer dat de AI verbinding maakt, gelden de nieuwe instellingen. Met toegang **Uit** worden ook alle logins beëindigd. De AI moet dus opnieuw inloggen nadat je de toegang weer hebt ingeschakeld. Een sleutel werkt daarna weer.

Als een zoekopdracht wacht op resultaten op basis van betekenis of als de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat hij de antwoorden terugstuurt. Als je de toegang uitschakelt, voorkomt dat dat antwoorden je gegevens delen. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

**Activiteit** bevat elke aanvraag, ook geweigerde. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

De details van elke aanvraag blijven 90 dagen in **Activiteit** staan. Een korte regel per aanvraag blijft altijd bewaard, ook na **Verwijderen**: wanneer de aanvraag plaatsvond, welke koppeling het was, het soort aanvraag, de uitkomst en de toegang die de AI had. Er staat niet in wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft hij daar gekoppeld met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld, verlopen of beperkter was. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de vervaldatum. Een AI die je 90 dagen niet hebt gebruikt, vraagt je opnieuw in te loggen.

De uploader voor programmeerchats uit de Claude-plugin logt in op een eigen pagina, waar alleen wordt gevraagd hoelang de toegang geldig moet zijn. De uploader kan niets lezen. Druk daarna op **Wijzigen** bij de uploader en schakel **Codeerchats uploaden** in. Je Claude Code- en Codex-chats vanaf die computer worden dan als notities toegevoegd die alleen jij ziet. Je kunt ze gebruiken om terug te kijken, maar ze maken of sluiten nooit een to-do aan en tellen niet als belofte.

Als Claude Code- of Codex-chats in The Machine uitstaan of als je daar een chat hebt gewist, verstuurt die computer ze niet.

Een AI die niet zelfstandig kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en de geldigheidsduur (1 jaar, tenzij je een kortere periode kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen: je ziet hem maar één keer. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Vanuit OpenClaw

Je eigen OpenClaw kan ook The Machine gebruiken: je to-do’s, beloftes, mensen en routines, en je berichten als je daarvoor toestemming geeft. Hiervoor heb je OpenClaw 2026.11.10 of hoger nodig.

Als beide op dezelfde computer draaien, open je The Machine daar: in een browser op die computer of in de desktop-app.

1. Open **Instellingen**, **Apps** en daarna **Claude Code, Codex, VS Code, OpenClaw**. Druk naast OpenClaw op **Koppelen**.
2. Kies de toegang, wat OpenClaw mag zien, hoelang de toegang geldig is en of OpenClaw **Berichten** mag lezen. Druk daarna op **Sleutel maken**.
3. Kopieer de opdracht en voer die uit in een terminal (op Windows in WSL). Er wordt om de sleutel gevraagd.
4. Kopieer de sleutel, plak hem daar en druk op Enter. Tijdens het plakken zie je de sleutel niet.

Hiervoor heb je geen Tailscale of adres nodig. De sleutel werkt alleen op die computer. OpenClaw bewaart de sleutel in het eigen instellingenbestand, `~/.openclaw/openclaw.json`. Iedereen die dat bestand kan lezen, kan de sleutel daar gebruiken. Dat geldt ook voor een uitvoering van The Machine die een terminal gebruikt. Klaar met OpenClaw? Druk onder **Gekoppelde AI’s** naast OpenClaw op **Wijzigen** en **Verwijderen**.

Als OpenClaw op een andere computer draait of je Machine gehost wordt, kopieer je de opdracht die daar wordt getoond, voer je die uit op die computer en log je in via je browser.

Met dezelfde opdracht worden ook acht skills van ClawHub toegevoegd, zodat OpenClaw weet wanneer het The Machine moet raadplegen: wat je hebt gemist, wie iemand is en wat er vandaag je aandacht nodig heeft. Start daarna een nieuwe chat in OpenClaw. Voer `openclaw skills update --all --global` uit voor nieuwere versies van de skills. Hiermee worden ook je andere ClawHub-skills bijgewerkt.

Wil je de skills verwijderen? Verwijder dan de mappen in `~/.openclaw/skills`: `the-machine`, `personal-crm`, `never-miss-a-follow-up`, `after-the-meeting`, `automatic-to-do-list`, `brief-me-on-anyone`, `make-any-skill-proactive` en `what-did-i-miss`. Voer `openclaw mcp unset the-machine` uit om de koppeling uit OpenClaw te verwijderen.

To-do’s en routines van The Machine gebruiken deze koppeling of skills nooit, omdat ze hun eigen tools en regels hebben.

## Veilig houden

Elke aanvraag wordt vastgelegd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde koppeling wordt geweigerd tot je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Met alleen een kopie van de gegevens kun je dus niets openen.
