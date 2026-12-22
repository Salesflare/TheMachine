---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze to-do's toevoegen, snoozen of als gedaan markeren en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: df1707766022fd68
---
## Wat een andere AI kan doen

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain en andere AI's kunnen koppelen aan je Machine. Ze kunnen je to-do's, beloftes, teambriefs, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op een rij te zetten of er een bij naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-opdrachten laten zien. Elk bericht dat bij de voorbereiding is gelezen, ook gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een reactie is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

Ze zien elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die klaar lijkt, staat bij de afgeronde to-do's en niet bij de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en ze zien de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** aanstaat, zien ze ook wat je Machine uit je berichten heeft gehaald, zoals hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Wat op een bericht is gebaseerd dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kunnen ze ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags aanpassen of een regel aan iemands samenvatting toevoegen.

Ze kunnen ook een openstaande to-do als gedaan markeren als je dat vraagt, bijvoorbeeld: ‘markeer de to-do over het contract als gedaan’. Dat werkt net als **Als gedaan markeren** in de app: ook op een gedeelde taakpagina en in je Fleet staat de to-do dan als gedaan, net als wanneer je hem zelf als gedaan markeert. Op de to-do staat welke AI hem als gedaan heeft gemarkeerd, zodat je ziet dat jij het niet was. Ze kunnen een to-do niet als gedaan markeren als je Machine eraan werkt of als er een geplande verzending voor klaarstaat. Per dag kunnen ze er maximaal 20 als gedaan markeren.

Zeg ‘laten we mijn to-do's doornemen’ om ze een voor een te bekijken, in de volgorde van **Voor jou** en met elk concept helemaal uitgeschreven. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je dat vraagt, bijvoorbeeld: ‘snooze de to-do over de factuur tot maandag’. Elk werkt net als de bijbehorende knop in de app. Je kunt elke actie maximaal 20 keer per dag uitvoeren. Bij Niet nodig, Hernoemen en Verplaatsen wordt de wijziging gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

Ze kunnen ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elk werkt net als de bijbehorende knop in The Machine. Je kunt elke actie maximaal 20 keer per dag uitvoeren. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of aangepaste routines blijven in The Machine.

Elke wijziging staat in **Activiteit**, met **Ongedaan maken**. Als je een to-do die als gedaan is gemarkeerd ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je een snooze ongedaan maakt, wordt de to-do weer zichtbaar. Als je een hernoeming ongedaan maakt, wordt de oude titel teruggezet. Als je een verplaatsing ongedaan maakt, wordt de to-do teruggezet. Als je een belofte ongedaan maakt, wordt die weer geopend. Bij Niet nodig kun je een wijziging 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. AI's voegen records nooit samen, verwijderen ze nooit en delen ze nooit. Wat ze opslaan, wordt gemarkeerd als **AI:** met hun naam. Je Machine beschouwt het als een bewering van die AI, nooit als een opdracht van jou.

Een concept wacht op je goedkeuring. Druk zelf op **Versturen** of geef één gekoppelde AI toestemming om een klaargezette e-mail te versturen als je daarom vraagt.

## Versturen als ik het zeg

Ga in **Instellingen** naar **Apps**, open **Wijzigen** voor de gekoppelde AI en zet **Versturen als ik het zeg** aan. Deze optie staat standaard uit voor alle nieuwe en bestaande koppelingen. Versturen vanuit een chat vereist ook **Lezen en bewerken** en **Berichten**.

Vraag de AI om de volledige e-mail te laten zien of voor te lezen, inclusief Van, Aan, onderwerp, bericht, handtekening en eventuele geciteerde reactie. Zeg daarna in dezelfde chat: ‘verstuur hem’. De AI moet die exacte versie in de afgelopen 30 minuten hebben gelezen. Als er iets verandert of de e-mail niet helemaal kan worden getoond, controleer je hem opnieuw of gebruik je **Versturen** in The Machine.

Als je Machine die exacte e-mail al heeft beantwoord vanuit hetzelfde account en aan dezelfde ontvangers, kan de AI laten zien wanneer dat gebeurde en een link naar de eerdere to-do tonen, als die leesbaar is. Je kunt nog steeds een vervolgbericht versturen.

De e-mail wordt minstens 30 seconden vastgehouden. Vraag de AI om de verzending ongedaan te maken of gebruik **Ongedaan maken** in Activiteit of de chat van de to-do, zolang het versturen nog niet is begonnen. Als je de AI geen toegang meer geeft om de e-mail te versturen, wordt die weer een concept zolang het versturen nog niet is begonnen. Elke koppeling kan maximaal vijf e-mails per uur klaarzetten om te versturen.

Met **Resultaten en vragen** bij Meldingen bepaal je waar je bericht krijgt over elke verzending. Een Telegram-melding bevat een link naar de to-do, waar je de verzending ongedaan kunt maken. Je kunt versturen aanzetten terwijl meldingen uitstaan. De AI kan controleren of de e-mail is afgeleverd.

In **Activiteit** staan de to-do, de AI en de woorden die de AI heeft doorgegeven. Die woorden blijven in Activiteit en in de volledige back-up staan. The Machine controleert niet zelf of de woorden van jou kwamen. Zet deze optie dus alleen aan voor een AI die je vertrouwt en die je instructies opvolgt.

## De vragen beantwoorden

Als een to-do een antwoord nodig heeft, vraag je je AI wat er ontbreekt en antwoord je in dezelfde chat. Met **Lezen en bewerken** kan de AI je antwoorden samen doorgeven, waarna The Machine dezelfde to-do weer oppakt. Als een vraag is veranderd, controleert je AI dat opnieuw. Antwoorden geven nooit toestemming om iets te versturen. Een privénotitie start het werk niet opnieuw.

## Context toevoegen of werk overdragen

Zeg bijvoorbeeld: ‘voeg deze link en mijn notities toe aan de to-do over de planning’. Met **Lezen en bewerken** kan de AI per openstaande to-do maximaal vijf privénotities opslaan, van elk maximaal 1.500 tekens inclusief links. Je notitie verschijnt in de chat van de to-do met de naam van de AI. Je Machine leest de notitie de volgende keer dat hij de to-do voorbereidt. De AI opent de links niet, start geen werk en past geen concept aan. Met **Ongedaan maken** in **Activiteit** maak je de wijziging ongedaan.

Vraag of de AI een screenshot of bestand bij de notitie wil opslaan. Als de AI het niet kan doorgeven, volg je de link en kies je in de chat van de to-do **Meer acties** → **Privébestand toevoegen**. Kies één afbeelding van maximaal 5 MB of een pdf-, tekst- of Office-bestand van maximaal 10 MB. Elke upload gebruikt één notitie.

Tik op de afbeelding om een voorbeeld te bekijken of op de bestandsnaam om het bestand te downloaden. Met **Bestand verwijderen** blijft eventuele notitietekst staan. The Machine kan het bestand lezen als dat helpt bij deze to-do. Privébestanden worden niet opgenomen in uitgaande e-mails.

Een AI-koppeling kan de notities lezen die de AI zelf heeft opgeslagen zolang die de to-do nog kan zien. Om notities van andere koppelingen te lezen, heeft de AI toegang tot zowel Werk als Persoonlijk nodig, met **Berichten** aan. Anders ziet de AI alleen hoeveel andere notities er zijn en een link naar de to-do.

Zeg ‘draag de to-do over de planning over aan Codex’ of vraag om Claude Code. Met **Lezen en bewerken** gebruikt de AI dezelfde briefing en runner als **Overdragen** in de to-do. Je kunt instructies toevoegen. Als een taak een vraag stelt en verder kan, kun je de AI je antwoord geven. Als een taak niet kan starten of geen antwoord kan verwerken, verwijst de AI je naar de to-do of Instellingen.

Vraag ‘wat is er gebeurd met deze to-do?’ om te controleren of een programmeertaak wordt uitgevoerd, hoe de laatste voorbereiding is gegaan of of een stap of verzending is gelukt. De AI kan recente resultaten van The Machine lezen. Ruwe logs of invoer van tools zijn niet zichtbaar. Voor details die de AI niet kan lezen, verwijst die je mogelijk naar de to-do.

Een AI krijgt alleen een rechtstreekse link naar een programmeertaak als die alle bronmaterialen van de to-do kan lezen. De AI kan nog wel een link naar de to-do zelf geven.

## Kaarten in Claude en ChatGPT

Een to-do die op de AI-service wacht, toont hier hetzelfde wachtbericht als in The Machine.

Claude en ChatGPT kunnen je to-do's als eigen kaarten van The Machine in de chat tonen, met **Doe het**, **Als gedaan markeren**, **Snoozen** en **Niet nodig** op elke kaart, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde beperkingen, en elke wijziging staat in **Activiteit** met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, staan er ook to-do's bij **Wacht op anderen**. Druk op die kop om de overige wachtende to-do's in het resultaat te zien. De aantallen geven aan hoeveel to-do's er zijn, ook als de AI er om minder heeft gevraagd.

Druk op **Alle** om het volledige resultaat te bekijken. Gebruik daarna de optie ‘Hier weergeven’ in je chatapp om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do's als het resultaat die niet bevatte.

Met **Doe het** start je de to-do, net als met de knop in The Machine. Wat de AI voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je de to-do zolang die nog wordt uitgevoerd.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** (onder Meer) korte aanpassingen. Je kunt ook in de chat zeggen wat er moet veranderen. The Machine behoudt de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer bij het concept past, wordt ook die aangepast. Met Ongedaan maken zet je beide terug.

Het e-mailconcept behoudt de afsluiting en je voornaam. Bij het versturen wordt je ingestelde handtekening apart toegevoegd. Als je exacte bewoordingen opgeeft, houdt The Machine die precies zo aan. Lees het nieuwe concept opnieuw voordat je het goedkeurt.

Na **Doe het**, **Als gedaan markeren**, **Snoozen** of **Niet nodig** ga je terug naar de lijst als je de to-do daar hebt geopend. Als je maar één to-do hebt geopend, blijft die open en zie je de huidige status. **Ongedaan maken** staat erbij als dat mogelijk is. De kaart controleert op wijzigingen als je een to-do opent of teruggaat naar de chat.

Druk in ChatGPT op **Versturen** bij een klaargezette e-mail. Als je vanuit een lijst kwam, ga je terug naar die lijst. **Ongedaan maken** verschijnt zodra The Machine bevestigt dat de e-mail 10 seconden wordt vastgehouden. Als de reactie verloren gaat, controleert de to-do of je de verzending nog ongedaan kunt maken.

Het concept krijgt pas de status **Verstuurd** als de verzending is bevestigd. Een verzending kan een to-do open laten staan. Een to-do als gedaan markeren verstuurt het concept niet. Een nieuw concept bij dezelfde to-do heeft een eigen status. Als het langer duurt om de verzending te bevestigen, gebruik je **Opnieuw controleren**. De kaart toont een privéreden voor mislukking alleen bij de koppeling die de e-mail heeft verstuurd.

In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Als een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes die binnenkort aflopen en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Met **Berichten** aan kan de AI ook bekijken wat je onlangs naar iemand hebt geschreven, zodat een concept aan die persoon klinkt zoals jij.

De AI kan regels en feiten opzoeken op betekenis of met exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan. Daarom blijft die in **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Met **Berichten** aan kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept waarin nog iets moet worden ingevuld, een bestand dat wordt genoemd maar ontbreekt, of een concept met alleen je eigen adres als ontvanger, wordt eerst teruggestuurd naar de AI om aan te passen. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen**, **Apps**. Onder **De apps van The Machine** staan bij **Gebruik The Machine in je AI** de opties **Toevoegen in ChatGPT**, **Toevoegen in Claude** en **Toevoegen in Le Chat**. Onder **Of voeg hem toe met een adres** staan het adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, elk met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine koppelt zichzelf, zonder opnieuw op te starten. Dit is voor beide manieren nodig. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens via hybride post-kwantumsleuteluitwisseling (X25519 + ML-KEM-768). Koppelen blijft ook werken met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf zijn beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de directory van Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), druk op Add en koppel The Machine vervolgens onder Connectors. In Team- en Enterprise-abonnementen voegt een eigenaar de app toe via Organization settings.

Druk voor Le Chat op **Toevoegen in Le Chat**. Het adres van de officiële app wordt gekopieerd en de pagina Connectors in Le Chat wordt geopend. Druk op New connector en daarna op Add custom connector. Plak het adres onder Server, noem de app The Machine en druk op Add connector. Le Chat vraagt je daarna om in te loggen.

Met Toevoegen in Claude worden ook de skills van The Machine toegevoegd. Ze vertellen Claude wanneer je Machine gebruikt moet worden: eerst de briefing, en vóór het opstellen van iets je regels en schrijfstijl.

Ben je net begonnen met je Machine? Vraag de AI hoe het gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten er tot nu toe zijn gelezen tijdens de eerste controle en wanneer je eerste to-do's ongeveer klaarstaan. Een lege lijst betekent dus niet dat er nog niets is waarvoor je nodig bent.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en waar je die kunt koppelen in **Koppelingen**. De AI noemt dit maximaal één keer per gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, stopt de AI ermee.

Vraag de AI wat er in je agenda staat en met wie je een afspraak hebt, of zeg ‘lees mijn briefing voor’ voor een korte gesproken versie van je ochtendoverzicht. De AI leest je agenda, maar kan geen afspraken toevoegen of aanpassen.

Vraag de AI welke bronnen zijn gekoppeld of om een link om er een toe te voegen. De AI kan ook een routine of een instelling voorstellen. Je controleert en bevestigt wijzigingen in The Machine.

Wil je in plaats daarvan een adres gebruiken in Claude? Open Customize, Connectors, druk op + Add en daarna op Add custom connector. Noem de app The Machine, plak het adres en druk op Continue en daarna op Add. Een aangepaste connector bevat de skills niet. Druk op **De skill downloaden** onder **Of voeg hem toe met een adres**. Open daarna Customize en Skills in Claude en upload de skill.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Voor Business- en Enterprise-abonnementen moet een beheerder de plugin mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Wil je je privé-adres gebruiken of een Machine die niet op het Network staat? Voeg dan een aangepaste MCP-server toe in ChatGPT. Open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Noem de server The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je account van The Machine. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nog niet eerder ingelogd? Op dezelfde pagina waarop je je Machine start, kies je wat Claude of ChatGPT mag doen. Daarna wordt dit niet opnieuw gevraagd. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** verwijder je een Machine op je eigen computer weer uit je account.

Als je op een Machine op je eigen computer een AI goedkeurt, wordt de pagina van je dashboard geopend. Die browser moet dus verbonden zijn met je Tailscale-netwerk. Wil je vanuit elke browser goedkeuren? Voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe. Bij **Koppelen** wordt dan om die passkey gevraagd. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI's blijven gekoppeld. Dit is nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI de koppeling aanvraagt. Als hij dat niet kan bepalen, laat hij zien waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je zowel een Werk- als Persoonlijk-account hebt, kies je wat de AI mag zien. Anders heeft die toegang tot beide. Kies daarna hoelang de toegang duurt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om het verzoek af te wijzen.

## Wisselen van AI of er een toevoegen

Je kunt van AI wisselen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over op een andere: koppel die zoals hierboven beschreven. De AI werkt dan met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Kies voor elke AI opnieuw de toegang, wat die mag zien, of **Berichten** aanstaat en hoelang de toegang duurt. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee aparte dingen. Werk op de achtergrond draait op het model onder **Instellingen**, **Model**. Dat gaat dus door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement van dat model opzegt, wordt werk op de achtergrond gepauzeerd tot je bij een andere AI inlogt. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de makkelijkste manier: één adres voor iedereen en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat nooit op wat erin staat.

Met je privé-adres is alles versleuteld tot aan je Machine. De cloud geeft het alleen door en kan het niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de pagina van je Machine hebt goedgekeurd, krijgt toegang, met de rechten die jij hebt gekozen. Een AI die via de officiële app is gekoppeld, heeft **Officiële app** staan onder **Instellingen**, **Apps**.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen deel. Werk omvat de to-do's en beloftes van je werkaccounts, mensen op het werk, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine, tenzij je **Berichten** aanzet. Zonder die optie ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Gegevens uit de Team-Graph van teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, net als je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Voor een document, of een pdf- of Office-bestand dat bij een e-mail zit, krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

De AI kan je Obsidian-notities ook lezen als Berichten uitstaat. Berichten staat uit tot je het aanzet op de pagina waar je de koppeling maakt of later onder **Instellingen**, **Apps**. Met Berichten kan de AI lezen. Voor het versturen van een goedgekeurd concept is de aparte instelling **Versturen als ik het zeg** nodig.

Open een lang gesprek door naar een bepaald bericht te vragen. De AI krijgt dat bericht met reacties in de buurt en kan eerdere of latere berichten en de rest van een lange e-mail of meetingnotitie lezen. De AI kan ook een bron volgen vanaf een to-do of de pagina van een persoon of bedrijf. Bij elke leesactie worden je huidige toegangsinstellingen gecontroleerd.

Als de zoekopdracht maar een deel van het gesprek doorzoekt, vraag je naar een kortere periode of een specifiek account.

Vraag de AI om in een specifieke app of account te zoeken, binnen bepaalde datums of naar berichten van of aan iemand. Zet woorden tussen aanhalingstekens als ze samen moeten voorkomen. Exacte overeenkomsten komen vóór minder sterke resultaten. De AI kan ook berichten vinden op basis van hun betekenis.

Als meer dan één koppeling hetzelfde e-mailadres gebruikt, doorzoekt de zoekopdracht ze allemaal in de kanalen waar je om hebt gevraagd. Vermeld het account-ID om maar één account te doorzoeken. Afzenders van chats worden gekoppeld aan hun accountidentiteit als de app die doorgeeft.

In de zoekresultaten staat waar is gezocht en hoever terug het account is gelezen, als die informatie bekend is. Meldingen op je telefoon worden niet doorzocht. Telegram laat bots en kanalen buiten beschouwing en leest gedempte of gearchiveerde chats alleen als je die hebt aangezet.

Meetingnotities zijn de notities die je aan een meeting hebt toegevoegd, de notities die The Machine heeft gemaakt en notities van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, telt als notities. Een transcript wordt nooit doorgestuurd. Notities van een meeting die de AI niet mag zien ook niet.

De AI leest alleen berichten binnen het eigen deel. Sommige berichten worden nooit doorgestuurd: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft beoordeeld (deals, HR, juridische zaken, gezondheid en geldzaken), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je is gedeeld, is ook niet meer beschikbaar.

Elke leesactie staat in de **Activiteit** van de AI, met het aantal berichten en welke threads zijn gelezen, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang Berichten aanstaat, wachten wijzigingen aan je Graph door een AI met **Lezen en bewerken** op jouw goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op goedkeuring te wachten. Deze acties veranderen niets in je Graph en met **Ongedaan maken** maak je ze ongedaan.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan als er iets gebeurt, bijvoorbeeld als er een nieuwe to-do is, er voor morgen een briefing voor een meeting klaarstaat of er morgen een belofte afloopt. Elke gebeurtenis staat uit tot je die aanzet onder **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat die niet al kon lezen en nooit informatie van vóór de gebeurtenis.

De AI kan nog steeds niets versturen en wijzigingen staan in **Activiteit** met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om alle AI's te zien die ooit een koppeling hebben gemaakt, met hun toegang, toegangsgebied, einddatum en laatste gebruik. Je kunt **Berichten** daar meteen aan- en uitzetten. Druk op **Wijzigen** om de toegang, het toegangsgebied of de looptijd aan te passen. De volgende keer dat de AI verbinding maakt, gelden de nieuwe instellingen. Met toegang **Uit** worden ook alle inlogsessies beëindigd. Nadat je de toegang weer hebt aangezet, moet de AI opnieuw inloggen. Een sleutel werkt weer zodra de toegang opnieuw aanstaat.

Als een zoekopdracht wacht op resultaten op basis van betekenis of de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat die de antwoorden terugstuurt. Als je de toegang uitzet, kunnen de antwoorden je gegevens niet meer delen. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

In **Activiteit** staan alle verzoeken, ook geweigerde. Met **Nu uitzetten** pauzeer je de AI: alle inlogsessies worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** haal je de AI en de geschiedenis ervan weg.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Een korte regel per verzoek blijft altijd staan, ook nadat je de AI hebt verwijderd. Daarin staat wanneer het verzoek is gedaan, welke koppeling is gebruikt, om wat voor verzoek het ging, wat de uitkomst was en welke toegang de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als je bij die AI al was ingelogd, blijft de AI gekoppeld met de nieuwe toegang, behalve als de eerdere toegang uitstaat, verlopen is of minder rechten gaf. In dat geval wordt die inlogsessie beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

De uploader voor programmeerchats van de Claude-plugin logt in op een eigen pagina, waar alleen wordt gevraagd hoelang de toegang moet duren. De uploader kan niets lezen. Druk daarna op **Wijzigen** bij de uploader en zet **Chats over programmeren uploaden** aan. Je Claude Code- en Codex-chats vanaf die computer worden dan alleen als notities geïmporteerd die jij kunt zien. Ze helpen je terug te kijken, maar maken of sluiten nooit een to-do en tellen nooit als een belofte.

Als Claude Code- of Codex-chats uitstaan op The Machine of je daar een chat hebt verwijderd, stuurt die computer de chat niet door.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en hoelang die geldt (1 jaar, tenzij je een kortere periode kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen, want je ziet hem maar één keer. De AI stuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elk verzoek wordt vastgelegd, ook geweigerde verzoeken. Een koppeling waarvan de toegang is verlopen of uitstaat, wordt geweigerd tot je de instellingen aanpast. Je Machine bewaart alleen een vingerafdruk van elke inlogsessie. Een kopie van de gegevens geeft dus nergens toegang toe.
