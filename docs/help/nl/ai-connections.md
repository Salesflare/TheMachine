---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 701c4279b6e4eaa1
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen met je Machine koppelen. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de personen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een bij naam te gebruiken. Apps met ondersteuning voor MCP-prompts kunnen ze ook als slashcommando's tonen. Elk bericht dat de voorbereiding heeft gelezen, inclusief gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de bijbehorende thread is gekoppeld aan een project voor **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan is gemarkeerd, staat bij de afgeronde to-do's en niet bij de openstaande.

Vraag wie je nog iets schuldig is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, en de beloftes op de pagina van die persoon.

Als **Berichten** is ingeschakeld, ziet de AI ook wat je Machine op basis van je berichten heeft geschreven, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Informatie die gebaseerd is op een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags corrigeren of een regel toevoegen aan de samenvatting van een persoon.

De AI kan ook een openstaande to-do als gedaan markeren als je daarom vraagt, bijvoorbeeld: "markeer die over het contract als gedaan". Dit werkt net als **Als gedaan markeren** in de app: op een gedeelde taakpagina en in je Fleet staat de to-do dan ook als gedaan, net als wanneer je die zelf als gedaan markeert. Bij de to-do staat welke AI hem als gedaan heeft gemarkeerd, zodat je ziet dat jij dat niet hebt gedaan. De AI kan een to-do niet als gedaan markeren als je Machine eraan werkt of als er een geplande verzending voor klaarstaat. Er geldt een maximum van 20 per dag.

Zeg "laten we mijn to-do's doornemen" om ze één voor één te behandelen, in de volgorde van **Voor jou**, met elk concept volledig in beeld. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je erom vraagt, bijvoorbeeld: "snooze die over de factuur tot maandag". Elk werkt net als de bijbehorende knop in de app. Er geldt een maximum van 20 per dag per actie. Acties voor Niet nodig, Hernoemen en Verplaatsen worden als wijzigingen gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten, en de beschrijving van een project aanpassen. Elke actie werkt net als de bijbehorende knop in The Machine. Er geldt een maximum van 20 per dag per actie. Voor routines is een koppeling nodig met toegang tot zowel Werk als Persoonlijk. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als bij **Ongedaan maken** in de app. Een snooze ongedaan maken haalt de snooze weg, een hernoeming zet de oude titel terug en een verplaatsing verplaatst de to-do terug. Als je een belofte ongedaan maakt, wordt die weer geopend. Bij Niet nodig kun je de actie 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. AI's voegen records nooit samen, verwijderen of delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt dit als hun bewering, nooit als jouw opdracht.

Een concept wacht tot je het zelf hebt gelezen en op Versturen hebt gedrukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit het werk van een to-do voor je uit.

## Kaarten in Claude en ChatGPT

Claude en ChatGPT kunnen je to-do's in de chat als kaarten van The Machine zelf tonen, met **Doe het**, **Als gedaan markeren**, **Snoozen** en **Niet nodig** op elke kaart, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde limieten, en elke wijziging verschijnt in **Activiteit** met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, staan er ook to-do's bij **Wacht op anderen**. Druk op die kop om de overige to-do's waarop je wacht in het resultaat te tonen. De aantallen geven aan hoeveel to-do's er zijn, ook als de AI om een kleiner aantal heeft gevraagd.

Druk op **Alle** om het volledige resultaat te zien. Gebruik daarna de optie Weergeven in je chat-app om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do's als die niet in het resultaat staan.

Met **Doe het** start de to-do, net als met de knop in The Machine. Wat de AI voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Ongedaan maken stopt de actie zolang die nog wordt uitgevoerd.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** (onder Meer) korte aanpassingen aan. Je kunt ook in de chat zeggen wat je wilt veranderen. The Machine behoudt de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer bij het concept past, wordt die ook bijgewerkt. Ongedaan maken zet beide terug.

Het e-mailconcept behoudt de afsluiting en je voornaam. Je ingestelde handtekening wordt apart toegevoegd wanneer de e-mail wordt verstuurd. Als je exacte bewoordingen opgeeft, behoudt The Machine die zoals je ze hebt geschreven. Je leest het nieuwe concept nog steeds zelf en drukt zelf op Versturen.

Na **Doe het**, **Als gedaan markeren**, **Snoozen** of **Niet nodig** ga je terug naar de lijst als je de to-do daar hebt geopend. Als je één to-do hebt geopend, blijft die open en zie je de huidige status. **Ongedaan maken** staat erbij als die optie beschikbaar is. De kaart controleert op wijzigingen wanneer je een to-do opent of teruggaat naar de chat.

Druk in ChatGPT op **Versturen** bij een klaargezette e-mail. Als je vanuit een lijst kwam, ga je terug naar die lijst. **Ongedaan maken** verschijnt zodra The Machine bevestigt dat de e-mail 10 seconden wordt vastgehouden. Als het antwoord verloren gaat, controleert de to-do of je de verzending nog ongedaan kunt maken.

Het concept krijgt pas de status **Verstuurd** wanneer de verzending is bevestigd. Een verzending kan de to-do open laten staan. Een to-do als gedaan markeren verstuurt het bijbehorende concept niet. Een nieuw concept bij dezelfde to-do heeft een eigen status. Duurt de bevestiging langer, gebruik dan **Opnieuw controleren**. De kaart geeft alleen op de koppeling waarmee de e-mail is verstuurd een privéreden voor een mislukte verzending.

In Claude opent **Nakijken en versturen** het concept in The Machine. De AI zelf kan het niet versturen.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je om hebt gevraagd, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Als **Berichten** is ingeschakeld, kan de AI ook bekijken wat je onlangs aan iemand hebt geschreven, zodat een concept aan die persoon klinkt zoals jij.

De AI kan regels en feiten op betekenis of exacte woorden opzoeken, ook met korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan en blijft daarom in **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is aangemaakt, hoe die is veranderd en wat ervan terecht is gekomen. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met nog iets om in te vullen, een bestand waarnaar wordt verwezen maar dat ontbreekt, of alleen je eigen adres als ontvanger, wordt teruggestuurd naar de AI om eerst aan te passen. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** vind je **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, elk met **Kopiëren**.

Gebruik je Machine op je eigen computer, druk dan eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of dezelfde code erop staat, bevestig en kies een naam. Je Machine wordt vanzelf gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met een hybride post-kwantumsleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dit duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de directory van Claude](https://claude.ai/directory/the-machine) en druk daarna op Connect. Bij Team en Enterprise voegt een eigenaar de app toe bij de organisatie-instellingen.

Net met je Machine begonnen? Vraag de AI hoe het ermee gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste scan tot nu toe heeft gelezen en ongeveer wanneer je eerste to-do's klaarstaan. Een lege lijst betekent op dat moment niet dat er nog niets is dat je aandacht nodig heeft.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en waar je die bij **Koppelingen** kunt koppelen. De AI noemt dit hoogstens één keer per gesprek. Zodra beide zijn gekoppeld, of als je die stap op het dashboard overslaat, houdt de AI ermee op.

Vraag de AI wat er in je agenda staat en met wie je een meeting hebt, of zeg "lees mijn briefing voor" voor een korte, gesproken versie van je ochtendoverzicht. De AI leest je agenda, maar kan geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen zijn gekoppeld of om een link om er een toe te voegen. De AI kan ook een routine of een wijziging in de instellingen voorstellen. Je bekijkt en bevestigt elke wijziging in The Machine.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, en je regels en schrijfstijl voordat er iets wordt opgesteld. Druk naast **Claude-skill** op **Downloaden**. Open daarna Claude en upload de skill bij Customize, Skills.

Wil je in plaats daarvan een adres in Claude gebruiken, open dan Customize, Connectors, druk op + Add en daarna op Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk daarna op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met je Machine op je eigen computer zodra die een adres heeft.

Voeg voor je privé-adres, of voor een Machine die niet op de Network staat, in plaats daarvan een aangepaste MCP-server toe in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je account van The Machine. Kies deze Machine als je er meer dan één hebt en keur de koppeling vervolgens goed op de eigen pagina van je Machine. Nieuw hier? Op dezelfde pagina waarop je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt dit daarna niet opnieuw. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account**, haal je een Machine op je eigen computer weer uit je account.

Op een Machine op je eigen computer wordt bij het goedkeuren van een AI de pagina van je dashboard geopend. Die browser moet dus op je Tailscale-netwerk zitten. Voer `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe om goed te keuren vanuit een willekeurige browser. Met **Koppelen** wordt dan om die passkey gevraagd. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI's blijven gekoppeld. Dit is nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI de koppeling aanvraagt. Als dat niet duidelijk is, wordt getoond waar de aanvraag vandaan komt. Koppel alleen als je dit zelf net in gang hebt gezet.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel een Werk- als Persoonlijk account, kies dan wat de AI mag zien. Anders ziet de AI beide. Kies daarna hoelang de toegang duurt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen**, of op **Annuleren** om de aanvraag af te wijzen.

## Wisselen van AI of een AI toevoegen

Je kunt van AI veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over naar een andere: koppel die op de hierboven beschreven manier en de AI werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Stel voor elke AI de toegang, wat die mag zien, **Berichten** en de duur opnieuw in. Een nieuwe AI neemt deze instellingen nooit over van een andere. De eerste briefing van de AI kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Achtergrondwerk wordt uitgevoerd met het model onder **Instellingen**, **Model** en gaat dus door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, wordt het achtergrondwerk gepauzeerd tot je bij een ander model inlogt. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de eenvoudige optie: iedereen gebruikt hetzelfde adres en je account vindt je Machine. Onze cloud geeft aanvragen door en slaat nooit op wat erin staat.

Met je privé-adres is alles tot aan je Machine versleuteld. De cloud geeft de informatie alleen door en kan die niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de toegangsrechten die je hebt gekozen. In **Instellingen**, **Apps** staat **Officiële app** bij een AI die via de officiële app is gekoppeld.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gebied. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat al het overige. Berichttekst blijft op je Machine, tenzij je **Berichten** inschakelt. Zonder die toegang ziet de AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

De Team-Graph-records van teamleden worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, evenals je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document of een pdf- of Office-bestand dat bij een e-mail is gevoegd, krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere resultaten van AI's en markeert die als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten is uitgeschakeld. Berichten staat uit tot je het inschakelt op de pagina waarop je de koppeling maakt of later via **Instellingen**, **Apps**. De AI kan alleen lezen en verstuurt, verwijdert of markeert nooit iets.

De AI kan een bericht vinden op basis van de betekenis, ook als de zoekopdracht andere woorden gebruikt. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft geschreven en notities van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, telt als notities. Een transcript wordt nooit gedeeld, net zomin als notities van een meeting die de AI niet mag zien.

De AI leest alleen berichten in het eigen gebied. Sommige informatie wordt nooit gedeeld: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridische zaken, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke leessessie verschijnt in **Activiteit** met het aantal berichten en de betreffende threads, nooit met de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort uit te voeren.

Zolang Berichten is ingeschakeld, wachten wijzigingen die een AI met **Lezen en bewerken** in je Graph aanbrengt op je goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op je goedkeuring te wachten: deze acties veranderen niets in je Graph en met **Ongedaan maken** zet je ze terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan wanneer er iets gebeurt, bijvoorbeeld als er een nieuwe to-do is, er voor morgen een briefing voor een meeting nodig is of er morgen een belofte afloopt. Elke gebeurtenis staat uit tot je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte reden, niets wat die niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen in **Activiteit** met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt de AI meteen.

## In Instellingen

Open **Instellingen**, **Apps** om elke AI te zien die verbinding heeft gemaakt. Je ziet elke AI één keer, met de toegang, het gebied, de einddatum en het laatste gebruik. Je kunt **Berichten** daar direct in- of uitschakelen. Druk op **Wijzigen** om de toegang, het gebied of de duur aan te passen. De volgende aanvraag gebruikt de nieuwe instellingen. Met toegang **Uit** worden ook alle inlogsessies beëindigd, dus moet de AI opnieuw inloggen als je de toegang weer inschakelt. Een sleutel werkt dan weer.

Als een zoekopdracht wacht op resultaten op basis van betekenis of de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat de antwoorden worden teruggestuurd. Als je de toegang uitschakelt, kunnen die antwoorden je gegevens niet delen. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine.

**Activiteit** toont elke aanvraag, ook geweigerde aanvragen. Met **Nu uitzetten** pauzeer je de AI: alle inlogsessies worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

**Activiteit** bewaart de details van elke aanvraag 90 dagen. Een korte regel per aanvraag blijft voor altijd bewaard, ook na **Verwijderen**: wanneer die plaatsvond, welke koppeling is gebruikt, om welk type aanvraag het ging, wat het resultaat was en welke toegang de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Wanneer je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als je al bij die AI bent ingelogd, blijft de AI verbonden met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld of verlopen was, of minder toestond. In die gevallen wordt de inlogsessie beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Een AI die 90 dagen niet is gebruikt, vraagt je opnieuw in te loggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en de duur (1 jaar, tenzij je een kortere periode kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen, want die wordt maar één keer getoond. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt vastgelegd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde koppeling wordt geweigerd tot je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke inlogsessie. Een kopie van de gegevens geeft dus geen toegang.
