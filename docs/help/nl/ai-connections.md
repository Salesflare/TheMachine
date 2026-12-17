---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: f4066746558db6a4
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen verbinding maken met je Machine. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een bij naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-opdrachten tonen. Alle berichten die de voorbereiding heeft gelezen, inclusief gerelateerde berichten, moeten binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een reactie is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan wordt weergegeven, staat bij de afgeronde to-do's, niet bij de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** aanstaat, ziet de AI ook wat je Machine uit je berichten heeft opgemaakt, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijke toegang ziet alleen dat deel. Informatie die op een bericht berust dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags aanpassen of een regel toevoegen aan de samenvatting van iemand.

De AI kan ook een openstaande to-do als gedaan markeren als je dat vraagt, bijvoorbeeld: "markeer de to-do over het contract als gedaan". Dat werkt net als **Als gedaan markeren** in de app: ook op een gedeelde taakpagina en in je Fleet staat de to-do dan als gedaan, net als wanneer je hem zelf als gedaan markeert. Bij de to-do staat welke AI hem heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren als je Machine eraan werkt of als er een gepland bericht voor klaarstaat. Ook kan de AI dit maximaal 20 keer per dag doen.

Zeg "laten we mijn to-do's doornemen" om ze één voor één te bekijken, in de volgorde van **Voor jou**, met elk concept volledig weergegeven. Jij bepaalt wat er met elke to-do gebeurt.

Op jouw verzoek kan de AI ook **Snooze**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk gebruiken. Bijvoorbeeld: "snooze de to-do over de factuur tot maandag". Dit werkt net als de betreffende knop in de app, maximaal 20 keer per dag per actie. Bij Niet nodig, Hernoemen en Verplaatsen wordt de wijziging gemarkeerd, zodat je AI-app eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elke actie werkt net als de betreffende knop in The Machine, maximaal 20 keer per dag per actie. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging verschijnt bij **Activiteit**, met **Ongedaan maken**. Als je het ongedaan maken van een als gedaan gemarkeerde to-do kiest, wordt die weer geopend, net als met **Ongedaan maken** in de app. Een gesnoozede to-do wordt weer actief, een hernoemde krijgt de oude titel terug en een verplaatste gaat terug naar de vorige plek. Een belofte wordt weer geopend als je de wijziging ongedaan maakt. Voor Niet nodig kun je de wijziging 5 minuten ongedaan maken, net als in de app.

Net als in de app kun je niet ongedaan maken wat een gedeelde taakpagina of je Fleet al heeft gezien. AI's voegen nooit records samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als iets wat de AI beweert, nooit als jouw instructie.

Een concept blijft klaarstaan tot je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit zelf het werk van een to-do uit.

## Kaarten in Claude en ChatGPT

Claude en ChatGPT kunnen je to-do's als kaarten van The Machine in de chat tonen. Op elke kaart staan **Doe het**, **Als gedaan markeren**, **Snooze** en **Niet nodig**, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde beperkingen, en elke wijziging verschijnt bij **Activiteit**, met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, worden ook to-do's van **Wacht op anderen** getoond. Druk op die kop om eventuele overige wachtende to-do's in het resultaat te zien. De aantallen laten zien hoeveel to-do's er zijn, ook als de AI om een kleiner aantal heeft gevraagd.

Druk op **Alle** om het volledige resultaat te zien. Gebruik daarna de optie Weergeven in deze chat-app om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do's als die niet in het resultaat staan.

Met **Doe het** start de to-do, net als met de knop in The Machine. Wat de AI voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je de taak zolang die nog wordt uitgevoerd.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** (onder Meer) korte aanpassingen. Je kunt ook in de chat vertellen wat er moet veranderen. The Machine herschrijft alleen de tekst van het concept en toont de nieuwe versie. De ontvangers en bijlagen blijven hetzelfde. Je drukt nog steeds zelf op Versturen. Met Ongedaan maken herstel je het oude concept.

Na **Doe het**, **Als gedaan markeren**, **Snooze** of **Niet nodig** ga je terug naar de lijst als je de to-do vanuit de lijst hebt geopend. Als je maar één to-do hebt geopend, blijft die openstaan en zie je de huidige status. **Ongedaan maken** staat erbij wanneer dat mogelijk is. De kaart controleert op wijzigingen als je een to-do opent of teruggaat naar de chat.

Druk in ChatGPT op **Versturen** om een klaargezet e-mailconcept te versturen. Als je vanuit een lijst kwam, ga je terug naar die lijst. **Ongedaan maken** verschijnt zodra The Machine bevestigt dat het bericht 10 seconden wordt tegengehouden. Als het antwoord niet aankomt, controleert de to-do of je het bericht nog ongedaan kunt maken.

De to-do krijgt de status **Verstuurd** zodra het versturen is bevestigd. Als het langer duurt om daarachter te komen, gebruik je **Opnieuw controleren**. Als het bericht niet is verstuurd, geeft de to-do een reden als je het vanuit die koppeling hebt verstuurd. In Claude opent **Nakijken en versturen** het concept in The Machine. De AI zelf kan niets versturen.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan die een briefing krijgen over alleen dat onderwerp. De AI kan ook relevante regels en feiten opzoeken bij **Leren** en bekijken hoe je in elk kanaal schrijft. Als **Berichten** aanstaat, kan de AI ook zien wat je iemand onlangs hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten op betekenis of exacte woorden opzoeken, ook met korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat jullie in de chat afspreken. Een feit wordt meteen opgeslagen, met **Ongedaan maken** bij **Activiteit**. Een regel stuurt het werk van je Machine aan en blijft daarom bij **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is aangemaakt, hoe die is veranderd en wat eruit is gekomen. Als **Berichten** aanstaat, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met een nog in te vullen veld, een genoemd bestand dat ontbreekt of alleen je eigen adres als ontvanger gaat eerst terug naar de AI om te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het officiële appadres voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij beide staat **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina van je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw op te starten. Dit is voor beide manieren nodig. In een terminal doet `assistant pair` hetzelfde.

Als je account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met een hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in Claude's overzicht](https://claude.ai/directory/the-machine) en druk op Connect. Bij Team en Enterprise voegt een eigenaar de app toe bij de organisatie-instellingen.

Ben je net met je Machine begonnen? Vraag de AI hoe het gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten er tot nu toe zijn gelezen bij de eerste controle en ongeveer wanneer je eerste to-do's verschijnen. Een lege lijst betekent dus niet dat er nog niets is waar je aandacht aan moet besteden.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat ook en kan die je vertellen waar je die bij **Koppelingen** kunt koppelen. De AI noemt dit maximaal één keer per gesprek. Zodra beide zijn gekoppeld, of je die stap op het dashboard hebt overgeslagen, houdt de AI erover op.

Vraag de AI wat er in je agenda staat en met wie je een afspraak hebt, of zeg "lees mijn briefing voor" voor een korte gesproken versie van je ochtendoverzicht. De AI kan je agenda lezen, maar geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen zijn gekoppeld of om een link om er een toe te voegen. De AI kan ook een routine of een wijziging in de instellingen voorstellen. Je bekijkt elke wijziging en bevestigt die in The Machine.

De skill van The Machine vertelt Claude wanneer die je Machine moet gebruiken: eerst de briefing, dan je regels en schrijfstijl voordat de AI iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna Customize en Skills in Claude en upload de skill.

Wil je in Claude liever een adres gebruiken? Open dan Customize en Connectors, druk op + Add en daarna op Add custom connector. Geef de koppeling de naam The Machine, plak het adres en druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Wil je je privé-adres gebruiken, of een Machine die niet op het Network staat? Voeg dan in ChatGPT een aangepaste MCP-server toe: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nieuw bij The Machine? Op dezelfde pagina waarop je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt dit daarna niet opnieuw. Met het privé-adres maakt de AI meteen verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan bij **Instellingen** en **Account** verwijder je een Machine op je eigen computer weer uit je account.

Op een Machine op je eigen computer wordt de pagina van je dashboard geopend wanneer je een AI goedkeurt. Je browser moet daarom verbinding hebben met je Tailscale-netwerk. Wil je de AI vanuit elke browser goedkeuren? Voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe. Daarna vraagt **Koppelen** om die passkey. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI's blijven gekoppeld. Dit is nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI om toegang vraagt. Als dat niet duidelijk is, zie je waar het verzoek vandaan komt. Koppel de AI alleen als je zelf net met het proces bent begonnen.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel Werk- als Persoonlijke accounts, kies dan wat de AI mag zien. Anders ziet die beide. Kies daarna hoe lang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om de aanvraag zonder wijzigingen af te wijzen.

## Wisselen van AI of een AI toevoegen

Je kunt van AI wisselen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over naar een andere: koppel die zoals hierboven beschreven en de AI werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles bij **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Voor elke AI kies je opnieuw de toegang, wat die mag zien, **Berichten** en hoelang de toegang geldt. Een nieuwe AI neemt die instellingen nooit over van een andere. De eerste briefing van de AI kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Werk op de achtergrond draait op het model bij **Instellingen** en **Model**, en gaat dus door als je een AI verwijdert bij **Instellingen** en **Apps**. Als je het abonnement voor dat model opzegt, wordt werk op de achtergrond onderbroken tot je inlogt bij een ander model. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de eenvoudigste optie: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft aanvragen door en slaat nooit de inhoud ervan op.

Met je privé-adres wordt alles versleuteld tot aan je Machine. De cloud geeft de gegevens alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. Bij **Instellingen** en **Apps** staat bij een AI die via de officiële app is gekoppeld **Officiële app**.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gebied. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven en projecten, en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichten blijven op je Machine, tenzij je **Berichten** aanzet. Zonder die toegang ziet de AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Records uit de Team-Graph van teamgenoten gaan nooit naar een externe AI.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, net als je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document, of een pdf- of Office-bestand dat bij een e-mail zit, haalt de AI de delen op die antwoord geven op de vraag. De AI vermeldt de pagina, kop, cellen of dia waar die delen vandaan komen. De AI kan ook eerdere AI-resultaten vinden en markeert die als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten uitstaat. Berichten staat uit tot je de functie aanzet op de pagina waar je de koppeling maakt, of later bij **Instellingen** en **Apps**. De AI kan alleen lezen: die verstuurt of verwijdert niets en markeert niets.

De AI kan een bericht vinden op basis van de betekenis, ook als er andere woorden in de zoekopdracht staan. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft geschreven en notities van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, geldt als notities. Een transcript wordt nooit verstuurd, net als notities van een meeting die de AI niet mag zien.

De AI leest alleen berichten in het eigen gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridische zaken, gezondheid en geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je is gedeeld, is ook niet beschikbaar.

Elke leesactie verschijnt bij de **Activiteit** van de AI, met het aantal berichten en de threads, nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort op te volgen.

Als Berichten aanstaat, wachten wijzigingen in de Graph van een AI met **Lezen en bewerken** op jouw goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op goedkeuring te wachten: dit verandert niets in je Graph en je kunt de actie ongedaan maken met **Ongedaan maken**.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan wanneer er iets gebeurt, bijvoorbeeld als er een nieuwe to-do is, er morgen een meetingbriefing nodig is of er morgen een belofte verloopt. Elke gebeurtenis staat uit tot je die aanzet bij **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar geen informatie die die niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen bij **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen** en **Apps** om elke gekoppelde AI één keer te zien, met de toegang, het gebied, de einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen aan- of uitzetten. Druk op **Wijzigen** om de toegang, het gebied of de duur te veranderen. De volgende aanvraag gebruikt de nieuwe instellingen. Met toegang **Uit** beëindig je ook elke login. De AI moet opnieuw inloggen zodra je de toegang weer aanzet. Een sleutel werkt weer zodra die weer is ingeschakeld.

Als een zoekopdracht wacht op resultaten op basis van betekenis, of als de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat de antwoorden worden teruggestuurd. Als je de toegang uitzet, kunnen die antwoorden je gegevens niet meer delen. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine.

Bij **Activiteit** staan alle aanvragen, ook geweigerde. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft bewaard. Met **Verwijderen** verwijder je de AI en de geschiedenis ervan.

Bij **Activiteit** blijven de details van elke aanvraag 90 dagen bewaard. Eén beknopte regel per aanvraag blijft altijd staan, ook nadat je de AI met **Verwijderen** hebt verwijderd: wanneer de aanvraag plaatsvond, welke koppeling het was, wat voor aanvraag het was, wat de uitkomst was en welke toegang de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als de AI al ergens was ingelogd, blijft die daar gekoppeld met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld of verlopen was, of minder toestond. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Een AI die je 90 dagen niet hebt gebruikt, vraagt je opnieuw in te loggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en de geldigheidsduur (1 jaar, tenzij je een kortere duur kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen: je ziet die maar één keer. De AI stuurt de sleutel mee als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt vastgelegd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde koppeling wordt geweigerd tot je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Een kopie van de gegevens geeft dus geen toegang.
