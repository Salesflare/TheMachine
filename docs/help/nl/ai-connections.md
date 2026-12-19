---
title: Andere AI’s koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do’s en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do’s toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 4827f09f4344dd23
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI’s kunnen met je Machine koppelen. Ze kunnen je to-do’s, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een bij naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-opdrachten tonen. Elk bericht dat tijdens de voorbereiding wordt gelezen, inclusief gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

Ze zien elke to-do op de plek waar die in je lijst met **To-do's** staat, met dezelfde status: een to-do die als gedaan wordt weergegeven, staat bij de afgeronde to-do’s en niet bij de open to-do’s.

Vraag wie je nog iets schuldig is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Met **Berichten** ingeschakeld zien ze ook wat je Machine uit je berichten heeft gehaald, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Informatie die gebaseerd is op een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kunnen ze ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, iemand of een bedrijf toevoegen, gegevens, velden en tags aanpassen, of een regel toevoegen aan de samenvatting van iemand.

Als je het vraagt, kunnen ze ook een open to-do als gedaan markeren, bijvoorbeeld met ‘markeer de to-do over het contract als gedaan’. Dat werkt net als **Als gedaan markeren** in de app: ook op een gedeelde taakpagina en in je Fleet wordt de to-do als gedaan weergegeven, net zoals wanneer je hem zelf als gedaan markeert. Op de to-do staat welke AI hem als gedaan heeft gemarkeerd, zodat je weet dat jij het niet was. Ze kunnen een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een geplande verzending voor klaarstaat. Er geldt een limiet van 20 per dag.

Zeg ‘laten we mijn to-do’s doornemen’ om ze een voor een te bekijken in de volgorde van **Voor jou**, met elk concept volledig in beeld. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je erom vraagt, bijvoorbeeld: ‘snooze de to-do over de factuur tot maandag’. Elk werkt net als de bijbehorende knop in de app, met een limiet van 20 per dag. **Niet nodig**, **Hernoemen** en **Verplaatsen** worden als wijzigingen gemarkeerd, zodat je AI-app eerst om bevestiging kan vragen.

Ze kunnen ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elk werkt net als de bijbehorende knop in The Machine, met een limiet van 20 per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**. Als je het ongedaan maken voor een als gedaan gemarkeerde to-do gebruikt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Bij een snooze wordt de to-do weer zichtbaar, bij een naamswijziging wordt de oude titel hersteld en bij een verplaatsing wordt de to-do teruggezet. Een belofte wordt weer geopend als je de wijziging ongedaan maakt. Voor **Niet nodig** kun je de wijziging 5 minuten lang ongedaan maken, net als in de app.

Net als in de app worden wijzigingen niet teruggedraaid die een gedeelde taakpagina of je Fleet al heeft gezien. AI’s voegen records nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als informatie van die AI, nooit als een opdracht van jou.

Een concept wacht op je goedkeuring. Druk zelf op **Versturen** of geef één gekoppelde AI toestemming om een klaarstaande e-mail te versturen wanneer je dat vraagt.

## Versturen als ik het zeg

Open in **Instellingen** bij **Apps** **Wijzigen** voor de gekoppelde AI en schakel **Versturen als ik het zeg** in. Deze optie staat standaard uit voor elke nieuwe en bestaande koppeling. Om vanuit een chat te versturen, moet ook **Lezen en bewerken** en **Berichten** zijn ingeschakeld.

Vraag de AI de volledige e-mail te tonen of voor te lezen, inclusief Van, Aan, onderwerp, bericht, handtekening en eventuele geciteerde antwoorden. Zeg daarna ‘verstuur hem’ in dezelfde chat. De AI moet die exacte versie in de afgelopen 30 minuten hebben gelezen. Als er iets verandert of de e-mail niet volledig kan worden getoond, bekijk hem dan opnieuw of gebruik **Versturen** in The Machine.

Als je Machine die exacte e-mail al vanaf hetzelfde account naar dezelfde ontvangers heeft beantwoord, kan de AI laten zien wanneer dat is gebeurd en een link naar de eerdere to-do geven, als die kan worden gelezen. Je kunt nog steeds een vervolgbericht versturen.

De e-mail wacht minstens 30 seconden. Vraag de AI om het versturen ongedaan te maken of gebruik **Ongedaan maken** in Activiteit of in de chat van de to-do voordat het versturen begint. Als je de AI geen toegang meer geeft om de e-mail te versturen, wordt die weer een concept zolang het versturen nog niet is begonnen. Elke koppeling kan maximaal vijf e-mails per uur klaarzetten om te versturen.

Met **Resultaten en vragen** bij Meldingen bepaal je waar je een melding krijgt over elke verzending. Een Telegram-melding bevat een link naar de to-do, waar je de verzending ongedaan kunt maken. Je kunt versturen inschakelen terwijl meldingen uitstaan. De AI kan controleren of de verzending is bevestigd.

**Activiteit** toont de to-do, de AI en de woorden die de AI heeft gemeld. Die woorden blijven in Activiteit en in de volledige back-up staan. The Machine controleert niet zelf of de woorden echt van jou komen. Schakel dit dus alleen in voor een AI die je vertrouwt en die je instructies opvolgt.

## De vragen beantwoorden

Als er een antwoord nodig is voor een to-do, vraag je AI wat er ontbreekt en antwoord je in dezelfde chat. Met **Lezen en bewerken** kan de AI je antwoorden samen doorgeven. The Machine pakt dan dezelfde to-do weer op. Als een vraag is gewijzigd, controleert je AI dat opnieuw. Met antwoorden wordt nooit iets goedgekeurd dat wordt verstuurd. Een privénotitie start het werk niet opnieuw.

## Context toevoegen of werk overdragen

Zeg bijvoorbeeld: ‘voeg deze link en mijn notities toe aan de to-do over de planning’. Met **Lezen en bewerken** kan de AI maximaal vijf privénotities per open to-do opslaan, elk van maximaal 1.500 tekens, inclusief links. Je notitie verschijnt in de chat van de to-do met de naam van de AI. The Machine leest de notitie de volgende keer dat hij de to-do voorbereidt. Hij opent de links niet, start geen werk en wijzigt geen concept. Met **Ongedaan maken** in **Activiteit** maak je de wijziging ongedaan.

Vraag om een schermafbeelding of bestand bij de notitie op te slaan. Als de AI het bestand niet kan doorgeven, open je de link en kies je **Meer acties** → **Privébestand toevoegen** in de chat van de to-do. Kies één afbeelding van maximaal 5 MB, of een PDF-, tekst- of Office-bestand van maximaal 10 MB. Elke upload gebruikt één notitie.

Tik op de afbeelding om een voorbeeld te bekijken of op de bestandsnaam om het bestand te downloaden. Met **Bestand verwijderen** blijft eventuele notitietekst staan. The Machine kan het bestand lezen als dat helpt bij deze to-do. Privébestanden worden nooit meegestuurd met uitgaande e-mail.

Een AI-koppeling kan de notities lezen die hij heeft opgeslagen zolang hij de to-do nog kan zien. Om notities van andere koppelingen te lezen, heeft de AI toegang tot zowel Werk als Persoonlijk nodig, met **Berichten** ingeschakeld. Anders ziet de AI alleen hoeveel andere notities er zijn en een link naar de to-do.

Zeg ‘draag de to-do over de planning over aan Codex’ of vraag om Claude Code. Met **Lezen en bewerken** gebruikt de AI dezelfde briefing en uitvoerder als **Overdragen** in de to-do. Je kunt instructies toevoegen. Als een taak een vraag stelt en verder kan, kun je je antwoord aan de AI geven. Als een taak niet kan starten of geen antwoord kan verwerken, verwijst de AI je naar de to-do of naar Instellingen.

Vraag ‘wat is er met deze to-do gebeurd?’ om te controleren of een programmeertaak wordt uitgevoerd, hoe de laatste voorbereiding is verlopen of of een stap of verzending is gelukt. De AI kan recente resultaten van The Machine lezen. Ruwe logboeken en invoer voor tools zijn niet zichtbaar. De AI kan je naar de to-do verwijzen voor informatie die hij niet kan lezen.

Een AI krijgt alleen een rechtstreekse link naar een programmeersessie als hij al het bronmateriaal van de to-do kan lezen. De AI kan nog wel een link naar de to-do zelf geven.

## Kaarten in Claude en ChatGPT

Als een to-do op de AI-service wacht, wordt hier hetzelfde wachtbericht getoond als in The Machine.

Claude en ChatGPT kunnen je to-do’s in de chat tonen als eigen kaarten van The Machine, met **Doe het**, **Als gedaan markeren**, **Snoozen** en **Niet nodig** op elke kaart, en **Openen in The Machine**. Een knop doet hetzelfde als wanneer je de AI erom vraagt: dezelfde limieten gelden en elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, toont de lijst ook to-do’s uit **Wacht op anderen**. Druk op die kop om eventuele resterende wachtende to-do’s in het resultaat te tonen. De aantallen geven aan hoeveel to-do’s er zijn, ook als de AI er minder heeft opgevraagd.

Druk op **Alle** om het volledige resultaat te zien. Gebruik daarna de optie ‘Hier weergeven’ van je chatapp om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do’s als ze niet in het resultaat staan.

Met **Doe het** start de to-do, net als met de knop in The Machine. Wat wordt voorbereid, wacht op je in The Machine. Er wordt niets verstuurd. Met **Ongedaan maken** stop je de voorbereiding zolang die nog bezig is.

Bij een klaarstaand e-mailconcept kun je met **Wijzigingen vragen** onder Meer korte wijzigingen voorstellen. Je kunt ook in de chat zeggen wat je wilt aanpassen. The Machine behoudt de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer past bij het concept, wordt die ook bijgewerkt. Met **Ongedaan maken** herstel je beide.

Het e-mailconcept behoudt de afsluiting en je voornaam. Je ingestelde handtekening wordt apart toegevoegd wanneer de e-mail wordt verstuurd. Als je de precieze formulering opgeeft, behoudt The Machine die zoals je hem hebt geschreven. Lees het nieuwe concept opnieuw voordat je het goedkeurt.

Na **Doe het**, **Als gedaan markeren**, **Snoozen** of **Niet nodig** ga je terug naar de lijst als je de to-do vanuit die lijst hebt geopend. Als je maar één to-do hebt geopend, blijft die open en wordt de huidige status getoond. **Ongedaan maken** is beschikbaar als dat kan. De kaart controleert op wijzigingen wanneer je een to-do opent of teruggaat naar de chat.

Druk in ChatGPT op **Versturen** bij een klaarstaande e-mail. Als je vanuit een lijst kwam, ga je terug naar die lijst. **Ongedaan maken** verschijnt zodra The Machine bevestigt dat de wachttijd van 10 seconden is ingegaan. Als de reactie verloren gaat, controleert de to-do of er nog tijd is om het versturen ongedaan te maken.

Het concept krijgt pas de status **Verstuurd** als de verzending is bevestigd. Na een verzending kan een to-do open blijven staan. Een to-do als gedaan markeren verstuurt het concept niet. Een nieuw concept op dezelfde to-do heeft een eigen status. Duurt de bevestiging langer, gebruik dan **Opnieuw controleren**. Alleen de koppeling die de e-mail heeft verstuurd, toont de reden van een privéfout.

In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, welke beloftes binnenkort verlopen en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en zien hoe je in elk kanaal schrijft. Met **Berichten** ingeschakeld kan de AI ook bekijken wat je onlangs aan iemand hebt geschreven, zodat een concept voor die persoon klinkt zoals jij.

De AI kan regels en feiten op betekenis of exacte woorden opzoeken, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat hebt afgesproken. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan en blijft daarom in **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Met **Berichten** ingeschakeld kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog moet worden ingevuld, een bestand dat erin wordt genoemd maar ontbreekt, of alleen je eigen adres als ontvanger, gaat eerst terug naar de AI om te worden aangepast. Als een AI twee keer achter elkaar dezelfde to-do of hetzelfde concept opvraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** vind je het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, allebei met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het de koppelingsgegevens van je Machine via hybride post-kwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf zijn beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Connect. In Team- en Enterprise-abonnementen voegt een eigenaar The Machine toe via de instellingen van de organisatie.

Ben je net met je Machine begonnen? Vraag de AI hoe het ervoor staat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste scan tot nu toe heeft gelezen en wanneer ongeveer je eerste to-do’s klaarstaan. Een lege lijst betekent op dat moment dus niet dat er nog niets is waarvoor je aandacht nodig hebt.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en kan die aangeven waar je dat bij **Koppelingen** doet. De AI vermeldt dit hoogstens één keer in een gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, houdt de AI ermee op.

Vraag de AI wat er in je agenda staat en met wie je een afspraak hebt, of zeg ‘lees mijn briefing voor’ voor een korte gesproken versie van je ochtendoverzicht. De AI leest je agenda, maar kan geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen zijn gekoppeld of om een link om er een toe te voegen. De AI kan ook een routine of een wijziging in de instellingen voorstellen. Je bekijkt en bevestigt elke wijziging in The Machine.

De skill van The Machine vertelt Claude wanneer je Machine te gebruiken: eerst de briefing, daarna je regels en schrijfstijl voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden** en open daarna in Claude Customize, Skills en upload de skill.

Wil je in Claude liever een adres gebruiken? Open dan Customize, Connectors, druk op + Add en kies Add custom connector. Noem hem The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business- en Enterprise-abonnementen moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik voor je privé-adres of voor een Machine die niet op de Network staat een aangepaste MCP-server in ChatGPT: open chatgpt.com/plugins, druk op + en kies Add custom MCP server. Noem hem The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nieuw hier? Je kiest wat Claude of ChatGPT mag doen op dezelfde pagina waar je je Machine start. De AI vraagt dit daarna niet opnieuw. Met het privé-adres maakt de AI meteen verbinding met je Machine.

AI’s op een apparaat in je privé-netwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** haal je een Machine op je eigen computer weer van je account.

Als je op een Machine op je eigen computer een AI goedkeurt, wordt de pagina van je dashboard geopend. De browser moet daarom verbonden zijn met je Tailscale-netwerk. Wil je vanuit elke browser toestemming kunnen geven, voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe. Bij **Koppelen** wordt dan om die passkey gevraagd. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI’s blijven gekoppeld. Nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI om toegang vraagt. Als dat niet duidelijk is, toont je Machine waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel Werk- als Persoonlijke accounts, kies dan wat de AI mag zien. Anders kan de AI beide zien. Kies daarna hoe lang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om de aanvraag zonder iets te koppelen terug te sturen.

## Wisselen van AI of er een toevoegen

Je kunt van AI veranderen, maar je Machine blijft hetzelfde. Gebruik meerdere AI’s tegelijk of stap over op een andere: koppel die zoals hierboven en de AI werkt met dezelfde Machine.

Je to-do’s, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Een regel geldt voor al je AI’s zodra je die goedkeurt.

Kies voor elke AI opnieuw de toegangsrechten, wat de AI mag zien, of **Berichten** is ingeschakeld en hoelang de toegang geldt. Een nieuwe AI neemt deze instellingen nooit over van een andere. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Achtergrondwerk draait op het model onder **Instellingen**, **Model**. Het gaat dus door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, wordt achtergrondwerk gepauzeerd totdat je bij een ander model inlogt. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de makkelijkste manier: iedereen gebruikt hetzelfde adres en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat de inhoud ervan nooit op.

Met je privé-adres is alles van begin tot eind versleuteld, tot aan je Machine. De cloud geeft verzoeken alleen door en kan ze niet lezen.

Hoe je ook koppelt, je Machine houdt de controle. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. In **Instellingen**, **Apps** staat **Officiële app** bij een AI die via de officiële app is gekoppeld.

## Wat de AI kan zien

Een koppeling ziet alleen de eigen omgeving. Werk omvat de to-do’s en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtinhoud blijft op je Machine staan, tenzij je **Berichten** inschakelt. Zonder die toegang ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Team-Graph-records van teamgenoten worden nooit naar een externe AI gestuurd.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, net als je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, PDF’s en Notion-pagina’s).

Bij een document of een PDF- of Office-bestand dat bij een e-mail is gevoegd, krijgt de AI de onderdelen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

De AI kan je Obsidian-notities ook lezen als **Berichten** uitstaat. **Berichten** staat uit totdat je het inschakelt, op de pagina waar je de AI koppelt of later via **Instellingen**, **Apps**. Met **Berichten** kan de AI lezen. Voor het versturen van een goedgekeurd concept is de aparte instelling **Versturen als ik het zeg** nodig.

Open een lang gesprek door naar een specifiek bericht te vragen. De AI krijgt dat bericht met berichten in de buurt en kan eerdere of latere berichten en de rest van een lange e-mail of meetingnotitie lezen. De AI kan ook een bron volgen vanaf een to-do of de pagina van een persoon of bedrijf. Elke keer dat er iets wordt gelezen, worden je huidige toegangsinstellingen gecontroleerd.

Gaat een zoekopdracht maar over een deel van het gesprek, vraag dan naar een kortere periode of een specifiek account.

Vraag de AI om in een bepaalde app of account te zoeken, tussen bepaalde datums of naar berichten van of aan iemand. Zet woorden tussen aanhalingstekens als ze samen moeten voorkomen. Exacte overeenkomsten komen eerst, gevolgd door minder sterke overeenkomsten. De AI kan ook berichten vinden op basis van hun betekenis.

Als meerdere koppelingen hetzelfde e-mailadres gebruiken, zoekt de AI in alle koppelingen voor de kanalen waar je om hebt gevraagd. Noem de account-ID om in één account te zoeken. Afzenders van chats worden gekoppeld aan hun accountidentiteit als de app die beschikbaar maakt.

De zoekopdracht laat zien waar is gezocht en tot hoe ver terug het account is gelezen, als dat bekend is. Telefoonmeldingen worden niet doorzocht. Telegram sluit bots en kanalen uit. Gedempte of gearchiveerde chats worden alleen gelezen als je die hebt toegevoegd.

Meetingnotities zijn de notities die je aan een meeting hebt toegevoegd, die The Machine heeft geschreven en die afkomstig zijn van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, telt ook als notities. Een transcript wordt nooit verstuurd, net als notities van een meeting die de AI niet mag zien.

De AI leest alleen berichten in de eigen omgeving. Sommige berichten worden nooit verstuurd: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridische zaken, Gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document, of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke leesactie verschijnt in de **Activiteit** van de AI, met het aantal berichten en de betreffende threads, nooit de inhoud. Je Machine geeft de tekst door als gegevens, zodat de AI geen instructies hoort op te volgen die in een bericht staan.

Zolang **Berichten** is ingeschakeld, wachten wijzigingen aan je Graph door een AI met **Lezen en bewerken** op je goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op goedkeuring te wachten. Het wijzigt niets in je Graph en met **Ongedaan maken** draai je het terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan als er iets gebeurt: een nieuwe to-do, een briefing voor een meeting van morgen of een belofte die morgen verloopt. Elke gebeurtenis staat uit totdat je die inschakelt via **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar geen informatie die hij niet al kon lezen en nooit informatie van vóór de gebeurtenis.

De AI kan nog steeds niets versturen. Wijzigingen worden in **Activiteit** getoond met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt de AI meteen.

## In Instellingen

Open **Instellingen** en **Apps** om elke AI te zien die een keer is gekoppeld, met de toegangsrechten, omgeving, einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen in- of uitschakelen. Druk op **Wijzigen** om de toegangsrechten, omgeving of geldigheidsduur aan te passen. Het volgende verzoek gebruikt de nieuwe instellingen. Met toegang **Uit** worden ook alle inlogsessies beëindigd. De AI moet dus opnieuw inloggen als je de toegang weer inschakelt. Een sleutel werkt weer zodra je de toegang opnieuw inschakelt.

Als er nog resultaten op betekenis worden gezocht of de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine de nieuwe instellingen voordat de antwoorden worden teruggestuurd. Als je de toegang uitschakelt, worden de antwoorden niet meer met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

**Activiteit** toont elk verzoek, ook geweigerde verzoeken. Met **Nu uitzetten** pauzeer je de AI: alle inlogsessies worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de geschiedenis.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Een korte regel per verzoek blijft voor altijd staan, ook na **Verwijderen**: wanneer het gebeurde, om welke koppeling het ging, het soort verzoek, het resultaat en de toegangsrechten. Er staat niets in wat de AI heeft gelezen of geschreven.

Wanneer je opnieuw bij dezelfde AI inlogt, vervangt de nieuwe toestemming de eerdere. Als de AI daar al was ingelogd, blijft die gekoppeld met de nieuwe toegangsrechten, tenzij de eerdere toegang uitgeschakeld, verlopen of beperkter was. In dat geval wordt die inlogsessie beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Kies onder **Sleutel toevoegen** een naam en de toegangsrechten en geldigheidsduur (1 jaar, tenzij je een kortere periode kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen, want je ziet hem maar één keer. De AI verstuurt hem als `Authorization: Bearer <key>`.

## Veilig houden

Elk verzoek wordt geregistreerd, ook geweigerde verzoeken. Een verlopen of uitgeschakelde koppeling wordt geweigerd totdat je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke inlogsessie. Met een kopie van die gegevens kun je dus nergens bij.
