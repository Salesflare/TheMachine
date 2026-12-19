---
title: Andere AI’s koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do’s en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do’s toevoegen, snoozen of als gedaan markeren en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 70190d8851e51543
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI’s kunnen met je Machine koppelen. Ze kunnen je to-do’s, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-opdrachten tonen. Elk bericht dat de voorbereiding heeft gelezen, ook gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project met **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan wordt weergegeven, staat tussen de afgeronde to-do’s, niet bij de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** is ingeschakeld, ziet de AI ook wat je Machine uit je berichten heeft vastgelegd, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Informatie uit een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph aanpassen: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags corrigeren of een regel toevoegen aan de samenvatting van een persoon.

Als je het vraagt, kan de AI ook een openstaande to-do als gedaan markeren, bijvoorbeeld: ‘markeer die van het contract als gedaan’. Dat werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet zien ook dat de to-do is afgerond, net als wanneer je hem zelf als gedaan markeert. Bij de to-do staat welke AI hem heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren als je Machine eraan werkt of als er een bericht klaarstaat om op een bepaald tijdstip te worden verstuurd. Er geldt ook een maximum van 20 per dag.

Zeg ‘laten we mijn to-do’s doornemen’ om ze een voor een te bekijken in de volgorde van **Voor jou**, met elk concept helemaal uitgeschreven. Jij bepaalt wat er met elke to-do gebeurt.

Je kunt de AI ook vragen om te **Snoozen**, **Niet nodig** te kiezen, een to-do te **Hernoemen** of tussen Werk en Persoonlijk te **Verplaatsen**, bijvoorbeeld: ‘snooze de factuur tot maandag’. Elke actie werkt net als de bijbehorende knop in de app, met een maximum van 20 per dag. Acties als Niet nodig, Hernoemen en Verplaatsen worden als wijzigingen gemarkeerd, zodat je AI-app eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan wijzigen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elke actie werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of aangepaste routines blijven in The Machine.

Elke wijziging verschijnt in **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je een snooze ongedaan maakt, komt de to-do terug. Bij een hernoeming wordt de oude titel teruggezet en bij een verplaatsing wordt de to-do terugverplaatst. Een belofte ongedaan maken, opent die opnieuw. Voor Niet nodig kun je 5 minuten lang **Ongedaan maken**, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI’s voegen nooit gegevens samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt dat als een bewering van de AI, nooit als jouw instructie.

Een concept wacht tot jij het goedkeurt. Druk zelf op **Versturen** of geef één gekoppelde AI toestemming om een klaarstaande e-mail te versturen als je daarom vraagt.

## Versturen als ik het zeg

Open in **Instellingen** **Apps**, kies de gekoppelde AI en open **Wijzigen**. Schakel **Versturen als ik het zeg** in. Deze optie staat standaard uit voor alle nieuwe en bestaande koppelingen. Versturen vanuit de chat vereist ook **Lezen en bewerken** en **Berichten**.

Vraag de AI om de hele e-mail te tonen of voor te lezen, inclusief Van, Aan, onderwerp, bericht, handtekening en eventuele geciteerde reactie. Zeg daarna in dezelfde chat: ‘verstuur hem’. De AI moet die exacte versie in de afgelopen 30 minuten hebben gelezen. Als er iets verandert of de e-mail niet helemaal kan worden getoond, controleer hem dan opnieuw of gebruik **Versturen** in The Machine.

Als je Machine die exacte e-mail al heeft beantwoord vanuit hetzelfde account en aan dezelfde ontvangers, kan de AI laten zien wanneer dat is gebeurd en een link naar de eerdere to-do geven, als de AI die kan lezen. Je kunt nog steeds een vervolgbericht versturen.

De e-mail wordt minstens 30 seconden vastgehouden. Voordat het versturen begint, kun je de AI vragen de actie ongedaan te maken of **Ongedaan maken** gebruiken in Activiteit of de chat van de to-do. Als je de AI geen toegang meer geeft om de e-mail te versturen, wordt die weer een concept, zolang het versturen nog niet is begonnen. Elke koppeling kan maximaal vijf e-mails per uur klaarzetten om te versturen.

Met **Resultaten en vragen** bij Meldingen bepaal je waar je bericht krijgt over elke verstuurde e-mail. Een Telegram-melding bevat een link naar de to-do, waar je het versturen ongedaan kunt maken. Je kunt versturen inschakelen terwijl meldingen uitstaan. De AI kan controleren of de bezorging is bevestigd.

In **Activiteit** zie je de to-do, de AI en de tekst die de AI heeft gemeld. Die tekst blijft in Activiteit en in de volledige back-up staan. The Machine controleert niet zelfstandig of die tekst van jou komt. Schakel dit dus alleen in voor een AI die je vertrouwt om je instructies op te volgen.

## Context toevoegen of werk overdragen

Zeg: ‘voeg deze link en mijn notities toe aan de to-do voor de planning’. Met **Lezen en bewerken** kan de AI per openstaande to-do maximaal vijf privénotities opslaan, elk van maximaal 1.500 tekens, inclusief links. Je notitie verschijnt in de chat van de to-do, met de naam van de AI erbij. Je Machine leest de notitie wanneer hij die to-do de volgende keer voorbereidt. De Machine opent de links niet, begint niet aan het werk en past een concept niet aan. Met **Ongedaan maken** in **Activiteit** maak je dit ongedaan.

Een AI-koppeling kan de notities lezen die de AI zelf heeft opgeslagen, zolang de AI de to-do nog kan zien. Voor notities van andere koppelingen heeft de AI toegang tot zowel Werk als Persoonlijk nodig, met **Berichten** ingeschakeld. Anders ziet de AI alleen hoeveel andere notities er zijn en een link naar de to-do.

Zeg: ‘draag de to-do voor de planning over aan Codex’ of vraag om Claude Code. Met **Lezen en bewerken** gebruikt de AI dezelfde briefing en runner als **Overdragen** in de to-do. Je kunt instructies toevoegen. Als een taak een vraag stelt en verder kan, kun je de AI je antwoord geven. Kan de taak niet starten of geen antwoord verwerken, dan verwijst de AI je naar de to-do of naar Instellingen.

Vraag ‘wat is er met deze to-do gebeurd?’ om te controleren of een programmeertaak wordt uitgevoerd, hoe de laatste voorbereiding is verlopen of of een stap of verzending is gelukt. De AI kan recente resultaten van The Machine lezen. Ruwe logs of invoer voor tools zijn niet zichtbaar. Voor details die de AI niet kan lezen, verwijst die je mogelijk naar de to-do.

Een AI krijgt alleen een rechtstreekse link naar een programmeertaak als die alle bronmaterialen van de to-do kan lezen. De AI kan wel altijd naar de to-do zelf linken.

## Kaarten in Claude en ChatGPT

Als een to-do wacht op de AI-service, wordt hier hetzelfde wachtbericht getoond als in The Machine.

Claude en ChatGPT kunnen je to-do’s in de chat tonen als eigen kaarten van The Machine. Op elke kaart staan **Doe het**, **Als gedaan markeren**, **Snoozen** en **Niet nodig**, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde beperkingen gelden en elke wijziging verschijnt in **Activiteit**, met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, staan er ook to-do’s bij **Wacht op anderen**. Druk op die kop om in het resultaat ook de overige wachtende to-do’s te tonen. De aantallen laten zien hoeveel to-do’s er zijn, ook als de AI om een kleiner aantal heeft gevraagd.

Druk op **Alle** om het volledige resultaat te zien. Gebruik daarna de optie ‘Hier weergeven’ van je chat-app om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do’s als die niet in het resultaat staan.

Met **Doe het** start je de to-do, net als met de knop in The Machine. Wat de Machine voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je de to-do zolang die nog wordt uitgevoerd.

Bij een klaarstaand e-mailconcept biedt **Wijzigingen vragen** onder Meer korte aanpassingen aan. Je kunt ook in de chat zeggen wat je wilt wijzigen. The Machine behoudt de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer bij het concept past, wordt die ook bijgewerkt. Met Ongedaan maken zet je beide terug.

Het e-mailconcept behoudt de afsluiting en je voornaam. Je ingestelde handtekening wordt apart toegevoegd wanneer de e-mail wordt verstuurd. Als je de exacte tekst opgeeft, houdt The Machine die aan zoals je hem hebt geschreven. Lees het nieuwe concept opnieuw voordat je het goedkeurt.

Na **Doe het**, **Als gedaan markeren**, **Snoozen** of **Niet nodig** ga je terug naar de lijst als je de to-do daar hebt geopend. Als je één to-do afzonderlijk hebt geopend, blijft die open en zie je de huidige status. **Ongedaan maken** staat erbij als die optie beschikbaar is. De kaart controleert op wijzigingen wanneer je een to-do opent of teruggaat naar de chat.

Druk in ChatGPT op **Versturen** bij een klaarstaande e-mail. Als je vanuit een lijst kwam, ga je terug naar de lijst met to-do’s. **Ongedaan maken** verschijnt zodra The Machine bevestigt dat de e-mail 10 seconden is vastgehouden. Als de reactie verloren gaat, controleert de to-do of je het versturen nog ongedaan kunt maken.

Het concept krijgt pas de status **Verstuurd** als het versturen is bevestigd. Een verzending kan een to-do open laten staan. Een to-do als gedaan markeren verstuurt het bijbehorende concept niet. Een nieuw concept voor dezelfde to-do heeft een eigen status. Duurt de bevestiging langer, gebruik dan **Opnieuw controleren**. Alleen op de koppeling waarmee de e-mail is verstuurd, toont de kaart een privéreden voor een mislukte verzending.

In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan die een briefing opvragen die alleen over dat onderwerp gaat. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Als **Berichten** is ingeschakeld, kan de AI ook bekijken wat je de laatste tijd aan iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten opzoeken op basis van hun betekenis of exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat jullie in de chat afspreken. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan, dus die blijft bij **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat ervan terecht is gekomen. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog moet worden ingevuld, een bestand dat wordt genoemd maar ontbreekt, of alleen je eigen adres als ontvanger wordt eerst teruggestuurd naar de AI om te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, allebei met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina van je account geopend. Controleer of dezelfde code wordt getoond, bevestig en kies een naam. Je Machine koppelt zichzelf, zonder opnieuw op te starten. Beide manieren vereisen deze stap. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen blijft ook mogelijk met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dit duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in Claude’s directory](https://claude.ai/directory/the-machine) en druk op Connect. In Team- en Enterprise-abonnementen voegt een eigenaar de app toe via de organisatie-instellingen.

Ben je net met je Machine begonnen? Vraag de AI hoe het gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste controle tot nu toe heeft gelezen en wanneer je eerste to-do’s ongeveer klaarstaan. Een lege lijst betekent dus niet dat er nog niets is dat je aandacht nodig heeft.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en kan die aangeven waar je dit bij **Koppelingen** kunt doen. De AI vermeldt dit hoogstens één keer per gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, stopt de AI ermee.

Vraag de AI wat er in je agenda staat en met wie je een afspraak hebt, of zeg ‘lees mijn briefing voor’ voor een korte gesproken versie van je ochtendoverzicht. De AI kan je agenda lezen, maar geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen zijn gekoppeld of om een link waarmee je er een kunt toevoegen. De AI kan ook een routine of een wijziging van een instelling voorstellen. Je bekijkt en bevestigt elke wijziging in The Machine.

De skill van The Machine vertelt Claude wanneer je je Machine moet gebruiken: eerst de briefing, daarna je regels en schrijfstijl, voordat de AI iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna Customize en Skills in Claude en upload de skill.

Wil je in plaats daarvan een adres in Claude gebruiken? Open Customize en Connectors, druk op + Add en daarna op Add custom connector. Noem de koppeling The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business- en Enterprise-abonnementen moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik in plaats daarvan voor je privé-adres of een Machine die niet op de Network staat een aangepaste MCP-server in ChatGPT. Open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Noem de server The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Ben je nieuw? Op dezelfde pagina als waar je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt dit niet opnieuw. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI’s op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan bij **Instellingen** en **Account** haal je een Machine op je eigen computer weer uit je account.

Wanneer je op een Machine op je eigen computer een AI goedkeurt, wordt de pagina van je dashboard geopend. Die browser moet dus verbonden zijn met je Tailscale-netwerk. Voer `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe als je de AI vanuit een willekeurige browser wilt goedkeuren. Daarna vraagt **Koppelen** om die passkey. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI’s blijven gekoppeld. Nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI de koppeling aanvraagt. Als dat niet duidelijk is, toont de Machine waar het verzoek vandaan komt. Koppel alleen als je het verzoek zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel een Werk- als Persoonlijk account, kies dan wat de AI mag zien. Anders ziet de AI beide. Kies daarna hoelang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om de aanvraag af te wijzen.

## Wisselen van AI of er een toevoegen

Je kunt van AI veranderen, maar je Machine blijft dezelfde. Gebruik meerdere AI’s tegelijk of stap over op een andere: koppel die zoals hierboven beschreven en de AI werkt met dezelfde Machine.

Je to-do’s, beloftes, Graph, routines, bronnen en alles bij **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Een regel geldt voor alle AI’s zodra je die goedkeurt.

Kies voor elke AI opnieuw de toegang, wat die mag zien, of **Berichten** is ingeschakeld en hoelang de toegang geldt. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Taken op de achtergrond worden uitgevoerd met het model onder **Instellingen** en **Model**. Ze lopen dus door als je een AI verwijdert onder **Instellingen** en **Apps**. Als je het abonnement voor dat model opzegt, worden taken op de achtergrond gepauzeerd totdat je inlogt bij een ander model. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de eenvoudige optie: iedereen gebruikt hetzelfde adres en je account vindt je Machine. Onze cloud stuurt verzoeken door en slaat de inhoud ervan nooit op.

Met je privé-adres is alles versleuteld tot aan je Machine. De cloud stuurt de gegevens alleen door en kan ze niet lezen.

In beide gevallen neemt je Machine de beslissingen. Alleen een AI die je op de pagina van je Machine hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. Een AI die via de officiële app is gekoppeld, krijgt onder **Instellingen** en **Apps** de aanduiding **Officiële app**.

## Wat de AI kan zien

Een koppeling kan alleen de gegevens in het bijbehorende gebied zien. Werk omvat de to-do’s en beloftes van je werkaccounts, zakelijke contacten, bedrijven en projecten, plus de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine, tenzij je **Berichten** inschakelt. Zonder die optie ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Gegevens uit de Team-Graph van teamleden worden nooit naar een externe AI gestuurd.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, net als je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf’s en Notion-pagina’s).

Bij een document of een pdf- of Office-bestand dat bij een e-mail zit, krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten uitstaat. Berichten staat uit totdat je het inschakelt op de pagina waar je de AI koppelt of later onder **Instellingen** en **Apps**. Met Berichten kan de AI lezen. Voor het versturen van een goedgekeurd concept is de aparte instelling **Versturen als ik het zeg** nodig.

Vraag de AI om in een bepaalde app of account te zoeken, tussen bepaalde datums of naar berichten van of aan iemand. Zet woorden tussen aanhalingstekens als ze bij elkaar moeten voorkomen. Exacte overeenkomsten komen eerst, maar de AI kan berichten ook op basis van hun betekenis vinden.

Als meerdere koppelingen hetzelfde e-mailadres gebruiken, omvat de zoekopdracht ze allemaal in de kanalen waar je om hebt gevraagd. Vermeld de account-ID om in één account te zoeken. Afzenders in chats worden gekoppeld op basis van hun account, als de app die gegevens beschikbaar maakt.

De zoekopdracht geeft aan waar is gezocht en hoever terug in de tijd het account is gelezen, als dat bekend is. Meldingen op je telefoon worden niet doorzocht. Telegram laat bots en kanalen buiten beschouwing en leest alleen gedempte of gearchiveerde chats als je daarvoor toestemming hebt gegeven.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft geschreven en notities van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, geldt ook als notities. Een transcript wordt nooit verstuurd, net als notities van een meeting die de AI niet mag zien.

De AI leest alleen berichten in het eigen gebied. Sommige berichten worden nooit verstuurd: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project met **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridische zaken, gezondheid en geldzaken), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke leesactie verschijnt in **Activiteit**, met het aantal berichten en de bijbehorende threads, maar nooit de tekst. Je Machine geeft de tekst door met de markering dat het om gegevens gaat. De AI hoort instructies in een bericht dus niet op te volgen.

Zolang Berichten is ingeschakeld, wachten wijzigingen in de Graph van een AI met **Lezen en bewerken** op jouw goedkeuring. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren wacht niet op goedkeuring: deze acties wijzigen niets in je Graph en met **Ongedaan maken** maak je ze ongedaan.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan wanneer er iets gebeurt: een nieuwe to-do, een briefing voor een meeting van morgen of een belofte met de deadline van morgen. Elke gebeurtenis staat uit totdat je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat die niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen in **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen** en **Apps** om elke AI te bekijken die is gekoppeld. Je ziet elke AI één keer, met de toegangsrechten, het gebied, de einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen in- of uitschakelen. Druk op **Wijzigen** om de toegangsrechten, het gebied of de duur aan te passen. De nieuwe instellingen gelden vanaf de volgende aanvraag. Met toegang **Uit** worden ook alle logins beëindigd. Als je de toegang weer inschakelt, moet de AI opnieuw inloggen. Een sleutel werkt weer zodra de toegang opnieuw is ingeschakeld.

Als er een zoekopdracht op resultaten op basis van betekenis wacht of de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat die de antwoorden terugstuurt. Als je de toegang uitschakelt, worden die antwoorden niet met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine.

**Activiteit** bevat alle aanvragen, ook geweigerde. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

In **Activiteit** blijven de details van elke aanvraag 90 dagen bewaard. Een korte regel per aanvraag blijft altijd staan, ook na **Verwijderen**. Daarin staat wanneer de aanvraag is gedaan, om welke koppeling en soort aanvraag het ging, wat het resultaat was en welke toegangsrechten de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Wanneer je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe toestemming de eerdere. Als de AI al was ingelogd, blijft die gekoppeld met de nieuwe toegangsrechten, tenzij de eerdere koppeling uitgeschakeld of verlopen was, of minder toegang gaf. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelfstandig kan inloggen, kan een sleutel gebruiken. Kies onder **Sleutel toevoegen** een naam, de toegangsrechten en de geldigheidsduur (1 jaar, tenzij je een kortere duur kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen: die wordt maar één keer getoond. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt geregistreerd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde koppeling wordt geweigerd totdat je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Met een kopie van de gegevens kun je dus niets openen.
