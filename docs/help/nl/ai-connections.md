---
title: Andere AI’s koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do’s en Graph lezen. Met Lezen en bewerken kunnen ze to-do’s toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: e35bd15ffb42c163
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI’s kunnen met je Machine koppelen. Ze kunnen je to-do’s, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps met ondersteuning voor MCP-prompts kunnen ze ook als slashcommando’s tonen. Elk bericht dat de voorbereiding heeft gelezen, inclusief gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan lijkt, staat bij de gedane to-do’s en niet bij de openstaande.

Vraag wie je nog iets verschuldigd is, wat jij hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, en de beloftes op de pagina van die persoon.

Als **Berichten** aanstaat, ziet de AI ook wat je Machine op basis van je berichten heeft geschreven, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Informatie die gebaseerd is op een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags aanpassen, of een regel toevoegen aan de samenvatting van een persoon.

De AI kan ook een openstaande to-do als gedaan markeren als je dat vraagt, bijvoorbeeld: ‘markeer die over het contract als gedaan’. Dat werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet zien ook dat de to-do is gedaan, net zoals wanneer je die zelf als gedaan markeert. Bij de to-do staat welke AI hem als gedaan heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren als je Machine eraan werkt of als er een verzending gepland staat. Dit kan maximaal 20 keer per dag.

Zeg ‘laten we mijn to-do’s doornemen’ om ze één voor één te bekijken in de volgorde van **Voor jou**, met elk concept volledig weergegeven. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je daarom vraagt. Bijvoorbeeld: ‘snooze de factuur tot maandag’. Elke actie werkt net als de bijbehorende knop in de app en kan maximaal 20 keer per dag. Niet nodig, Hernoemen en Verplaatsen worden als wijzigingen gemarkeerd, zodat je AI-app eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elke actie werkt net als de bijbehorende knop in The Machine en kan maximaal 20 keer per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of aangepaste routines blijven in The Machine.

Elke wijziging staat bij **Activiteit**, met **Ongedaan maken**. Als je het ongedaan maken bij een als gedaan gemarkeerde to-do gebruikt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Een gesnoozede to-do komt weer terug, een hernoemde krijgt de oude titel terug en een verplaatste gaat terug naar de vorige plek. Een belofte wordt weer geopend als je de wijziging ongedaan maakt. Bij Niet nodig kun je een wijziging 5 minuten lang ongedaan maken, net als in de app.

Net als in de app kun je niet ongedaan maken wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI’s voegen records nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, krijgt het label **AI:** met hun naam. Je Machine behandelt dit als informatie van de AI, nooit als jouw instructie.

Een concept wacht op jouw goedkeuring. Druk zelf op **Versturen** of geef één gekoppelde AI toestemming om een klaargezette e-mail te versturen als je daarom vraagt.

## Versturen als ik het zeg

Open in **Instellingen** bij **Apps** **Wijzigen** voor de gekoppelde AI en zet **Versturen als ik het zeg** aan. Deze optie staat standaard uit voor alle nieuwe en bestaande koppelingen. Versturen vanuit een chat vereist ook **Lezen en bewerken** en **Berichten**.

Vraag de AI om de hele e-mail te tonen of voor te lezen, inclusief Van, Aan, onderwerp, bericht, handtekening en eventuele geciteerde reactie. Zeg daarna in dezelfde chat ‘verstuur hem’. De AI moet die exacte versie in de afgelopen 30 minuten hebben gelezen. Als er iets verandert of de e-mail niet volledig kan worden getoond, controleer hem dan opnieuw of gebruik **Versturen** in The Machine.

Als je Machine al vanuit hetzelfde account op die exacte e-mail heeft gereageerd aan dezelfde ontvangers, kan de AI laten zien wanneer dat was en een link naar de eerdere to-do tonen, als de AI die kan lezen. Je kunt nog steeds een vervolgbericht versturen.

De e-mail wacht minstens 30 seconden. Vraag de AI vóór het versturen om het ongedaan te maken, of gebruik **Ongedaan maken** bij Activiteit of in de chat van de to-do. Als je de AI de toegang ontneemt om de e-mail te versturen, wordt die weer een concept zolang het versturen nog niet is begonnen. Elke koppeling kan maximaal vijf e-mails per uur klaarzetten om te versturen.

Met **Resultaten en vragen** bij Meldingen bepaal je waar je bericht krijgt over elke verzending. Een Telegram-melding linkt naar de to-do, waar je de verzending ongedaan kunt maken. Je kunt verzenden aanzetten terwijl meldingen uitstaan. De AI kan controleren of de bezorging is bevestigd.

Bij **Activiteit** zie je de to-do, de AI en de woorden die de AI heeft gemeld. Die woorden blijven in Activiteit en in de volledige back-up staan. The Machine controleert niet zelfstandig of de woorden van jou kwamen. Zet dit dus alleen aan voor een AI waarvan je erop vertrouwt dat die je instructies volgt.

## Beantwoord vragen van de AI

Als een to-do een antwoord nodig heeft, vraag je AI dan wat er ontbreekt en antwoord in dezelfde chat. Met **Lezen en bewerken** kan de AI je antwoorden samen doorgeven en pakt The Machine dezelfde to-do weer op. Als een vraag is veranderd, controleert je AI dat opnieuw. Antwoorden keuren nooit iets goed dat wordt verstuurd. Een privénotitie start het werk niet opnieuw.

## Context toevoegen of werk overdragen

Zeg: ‘voeg deze link en mijn notities toe aan de to-do voor de planning’. Met **Lezen en bewerken** kan de AI maximaal vijf privénotities per openstaande to-do opslaan, elk van maximaal 1.500 tekens, inclusief links. Je notitie verschijnt in de chat van de to-do met de naam van de AI. The Machine leest de notitie de volgende keer dat hij de to-do voorbereidt. Hij opent de links niet, start geen werk en past geen concept aan. Met **Ongedaan maken** bij **Activiteit** maak je de wijziging ongedaan.

Een AI-koppeling kan de notities lezen die hij zelf heeft opgeslagen zolang hij de to-do nog kan zien. Om notities van andere koppelingen te lezen, heeft de AI toegang nodig tot zowel Werk als Persoonlijk, met **Berichten** aan. Anders ziet de AI alleen hoeveel andere notities er zijn en een link naar de to-do.

Zeg ‘draag de to-do voor de planning over aan Codex’ of vraag om Claude Code. Met **Lezen en bewerken** gebruikt de AI dezelfde briefing en runner als **Overdragen** bij de to-do. Je kunt instructies toevoegen. Als een taak een vraag stelt en daarna verder kan, kun je je antwoord aan de AI geven. Als een taak niet kan starten of geen antwoord kan verwerken, verwijst de AI je naar de to-do of naar Instellingen.

Vraag ‘wat is er met deze to-do gebeurd?’ om te controleren of een programmeertaak loopt, hoe de laatste voorbereiding ging of of een stap of verzending is gelukt. De AI kan recente resultaten uit The Machine lezen. Hij ziet geen ruwe logs of invoer voor tools. De AI verwijst je mogelijk naar de to-do voor details die hij niet kan lezen.

Een AI krijgt alleen een rechtstreekse link naar een programmeertaak als hij al het bronmateriaal van de to-do kan lezen. De AI kan wel een link naar de to-do zelf geven.

## Kaarten in Claude en ChatGPT

Een to-do die op de AI-service wacht, toont hier hetzelfde wachtbericht als in The Machine.

Claude en ChatGPT kunnen je to-do’s in de chat tonen als kaarten van The Machine zelf, met bij elke kaart **Doe het**, **Als gedaan markeren**, **Snoozen** en **Niet nodig**, en met **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het de AI vraagt: dezelfde beperkingen, en elke wijziging verschijnt bij **Activiteit** met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, toont de lijst ook to-do’s bij **Wacht op anderen**. Druk op die kop om de overige wachtende to-do’s in het resultaat te tonen. De aantallen geven aan hoeveel to-do’s er zijn, ook als de AI om minder to-do’s heeft gevraagd.

Druk op **Alle** om het volledige resultaat te zien. Gebruik daarna de optie ‘Hier weergeven’ van je chatapp om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do’s als het resultaat die niet bevatte.

Met **Doe het** start je de to-do, net als met de knop in The Machine. Wat The Machine voorbereidt, staat daar voor je klaar. Er wordt niets verstuurd. Met Ongedaan maken stop je de to-do zolang eraan wordt gewerkt.

Bij een klaargezet e-mailconcept kun je met **Wijzigingen vragen** (onder Meer) korte wijzigingen voorstellen, of in de chat zeggen wat je wilt aanpassen. The Machine bewaart de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer bij het concept past, past The Machine die ook aan. Met Ongedaan maken zet je beide terug.

Het e-mailconcept behoudt de afsluiting en je voornaam. Je ingestelde handtekening wordt bij het versturen apart toegevoegd. Als je exacte bewoordingen opgeeft, houdt The Machine die aan zoals je ze hebt geschreven. Lees het nieuwe concept opnieuw door voordat je het goedkeurt.

Na **Doe het**, **Als gedaan markeren**, **Snoozen** of **Niet nodig** ga je terug naar de lijst als je de to-do daar hebt geopend. Als je één to-do hebt geopend, blijft die open en zie je de huidige status. **Ongedaan maken** is beschikbaar als dat kan. De kaart controleert op wijzigingen als je een to-do opent of teruggaat naar de chat.

Druk in ChatGPT bij een klaargezette e-mail op **Versturen**. Als je vanuit een lijst kwam, ga je terug naar die lijst. **Ongedaan maken** verschijnt zodra The Machine bevestigt dat de verzending 10 seconden wordt tegengehouden. Als het antwoord niet aankomt, controleert de to-do of je de verzending nog ongedaan kunt maken.

Het concept krijgt pas de status **Verstuurd** als de verzending is bevestigd. Een verzending kan een to-do open laten staan. Een to-do als gedaan markeren verstuurt het concept niet. Een nieuw concept bij dezelfde to-do heeft een eigen status. Als de bevestiging langer duurt, gebruik je **Opnieuw controleren**. Alleen de koppeling die de e-mail heeft verstuurd, toont op de kaart een privéreden als de verzending is mislukt.

In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Als een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan hij een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken bij **Leren** en lezen hoe je in elk kanaal schrijft. Als **Berichten** aanstaat, kan de AI ook bekijken wat je onlangs aan iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten opzoeken op basis van betekenis of exacte woorden, waaronder korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** bij **Activiteit**. Een regel stuurt het werk van je Machine aan, dus die wacht bij **Leren** tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe jij schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is gekomen. Als **Berichten** aanstaat, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept dat nog moet worden aangevuld, een bestand vermeldt dat niet beschikbaar is of alleen je eigen adres bevat, gaat terug naar de AI om eerst te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij allebei staat **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er opent een pagina in je account. Controleer of de code overeenkomt, bevestig en kies een naam. Je Machine wordt vanzelf gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens via een hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf zijn beveiligde adres in. Dit duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de directory van Claude](https://claude.ai/directory/the-machine) en druk op Connect. Bij Team en Enterprise voegt een eigenaar The Machine toe via Organisatie-instellingen.

Net je Machine gestart? Vraag de AI hoe het gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste keer tot nu toe zijn gelezen en wanneer ongeveer je eerste to-do’s verschijnen. Een lege lijst betekent op dat moment niet dat er nog niets is waarvoor je aandacht nodig hebt.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat ook en weet hij waar je die bij **Koppelingen** kunt koppelen. De AI vermeldt dit maximaal één keer per gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, stopt hij ermee.

Vraag de AI wat er in je agenda staat en met wie je een meeting hebt, of zeg ‘lees mijn briefing voor’. De AI leest dan een korte gesproken versie van je ochtendoverzicht voor. Hij kan je agenda lezen, maar geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen zijn gekoppeld of om een link om er een toe te voegen. De AI kan ook een routine of een wijziging van een instelling voorstellen. Je controleert en bevestigt elke wijziging in The Machine.

De skill van The Machine vertelt Claude wanneer hij je Machine moet gebruiken: eerst de briefing en je regels en schrijfstijl voordat hij iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize en Skills en upload de skill.

Als je in plaats daarvan een adres in Claude wilt gebruiken, open je Customize en Connectors. Druk op + Add en daarna op Add custom connector. Geef de koppeling de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder dit mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Voor je privéadres of een Machine die niet op de Network staat, voeg je in plaats daarvan een aangepaste MCP-server toe in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nog geen account? Je kiest op dezelfde pagina waarop je je Machine start wat Claude of ChatGPT mag doen. De AI vraagt dit daarna niet opnieuw. Met het privéadres maakt de AI rechtstreeks verbinding met je Machine.

AI’s op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account**, verwijder je een Machine op je eigen computer weer uit je account.

Als je op een Machine op je eigen computer een AI goedkeurt, opent de pagina van je dashboard. Die browser moet dus op je Tailscale-netwerk zitten. Als je de AI vanuit een willekeurige browser wilt goedkeuren, voer je `assistant passkey` uit op de computer waarop je Machine draait en voeg je een toegangssleutel toe. **Koppelen** vraagt dan om die toegangssleutel. Met `assistant passkey reset` verwijder je de sleutel. Gekoppelde AI’s blijven gekoppeld. Nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI de koppeling aanvraagt. Als dat niet duidelijk is, toont hij waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Als je zowel Werk- als Persoonlijke accounts hebt, kies je wat de AI mag zien. Anders ziet de AI beide. Kies daarna hoelang de toegang duurt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om de aanvraag af te wijzen.

## Van AI wisselen of een AI toevoegen

Je AI kan veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI’s tegelijk of stap over op een andere: koppel die zoals hierboven beschreven en hij werkt met dezelfde Machine.

Je to-do’s, beloftes, Graph, routines, bronnen en alles bij **Leren** blijven op je Machine staan. Een feit dat je via de ene AI opslaat, is er ook voor de volgende. Zodra je een regel goedkeurt, geldt die voor alle AI’s.

Kies voor elke AI opnieuw de toegang, wat hij mag zien, **Berichten** en hoelang de toegang duurt. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Achtergrondwerk draait op het model bij **Instellingen**, **Model**. Dat gaat dus door als je een AI verwijdert bij **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, wordt het achtergrondwerk gepauzeerd totdat je bij een ander model inlogt. Zie [Model](model.md).

## Officiële app of privéadres

De officiële app is de eenvoudige optie: één adres voor iedereen, waarna je account je Machine vindt. Onze cloud geeft verzoeken door en slaat nooit op wat erin staat.

Met je privéadres is alles versleuteld tot aan je Machine. De cloud geeft verzoeken alleen door en kan ze niet lezen.

Hoe dan ook neemt je Machine de beslissingen. Alleen een AI die je op de pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. Bij **Instellingen**, **Apps**, staat bij een AI die via de officiële app is gekoppeld **Officiële app**.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gebied. Werk omvat de to-do’s en beloftes van je werkaccounts, zakelijke contacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtinhoud blijft op je Machine tenzij je **Berichten** aanzet. Zonder die instelling ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Records van teamgenoten in de Team-Graph worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats, je meetingnotities en de documenten lezen die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf’s en Notion-pagina’s).

Bij een document of een pdf- of Office-bestand in een e-mailbijlage haalt de AI de delen op die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert ze als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten uitstaat. Berichten staat uit totdat je het aanzet, op de pagina waar je de koppeling maakt of later bij **Instellingen**, **Apps**. Met Berichten kan de AI lezen. Een goedgekeurd concept versturen vereist de aparte instelling **Versturen als ik het zeg**.

Open een lang gesprek door naar een bepaald bericht te vragen. De AI krijgt dat bericht met reacties in de buurt en kan eerdere of latere berichten en de rest van een lange e-mail of meetingnotitie lezen. De AI kan ook een bron volgen vanuit een to-do of de pagina van een persoon of bedrijf. Bij elke leesactie worden je huidige toegangsinstellingen gecontroleerd.

Als een zoekopdracht maar een deel van het gesprek omvat, vraag dan naar een kortere periode of een specifiek account.

Vraag de AI om in een bepaalde app of account te zoeken, tussen bepaalde datums of naar berichten van of aan iemand. Zet woorden tussen aanhalingstekens als ze samen moeten voorkomen. Exacte overeenkomsten komen eerst; de AI kan ook berichten vinden op basis van hun betekenis.

Als meerdere koppelingen hetzelfde e-mailadres gebruiken, omvat een zoekopdracht alle koppelingen in de kanalen waar je om hebt gevraagd. Vermeld de account-ID om maar één account te doorzoeken. Afzenders in chats worden gekoppeld op basis van hun accountidentiteit, als de app die beschikbaar stelt.

In de zoekresultaten staat waar is gezocht en hoever terug het account is gelezen, als dat bekend is. Meldingen op je telefoon worden niet doorzocht. Telegram laat bots en kanalen buiten beschouwing en leest alleen gedempte of gearchiveerde chats als je daarvoor toestemming hebt gegeven.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft geschreven en notities van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, telt ook als notities. Een transcript wordt nooit verstuurd, en dat geldt ook voor notities van een meeting die de AI niet mag zien.

De AI leest alleen berichten in zijn eigen gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die gekoppeld zijn aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridisch, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke leesactie staat bij de **Activiteit** van de AI, met het aantal berichten en de threads, nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort te volgen.

Zolang Berichten aanstaat, wachten Graph-wijzigingen van een AI met **Lezen en bewerken** op jouw goedkeuring. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren wacht niet op goedkeuring. Het verandert niets in je Graph en met **Ongedaan maken** zet je het terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan als er iets gebeurt: er komt een nieuwe to-do bij, er is een briefing voor een meeting van morgen of er verloopt morgen een belofte. Elke gebeurtenis staat uit totdat je die aanzet via **Wijzigen**. De AI krijgt dan de titel en een korte toelichting, maar geen informatie die hij niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen bij **Activiteit** met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om alle AI’s te zien die een koppeling hebben gemaakt, elk één keer, met hun toegang, gebied, einddatum en laatste gebruik. Je kunt **Berichten** daar meteen aan- en uitzetten. Druk op **Wijzigen** om de toegang, het gebied of de duur aan te passen. De volgende keer dat de AI iets opvraagt, gelden de nieuwe instellingen. Als je de toegang op **Uit** zet, worden ook alle logins beëindigd. De AI moet opnieuw inloggen nadat je de toegang weer hebt aangezet. Een sleutel werkt weer zodra je de toegang opnieuw aanzet.

Als een zoekopdracht op resultaten op basis van betekenis wacht of de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat hij antwoorden terugstuurt. Als je de toegang uitzet, worden die antwoorden niet met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

Bij **Activiteit** staan alle verzoeken, ook geweigerde. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en zijn geschiedenis.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Per verzoek blijft er voor altijd een korte regel staan, ook nadat je de AI hebt **Verwijderen**: wanneer het verzoek plaatsvond, om welke koppeling het ging, wat voor verzoek het was, het resultaat en de toegang die de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft hij daar gekoppeld met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld of verlopen was, of minder toestond. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Kies bij **Sleutel toevoegen** een naam, de toegang en hoelang die geldig is (1 jaar, tenzij je een kortere periode kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen: je ziet hem maar één keer. De AI stuurt hem als `Authorization: Bearer <key>`.

## Veilig houden

Elk verzoek wordt vastgelegd, ook geweigerde verzoeken. Een verlopen of uitgeschakelde koppeling wordt geweigerd totdat je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Een kopie van de gegevens geeft dus geen toegang.
