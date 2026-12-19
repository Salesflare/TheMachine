---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen maken die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 05f4faa7722b5145
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen aan je Machine worden gekoppeld. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de personen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-opdrachten tonen. Alle berichten die bij de voorbereiding worden gelezen, inclusief gerelateerde berichten, moeten binnen de toegang voor Werk of Persoonlijk van de koppeling vallen.

Skills blijven op je Machine als ze uit notities komen of als de bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die klaar lijkt, staat bij de afgeronde en niet bij de open to-do's.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** aanstaat, ziet de AI ook wat je Machine uit je berichten heeft geschreven, zoals hoe een belofte is afgehandeld. Een koppeling met alleen Werk of Persoonlijk ziet alleen dat deel. Informatie uit een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags aanpassen, of een regel toevoegen aan de samenvatting van een persoon.

De AI kan ook een open to-do als gedaan markeren als je dat vraagt, bijvoorbeeld: “markeer die over het contract als gedaan”. Dit werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet zien dan ook dat de to-do is afgerond, net als wanneer je hem zelf als gedaan markeert. Bij de to-do staat welke AI hem heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een verzending is ingepland. Dit kan maximaal 20 keer per dag.

Zeg “laten we mijn to-do's doornemen” om ze een voor een te bespreken, in de volgorde van **Voor jou**, met elk concept volledig in beeld. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je erom vraagt, bijvoorbeeld: “snooze de factuur tot maandag”. Elk werkt net als de bijbehorende knop in de app, maximaal 20 keer per dag. Niet nodig, Hernoemen en Verplaatsen worden als wijzigingen gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elk werkt net als de bijbehorende knop in The Machine, maximaal 20 keer per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging staat in **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je een snooze ongedaan maakt, wordt de to-do weer zichtbaar. Bij een hernoeming wordt de oude titel teruggezet en bij een verplaatsing gaat de to-do terug naar de vorige plek. Een belofte wordt weer geopend als je die wijziging ongedaan maakt. Voor Niet nodig kun je 5 minuten lang **Ongedaan maken** gebruiken, net als in de app.

Net als in de app maakt **Ongedaan maken** niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI's voegen records nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt dit als iets wat de AI beweert, nooit als jouw instructie.

Een concept wacht op jouw goedkeuring. Druk zelf op **Versturen** of geef één gekoppelde AI toestemming om een klaargezette e-mail te versturen als je dat vraagt.

## Versturen als ik het zeg

Ga in **Instellingen** naar **Apps**, open **Wijzigen** voor de gekoppelde AI en zet **Versturen als ik het zeg** aan. Deze instelling staat uit voor elke nieuwe en bestaande koppeling. Versturen vanuit een chat vereist ook **Lezen en bewerken** en **Berichten**.

Vraag de AI om de volledige e-mail te tonen of voor te lezen, inclusief Van, Aan, onderwerp, bericht, handtekening en eventuele geciteerde reactie. Zeg daarna in dezelfde chat: “verstuur hem”. De AI moet die exacte versie in de afgelopen 30 minuten hebben gelezen. Als er iets verandert of de e-mail niet volledig kan worden getoond, controleer hem dan opnieuw of gebruik **Versturen** in The Machine.

Als je Machine al op precies die e-mail heeft geantwoord vanaf hetzelfde account aan dezelfde ontvangers, kan de AI laten zien wanneer dat was en een link geven naar de eerdere to-do, als hij die kan lezen. Je kunt nog steeds een vervolgbericht versturen.

De e-mail wacht minstens 30 seconden. Voordat het versturen begint, kun je de AI vragen dit ongedaan te maken of **Ongedaan maken** gebruiken in Activiteit of de chat van de to-do. Als je de AI de toegang ontneemt om de e-mail te versturen, wordt die weer een concept zolang het versturen nog niet is begonnen. Per koppeling kunnen maximaal vijf e-mails per uur in de wachtrij staan.

Met **Resultaten en vragen** bij Meldingen stel je in waar je een melding over elke verzending krijgt. Een Telegram-melding linkt naar de to-do, waar je de verzending ongedaan kunt maken. Je kunt versturen aanzetten terwijl meldingen uitstaan. De AI kan controleren of de bezorging is bevestigd.

In **Activiteit** zie je de to-do, de AI en de woorden die de AI heeft gemeld. Die woorden blijven in Activiteit en in de volledige back-up staan. The Machine controleert niet onafhankelijk of de woorden van jou kwamen. Zet dit dus alleen aan voor een AI waarvan je erop vertrouwt dat die je instructies volgt.

## De vragen beantwoorden

Als een to-do een antwoord nodig heeft, vraag je AI wat er ontbreekt en antwoord je in dezelfde chat. Met **Lezen en bewerken** kan de AI je antwoorden doorgeven en pakt The Machine dezelfde to-do weer op. Als een vraag is veranderd, controleert je AI dit opnieuw. Antwoorden keuren nooit iets goed dat wordt verstuurd. Een privénotitie start het werk niet opnieuw.

## Context toevoegen of werk overdragen

Zeg “voeg deze link en mijn notities toe aan de to-do voor de planning”. Met **Lezen en bewerken** kan de AI maximaal vijf privénotities per open to-do opslaan, elk maximaal 1.500 tekens inclusief links. Je notitie verschijnt in de chat van de to-do met de naam van de AI. The Machine leest de notitie wanneer hij die to-do de volgende keer voorbereidt. De AI opent geen links, start geen werk en wijzigt geen concept. Met **Ongedaan maken** in **Activiteit** maak je de wijziging ongedaan.

Een AI-koppeling kan de notities lezen die hij zelf heeft opgeslagen, zolang hij de to-do nog kan zien. Om notities van andere koppelingen te lezen, heeft de AI toegang nodig tot zowel Werk als Persoonlijk, met **Berichten** aan. Anders ziet hij alleen hoeveel andere notities er zijn en een link naar de to-do.

Zeg “draag de to-do voor de planning over aan Codex” of vraag om Claude Code. Met **Lezen en bewerken** gebruikt de AI dezelfde briefing en runner als **Overdragen** in de to-do. Je kunt instructies toevoegen. Als een taak een vraag stelt en verder kan, kun je de AI je antwoord geven. Als een taak niet kan starten of geen antwoord kan verwerken, verwijst de AI je naar de to-do of naar Instellingen.

Vraag “wat is er met deze to-do gebeurd?” om te controleren of een codeertaak loopt, hoe de laatste voorbereiding is verlopen of of een stap of verzending is gelukt. De AI kan recente resultaten van The Machine lezen. Hij ziet geen ruwe logs of invoer voor tools. Voor details die de AI niet kan lezen, verwijst hij je mogelijk naar de to-do.

Een AI krijgt alleen een directe link naar een codeersessie als hij al het bronmateriaal van de to-do kan lezen. De AI kan nog wel naar de to-do zelf linken.

## Kaarten in Claude en ChatGPT

Als een to-do op de AI-dienst wacht, zie je hier dezelfde wachtmelding als in The Machine.

Claude en ChatGPT kunnen je to-do's als eigen kaarten van The Machine in de chat tonen, met **Doe het**, **Als gedaan markeren**, **Snoozen**, **Niet nodig** en **Openen in The Machine** op elke kaart. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde beperkingen, en elke wijziging staat in **Activiteit** met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, staan er ook to-do's bij **Wacht op anderen**. Druk op die kop om eventuele overige wachtende to-do's in het resultaat te tonen. De aantallen geven aan hoeveel to-do's er zijn, ook als de AI om een kleiner aantal heeft gevraagd.

Druk op **Alle** om het volledige resultaat te zien. Gebruik daarna de optie Weergeven hier in je chat-app om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do's als ze niet in het resultaat staan.

**Doe het** start de to-do, net als de knop in The Machine. Wat de Machine voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met **Ongedaan maken** stop je de to-do terwijl er nog aan wordt gewerkt.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** onder Meer korte wijzigingen aan. Je kunt ook in de chat zeggen wat je wilt aanpassen. The Machine behoudt de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer past bij het concept, wordt die ook bijgewerkt. Met **Ongedaan maken** zet je beide terug.

Het e-mailconcept behoudt de afsluiting en je voornaam. Je ingestelde handtekening wordt apart toegevoegd wanneer de e-mail wordt verstuurd. Als je de exacte bewoording geeft, houdt The Machine die aan zoals je die hebt geschreven. Lees het nieuwe concept nog eens na voordat je het goedkeurt.

Na **Doe het**, **Als gedaan markeren**, **Snoozen** of **Niet nodig** ga je terug naar de lijst als je de to-do daar hebt geopend. Als je één to-do hebt geopend, blijft die open en zie je de huidige status. **Ongedaan maken** staat erbij als dat beschikbaar is. De kaart controleert op wijzigingen wanneer je een to-do opent of teruggaat naar de chat.

Druk in ChatGPT op **Versturen** bij een klaargezette e-mail. Als je vanuit een lijst kwam, ga je terug naar die lijst. **Ongedaan maken** verschijnt zodra The Machine bevestigt dat de e-mail 10 seconden wordt vastgehouden. Als het antwoord verloren gaat, controleert de to-do of er nog tijd is om de verzending ongedaan te maken.

Het concept krijgt pas de status **Verstuurd** als de verzending is bevestigd. Een verzending kan een to-do open laten staan. Een to-do als gedaan markeren verstuurt het bijbehorende concept niet. Een nieuw concept bij dezelfde to-do heeft een eigen status. Als de bevestiging langer duurt, gebruik je **Opnieuw controleren**. Alleen de koppeling waarmee de e-mail is verstuurd, ziet de privéreden voor een mislukte verzending.

In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan hij een briefing over alleen dat onderwerp ophalen. Hij kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Met **Berichten** aan kan de AI ook bekijken wat je onlangs naar iemand hebt geschreven, zodat een concept aan die persoon klinkt zoals jij.

De AI kan regels en feiten opzoeken op betekenis of op exacte woorden, inclusief korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat hebt afgesproken. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan, dus die blijft in **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. Een regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is gekomen. Met **Berichten** aan kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept waarin nog iets moet worden ingevuld, een bestand dat wordt genoemd maar ontbreekt, of een concept waarop alleen je eigen adres staat, gaat eerst terug naar de AI om te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, elk met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw op te starten. Beide manieren vereisen deze stap. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Daarna stelt je Machine zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Connect. Bij Team en Enterprise voegt een eigenaar de app toe via de organisatie-instellingen.

Heb je je Machine net gestart? Vraag de AI hoe het ermee gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten er tot nu toe tijdens de eerste controle zijn gelezen en ongeveer wanneer je eerste to-do's klaarstaan. Een lege lijst betekent op dat moment dus niet dat er nog niets is waarvoor je aandacht nodig is.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en waar je dat kunt doen bij **Koppelingen**. De AI vermeldt dit maximaal één keer per gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, stopt de AI met die melding.

Vraag de AI wat er in je agenda staat en met wie je een meeting hebt, of zeg “lees mijn briefing voor” voor een korte gesproken versie van je ochtendoverzicht. De AI leest je agenda, maar kan geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen zijn gekoppeld of om een link om er een toe te voegen. De AI kan ook een routine of een wijziging in Instellingen voorstellen. Je bekijkt en bevestigt elke wijziging in The Machine.

De skill van The Machine vertelt Claude wanneer hij je Machine moet gebruiken: eerst de briefing, daarna je regels en schrijfstijl voordat de AI iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize en Skills en upload de skill.

Wil je in Claude liever een adres gebruiken? Open dan Customize en Connectors, druk op + Add en daarna op Add custom connector. Geef de koppeling de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en kies daarna Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder dit mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Voeg voor je privé-adres of een Machine die niet op het Network staat een aangepaste MCP-server toe in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling goed op de eigen pagina van je Machine. Nieuw hier? Op dezelfde pagina waar je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt hier daarna niet opnieuw om. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** verwijder je een Machine op je eigen computer weer van je account.

Op een Machine op je eigen computer opent het goedkeuren van een AI de pagina van je dashboard. De browser moet daarom verbonden zijn met je Tailscale-netwerk. Wil je goedkeuren vanuit elke browser? Voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe. Bij **Koppelen** vraagt de app dan om die passkey. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI's blijven gekoppeld. Dit is nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI om toegang vraagt. Als dat niet duidelijk is, toont je Machine waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel Werk- als Persoonlijke accounts, kies dan wat de AI mag zien. Anders ziet de AI beide. Kies daarna hoelang de toegang duurt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om de AI terug te sturen zonder toegang.

## Wisselen van AI of een AI toevoegen

Je kunt van AI veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over naar een andere: koppel die zoals hierboven beschreven en de AI werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Zodra je een regel goedkeurt, geldt die voor alle AI's.

Kies voor elke AI opnieuw de toegang, wat de AI mag zien, **Berichten** en de geldigheidsduur. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Achtergrondwerk draait op het model onder **Instellingen**, **Model**, dus dat gaat door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, wordt het achtergrondwerk gepauzeerd totdat je inlogt bij een ander model. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de eenvoudigste manier: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat nooit op wat ze bevatten.

Met je privé-adres is alles volledig versleuteld tot aan je Machine. De cloud geeft de gegevens alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. Bij **Instellingen**, **Apps** staat **Officiële app** bij een AI die via de officiële app is verbonden.

## Wat de AI kan zien

Een koppeling ziet alleen gegevens uit het eigen gebied. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtinhoud blijft op je Machine, tenzij je **Berichten** aanzet. Zonder die toegang ziet een AI de bronnen van een to-do alleen op basis van afzender, onderwerp en datum.

Records uit de Team-Graph van teamgenoten worden nooit naar een externe AI gestuurd.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats, je meetingnotities en de documenten lezen die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document of een pdf- of Office-bestand dat bij een e-mail is gevoegd, krijgt de AI de delen die antwoord geven op de vraag, inclusief de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten uitstaan. Berichten staat uit totdat je de instelling aanzet, op de pagina waar je de AI koppelt of later bij **Instellingen**, **Apps**. Met Berichten kan de AI lezen. Voor het versturen van een goedgekeurd concept is de aparte instelling **Versturen als ik het zeg** nodig.

Vraag de AI om in een specifieke app of account te zoeken, binnen bepaalde datums of naar berichten van of aan iemand. Zet woorden tussen aanhalingstekens als ze bij elkaar moeten voorkomen. Exacte overeenkomsten komen eerst, maar de AI kan ook berichten vinden op basis van hun betekenis.

Als meerdere koppelingen hetzelfde e-mailadres gebruiken, omvat een zoekopdracht alle bijbehorende accounts in de kanalen waar je om hebt gevraagd. Noem de account-ID om in één account te zoeken. Afzenders in chats worden herkend aan de hand van hun accountidentiteit als de app die doorgeeft.

In de zoekresultaten staat waar de AI heeft gezocht en hoe ver de accountgegevens zijn teruggelezen, als dat bekend is. Meldingen op je telefoon worden niet doorzocht. Telegram laat bots en kanalen buiten beschouwing en leest gedempte of gearchiveerde chats alleen als je die hebt toegevoegd.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft gemaakt en notities van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, telt ook als notities. Een transcript wordt nooit verstuurd. Ook notities van een meeting die de AI niet mag zien, worden niet verstuurd.

De AI leest alleen berichten uit het eigen gebied. Sommige berichten worden nooit verstuurd: eenmalige codes en inloglinks, threads die aan een bord of project voor **Alleen jij** zijn gekoppeld, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridische zaken, gezondheid en geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je is gedeeld, is ook niet beschikbaar.

Elke leesactie staat in **Activiteit**, met het aantal berichten en de threads, maar nooit de inhoud. Je Machine geeft de inhoud door als gegevens, zodat de AI instructies in een bericht niet hoort op te volgen.

Als Berichten aanstaat, wachten wijzigingen in de Graph van een AI met **Lezen en bewerken** op je goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op je goedkeuring te wachten. Dit verandert niets in je Graph en met **Ongedaan maken** zet je de wijziging terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan wanneer er iets gebeurt, bijvoorbeeld bij een nieuwe to-do, een briefing voor de meeting van morgen of een belofte met de deadline van morgen. Elke gebeurtenis staat uit totdat je die aanzet onder **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat hij niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen staan in **Activiteit** met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om elke AI te zien die is gekoppeld, met de toegang, het gebied, de einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen aan- en uitzetten. Druk op **Wijzigen** om de toegang, het gebied of de geldigheidsduur aan te passen. De volgende keer dat de AI verbinding maakt, gelden de nieuwe instellingen. Als je de toegang op **Uit** zet, eindigen ook alle logins. De AI moet dan opnieuw inloggen zodra je de toegang weer aanzet. Een sleutel werkt weer zodra je de toegang opnieuw inschakelt.

Als een zoekopdracht nog wacht op resultaten op basis van betekenis, of de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat de antwoorden worden teruggestuurd. Als je de toegang uitzet, worden die antwoorden niet met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine.

**Activiteit** bevat elke oproep, ook geweigerde oproepen. Met **Nu uitzetten** pauzeer je de AI: alle logins eindigen, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en diens geschiedenis.

**Activiteit** bewaart de details van elke oproep 90 dagen. Een korte regel per oproep blijft voor altijd staan, ook na **Verwijderen**: wanneer de oproep plaatsvond, welke koppeling is gebruikt, om wat voor oproep het ging, de uitkomst en de bijbehorende toegang. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als de AI al ergens was ingelogd, blijft die daar verbonden met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld, verlopen of beperkter was. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelfstandig kan inloggen, kan een sleutel gebruiken. Kies onder **Sleutel toevoegen** een naam, de toegang en de geldigheidsduur (1 jaar, tenzij je een kortere periode kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen, want hij wordt maar één keer getoond. De AI stuurt hem als `Authorization: Bearer <key>`.

## Veilig houden

Elke oproep wordt geregistreerd, ook geweigerde oproepen. Een verlopen of uitgeschakelde koppeling wordt geweigerd totdat je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login, dus met een kopie van de gegevens kun je nergens in.
