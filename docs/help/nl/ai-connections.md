---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do's toevoegen, snoozen of als gedaan markeren en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: c03d0a13cbe97c08
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen je Machine koppelen. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de personen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een bij naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-commando's tonen. Elk bericht dat de voorbereiding heeft gelezen, inclusief gerelateerde berichten, moet binnen de toegang voor Werk of Persoonlijk van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als de bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread aan een project voor **Alleen jij** is gekoppeld.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die voltooid lijkt, staat bij de voltooide to-do's en niet bij de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** is ingeschakeld, ziet de AI ook wat je Machine uit je berichten heeft geschreven, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen toegang tot Werk of Persoonlijk ziet alleen dat deel. Wat is gebaseerd op een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags aanpassen of een regel toevoegen aan de samenvatting van iemand.

Als je daarom vraagt, kan de AI ook een openstaande to-do als gedaan markeren, bijvoorbeeld met "markeer die over het contract als gedaan". Dat werkt net als **Als gedaan markeren** in de app: ook op een gedeelde taakpagina en in je Fleet staat de to-do dan als gedaan, net als wanneer je hem zelf als gedaan markeert. Op de to-do staat welke AI hem als gedaan heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren als je Machine eraan werkt of als er een bericht voor is ingepland. Dit kan maximaal 20 keer per dag.

Zeg "laten we mijn to-do's doornemen" om ze één voor één te bekijken in de volgorde van **Voor jou**, met elk concept volledig uitgeschreven. Jij bepaalt wat er met elk concept gebeurt.

Op verzoek geldt hetzelfde voor **Snooze**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, bijvoorbeeld: "snooze die over de factuur tot maandag". Ze werken allemaal net als de bijbehorende knop in de app, maximaal 20 keer per dag. Bij Niet nodig, Hernoemen en Verplaatsen wordt de wijziging gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elk van deze acties werkt net als de bijbehorende knop in The Machine, maximaal 20 keer per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Een snooze ongedaan maken brengt de to-do terug, een hernoeming ongedaan maken herstelt de oude titel en een verplaatsing ongedaan maken zet de to-do terug. Als je een belofte ongedaan maakt, wordt die weer geopend. Voor Niet nodig kun je de actie 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. AI's voegen records nooit samen, verwijderen ze nooit en delen ze nooit. Wat ze opslaan, krijgt het label **AI:** met hun naam. Je Machine behandelt dit als een bewering van de AI, nooit als een opdracht van jou.

Een concept blijft wachten tot je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit het werk van een to-do voor je uit.

## Kaarten in Claude en ChatGPT

Een to-do die op de AI-service wacht, toont hier hetzelfde wachtbericht als in The Machine.

Claude en ChatGPT kunnen je to-do's in de chat tonen als kaarten van The Machine zelf, met **Doe het**, **Als gedaan markeren**, **Snooze** en **Niet nodig** op elke kaart, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde limieten, en elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**.

De korte lijst toont **Voor jou** bovenaan. Als er ruimte is, toont hij ook to-do's van **Wacht op anderen**. Druk op die kop om de overige to-do's waarop je wacht in het resultaat te tonen. De aantallen geven aan hoeveel to-do's er zijn, ook als de AI om minder to-do's heeft gevraagd.

Druk op **Alle** om het volledige resultaat te bekijken. Gebruik daarna de optie Weergeven in je chat-app om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do's als ze niet in het resultaat staan.

**Doe het** start de to-do, net als de knop in The Machine. Wat wordt voorbereid, wacht op je in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je de actie zolang die nog bezig is.

Bij een klaargezet e-mailconcept geeft **Wijzigingen vragen** (onder Meer) je een paar korte wijzigingsopties. Je kunt ook in de chat zeggen wat je wilt aanpassen. The Machine behoudt de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer bij het concept past, wordt die ook bijgewerkt. Met Ongedaan maken herstel je beide.

Het e-mailconcept behoudt de afsluiting en je voornaam. Je ingestelde handtekening wordt apart toegevoegd wanneer je het bericht verstuurt. Als je de precieze tekst opgeeft, neemt The Machine die precies zo over. Je leest het nieuwe concept nog steeds zelf en drukt zelf op Versturen.

Na **Doe het**, **Als gedaan markeren**, **Snooze** of **Niet nodig** ga je terug naar de lijst als je de to-do daar hebt geopend. Als je maar één to-do hebt geopend, blijft die open en zie je de huidige status. **Ongedaan maken** is beschikbaar als dat kan. De kaart controleert op wijzigingen wanneer je een to-do opent of teruggaat naar de chat.

Druk in ChatGPT op **Versturen** bij een klaargezet e-mailconcept. Als je vanuit een lijst kwam, ga je terug naar de lijst. **Ongedaan maken** verschijnt zodra The Machine bevestigt dat de verzending 10 seconden is tegengehouden. Als het antwoord niet aankomt, controleert de to-do of je de verzending nog ongedaan kunt maken.

Het concept krijgt pas de status **Verstuurd** als de verzending is bevestigd. Een bericht versturen kan een to-do open laten staan, en een to-do als gedaan markeren verstuurt het bijbehorende concept niet. Een nieuw concept bij dezelfde to-do heeft een eigen status. Duurt de bevestiging langer, gebruik dan **Opnieuw controleren**. Alleen in de koppeling die het bericht heeft verstuurd, wordt de specifieke oorzaak van een fout getoond.

In Claude opent **Nakijken en versturen** het concept in The Machine. De AI kan het zelf niet versturen.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je om hebt gevraagd, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Als **Berichten** is ingeschakeld, kan de AI ook bekijken wat je onlangs naar iemand hebt geschreven, zodat een concept aan die persoon klinkt zoals jij.

De AI kan regels en feiten opzoeken op betekenis of met exacte woorden, inclusief korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan, dus die blijft wachten in **Leren** tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept waarin nog iets moet worden ingevuld, een bestand waarnaar wordt verwezen maar dat ontbreekt, of een concept met alleen je eigen adres als ontvanger, gaat eerst terug naar de AI om te worden aangepast. Als een AI twee keer achter elkaar dezelfde to-do of hetzelfde concept opvraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen**, **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** vind je het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, elk met **Kopiëren**.

Druk op een Machine op je eigen computer eerst onder **Je adres ophalen** op **Instellen**. Er wordt een pagina in je account geopend: controleer of de code overeenkomt, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Beide manieren vereisen dit. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de inloggegevens voor de koppeling via hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de directory van Claude](https://claude.ai/directory/the-machine) en druk daarna op Connect. Bij Team en Enterprise voegt een eigenaar de app toe via Organization settings.

Ben je net begonnen met je Machine? Vraag de AI hoe het ermee gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste keer tot nu toe zijn gelezen en wanneer je eerste to-do's ongeveer verschijnen. Een lege lijst betekent op dat moment niet dat er nog niets is waarvoor je aandacht nodig hebt.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en weet die waar je dit kunt doen in **Koppelingen**. De AI vermeldt dit maximaal één keer per gesprek. Zodra beide zijn gekoppeld, of je die stap op het dashboard hebt overgeslagen, stopt de AI ermee.

Vraag de AI wat er in je agenda staat en met wie je een afspraak hebt, of zeg "lees mijn briefing voor" voor een korte, gesproken versie van je ochtendoverzicht. De AI kan je agenda lezen, maar geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen zijn gekoppeld of om een link waarmee je er een kunt toevoegen. De AI kan ook een routine of wijziging van een instelling voorstellen. Je bekijkt en bevestigt elke wijziging in The Machine.

De skill van The Machine vertelt Claude wanneer die je Machine moet gebruiken: eerst de briefing, dan je regels en schrijfstijl voordat de AI iets opstelt. Druk naast **Claude-skill** op **Downloaden** en open daarna in Claude Customize, Skills en upload de skill.

Als je in Claude liever een adres gebruikt, open je Customize, Connectors, druk je op + Add en daarna op Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex het commando, voer het uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en kies daarna Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk daarna op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

Via de officiële app maakt de AI verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik voor je privé-adres of een Machine die niet op het Network staat liever een aangepaste MCP-server in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nog geen account? Je kiest op dezelfde pagina waarop je je Machine start wat Claude of ChatGPT mag doen. De AI vraagt dit niet opnieuw. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken met `/mcp` erachter. Met **Deze Machine ontkoppelen**, onderaan **Instellingen**, **Account**, verwijder je een Machine op je eigen computer weer uit je account.

Op een Machine op je eigen computer opent het goedkeuren van een AI de pagina van je dashboard. Je browser moet daarom verbonden zijn met je Tailscale-netwerk. Voer `assistant passkey` uit op de computer waarop je Machine draait en voeg een toegangssleutel toe als je vanuit een willekeurige browser wilt goedkeuren. Met **Koppelen** wordt dan om die toegangssleutel gevraagd. Met `assistant passkey reset` verwijder je de toegangssleutel; gekoppelde AI's blijven gekoppeld. Nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI de koppeling aanvraagt. Als dat niet te bepalen is, toont je Machine waar de aanvraag vandaan komt. Koppel alleen als je deze aanvraag zelf net hebt gestart.

Kies wat de AI mag doen, **Lezen** of **Lezen en bewerken**. Als je zowel een Werk- als een Persoonlijk-account hebt, kies je wat de AI kan zien. Anders ziet de AI beide. Kies daarna hoelang de toegang geldig is: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen**, of op **Annuleren** om de aanvraag zonder toegang af te wijzen.

## Van AI wisselen of er een toevoegen

Je AI kan veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over naar een andere: koppel die zoals hierboven beschreven en de AI werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Kies voor elke AI opnieuw de toegang, wat die kan zien, **Berichten** en hoelang die toegang heeft. Een nieuwe AI neemt deze instellingen niet over van een andere AI. De eerste briefing van de nieuwe AI kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI die op je Machine draait, zijn twee aparte dingen. Achtergrondtaken draaien op het model onder **Instellingen**, **Model**, dus die lopen door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, worden achtergrondtaken gepauzeerd tot je bij een ander model inlogt. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de makkelijke optie: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft aanvragen door en slaat de inhoud ervan nooit op.

Met je privé-adres is alles versleuteld tot aan je Machine. De cloud geeft aanvragen alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. Bij een AI die via de officiële app verbinding heeft gemaakt, staat **Officiële app** onder **Instellingen**, **Apps**.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gebied. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtinhoud blijft op je Machine tenzij je **Berichten** inschakelt. Zonder die instelling ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Records uit de Team-Graph van je teamgenoten worden nooit naar een externe AI gestuurd.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, net als je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document of een pdf- of Office-bestand dat aan een e-mail is toegevoegd, krijgt de AI de delen die antwoord geven op de vraag, inclusief de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten is uitgeschakeld. Berichten staat uit totdat je het inschakelt op de pagina waar je de app koppelt of later onder **Instellingen**, **Apps**. De AI kan alleen lezen en verstuurt, verwijdert of markeert nooit iets.

Vraag de AI om in een specifieke app of account te zoeken, tussen bepaalde datums of naar berichten van of aan iemand. Zet woorden tussen aanhalingstekens als ze samen moeten voorkomen. Exacte overeenkomsten komen eerst, maar de AI kan ook berichten vinden op basis van hun betekenis.

Als meerdere koppelingen hetzelfde e-mailadres gebruiken, doorzoekt de AI ze allemaal in de kanalen waar je om hebt gevraagd. Noem de account-ID om maar één account te doorzoeken. Afzenders van chats worden gekoppeld aan hun accountidentiteit als de app die doorgeeft.

De zoekresultaten tonen waar de AI heeft gezocht en hoever terug het account is gelezen, als dat bekend is. Meldingen op je telefoon worden niet doorzocht. Telegram laat bots en kanalen buiten beschouwing en leest alleen gedempte of gearchiveerde chats als je die daarvoor hebt geselecteerd.

Meetingnotities zijn de notities die je aan een meeting hebt toegevoegd, die The Machine heeft geschreven en die afkomstig zijn van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, telt ook als notities. Een transcript wordt nooit verstuurd, net zomin als notities van een meeting die de AI niet mag zien.

De AI leest alleen berichten binnen het eigen gebied. Sommige berichten worden nooit doorgestuurd: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft beoordeeld (deals, HR, juridisch, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet langer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke leesactie verschijnt in de **Activiteit** van de koppeling, met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort te volgen.

Zolang Berichten is ingeschakeld, wachten wijzigingen van de Graph door een AI met **Lezen en bewerken** op je goedkeuring. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op goedkeuring te wachten: deze acties wijzigen niets in je Graph en met **Ongedaan maken** maak je ze ongedaan.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan als er iets gebeurt: een nieuwe to-do, een briefing voor de meeting van morgen of een belofte met een deadline van morgen. Elke gebeurtenis staat uit tot je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, niets wat die niet al kon lezen en nooit iets van vóór dat moment.

De AI kan nog steeds niets versturen en wijzigingen verschijnen in **Activiteit** met **Ongedaan maken**. Als je een gebeurtenis uitschakelt of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om elke AI te zien die verbinding heeft gemaakt, één keer per AI, met de toegangsrechten, het gebied, de vervaldatum en het laatste gebruik. Je kunt **Berichten** daar meteen in- of uitschakelen. Druk op **Wijzigen** om de toegangsrechten, het gebied of de geldigheidsduur aan te passen. De nieuwe instellingen gelden vanaf de volgende aanvraag. Met toegang **Uit** beëindig je ook alle logins, waardoor de AI opnieuw moet inloggen zodra je de toegang weer inschakelt. Een sleutel werkt weer zodra de toegang is ingeschakeld.

Als een zoekopdracht wacht op resultaten op basis van betekenis of als de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat die de antwoorden terugstuurt. Als je de toegang uitschakelt, worden antwoorden niet meer met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine.

**Activiteit** toont elke aanvraag, ook geweigerde aanvragen. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

De details van elke aanvraag blijven 90 dagen in **Activiteit** staan. Een enkele regel per aanvraag blijft altijd staan, ook na **Verwijderen**: wanneer de aanvraag plaatsvond, om welke koppeling het ging, het soort aanvraag, de uitkomst en de toegangsrechten. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft de verbinding bestaan met de nieuwe toegangsrechten, behalve als de eerdere toegang uitgeschakeld was, verlopen was of minder rechten gaf. In die gevallen wordt de login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de vervaldatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Druk onder **Sleutel toevoegen** op de naam, kies de toegangsrechten en de geldigheidsduur (1 jaar, tenzij je een kortere duur kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen: die wordt maar één keer getoond. De AI verstuurt die als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt vastgelegd, ook geweigerde aanvragen. Een koppeling waarvan de toegang is verlopen of uitgeschakeld, wordt geweigerd tot je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login, dus een kopie van de gegevens geeft geen toegang.
