---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: be2feed328b90f76
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen koppelen met je Machine. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps met ondersteuning voor MCP-prompts kunnen ze ook als slashopdrachten weergeven. Elk bericht dat de voorbereiding heeft gelezen, inclusief gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst met **To-do's** staat, met dezelfde status: een to-do die als gedaan staat, staat tussen de afgeronde to-do's en niet tussen de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** aanstaat, ziet de AI ook wat je Machine op basis van je berichten heeft geschreven, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen Werk of Persoonlijk ziet alleen dat deel. Informatie op basis van een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, iemand of een bedrijf toevoegen, gegevens, velden en tags aanpassen of een regel toevoegen aan de samenvatting van iemand.

De AI kan ook een openstaande to-do als gedaan markeren als je dat vraagt, bijvoorbeeld: "markeer de to-do over het contract als gedaan". Dat werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet tonen de to-do dan ook als gedaan, net als wanneer je hem zelf als gedaan markeert. Bij de to-do staat welke AI hem heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of wanneer er een verzending voor is ingepland. Er geldt een maximum van 20 per dag.

Zeg "laten we mijn to-do's doornemen" om ze één voor één te bespreken, in de volgorde van **Voor jou**, met elk concept volledig in beeld. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je erom vraagt: "snooze de to-do over de factuur tot maandag". Elk werkt net als de bijbehorende knop in de app, met een maximum van 20 per soort per dag. Bij Niet nodig, Hernoemen en Verplaatsen wordt de wijziging gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elk werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per soort per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of aangepaste routines blijven in The Machine.

Elke wijziging verschijnt in **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je snoozen ongedaan maakt, wordt de to-do weer actief. Als je een naamwijziging ongedaan maakt, wordt de oude titel teruggezet. Als je een verplaatsing ongedaan maakt, wordt de to-do teruggezet. Als je een belofte ongedaan maakt, wordt die weer geopend. Voor Niet nodig kun je de eerste 5 minuten **Ongedaan maken**, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI voegt records nooit samen, verwijdert ze niet en deelt ze niet. Wat de AI opslaat, wordt gemarkeerd met **AI:** en zijn naam. Je Machine behandelt het als een bewering van de AI, nooit als een opdracht van jou.

Een concept wacht op je goedkeuring. Druk zelf op **Versturen**, of geef één gekoppelde AI toestemming om een klaargezette e-mail te versturen wanneer je daarom vraagt.

## Versturen als ik het zeg

Ga in **Instellingen** naar **Apps**, open **Wijzigen** voor de gekoppelde AI en zet **Versturen als ik het zeg** aan. Deze optie staat uit voor elke nieuwe en bestaande koppeling. Versturen vanuit een chat vereist ook **Lezen en bewerken** en **Berichten**.

Vraag de AI om de volledige e-mail te tonen of voor te lezen, inclusief Van, Aan, onderwerp, bericht, handtekening en eventuele geciteerde reactie. Zeg daarna "verstuur hem" in dezelfde chat. De AI moet die exacte versie in de afgelopen 30 minuten hebben gelezen. Als er iets verandert of de e-mail niet volledig kan worden getoond, controleer hem dan opnieuw of gebruik **Versturen** in The Machine.

De e-mail wacht minstens 30 seconden. Vraag de AI om de verzending ongedaan te maken of gebruik **Ongedaan maken** in Activiteit of de chat van de to-do voordat het versturen begint. Als je de AI de toegang ontneemt om de e-mail te versturen, wordt die weer een concept zolang het versturen nog niet is begonnen. Elke koppeling kan maximaal vijf e-mails per uur klaarzetten om te versturen.

Met **Resultaten en vragen** bij Meldingen bepaal je waar je bericht krijgt over elke verzending. Een Telegram-melding bevat een link naar de to-do, waar je de verzending ongedaan kunt maken. Je kunt versturen aanzetten terwijl meldingen uitstaan. De AI kan controleren of de bezorging is bevestigd.

**Activiteit** toont de to-do, de AI en de woorden die de AI heeft gemeld. Die woorden blijven in Activiteit en in de volledige back-up staan. The Machine controleert niet zelf of de woorden van jou afkomstig zijn. Zet dit dus alleen aan voor een AI die je vertrouwt en die je instructies opvolgt.

## Context toevoegen of werk overdragen

Zeg "voeg deze link en mijn notities toe aan de to-do over de planning". Met **Lezen en bewerken** kan de AI maximaal vijf privénotities per openstaande to-do opslaan, van elk maximaal 1.500 tekens, inclusief links. Je notitie verschijnt in de chat van de to-do met de naam van de AI erbij. Je Machine leest de notitie de volgende keer dat hij de to-do voorbereidt. Hij opent de links niet, begint niet aan het werk en past geen concept aan. Met **Ongedaan maken** in **Activiteit** maak je de wijziging ongedaan.

Een AI-koppeling kan de notities lezen die hij zelf heeft opgeslagen zolang hij de to-do nog kan zien. Om notities van andere koppelingen te lezen, heeft de AI toegang nodig tot zowel Werk als Persoonlijk, met **Berichten** aan. Anders ziet de AI alleen hoeveel andere notities er zijn en een link naar de to-do.

Zeg "draag de to-do over de planning over aan Codex" of vraag om Claude Code. Met **Lezen en bewerken** gebruikt de AI dezelfde briefing en uitvoerder als **Overdragen** in de to-do. Je kunt instructies toevoegen. Als een opdracht een vraag stelt en verder kan, kun je de AI je antwoord geven. Als een opdracht niet kan starten of geen antwoord kan verwerken, verwijst de AI je naar de to-do of naar Instellingen.

Vraag "wat is er met deze to-do gebeurd?" om te controleren of een programmeeropdracht loopt, hoe de laatste voorbereiding is verlopen of of een stap of verzending is gelukt. De AI kan recente resultaten van The Machine lezen. Ruwe logboeken en invoer van tools zijn niet zichtbaar. De AI kan je naar de to-do verwijzen voor details die hij niet kan lezen.

Een AI krijgt alleen een rechtstreekse link naar een programmeersessie als hij al het bronmateriaal van de to-do kan lezen. De AI kan wel een link naar de to-do zelf geven.

## Kaarten in Claude en ChatGPT

Als een to-do op de AI-service wacht, wordt hier hetzelfde wachtbericht getoond als in The Machine.

Claude en ChatGPT kunnen je to-do's als kaarten van The Machine zelf in de chat tonen, met **Doe het**, **Als gedaan markeren**, **Snoozen** en **Niet nodig** op elke kaart, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het de AI vraagt: dezelfde beperkingen, en elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**.

In de korte lijst staan eerst de to-do's van **Voor jou**. Als er ruimte is, worden ook to-do's van **Wacht op anderen** getoond. Druk op die kop om resterende to-do's waarop je wacht in het resultaat te tonen. De aantallen geven aan hoeveel to-do's er zijn, ook als de AI om een kleiner aantal heeft gevraagd.

Druk op **Alle** om het volledige resultaat te zien en gebruik daarna de optie Weergeven in deze chat-app om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do's als die niet in het resultaat staan.

Met **Doe het** start je de to-do, net als met de knop in The Machine. Wat de AI voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je de to-do zolang eraan wordt gewerkt.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** onder Meer een aantal korte aanpassingen. Je kunt ook in de chat zeggen wat je wilt veranderen. The Machine behoudt de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer bij het concept past, past The Machine die ook aan. Met Ongedaan maken zet je beide terug.

Het e-mailconcept behoudt de afsluiting en je voornaam. Je ingestelde handtekening wordt bij het versturen apart toegevoegd. Als je de exacte tekst opgeeft, behoudt The Machine die precies zoals je hem hebt geschreven. Lees het nieuwe concept opnieuw voordat je het goedkeurt.

Na **Doe het**, **Als gedaan markeren**, **Snoozen** of **Niet nodig** ga je terug naar de lijst als je de to-do daar hebt geopend. Als je één to-do hebt geopend, blijft die open en zie je de huidige status. **Ongedaan maken** is beschikbaar als dat kan. De kaart controleert op wijzigingen wanneer je een to-do opent of teruggaat naar de chat.

Druk in ChatGPT op **Versturen** bij een klaargezette e-mail. Als je vanuit een lijst kwam, ga je terug naar die lijst. **Ongedaan maken** verschijnt zodra The Machine bevestigt dat de e-mail 10 seconden wordt vastgehouden. Als het antwoord verloren gaat, controleert de to-do of je de verzending nog ongedaan kunt maken.

Het concept krijgt pas de status **Verstuurd** als de verzending is bevestigd. Een verzending kan een to-do open laten staan. Een to-do als gedaan markeren verstuurt het concept niet. Een nieuw concept op dezelfde to-do heeft een eigen status. Duurt de bevestiging langer, gebruik dan **Opnieuw controleren**. Alleen de koppeling die de e-mail heeft verstuurd, ziet de privéreden als het versturen is mislukt.

In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan hij een briefing krijgen die alleen over dat onderwerp gaat. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Met **Berichten** aan kan de AI ook bekijken wat je onlangs aan iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten op betekenis of exacte woorden opzoeken, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan en wacht daarom in **Leren** tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Met **Berichten** aan kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog moet worden ingevuld, een bestand waarnaar wordt verwezen maar dat ontbreekt, of alleen je eigen adres als ontvanger, wordt teruggestuurd naar de AI om eerst aan te passen. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het officiële app-adres, `https://mcp.themachine.computer/mcp`, dat voor elke Machine hetzelfde is, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, beide met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Beide manieren vereisen deze stap. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens via hybride post-kwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk daarna op Connect. In Team en Enterprise voegt een eigenaar de app toe via de organisatie-instellingen.

Net je Machine gestart? Vraag de AI hoe het ermee gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste scan tot nu toe heeft gelezen en wanneer je eerste to-do's ongeveer klaarstaan. Een lege lijst betekent dus niet dat er nog niets is waarvoor je aandacht nodig is.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat ook en weet hij waar je die in **Koppelingen** kunt koppelen. De AI noemt dit maximaal één keer per gesprek. Zodra beide zijn gekoppeld, of je die stap op het dashboard hebt overgeslagen, houdt hij ermee op.

Vraag de AI wat er in je agenda staat en met wie je een meeting hebt, of zeg "lees mijn briefing voor" voor een korte, gesproken versie van je ochtendoverzicht. De AI leest je agenda, maar kan geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen zijn gekoppeld of om een link om er een toe te voegen. De AI kan ook een routine of een wijziging van een instelling voorstellen. Je controleert en bevestigt elke wijziging in The Machine.

De skill van The Machine vertelt Claude wanneer hij je Machine moet gebruiken: eerst de briefing, daarna je regels en schrijfstijl voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize, Skills en upload de skill.

Wil je in Claude in plaats daarvan een adres gebruiken? Open dan Customize, Connectors, druk op + Add en daarna op Add custom connector. Geef de koppeling de naam The Machine, plak het adres en druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk daarna op Install plugin. In Business en Enterprise moet een beheerder dit mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en ook met een Machine op je eigen computer zodra die een adres heeft.

Gebruik in ChatGPT een aangepaste MCP-server voor je privéadres of een Machine die niet op het Network staat: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Ben je nieuw? Op dezelfde pagina waar je je Machine start, kies je wat Claude of ChatGPT mag doen. Daarna vraagt de AI dit niet opnieuw. Met het privéadres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** verwijder je een Machine op je eigen computer weer uit je account.

Op een Machine op je eigen computer wordt bij het goedkeuren van een AI de pagina van je dashboard geopend. De browser moet daarom verbonden zijn met je Tailscale-netwerk. Wil je goedkeuren vanuit een willekeurige browser? Voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe. Met **Koppelen** wordt vervolgens om die passkey gevraagd. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI's blijven gekoppeld. Nog niet getest op een Mac of Windows.

Je Machine toont welke AI de koppeling aanvraagt. Als hij dat niet kan bepalen, toont hij waar de aanvraag vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel Werk- als Persoonlijke accounts, kies dan wat de AI mag zien. Anders ziet de AI beide. Kies daarna hoelang de koppeling geldig is: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om de aanvraag af te wijzen.

## Van AI wisselen of er een toevoegen

Je AI kan veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over op een andere: koppel die zoals hierboven beschreven en hij werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Zodra je een regel goedkeurt, geldt die voor alle AI's.

Kies voor elke AI opnieuw de toegang, wat de AI mag zien, of **Berichten** aanstaat en hoelang de koppeling geldig is. Een nieuwe AI neemt deze instellingen nooit over van een andere. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee aparte dingen. Achtergrondwerk draait op het model onder **Instellingen**, **Model** en gaat dus door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, wordt achtergrondwerk gepauzeerd totdat je bij een ander model inlogt. Zie [Model](model.md).

## Officiële app of privéadres

De officiële app is de eenvoudige optie: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft aanvragen door en slaat de inhoud ervan nooit op.

Met je privéadres is alles versleuteld tot aan je Machine. De cloud geeft de inhoud alleen door en kan die niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de toegang die jij hebt gekozen. In **Instellingen**, **Apps** staat bij een AI die via de officiële app is gekoppeld **Officiële app**.

## Wat de AI kan zien

Een koppeling ziet alleen het bijbehorende gebied. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine staan, tenzij je **Berichten** aanzet. Zonder die optie ziet een AI de bronnen van een to-do alleen aan de hand van afzender, onderwerp en datum.

Records uit de Team-Graph van teamleden worden nooit naar een externe AI gestuurd.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, plus je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document, pdf of Office-bestand in een e-mailbijlage krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert ze als zodanig.

De AI kan je Obsidian-notities ook lezen als Berichten uitstaat. Berichten staat uit totdat je het aanzet, op de pagina waar je de AI koppelt of later via **Instellingen**, **Apps**. Met Berichten kan de AI lezen. Voor het versturen van een goedgekeurd concept is de aparte instelling **Versturen als ik het zeg** nodig.

Vraag de AI om in een bepaalde app of account te zoeken, binnen een datumbereik of naar berichten van of aan iemand. Zet woorden tussen aanhalingstekens als ze samen in het bericht moeten voorkomen. Exacte overeenkomsten komen eerst. De AI kan ook berichten vinden op basis van hun betekenis.

Als meerdere koppelingen hetzelfde e-mailadres gebruiken, worden in de zoekresultaten alle berichten uit die koppelingen opgenomen in de kanalen waar je om hebt gevraagd. Noem de account-ID om in één account te zoeken. Afzenders in chats worden herkend aan de identiteit van hun account als de app die doorgeeft.

In de zoekresultaten staat waar de AI heeft gezocht en hoe ver terug het account is gelezen, als dat bekend is. Telefoonmeldingen worden niet doorzocht. Telegram laat bots en kanalen buiten beschouwing en leest gedempte of gearchiveerde chats alleen als je daarvoor hebt gekozen.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft geschreven en notities van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, telt ook als notities. Een transcript wordt nooit verstuurd, net als notities van een meeting die de AI niet mag zien.

De AI leest alleen berichten uit zijn eigen gebied. Sommige berichten worden nooit verstuurd: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridisch, gezondheid en geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je wordt gedeeld, is ook niet beschikbaar.

Elke leesactie verschijnt in de **Activiteit** van de AI, met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang Berichten aanstaat, wachten wijzigingen die een AI met **Lezen en bewerken** in je Graph maakt op je goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of markeren als niet nodig wordt niet uitgesteld: dit verandert niets in je Graph en met **Ongedaan maken** zet je het terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT uit zichzelf aan de slag gaan als er iets gebeurt: een nieuwe to-do, een briefing voor een meeting morgen of een belofte met een deadline morgen. Elke gebeurtenis staat uit totdat je die aanzet via **Wijzigen**. De AI krijgt dan de titel en een korte toelichting, maar geen informatie die hij niet al kon lezen en nooit informatie van vóór de gebeurtenis.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen in **Activiteit** met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om alle AI's te zien die een koppeling hebben gemaakt, elk één keer, met hun toegang, gebied, einddatum en laatste gebruik. Je kunt **Berichten** hier meteen aan- of uitzetten. Druk op **Wijzigen** om de toegang, het gebied of de geldigheidsduur aan te passen. De volgende aanvraag gebruikt de nieuwe instellingen. Als je de toegang op **Uit** zet, worden ook alle logins beëindigd. De AI moet dus opnieuw inloggen nadat je de toegang weer aanzet. Een sleutel werkt weer zodra de toegang aanstaat.

Als een zoekopdracht nog op resultaten op basis van betekenis wacht, of de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat hij de antwoorden terugstuurt. Als je de toegang uitzet, worden die antwoorden niet met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

In **Activiteit** staan alle aanvragen, ook de geweigerde. Met **Nu uitzetten** pauzeer je de koppeling: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de koppeling en de geschiedenis.

De details van elke aanvraag blijven 90 dagen in **Activiteit** staan. Van elke aanvraag blijft voor altijd een korte regel bewaard, ook nadat je op **Verwijderen** drukt: wanneer de aanvraag plaatsvond, om welke koppeling het ging, het soort aanvraag, het resultaat en de toegang die de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft hij daar gekoppeld met de nieuwe toegang, tenzij de eerdere koppeling uitgeschakeld of verlopen was, of minder toegang had. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je de AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Kies onder **Sleutel toevoegen** een naam, de toegang en de geldigheidsduur (standaard 1 jaar, tenzij je een kortere kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen, want hij wordt maar één keer getoond. De AI stuurt hem mee als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt geregistreerd, ook geweigerde aanvragen. Een koppeling die is verlopen of uitstaat, wordt geweigerd totdat je dat verandert. Je Machine bewaart alleen een vingerafdruk van elke login. Met een kopie van de gegevens kun je dus niets openen.
