---
title: Andere AI’s koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do’s en Graph lezen. Met Lezen en bewerken kunnen ze to-do’s toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 0167c1e2be5d1b71
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI’s kunnen verbinding maken met je Machine. Ze kunnen je to-do’s, beloftes, teambriefings, actieve skills en de personen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een op naam te gebruiken. Apps met ondersteuning voor MCP-prompts kunnen ze ook als slash-opdrachten tonen. Elk bericht dat de voorbereiding heeft gelezen, inclusief gerelateerde berichten, moet binnen de Werk- of Persoonlijk-toegang van de koppeling vallen.

Skills blijven op je Machine als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de bijbehorende thread is gekoppeld aan een project **Alleen jij**.

Ze zien elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: wat als gedaan wordt weergegeven, staat bij de afgeronde to-do’s en niet bij de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en ze zien de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** aanstaat, zien ze ook wat je Machine op basis van je berichten heeft geschreven, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijk-toegang ziet alleen dat deel. Informatie die gebaseerd is op een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kunnen ze ook een to-do of een e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags corrigeren, of een regel toevoegen aan de samenvatting van iemand.

Ze kunnen ook een openstaande to-do als gedaan markeren als je daarom vraagt, bijvoorbeeld: ‘markeer die over het contract als gedaan’. Dit werkt net als **Als gedaan markeren** in de app: op een gedeelde taakpagina en in je Fleet staat de to-do dan ook als gedaan, net zoals wanneer je hem zelf als gedaan markeert. Bij de to-do staat welke AI hem heeft gemarkeerd, zodat je ziet dat jij het niet was. Ze kunnen een to-do niet als gedaan markeren terwijl je Machine eraan werkt of wanneer er een verzending is ingepland. Er geldt een maximum van 20 per dag.

Zeg ‘laten we mijn to-do’s doornemen’ om ze één voor één te bekijken in de volgorde van **Voor jou**, met elk concept volledig weergegeven. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je daarom vraagt: ‘snooze die factuur tot maandag’. Elk werkt net als de bijbehorende knop in de app, met een maximum van 20 per dag. Bij Niet nodig, Hernoemen en Verplaatsen worden wijzigingen gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

Ze kunnen ook een belofte als gedaan of niet nodig markeren, de datum verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project corrigeren. Elk werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging verschijnt in **Activiteit**, met **Ongedaan maken**. Als je het ongedaan maken van een als gedaan gemarkeerde to-do gebruikt, wordt die weer geopend, net als bij **Ongedaan maken** in de app. Een snooze wordt ongedaan gemaakt door de to-do terug te zetten, een hernoeming door de oude titel terug te zetten en een verplaatsing door de to-do terug te verplaatsen. Een belofte wordt opnieuw geopend als je die ongedaan maakt. Bij Niet nodig kun je wijzigingen 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. Ze voegen records nooit samen, verwijderen ze nooit en delen ze nooit. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt dat als een bewering van de AI, nooit als jouw instructie.

Een concept blijft wachten tot je het leest en zelf op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit het werk voor een to-do voor je uit.

## Kaarten in Claude en ChatGPT

Claude en ChatGPT kunnen je to-do’s in de chat tonen als kaarten van The Machine, met **Doe het**, **Als gedaan markeren**, **Snoozen** en **Niet nodig** op elke kaart, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde limieten, en elke wijziging verschijnt in **Activiteit**, met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, staan er ook to-do’s uit **Wacht op anderen** in. Druk op die kop om eventuele overige wachtende to-do’s in het resultaat te tonen. De aantallen geven aan hoeveel to-do’s er zijn, ook als de AI om minder to-do’s heeft gevraagd.

Druk op **Alle** om het volledige resultaat te bekijken. Gebruik daarna de optie ‘Show here’ in je chatapp om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do’s als die niet in het resultaat staan.

**Doe het** start de to-do net als de knop in The Machine. Wat de AI voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je de to-do zolang die nog wordt uitgevoerd.

Bij een klaar e-mailconcept biedt **Wijzigingen vragen** (onder Meer) korte aanpassingen aan. Je kunt ook in de chat zeggen wat er moet veranderen. The Machine herschrijft alleen de tekst van het concept en toont de nieuwe versie. De ontvangers en bijlagen blijven hetzelfde. Je drukt nog steeds zelf op Versturen. Met Ongedaan maken herstel je het oude concept.

Na een druk op een knop laat de kaart zien wat er is gebeurd, met **Ongedaan maken** erbij. Wat je zelf op de kaart doet, telt niet mee voor de dagelijkse limiet van de AI.

In ChatGPT staat een klaar e-mailconcept op de kaart met **Versturen**. De e-mail wordt pas verstuurd als je erop drukt. Daarna heb je een paar seconden om de verzending **Ongedaan maken**. De AI kan zelf niets versturen. In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, naderende deadlines voor beloftes en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Als **Berichten** aanstaat, kan de AI ook bekijken wat je onlangs naar iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten opzoeken op basis van betekenis of exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat jullie in de chat afspreken. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan, dus die blijft in **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat het resultaat was. Als **Berichten** aanstaat, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog ingevuld moet worden, een bestand waarnaar wordt verwezen maar dat niet beschikbaar is, of alleen je eigen adres als ontvanger, gaat eerst terug naar de AI om te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen**, **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, beide met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend: controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw op te starten. Dit is voor beide manieren nodig. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met behulp van hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna automatisch het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de directory van Claude](https://claude.ai/directory/the-machine) en druk daarna op Connect. Op Team- en Enterprise-abonnementen voegt een eigenaar de app toe via de organisatie-instellingen.

Je Machine net gestart? Vraag de AI hoe het ermee gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste controle tot nu toe heeft gelezen en ongeveer wanneer je eerste to-do’s klaarstaan. Een lege lijst betekent op dat moment niet dat er nog niets is waarvoor je aandacht nodig hebt.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en vertelt die waar je de koppeling kunt maken in **Koppelingen**. De AI vermeldt dit maximaal één keer per gesprek. Zodra beide zijn gekoppeld, of je die stap op het dashboard hebt uitgesteld, houdt de AI ermee op.

Vraag de AI wat er in je agenda staat en met wie je een meeting hebt, of zeg ‘lees mijn briefing voor’ voor een korte gesproken versie van je ochtendoverzicht. De AI kan je agenda lezen, maar geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen zijn gekoppeld of om een link om er een toe te voegen. De AI kan ook een routine of wijziging in de instellingen voorstellen. Je bekijkt en bevestigt wijzigingen in The Machine.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, en je regels en schrijfstijl voordat Claude iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open vervolgens Customize en daarna Skills in Claude en upload de skill.

Wil je in Claude liever een adres gebruiken? Open dan Customize en Connectors, druk op + Add en daarna op Add custom connector. Geef de koppeling de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en vervolgens op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk daarna op Install plugin. Bij Business- en Enterprise-abonnementen moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Voeg voor je privé-adres, of voor een Machine die niet op de Network staat, in plaats daarvan een aangepaste MCP-server toe in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je account van The Machine. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nieuw bij The Machine? Op dezelfde pagina waar je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt dit daarna niet opnieuw. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI’s op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account**, verwijder je een Machine op je eigen computer weer uit je account.

Op een Machine op je eigen computer opent het goedkeuren van een AI de pagina van je dashboard. Die browser moet dus op je Tailscale-netwerk zitten. Wil je vanuit een willekeurige browser goedkeuren? Voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe. Bij **Koppelen** wordt vervolgens om die passkey gevraagd. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI’s blijven gekoppeld. Dit is nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI de koppeling aanvraagt. Als dat niet te bepalen is, toont je Machine waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel Werk- als Persoonlijk-accounts, kies dan wat de AI mag zien. Anders ziet de AI beide. Kies daarna hoelang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen**, of op **Annuleren** om de AI zonder toegang terug te sturen.

## Wisselen van AI of er een toevoegen

Je AI kan veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI’s tegelijk of stap over naar een andere: koppel die zoals hierboven beschreven en de AI werkt met dezelfde Machine.

Je to-do’s, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je via de ene AI opslaat, is er ook voor de volgende. Een regel geldt voor alle AI’s zodra je die goedkeurt.

Je kiest voor elke AI opnieuw de toegang, wat die mag zien, **Berichten** en hoelang de toegang geldt. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Werk op de achtergrond draait op het model onder **Instellingen**, **Model**. Dat werk gaat dus door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, wordt werk op de achtergrond gepauzeerd tot je inlogt bij een ander model. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de eenvoudigste manier: één adres voor iedereen en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat de inhoud ervan nooit op.

Met je privé-adres is alles versleuteld tot aan je Machine. De cloud geeft de gegevens alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de pagina van je Machine hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. In **Instellingen**, **Apps** staat **Officiële app** bij een AI die via de officiële app is gekoppeld.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gebied. Werk omvat de to-do’s en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichttekst blijft op je Machine staan tenzij je **Berichten** inschakelt. Zonder die instelling ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Team-Graph-records van teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, evenals je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf’s en Notion-pagina’s).

Bij een document, pdf of Office-bestand in een e-mailbijlage krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten uitstaat. Berichten staat uit totdat je het inschakelt op de pagina waar je de AI koppelt of later via **Instellingen**, **Apps**. De AI kan alleen lezen: nooit iets versturen, verwijderen of markeren.

De AI kan een bericht vinden op basis van de betekenis, ook als de zoekopdracht andere woorden gebruikt. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft geschreven en notities van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, geldt ook als notities. Een transcript wordt nooit gedeeld, net als notities van een meeting die de AI niet mag zien.

De AI leest alleen berichten in het eigen gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project **Alleen jij**, threads die The Machine als gevoelig heeft beoordeeld (deals, personeelszaken, juridisch, gezondheid en geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document, of een document dat niet meer met je is gedeeld, is ook niet meer beschikbaar.

Elke leesactie verschijnt in de **Activiteit** van de AI, met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door met de markering dat het om gegevens gaat, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang Berichten aanstaat, wachten wijzigingen in Graph door een AI met **Lezen en bewerken** op jouw goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet te wachten: dit verandert niets in je Graph en met **Ongedaan maken** draai je de wijziging terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan als er iets gebeurt: een nieuwe to-do, een briefing voor een meeting van morgen of een belofte met een deadline voor morgen. Elke gebeurtenis staat uit totdat je die inschakelt via **Wijzigen**. De AI krijgt dan de titel en een korte toelichting, maar geen informatie die die niet al kon lezen en nooit iets van vóór de gebeurtenis.

De AI kan nog steeds niets versturen. Wijzigingen verschijnen in **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om elke AI te zien die is gekoppeld, met de bijbehorende toegang, het gebied, de einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen in- en uitschakelen. Druk op **Wijzigen** om de toegang, het gebied of de geldigheidsduur aan te passen. De volgende aanvraag gebruikt de nieuwe instellingen. Als je de toegang op **Uit** zet, eindigen ook alle logins. De AI moet dan opnieuw inloggen nadat je de toegang weer aanzet. Een sleutel werkt weer zodra de toegang opnieuw aanstaat.

Als er wordt gewacht op resultaten van zoeken op betekenis, of als de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat de antwoorden worden teruggegeven. Als je de toegang uitzet, worden de antwoorden niet meer met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

**Activiteit** toont elke aanvraag, ook geweigerde aanvragen. Met **Nu uitzetten** pauzeer je de AI: alle logins eindigen, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de geschiedenis.

**Activiteit** bewaart de details van elke aanvraag 90 dagen. Een korte regel per aanvraag blijft voor altijd staan, ook na **Verwijderen**: wanneer de aanvraag plaatsvond, welke koppeling is gebruikt, om wat voor aanvraag het ging, het resultaat en de toegang die de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als de AI al ergens was ingelogd, blijft die daar gekoppeld met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld was, verlopen was of minder rechten gaf. In dat geval eindigt die login. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Bij een AI die je 90 dagen niet hebt gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef die onder **Sleutel toevoegen** een naam, kies de toegang en de geldigheidsduur (standaard 1 jaar, of korter als je dat kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen, want die wordt maar één keer getoond. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt geregistreerd, ook geweigerde aanvragen. Een koppeling die is verlopen of uitstaat, wordt geweigerd totdat je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Een kopie van de gegevens geeft dus geen toegang.
