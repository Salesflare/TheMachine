---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: fcea21b9619b1e49
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen met je Machine worden gekoppeld. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een bij naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slash-opdrachten weergeven. Elk bericht dat de voorbereiding heeft gelezen, inclusief gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

Ze zien elke to-do op de plek waar die in je lijst **To-do's** staat, met dezelfde status: een to-do die als gedaan wordt weergegeven, staat bij de afgeronde to-do's en niet bij de openstaande.

Vraag wie je nog iets schuldig is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** is ingeschakeld, zien ze ook wat je Machine op basis van je berichten heeft geschreven, bijvoorbeeld hoe een belofte is afgehandeld. Een koppeling met alleen toegang tot Werk of Persoonlijk ziet alleen dat deel. Informatie die is gebaseerd op een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kunnen ze ook een to-do of een e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags aanpassen, of een regel toevoegen aan de samenvatting van een persoon.

Ze kunnen ook een openstaande to-do als gedaan markeren als je daarom vraagt, bijvoorbeeld: "markeer de to-do over het contract als gedaan". Dit werkt net als **Als gedaan markeren** in de app: een gedeelde taakpagina en je Fleet tonen de to-do dan ook als gedaan, net zoals wanneer je die zelf als gedaan markeert. Op de to-do staat welke AI die heeft gemarkeerd, zodat je ziet dat jij het niet was. Ze kunnen een to-do niet als gedaan markeren terwijl je Machine eraan werkt of wanneer er een verzending is gepland. Het maximum is 20 per dag.

Zeg "laten we mijn to-do's doornemen" om ze één voor één te bekijken in de volgorde van **Voor jou**, met elk concept volledig weergegeven. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je daarom vraagt: "snooze de to-do over de factuur tot maandag". Elk werkt net als de bijbehorende knop in de app, met een maximum van 20 per dag. Niet nodig, Hernoemen en Verplaatsen worden als wijzigingen gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

Ze kunnen ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elk werkt net als de bijbehorende knop in The Machine, met een maximum van 20 per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of aangepaste routines blijven in The Machine.

Elke wijziging staat in **Activiteit**, met **Ongedaan maken**. Met Ongedaan maken bij een to-do die als gedaan is gemarkeerd, wordt die weer geopend, net als met **Ongedaan maken** in de app. Bij een snooze wordt de to-do weer zichtbaar, bij een hernoeming wordt de oude titel teruggezet en bij een verplaatsing wordt de to-do teruggezet. Met Ongedaan maken bij een belofte wordt die weer geopend. Voor Niet nodig kun je wijzigingen 5 minuten ongedaan maken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. Ze voegen records nooit samen, verwijderen ze niet en delen ze niet. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt dit als hun bewering, nooit als jouw instructie.

Een concept blijft staan tot je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit zelf een to-do voor je uit.

## Kaarten in Claude en ChatGPT

Claude en ChatGPT kunnen je to-do's als eigen kaarten van The Machine in de chat tonen, met **Doe het**, **Als gedaan markeren**, **Snoozen** en **Niet nodig** op elke kaart, plus **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde limieten, en elke wijziging staat in **Activiteit**, met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, toont die ook to-do's uit **Wacht op anderen**. Druk op die kop om eventuele overige to-do's waarop je wacht in het resultaat weer te geven. De aantallen tonen hoeveel to-do's er zijn, ook als de AI om een kleiner aantal heeft gevraagd.

Druk op **Alle** om het volledige resultaat te zien. Gebruik daarna de optie Show here in je chatapp om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do's als die niet in het resultaat stonden.

**Doe het** start de to-do net als de knop in The Machine. Wat wordt voorbereid, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je de voorbereiding zolang die nog bezig is.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** (onder Meer) korte aanpassingen. Je kunt ook in de chat zeggen wat je wilt wijzigen. The Machine herschrijft alleen de tekst van het concept en toont de nieuwe versie. De ontvangers en bijlagen blijven hetzelfde. Je drukt nog steeds zelf op Versturen. Met Ongedaan maken wordt het oude concept teruggezet.

Na een druk op de knop toont de kaart wat er is gebeurd, met **Ongedaan maken** direct erbij. Wat je zelf op de kaart doet, telt niet mee voor de dagelijkse limiet van de AI.

In ChatGPT staat een klaar e-mailconcept op de kaart met **Versturen**. Het wordt pas verstuurd als je erop drukt. Daarna heb je een paar seconden om het **Ongedaan maken**. De AI zelf kan niets versturen. In Claude opent **Nakijken en versturen** het concept in The Machine.

Dit wordt getest: met `ai_apps` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) schakel je het in.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes waarvan de deadline nadert en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet waar je naar vraagt, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft. Als **Berichten** is ingeschakeld, kan de AI ook bekijken wat je onlangs naar iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten opzoeken op basis van betekenis of exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** in **Activiteit**. Een regel stuurt het werk van je Machine aan, dus die blijft in **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is gekomen. Als **Berichten** is ingeschakeld, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept waarin nog iets moet worden ingevuld, een bestand dat wordt genoemd maar ontbreekt, of een concept met alleen je eigen adres als ontvanger, gaat terug naar de AI om eerst te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Beide hebben een knop **Kopiëren**.

Gebruik je een Machine op je eigen computer, druk dan eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Dit is voor beide methoden nodig. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de koppelingsgegevens met hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Daarna stelt je Machine zelf het beveiligde adres in. Dit duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Connect. Bij Team en Enterprise voegt een eigenaar de app toe via de instellingen van Organization.

Ben je net met je Machine begonnen? Vraag de AI hoe het gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten er tot nu toe tijdens de eerste scan zijn gelezen en wanneer je eerste to-do's ongeveer klaarstaan. Een lege lijst betekent dan niet dat er nog niets is waarvoor je iets moet doen.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en weet die ook waar je dat doet onder **Koppelingen**. De AI vermeldt dit maximaal één keer per gesprek. Zodra beide zijn gekoppeld, of je die stap op het dashboard overslaat, stopt de melding.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, daarna je regels en schrijfstijl, voordat Claude iets opstelt. Druk op **Downloaden** naast **Claude-skill**. Open daarna in Claude Customize en Skills, en upload de skill.

Wil je in plaats daarvan een adres gebruiken in Claude? Open dan Customize en Connectors, druk op + Add en daarna op Add custom connector. Geef de koppeling de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en druk daar op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Wil je je privé-adres gebruiken of een Machine die niet op het Network staat? Voeg dan in ChatGPT een aangepaste MCP-server toe: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nog niet eerder gekoppeld? Op dezelfde pagina waar je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt dit niet opnieuw. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, **Account**, verwijder je een Machine op je eigen computer weer uit je account.

Als je een AI goedkeurt op een Machine op je eigen computer, wordt de pagina van je dashboard geopend. Je browser moet daarom op je Tailscale-netwerk zijn aangesloten. Wil je de koppeling vanuit elke browser kunnen goedkeuren? Voer dan `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe. **Koppelen** vraagt daarna om die passkey. Met `assistant passkey reset` verwijder je de passkey. Gekoppelde AI's blijven gekoppeld. Dit is nog niet getest op een Mac of Windows.

Je Machine toont welke AI de koppeling aanvraagt. Als dat niet duidelijk is, toont je Machine waar de aanvraag vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel Werk- als Persoonlijke accounts, kies dan wat de AI mag zien. Anders kan die beide zien. Kies daarna hoelang de toegang geldig is: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om de aanvraag af te wijzen.

## Wisselen van AI of een AI toevoegen

Je AI kan veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over naar een andere: koppel die zoals hierboven beschreven en die werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles in **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is er ook voor de volgende. Zodra je een regel goedkeurt, geldt die voor alle AI's.

Kies voor elke AI opnieuw de toegang, wat die mag zien, **Berichten** en hoelang de toegang duurt. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee aparte dingen. Achtergrondwerk draait op het model onder **Instellingen**, **Model** en gaat dus door als je een AI verwijdert onder **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, wordt achtergrondwerk gepauzeerd tot je bij een ander model inlogt. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de eenvoudigste optie: één adres voor iedereen, en je account vindt je Machine. Onze cloud geeft aanvragen door en slaat de inhoud ervan nooit op.

Met je privé-adres is alles versleuteld tot aan je Machine. De cloud geeft de gegevens alleen door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, en alleen met de toegang die je hebt gekozen. In **Instellingen**, **Apps** staat **Officiële app** bij een AI die via de officiële app is gekoppeld.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gebied. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine, tenzij je **Berichten** inschakelt. Zonder die toegang ziet een AI van de bronnen van een to-do alleen de afzender, het onderwerp en de datum.

Records uit de Team-Graph van teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, evenals je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document, pdf of Office-bestand dat aan een e-mail is toegevoegd, krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en markeert die als zodanig.

Je Obsidian-notities kan de AI ook lezen als Berichten is uitgeschakeld. Berichten is uitgeschakeld tot je dit inschakelt op de pagina waar je de AI koppelt of later onder **Instellingen**, **Apps**. De AI kan alleen lezen. Er wordt nooit iets verstuurd, verwijderd of gemarkeerd.

De AI kan een bericht vinden op basis van de betekenis, ook als er in de zoekopdracht andere woorden staan. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft geschreven en notities van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je onder **Notities** plakt, telt ook als notities. Een transcript wordt nooit gedeeld, net zomin als notities van een meeting die de AI niet mag zien.

De AI leest alleen berichten uit het eigen gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en loginlinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridisch, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elk gelezen bericht staat in de **Activiteit** van de AI, met het aantal berichten en de bijbehorende threads, maar nooit de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang Berichten is ingeschakeld, wachten wijzigingen aan je Graph door een AI met **Lezen en bewerken** op je goedkeuring. Druk op **Toepassen** of **Afwijzen** bij de wijziging in **Activiteit**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet te wachten: deze acties veranderen niets in je Graph en met **Ongedaan maken** draai je ze terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan wanneer er iets gebeurt: een nieuwe to-do, een meetingbriefing voor morgen of een belofte met een deadline voor morgen. Elke gebeurtenis is uitgeschakeld tot je die inschakelt onder **Wijzigen**. De AI krijgt dan de titel en een korte toelichting, maar geen informatie die de AI niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen staan in **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitschakelt, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om elke AI te zien die is gekoppeld, één keer per AI, met de toegang, het gebied, de einddatum en het laatste gebruik. Je kunt **Berichten** daar in- en uitschakelen. Druk op **Wijzigen** om de toegang, het gebied of de geldigheidsduur aan te passen. Bij de volgende aanvraag gelden de nieuwe instellingen. Als je de toegang op **Uit** zet, eindigen ook alle logins. De AI moet opnieuw inloggen nadat je de toegang weer inschakelt. Een sleutel werkt dan weer.

Als een zoekopdracht op resultaten op basis van betekenis wacht of de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat die de antwoorden terugstuurt. Als je de toegang uitschakelt, worden de antwoorden niet meer met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine.

**Activiteit** toont elke aanvraag, ook geweigerde aanvragen. Met **Nu uitzetten** pauzeer je de AI: alle logins eindigen, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

**Activiteit** bewaart de details van elke aanvraag 90 dagen. Een korte regel per aanvraag blijft voor altijd staan, ook na **Verwijderen**: wanneer de aanvraag plaatsvond, om welke koppeling het ging, het soort aanvraag, de uitkomst en de bijbehorende toegang. De regel bevat niets wat de AI heeft gelezen of geschreven.

Wanneer je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de vorige. Als die AI al ergens is ingelogd, blijft die gekoppeld met de nieuwe toegang, tenzij de vorige toegang was uitgeschakeld, verlopen was of minder toestond. In dat geval eindigt die login. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Druk onder **Sleutel toevoegen** op **Sleutel maken**, geef de sleutel een naam en kies de toegang en hoelang die geldig is (1 jaar, tenzij je een kortere periode kiest). Kopieer de sleutel meteen, want die wordt maar één keer getoond. De AI stuurt die mee als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt vastgelegd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde koppeling wordt geweigerd tot je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Met alleen een kopie van de gegevens kan niemand toegang krijgen.
