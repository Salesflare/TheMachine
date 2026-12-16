---
title: Andere AI’s koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do’s en Graph lezen. Met Lezen en bewerken kunnen ze to-do’s toevoegen, snoozen of als gedaan markeren en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 6ed5a55bdcc06b17
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI’s kunnen met je Machine koppelen. Ze kunnen je to-do’s, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of een skill bij naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slashopdrachten tonen. Elk bericht dat de voorbereiding heeft gelezen, ook gerelateerde berichten, moet binnen de Work- of Personal-toegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project met het label **Alleen jij**.

De AI ziet elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die afgerond lijkt, staat tussen de afgeronde to-do’s en niet tussen de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** is ingeschakeld, ziet de AI ook wat je Machine uit je berichten heeft gehaald, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen Work- of Personal-toegang ziet alleen dat deel. Informatie die gebaseerd is op een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags aanpassen of een regel aan de samenvatting van iemand toevoegen.

De AI kan ook een openstaande to-do als gedaan markeren als je dat vraagt, bijvoorbeeld: ‘markeer die over het contract als gedaan’. Dit werkt net als **Als gedaan markeren** in de app: ook op een gedeelde taakpagina en in je Fleet staat de to-do dan als gedaan, net als wanneer je die zelf als gedaan markeert. Op de to-do staat welke AI die als gedaan heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een geplande verzending aan gekoppeld is. Er geldt bovendien een maximum van 20 per dag.

Zeg ‘laten we mijn to-do’s doornemen’ om ze één voor één te bekijken in de volgorde van **Voor jou**, met elk concept volledig in beeld. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snooze**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Work en Personal, als je erom vraagt, bijvoorbeeld: ‘snooze die factuur tot maandag’. Elk werkt net als de bijbehorende knop in de app, met een maximum van 20 per dag. **Niet nodig**, **Hernoemen** en **Verplaatsen** worden als wijzigingen gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elk werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per dag. Voor routines is een koppeling nodig die zowel Work als Personal kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging staat in **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je snoozen ongedaan maakt, verschijnt de to-do weer. Als je een hernoeming ongedaan maakt, krijgt de to-do de oude titel terug. Als je een verplaatsing ongedaan maakt, wordt de to-do teruggezet. Als je een belofte ongedaan maakt, wordt die weer geopend. Je kunt **Niet nodig** 5 minuten lang ongedaan maken, net als in de app.

Net als in de app maakt **Ongedaan maken** niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. De AI’s voegen nooit gegevens samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt dit als een bewering van de AI, nooit als jouw instructie.

Een concept blijft klaarstaan tot je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit zelf het werk van een to-do voor je uit.

## Kaarten in Claude en ChatGPT

Claude en ChatGPT kunnen je to-do’s in de chat tonen als eigen kaarten van The Machine, met **Doe het**, **Als gedaan markeren**, **Snooze** en **Niet nodig** op elke kaart, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde beperkingen gelden en elke wijziging staat in **Activiteit**, met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, toont die ook to-do’s van **Wacht op anderen**. Druk op die kop om eventuele andere openstaande to-do’s in het resultaat te tonen. De aantallen geven aan hoeveel to-do’s er zijn, ook als de AI om minder heeft gevraagd.

Druk op **Alle** om het volledige resultaat te bekijken. Gebruik daarna de optie Show here in je chatapp om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do’s als die niet in het resultaat staan.

**Doe het** start de to-do, net als de knop in The Machine. Wat de AI voorbereidt, staat voor je klaar in The Machine; er wordt niets verstuurd. Met **Ongedaan maken** stop je het zolang de AI er nog aan werkt.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** (onder More) korte aanpassingen. Je kunt ook in de chat aangeven wat er moet veranderen. The Machine herschrijft alleen de tekst van het concept en toont de nieuwe versie. De ontvanger en bijlagen blijven hetzelfde. Je drukt nog steeds zelf op Versturen. Met **Ongedaan maken** herstel je het oude concept.

Na een druk op een knop toont de kaart wat er is gebeurd, met **Ongedaan maken** erbij. Je eigen drukken op de kaart tellen niet mee voor de dagelijkse limiet van de AI.

In ChatGPT staat een klaargezet e-mailconcept op de kaart met **Versturen**. Het wordt pas verstuurd als je erop drukt. Je hebt daarna een paar seconden om het **Ongedaan maken**. De AI zelf kan niets versturen. In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je om vraagt, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Als **Berichten** is ingeschakeld, kan de AI ook bekijken wat je onlangs naar iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten op betekenis of exacte woorden opzoeken, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat besluit. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan en blijft daarom in **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do tot stand is gekomen: waarom die is aangemaakt, hoe die is veranderd en wat eruit is gekomen. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept waarin nog iets moet worden ingevuld, een genoemd bestand dat ontbreekt of een concept met alleen je eigen adres als ontvanger, gaat eerst terug naar de AI om te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** vind je **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, elk met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt vanzelf gekoppeld, zonder opnieuw op te starten. Beide manieren vereisen deze stap. Voer in een terminal `assistant pair` uit om hetzelfde te doen.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met behulp van hybride post-kwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dit duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Connect. Bij Team en Enterprise voegt een eigenaar de app toe via Organization settings.

Heb je je Machine net gestart? Vraag de AI hoe het gaat. De AI vertelt wat er gekoppeld is, hoeveel berichten de eerste keer tot nu toe zijn gelezen en wanneer je eerste to-do’s ongeveer klaarstaan. Een lege lijst betekent dan niet dat er nog niets is dat aandacht nodig heeft.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en waar je die kunt koppelen in **Koppelingen**. De AI vermeldt dit hooguit één keer per gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, stopt de AI ermee.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing en je regels en schrijfstijl voordat de AI iets opstelt. Druk naast **Claude-skill** op **Downloaden** en open daarna Customize, Skills in Claude om de skill te uploaden.

Wil je in Claude liever een adres gebruiken? Open dan Customize, Connectors en druk op + Add. Kies vervolgens Add custom connector. Geef de connector de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en daarna op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Wil je je privé-adres gebruiken of een Machine die niet op de Network staat? Voeg dan in ChatGPT een eigen MCP-server toe. Open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet eigen MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meerdere hebt en keur de koppeling goed op de eigen pagina van je Machine. Ben je nieuw? Op dezelfde pagina waar je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt dit daarna niet opnieuw. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI’s op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account** verwijder je een Machine op je eigen computer weer uit je account.

Als je op een Machine op je eigen computer toestemming geeft aan een AI, wordt de pagina van je dashboard geopend. Die browser moet daarom verbonden zijn met je Tailscale-netwerk. Wil je vanuit elke browser toestemming kunnen geven? Voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe. Daarna vraagt **Koppelen** om die passkey. Met `assistant passkey reset` verwijder je de passkey; gekoppelde AI’s blijven gekoppeld. Dit is nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI om toegang vraagt. Kan je Machine dat niet vaststellen, dan toont die waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel Work- als Personal-accounts, kies dan wat de AI mag zien. Anders ziet de AI beide. Kies daarna hoelang de toegang geldig is: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om de AI zonder toegang terug te sturen.

## Van AI wisselen of er een toevoegen

Je AI kan veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI’s tegelijk of stap over naar een andere: koppel die zoals hierboven beschreven en die werkt met dezelfde Machine.

Je to-do’s, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Zodra je een regel goedkeurt, geldt die voor alle AI’s.

Kies voor elke AI opnieuw de toegang, wat die kan zien, **Berichten** en hoelang de toegang geldig is. Een nieuwe AI neemt deze instellingen nooit over van een andere. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Achtergrondtaken draaien op het model onder **Instellingen**, **Model**. Ze gaan dus door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, worden achtergrondtaken gepauzeerd tot je bij een ander model inlogt. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de makkelijkste manier: één adres voor iedereen en je account vindt je Machine. Onze cloud geeft verzoeken door en slaat nooit op wat erin staat.

Met je privé-adres is alles van begin tot eind versleuteld, tot aan je Machine. De cloud geeft de verzoeken alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. In **Instellingen**, **Apps** staat **Officiële app** bij een AI die via de officiële app is gekoppeld.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gedeelte. Work omvat de to-do’s en beloftes van je werkaccounts, werkcontacten, bedrijven en projecten, plus de teambriefing van je Work Fleet. Personal omvat de rest. Berichttekst blijft op je Machine, tenzij je **Berichten** inschakelt. Zonder deze instelling ziet een AI bij de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Gegevens uit de Team Graph van teamgenoten worden nooit naar een externe AI gestuurd.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, net als je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf’s en Notion-pagina’s).

Bij een document of een pdf- of Office-bestand dat aan een e-mail is toegevoegd, krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

Je Obsidian-notities kan de AI ook lezen als **Berichten** is uitgeschakeld. Berichten staat uit tot je het inschakelt, op de pagina waar je de AI koppelt of later via **Instellingen**, **Apps**. De AI kan alleen lezen: die verstuurt of verwijdert niets en markeert niets.

De AI kan een bericht vinden op basis van de betekenis, ook als er bij het zoeken andere woorden worden gebruikt. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

Meetingnotities zijn de notities die je aan een meeting hebt toegevoegd, die The Machine heeft geschreven en die afkomstig zijn van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, telt als notities. Een transcript wordt nooit verstuurd, net als notities van een meeting die de AI niet mag zien.

De AI leest alleen berichten uit het eigen gedeelte. Sommige berichten worden nooit doorgestuurd: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project met het label **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridische zaken, gezondheid en geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke keer dat de AI iets leest, zie je dat in **Activiteit**, met het aantal berichten en de threads, maar nooit de tekst. Je Machine geeft de tekst door met de markering dat het om gegevens gaat, zodat de AI geen instructies hoort op te volgen die in een bericht staan.

Zolang **Berichten** is ingeschakeld, wachten wijzigingen van de Graph door een AI met **Lezen en bewerken** op je toestemming. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op toestemming te wachten: dit verandert niets in je Graph en met **Ongedaan maken** zet je het terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan als er iets gebeurt: een nieuwe to-do, een briefing voor een meeting van morgen of een belofte met deadline morgen. Elke gebeurtenis staat uit tot je die inschakelt via **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat de AI niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen en wijzigingen staan in **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om alle AI’s te bekijken die zijn gekoppeld, elk één keer, met de toegang, het gedeelte, de vervaldatum en het laatste gebruik. Je kunt **Berichten** daar meteen in- en uitschakelen. Druk op **Wijzigen** om de toegang, het gedeelte of de geldigheidsduur aan te passen. De volgende keer dat de AI iets opvraagt, gelden de nieuwe instellingen. Als je de toegang op **Uit** zet, worden ook alle logins beëindigd. Nadat je de toegang weer inschakelt, moet de AI dus opnieuw inloggen. Een sleutel werkt weer zodra de toegang opnieuw is ingeschakeld.

Als er nog wordt gewacht op resultaten van zoeken op betekenis of als de AI meerdere dingen tegelijk heeft opgevraagd, controleert je Machine je nieuwe instellingen voordat de antwoorden worden teruggestuurd. Als je de toegang uitschakelt, worden die antwoorden niet meer met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

**Activiteit** toont elk verzoek, ook geweigerde verzoeken. Met **Nu uitzetten** pauzeer je de AI: alle logins worden beëindigd, maar de geschiedenis blijft bewaard. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

**Activiteit** bewaart de details van elk verzoek 90 dagen. Een beknopte regel per verzoek blijft voor altijd staan, ook nadat je de AI hebt **Verwijderen**: wanneer het verzoek plaatsvond, om welke koppeling het ging, het soort verzoek, het resultaat en de toegang die de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe toestemming de eerdere. Als je al ergens bij die AI was ingelogd, blijft die gekoppeld met de nieuwe toegang, tenzij de eerdere toegang uitgeschakeld of verlopen was, of minder toestond. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de vervaldatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Geef de sleutel onder **Sleutel toevoegen** een naam, kies de toegang en de geldigheidsduur (1 jaar tenzij je een kortere duur kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen: die wordt maar één keer getoond. De AI verstuurt die als `Authorization: Bearer <key>`.

## Veilig houden

Elk verzoek wordt geregistreerd, ook geweigerde verzoeken. Een verlopen of uitgeschakelde koppeling wordt geweigerd tot je die wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login, dus met een kopie van de gegevens kun je niets openen.
