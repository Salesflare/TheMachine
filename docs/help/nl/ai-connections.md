---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 67d23bf627f3ad08
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen met je Machine koppelen. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een bij naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-opdrachten tonen. Alle berichten die de voorbereiding heeft gelezen, ook gerelateerde berichten, moeten binnen de Werk- of Privétoegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project met het label **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan is gemarkeerd, staat bij de afgeronde to-do's en niet bij de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattende regels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** is ingeschakeld, ziet de AI ook wat je Machine uit je berichten heeft gehaald, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Privétoegang ziet alleen dat deel. Informatie die berust op een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of een e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, iemand of een bedrijf toevoegen, gegevens, velden en tags aanpassen, of een regel aan de samenvatting van iemand toevoegen.

Als je erom vraagt, kan de AI ook een openstaande to-do als gedaan markeren, bijvoorbeeld met ‘markeer die van het contract als gedaan’. Dit werkt net als **Als gedaan markeren** in de app: ook op een gedeelde taakpagina en in je Fleet staat de to-do dan als gedaan, net zoals wanneer je hem zelf als gedaan markeert. Op de to-do staat welke AI hem heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren als je Machine eraan werkt of als er een verzending is gepland. Er geldt een maximum van 20 per dag.

Zeg ‘laten we mijn to-do's doornemen’ om ze één voor één te bekijken, te beginnen met de meest urgente en met het volledige concept erbij. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snooze**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Privé, als je erom vraagt, bijvoorbeeld: ‘snooze die van de factuur tot maandag’. Elk werkt net als de knop in de app, met een maximum van 20 per dag voor elke actie. Voor Niet nodig, Hernoemen en Verplaatsen wordt een wijziging vastgelegd, zodat je AI-app eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Dit werkt telkens net als de knop in The Machine, met een maximum van 20 per dag voor elke actie. Voor routines is een koppeling nodig die zowel Werk als Privé kan zien. Nieuwe of aangepaste routines blijven in The Machine.

Elke wijziging staat in **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Een snooze ongedaan maken haalt de snooze eraf, een hernoeming ongedaan maken zet de oude titel terug en een verplaatsing ongedaan maken zet de to-do terug op de vorige plek. Als je een belofte ongedaan maakt, wordt die weer geopend. Bij Niet nodig kun je een wijziging 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI voegt records nooit samen, verwijdert of deelt ze nooit. Wat de AI opslaat, krijgt het label **AI:** met de naam van de AI. Je Machine behandelt dit als een bewering van de AI, nooit als jouw opdracht.

Een concept blijft wachten tot je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit het werk voor een to-do voor je uit.

## Kaarten in Claude en ChatGPT

Claude en ChatGPT kunnen je to-do's als kaarten van The Machine in de chat tonen. Op elke kaart staan **Doe het**, **Als gedaan markeren**, **Snooze** en **Niet nodig**, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde beperkingen gelden en elke wijziging staat in **Activiteit**, met **Ongedaan maken**.

In de open lijst van de chat staan to-do's die The Machine als urgent heeft gemarkeerd bovenaan. De korte lijst toont alle urgente to-do's in het resultaat. Druk op **Alle** om de rest te zien. Gebruik daarna de optie ‘Hier weergeven’ van je chat-app om terug te gaan naar de korte lijst.

Met **Doe het** start je de to-do net als met de knop in The Machine. Wat de AI voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je het proces zolang het nog bezig is.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** onder Meer korte aanpassingen aan. Je kunt ook in de chat zeggen wat je wilt wijzigen. The Machine herschrijft alleen de tekst van het concept en toont de nieuwe versie. De ontvangers en bijlagen blijven hetzelfde, en je drukt nog steeds zelf op Versturen. Met Ongedaan maken herstel je het oude concept.

Na een druk op de knop laat de kaart zien wat er is gebeurd, met **Ongedaan maken** erbij. Wat je zelf op de kaart doet, telt niet mee voor de dagelijkse limiet van de AI.

In ChatGPT staat een klaargezet e-mailconcept op de kaart met **Versturen**. Het wordt alleen verstuurd als je erop drukt. Daarna kun je het nog een paar seconden **Ongedaan maken**. De AI zelf kan niets versturen. In Claude opent **Nakijken en versturen** het concept in The Machine.

Dit wordt momenteel getest: met `ai_apps` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) schakel je het in.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes die bijna verlopen en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je naar vraagt, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Als **Berichten** is ingeschakeld, kan de AI ook bekijken wat je onlangs aan iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten op betekenis of exacte woorden opzoeken, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat jullie in de chat afspreken. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan. Daarom blijft die in **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog moet worden ingevuld, een bestand waarnaar wordt verwezen maar dat ontbreekt, of alleen je eigen adres als ontvanger, gaat eerst terug naar de AI om te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen**, **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** vind je het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij beide staat **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine koppelt automatisch, zonder opnieuw op te starten. Dit is voor beide manieren nodig. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met een hybride post-kwantumsleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dit duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk daarna op Koppelen. Bij Team en Enterprise voegt een eigenaar de app toe via de organisatie-instellingen.

Ben je net met je Machine begonnen? Vraag de AI hoe het gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste scan tot nu toe heeft gelezen en wanneer je eerste to-do's ongeveer klaarstaan. Een lege lijst betekent dan niet dat er nog niets is waarvoor je iets moet doen.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en weet die waar je dat in **Koppelingen** kunt doen. De AI vermeldt dit hoogstens één keer per gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, houdt de AI ermee op.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, en je regels en schrijfstijl voordat de AI iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize, Skills en upload de skill.

Wil je in Claude liever een adres gebruiken? Open dan Customize, Connectors, druk op + Add en daarna op Add custom connector. Geef de koppeling de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk daarna op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

Via de officiële app bereik je een gehoste Machine. Ook een Machine op je eigen computer is bereikbaar zodra die een adres heeft.

Wil je je privé-adres gebruiken of een Machine die niet op de Network staat? Voeg dan in ChatGPT een eigen MCP-server toe: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet eigen MCP-servers toestaan.

Via de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nog geen account? Op dezelfde pagina waar je je Machine start, kies je wat Claude of ChatGPT mag doen. Daarna vraagt de AI hier niet opnieuw om. Met het privé-adres komt de AI rechtstreeks bij je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** verwijder je een Machine op je eigen computer weer van je account.

Op een Machine op je eigen computer opent het goedkeuren van een AI de pagina van je dashboard. De browser moet daarom verbinding hebben met je Tailscale-netwerk. Wil je vanuit elke browser goedkeuren? Voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe. Met **Koppelen** vraagt de app vervolgens om die passkey. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI's blijven gekoppeld. Dit is nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI de koppeling aanvraagt. Kan de app dat niet vaststellen, dan laat die zien waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel een Werk- als Privéaccount, kies dan wat de AI mag zien. Anders kan de AI beide zien. Kies daarna hoelang de toegang duurt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om de AI zonder toegang terug te sturen.

## Wisselen van AI of er een toevoegen

Je AI kan veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over op een andere: koppel die zoals hierboven beschreven en de AI werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Kies voor elke AI opnieuw de toegang, wat die mag zien, **Berichten** en hoelang de toegang duurt. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing van de nieuwe AI kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Achtergrondtaken draaien op het model onder **Instellingen**, **Model**. Die gaan dus door als je een AI verwijdert onder **Instellingen**, **Apps**. Annuleer je het abonnement dat dat model gebruikt, dan worden de achtergrondtaken gepauzeerd tot je inlogt bij een ander model. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de makkelijkste manier: iedereen gebruikt hetzelfde adres en je account vindt je Machine. Onze cloud stuurt verzoeken door en slaat nooit de inhoud ervan op.

Met je privé-adres wordt alles helemaal tot aan je Machine versleuteld. De cloud stuurt het alleen door en kan het niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. In **Instellingen**, **Apps** staat bij een AI die via de officiële app is gekoppeld **Officiële app**.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gebied. Werk omvat to-do's en beloftes van je werkaccounts, zakelijke contacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Privé omvat de rest. Berichtteksten blijven op je Machine, tenzij je **Berichten** inschakelt. Zonder die toegang ziet een AI van de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Records uit de Team Graph van teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, evenals je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document, of een pdf- of Office-bestand dat bij een e-mail is gevoegd, haalt de AI de delen op die antwoord geven op de vraag. De AI vermeldt de pagina, kop, cellen of dia waar die delen vandaan komen. Ook eerdere AI-resultaten worden gevonden en als zodanig gemarkeerd.

De AI kan je Obsidian-notities ook lezen als Berichten is uitgeschakeld. Berichten staat uit tot je het inschakelt, op de pagina waar je de koppeling maakt of later onder **Instellingen**, **Apps**. De AI kan alleen lezen. Berichten worden nooit verstuurd of verwijderd en nergens wordt iets als gelezen gemarkeerd.

De AI kan een bericht vinden op basis van de betekenis, ook als de zoekopdracht andere woorden gebruikt. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft geschreven en notities uit Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, geldt ook als notitie. Een transcript wordt nooit gedeeld, net zomin als notities van een meeting die de AI niet mag zien.

De AI leest alleen berichten uit het eigen gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project met het label **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridisch, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke leesactie staat in de **Activiteit** van de AI, met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang Berichten is ingeschakeld, wachten wijzigingen van een AI met **Lezen en bewerken** in je Graph op jouw goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet te wachten: dit verandert niets in je Graph en met **Ongedaan maken** draai je de actie terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan als er iets gebeurt, bijvoorbeeld wanneer er een nieuwe to-do is, er een meetingbriefing voor morgen klaarstaat of er morgen een belofte afloopt. Elke gebeurtenis staat uit tot je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar geen informatie die de AI niet al kon lezen. De AI krijgt nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen staan in **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om alle AI's te zien die ooit zijn gekoppeld, met hun toegang, gebied, einddatum en laatste gebruik. Je kunt **Berichten** daar meteen in- en uitschakelen. Druk op **Wijzigen** om de toegang, het gebied of de duur aan te passen. De volgende aanvraag gebruikt de nieuwe instellingen. Met toegang **Uit** beëindig je ook elke login. Zodra je de toegang weer inschakelt, moet de AI opnieuw inloggen. Een sleutel werkt weer zodra de toegang opnieuw is ingeschakeld.

Als een zoekopdracht op resultaten op basis van betekenis wacht of de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat die de antwoorden teruggeeft. Als je de toegang uitschakelt, kunnen die antwoorden je gegevens niet delen. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

**Activiteit** toont elke aanvraag, ook geweigerde aanvragen. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de geschiedenis.

**Activiteit** bewaart de details van elke aanvraag 90 dagen. Een korte regel per aanvraag blijft altijd staan, ook na **Verwijderen**: wanneer de aanvraag plaatsvond, welke koppeling het was, het soort aanvraag, het resultaat en de toegang die de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als je bij die AI al was ingelogd, blijft de AI gekoppeld met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld of verlopen was, of minder rechten gaf. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en hoelang die geldig is (1 jaar, tenzij je een kortere periode kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen: die wordt maar één keer getoond. De AI verstuurt die als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt vastgelegd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde koppeling wordt geweigerd tot je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Met een kopie van de gegevens kan dus niets worden geopend.
