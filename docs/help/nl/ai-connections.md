---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do's toevoegen, snoozen of als gedaan markeren en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: a1e8c5eb4103f9f8
---
## Wat een andere AI kan doen

Claude, ChatGPT, Cursor, Codex, GBrain en andere AI's kunnen koppelen met je Machine. Ze kunnen je to-do's, beloftes, teambriefings, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of er een bij naam te gebruiken. Apps met ondersteuning voor MCP-prompts kunnen ze ook als slashcommando's tonen. Alle berichten die voor de voorbereiding zijn gelezen, inclusief verwante berichten, moeten binnen de Werk- of Persoonlijk-toegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

De AI ziet elke to-do die in je lijst **To-do's** staat, met dezelfde status: een to-do die afgerond lijkt, staat bij de afgeronde to-do's en niet bij de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** aanstaat, ziet de AI ook wat je Machine uit je berichten heeft afgeleid, zoals hoe een belofte is afgehandeld. Een koppeling met alleen Werk- of Persoonlijk-toegang ziet alleen dat deel. Informatie die op een bericht is gebaseerd dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kan de AI ook een to-do of e-mailconcept toevoegen en je Graph aanpassen: een feit opslaan, gegevens, velden en tags corrigeren of een regel aan de samenvatting van iemand toevoegen.

Als je daarom vraagt, kan de AI ook een openstaande to-do als gedaan markeren, bijvoorbeeld: "markeer die over het contract als gedaan". Dat werkt net als **Als gedaan markeren** in de app: op een gedeelde taakpagina en in je Fleet staat de to-do dan ook als gedaan, net als wanneer je die zelf als gedaan markeert. Bij de to-do staat welke AI hem heeft gemarkeerd, zodat je ziet dat jij het niet was. De AI kan een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een geplande verzending aan gekoppeld is. Er geldt een maximum van 20 per dag.

Zeg "laten we mijn to-do's doornemen" om ze een voor een af te handelen, te beginnen met de dringendste en het volledige concept erbij. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je daarom vraagt. Bijvoorbeeld: "snooze de factuur tot maandag". Elk werkt net als de bijbehorende knop in de app, met een maximum van 20 per dag. Niet nodig, Hernoemen en Verplaatsen worden als wijzigingen gemarkeerd, zodat je AI-app eerst om bevestiging kan vragen.

De AI kan ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Dit werkt telkens net als de bijbehorende knop in The Machine, met een maximum van 20 per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging staat bij **Activiteit**, met **Ongedaan maken**. Als je een als gedaan gemarkeerde to-do ongedaan maakt, wordt die weer geopend, net als met **Ongedaan maken** in de app. Als je snoozen ongedaan maakt, komt de to-do terug. Als je hernoemen ongedaan maakt, krijgt de to-do de oude titel terug. Als je verplaatsen ongedaan maakt, wordt de to-do teruggezet. Als je een belofte ongedaan maakt, wordt die weer geopend. Voor Niet nodig kun je 5 minuten lang op Ongedaan maken drukken, net als in de app.

Net als in de app maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. AI's voegen gegevens nooit samen, verwijderen ze nooit en delen ze nooit. Wat ze opslaan, wordt gemarkeerd als **AI:** met hun naam. Je Machine behandelt dit als een bewering van de AI, nooit als een opdracht van jou.

Een concept blijft staan tot je het zelf leest en op Versturen drukt. Een gekoppelde AI verstuurt nooit een bericht en voert nooit een to-do voor je uit.

## Kaarten in Claude en ChatGPT

Claude en ChatGPT kunnen je to-do's als kaarten van The Machine in de chat tonen. Op elke kaart staan **Doe het**, **Als gedaan markeren**, **Snoozen**, **Niet nodig** en **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde limieten, en elke wijziging staat bij **Activiteit**, met **Ongedaan maken**.

**Doe het** start de to-do net als de knop in The Machine. Wat de AI voorbereidt, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je de taak zolang die nog wordt uitgevoerd.

We testen deze functie: met `ai_apps` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) zet je hem aan.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan die een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken in **Leren** en lezen hoe je in elk kanaal schrijft.

De AI kan regels en feiten op betekenis of exacte woorden opzoeken, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** bij **Activiteit**. Een regel stuurt het werk van je Machine aan en blijft daarom bij **Leren** staan tot je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook navragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat eruit is voortgekomen. Als **Berichten** aanstaat, kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog ingevuld moet worden, een bestand dat wordt genoemd maar ontbreekt, of alleen je eigen adres erin, wordt teruggestuurd naar de AI om eerst aan te passen. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine** staan **Toevoegen in ChatGPT** en **Toevoegen in Claude**. Onder **Of voeg hem toe met een adres** staan het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`. Bij beide staat **Kopiëren**.

Gebruik je een Machine op je eigen computer, druk dan eerst op **Instellen** onder **Je adres ophalen**. Er wordt een pagina in je account geopend: controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Dit is voor beide manieren nodig. In een terminal doet `assistant pair` hetzelfde.

Als je account versie 2 van het koppelingsprotocol ondersteunt, stuurt die je Machine de koppelingsgegevens met hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna zelf het beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de Claude-directory](https://claude.ai/directory/the-machine) en druk op Connect. Bij Team en Enterprise voegt een eigenaar de app toe via de instellingen van de organisatie.

Ben je net met je Machine begonnen? Vraag de AI hoe het ermee gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste scan tot nu toe heeft gelezen en wanneer je eerste to-do's ongeveer klaarstaan. Een lege lijst betekent op dat moment niet dat er nog niets is dat je aandacht nodig heeft.

De skill van The Machine vertelt Claude wanneer je Machine moet worden gebruikt: eerst de briefing, en je regels en schrijfstijl voordat de AI iets opstelt. Druk naast **Claude-skill** op **Downloaden**. Open daarna in Claude Customize, Skills en upload de skill.

Wil je in plaats daarvan een adres gebruiken in Claude? Open dan Customize, Connectors, druk op + Add en daarna op Add custom connector. Geef de koppeling de naam The Machine, plak het adres, druk op Continue en daarna op Add.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. Bij Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik voor je privé-adres of voor een Machine die niet op het Network staat liever een aangepaste MCP-server in ChatGPT: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Geef de server de naam The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je The Machine-account. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nog niet eerder gedaan? Op dezelfde pagina waar je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt dit daarna niet opnieuw. Met het privé-adres maakt de AI rechtstreeks verbinding met je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen**, onderaan **Instellingen** en **Account**, haal je een Machine op je eigen computer weer uit je account.

Je Machine laat zien welke AI de verbinding aanvraagt. Als hij dat niet kan bepalen, laat hij zien waar het verzoek vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel Werk- als Persoonlijke accounts, kies dan wat de AI mag zien. Kies daarna hoelang de toegang duurt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om de aanvraag zonder toegang terug te sturen.

## Van AI wisselen of een AI toevoegen

Je kunt van AI wisselen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over op een andere: koppel die zoals hierboven beschreven en de AI werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles bij **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is beschikbaar voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Kies voor elke AI opnieuw de toegangsrechten, wat de AI mag zien, **Berichten** en hoelang de toegang duurt. Een nieuwe AI neemt deze instellingen nooit over van een andere. De eerste briefing van een nieuwe AI kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee aparte dingen. Achtergrondtaken draaien op het model onder **Instellingen** en **Model**. Ze lopen dus door als je een AI verwijdert onder **Instellingen** en **Apps**. Als je het abonnement voor dat model opzegt, worden achtergrondtaken gepauzeerd tot je inlogt bij een ander model. Bekijk [Model](model.md).

## Officiële app of privé-adres

De officiële app is de eenvoudigste manier: iedereen gebruikt hetzelfde adres en je account vindt je Machine. Onze cloud stuurt aanvragen door en slaat nooit op wat erin staat.

Met je privé-adres wordt alles volledig versleuteld naar je Machine gestuurd. De cloud stuurt het alleen door en kan het niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de pagina hebt goedgekeurd, krijgt toegang, en alleen met de rechten die je hebt gekozen. Een AI die via de officiële app is gekoppeld, staat in **Instellingen** en **Apps** vermeld als **Officiële app**.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gebied. Werk omvat de to-do's en beloftes van je werkaccounts, werkcontacten, bedrijven, projecten en de teambriefing van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine, tenzij je **Berichten** aanzet. Zonder die instelling ziet een AI alleen de afzender, het onderwerp en de datum van de bronnen van een to-do.

Gegevens uit de Team-Graph van teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, plus de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Voor een document of een pdf- of Office-bestand in een e-mailbijlage krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten en herkent die als zodanig.

De AI kan je Obsidian-notities ook lezen als Berichten uitstaat. Berichten staat uit tot je het aanzet op de pagina waar je de AI koppelt of later onder **Instellingen** en **Apps**. De AI kan alleen lezen: hij verstuurt, verwijdert of markeert nooit iets.

De AI kan een bericht vinden op basis van de betekenis, ook als de zoekopdracht andere woorden gebruikt. Als zoeken op betekenis niet beschikbaar is of te lang duurt, zoekt de AI op trefwoorden.

De AI leest alleen berichten binnen het eigen gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die gekoppeld zijn aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft beoordeeld (deals, HR, juridisch, gezondheid en geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document, of een document dat niet meer met je wordt gedeeld, is ook niet meer beschikbaar.

Elke leesactie staat bij **Activiteit**, met het aantal berichten en de threads, maar nooit de tekst zelf. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang Berichten aanstaat, wachten wijzigingen aan je Graph door een AI met **Lezen en bewerken** op je goedkeuring. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren wacht niet op goedkeuring: dit wijzigt niets in je Graph en **Ongedaan maken** draait de wijziging terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT vanzelf aan de slag gaan als er iets gebeurt: er komt een nieuwe to-do bij, er staat een meetingbriefing voor morgen klaar of er loopt morgen een belofte af. Elke gebeurtenis staat uit tot je die aanzet via **Wijzigen**. De AI krijgt dan de titel en een korte toelichting, en niets wat de AI niet al kon lezen. De AI krijgt nooit informatie van vóór de gebeurtenis.

De AI kan nog steeds niets versturen. Wijzigingen staan bij **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen** en **Apps** om elke AI die een keer is gekoppeld te bekijken, met de toegangsrechten, het gebied, de einddatum en het laatste gebruik. Je kunt **Berichten** daar meteen aan- en uitzetten. Druk op **Wijzigen** om de toegangsrechten, het gebied of de duur aan te passen. De volgende aanvraag gebruikt de nieuwe instellingen. Zet je de toegang op **Uit**, dan worden ook alle inlogsessies beëindigd. De AI moet dus opnieuw inloggen als je de toegang weer aanzet. Een sleutel werkt daarna gewoon weer.

Als een zoekopdracht op resultaten op basis van betekenis wacht, of als de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat de antwoorden worden teruggestuurd. Als je de toegang uitzet, worden die antwoorden niet meer met je gegevens gedeeld. Beperk je de toegang, dan blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine.

**Activiteit** vermeldt elke aanvraag, ook geweigerde aanvragen. Met **Nu uitzetten** pauzeer je de AI: alle inlogsessies worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** haal je de AI en de geschiedenis weg.

**Activiteit** bewaart de details van elke aanvraag 90 dagen. Een korte regel per aanvraag blijft voor altijd staan, ook nadat je op **Verwijderen** hebt gedrukt: wanneer de aanvraag plaatsvond, om welke koppeling het ging, wat voor soort aanvraag het was, wat het resultaat was en welke toegangsrechten de AI had. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de vorige. Is die AI al ergens ingelogd, dan blijft die gekoppeld met de nieuwe toegangsrechten, tenzij de vorige toegang uit stond, verlopen was of minder toestond. In dat geval wordt die inlogsessie beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Als je een AI 90 dagen niet gebruikt, moet je opnieuw inloggen.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Druk onder **Sleutel toevoegen** op de knop, geef de sleutel een naam, kies de toegangsrechten en hoelang die geldig is (1 jaar, tenzij je een kortere periode kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen: je kunt hem maar één keer zien. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt vastgelegd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde koppeling wordt geweigerd tot je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke inlogsessie. Met een kopie van die gegevens krijg je dus nergens toegang toe.
