---
title: Andere AI's koppelen
area: connections
summary: Laat Claude, ChatGPT, Cursor, Codex of GBrain je to-do's en Graph lezen. Met Lezen en bewerken kunnen ze ook to-do's toevoegen, snoozen of als gedaan markeren, en wijzigingen aanbrengen die je ongedaan kunt maken.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, machine/fleet/pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: e7903a9f3a54d172
---
## Wat een andere AI kan doen

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain en andere AI's kunnen met je Machine worden gekoppeld. Ze kunnen je to-do's, beloftes, teambriefs, actieve skills en de mensen en bedrijven in je Graph lezen.

Vraag de AI om je [skills](skills.md) op te sommen of een skill bij naam te gebruiken. Apps die MCP-prompts ondersteunen, kunnen ze ook als slashopdrachten tonen. Elk bericht dat de voorbereiding heeft gelezen, inclusief gerelateerde berichten, moet binnen de Werk- of Persoonlijke toegang van de koppeling vallen.

Skills blijven op je Machine staan als ze uit notities komen of als hun bronnen privé zijn, ontbreken of niet zijn vastgelegd. Een antwoord is privé als de thread is gekoppeld aan een project voor **Alleen jij**.

Ze zien elke to-do op de lijst waar die op je **To-do's**-lijst staat, met dezelfde status: een to-do die als gedaan is gemarkeerd, staat bij de afgeronde to-do's en niet bij de openstaande.

Vraag wie je nog iets verschuldigd is, wat je hebt beloofd of wat er onlangs is afgehandeld. Vraag naar iemand en de AI ziet de feiten en samenvattingsregels die je hebt geschreven, plus de beloftes op de pagina van die persoon.

Als **Berichten** aanstaat, zien ze ook wat je Machine op basis van je berichten heeft geschreven, zoals hoe een belofte is afgehandeld. Een koppeling die alleen Werk of Persoonlijk mag zien, krijgt alleen dat deel te zien. Informatie op basis van een bericht dat je privé hebt gehouden, blijft buiten beeld.

Met **Lezen en bewerken** kunnen ze ook een to-do of e-mailconcept toevoegen en je Graph bijwerken: een feit opslaan, een persoon of bedrijf toevoegen, gegevens, velden en tags aanpassen, of een regel toevoegen aan de samenvatting van een persoon.

Als je erom vraagt, kunnen ze een openstaande to-do ook als gedaan markeren, bijvoorbeeld met "markeer die over het contract als gedaan". Dit werkt net als **Als gedaan markeren** in de app: ook een gedeelde taakpagina en je Fleet zien de to-do als gedaan, net als wanneer je hem zelf als gedaan markeert. Op de to-do staat welke AI hem heeft gemarkeerd, zodat je weet dat jij het niet was. Ze kunnen een to-do niet als gedaan markeren terwijl je Machine eraan werkt of als er een verzending is ingepland. Dit kan maximaal 20 keer per dag.

Zeg "laten we mijn to-do's doornemen" om ze een voor een te bekijken in de volgorde van **Voor jou**, met elk concept helemaal uitgeschreven. Jij bepaalt wat er met elke to-do gebeurt.

Hetzelfde geldt voor **Snoozen**, **Niet nodig**, **Hernoemen** en **Verplaatsen** tussen Werk en Persoonlijk, als je erom vraagt: "snooze de factuur tot maandag". Elk werkt net als de bijbehorende knop in de app, maximaal 20 keer per dag. Niet nodig, Hernoemen en Verplaatsen worden als wijzigingen gemarkeerd, zodat je AI-app je eerst om bevestiging kan vragen.

Ze kunnen ook een belofte als gedaan of niet nodig markeren, de datum ervan verplaatsen, een routine pauzeren of hervatten en de beschrijving van een project aanpassen. Elk werkt net als de bijbehorende knop in The Machine, maximaal 20 keer per dag. Voor routines is een koppeling nodig die zowel Werk als Persoonlijk kan zien. Nieuwe of gewijzigde routines blijven in The Machine.

Elke wijziging staat bij **Activiteit**, met **Ongedaan maken**. Als je het ongedaan maken kiest voor een to-do die als gedaan is gemarkeerd, wordt die weer geopend, net als met **Ongedaan maken** in de app. Bij een snooze wordt de to-do weer actief, bij een hernoeming wordt de oude titel teruggezet en bij een verplaatsing wordt de to-do teruggezet. Als je een belofte ongedaan maakt, wordt die weer geopend. Bij Niet nodig kun je een wijziging 5 minuten ongedaan maken, net als in de app.

Net als in de app, maakt Ongedaan maken niet ongedaan wat een gedeelde taakpagina of je Fleet al heeft gezien. Ze voegen records nooit samen, verwijderen ze nooit en delen ze nooit. Wat ze opslaan, wordt gemarkeerd met **AI:** en hun naam. Je Machine behandelt het als een bewering van de AI, nooit als een opdracht van jou.

Een concept wacht op jouw goedkeuring. Druk zelf op **Versturen** of geef één gekoppelde AI toestemming om een klaargezette e-mail te versturen wanneer je dat vraagt.

## Versturen als ik het zeg

Open in **Instellingen** bij **Apps** de optie **Wijzigen** voor de gekoppelde AI en zet **Versturen als ik het zeg** aan. Deze optie staat uit voor elke nieuwe en bestaande koppeling. Versturen vanuit een chat vereist ook **Lezen en bewerken** en **Berichten**.

Vraag de AI om de hele e-mail te tonen of voor te lezen, inclusief Van, Aan, onderwerp, bericht, handtekening en eventuele geciteerde reactie. Zeg daarna in dezelfde chat: “verstuur maar”. De AI moet die exacte versie in de afgelopen 30 minuten hebben gelezen. Als er iets verandert of de e-mail niet helemaal kan worden getoond, controleer die dan opnieuw of gebruik **Versturen** in The Machine.

Als je Machine die exacte e-mail al heeft beantwoord vanaf hetzelfde account en aan dezelfde ontvangers, kan de AI laten zien wanneer dat is gebeurd en een link naar de eerdere to-do tonen, als de AI die kan lezen. Je kunt nog steeds een vervolgbericht versturen.

De e-mail wacht minstens 30 seconden. Voordat het versturen begint, kun je de AI vragen dit ongedaan te maken of **Ongedaan maken** gebruiken bij Activiteit of in de chat van de to-do. Als je de AI geen toegang meer geeft om de e-mail te versturen, wordt die weer een concept zolang het versturen nog niet is begonnen. Elke koppeling kan maximaal vijf e-mails per uur klaarzetten om te versturen.

**Resultaten en vragen** bij Meldingen bepaalt waar je bericht krijgt over elke verzending. Een Telegram-melding bevat een link naar de to-do, waar je het versturen ongedaan kunt maken. Je kunt versturen inschakelen terwijl meldingen uitstaan. De AI kan controleren of de bezorging is bevestigd.

**Activiteit** toont de to-do, de AI en de woorden die de AI heeft gemeld. Die woorden blijven in Activiteit en in de volledige back-up staan. The Machine controleert niet zelf of die woorden van jou kwamen. Schakel dit dus alleen in voor een AI die je vertrouwt en die je instructies opvolgt.

## De vragen beantwoorden

Als een to-do een antwoord nodig heeft, vraag je AI wat er ontbreekt en geef je antwoord in dezelfde chat. Met **Lezen en bewerken** kan de AI je antwoorden doorgeven. The Machine pakt dan dezelfde to-do weer op. Als een vraag is veranderd, controleert je AI dat opnieuw. Met antwoorden wordt nooit iets goedgekeurd dat wordt verstuurd. Een privénotitie start het werk niet opnieuw.

## Context toevoegen of werk overdragen

Zeg bijvoorbeeld: “voeg deze link en mijn notities toe aan de to-do over de planning”. Met **Lezen en bewerken** kan de AI maximaal vijf privénotities per openstaande to-do opslaan, van maximaal 1.500 tekens per stuk, inclusief links. Je notitie verschijnt in de chat van de to-do met de naam van de AI. The Machine leest de notitie de volgende keer dat hij die to-do voorbereidt. Hij opent de links niet, start geen werk en wijzigt geen concept. Met **Ongedaan maken** bij **Activiteit** kun je de notitie terugdraaien.

Vraag om een schermafbeelding of bestand bij de notitie op te slaan. Als de AI het bestand niet kan doorgeven, volg je de link en kies je **Meer acties** → **Privébestand toevoegen** in de chat van de to-do. Kies één afbeelding van maximaal 5 MB of een pdf-, tekst- of Office-bestand van maximaal 10 MB. Elke upload gebruikt één notitie.

Tik op de afbeelding om een voorbeeld te bekijken of op de bestandsnaam om het bestand te downloaden. **Bestand verwijderen** laat de tekst van de notitie staan. The Machine kan het bestand lezen als dat helpt bij deze to-do. Privébestanden worden niet meegestuurd met e-mail.

Een AI-koppeling kan de notities lezen die hij heeft opgeslagen zolang hij de to-do nog kan zien. Om notities van andere koppelingen te lezen, heeft de AI toegang tot zowel Werk als Persoonlijk nodig, met **Berichten** ingeschakeld. Anders ziet de AI alleen hoeveel andere notities er zijn en een link naar de to-do.

Zeg bijvoorbeeld: “draag de to-do over de planning over aan Codex” of vraag om Claude Code. Met **Lezen en bewerken** gebruikt de AI dezelfde briefing en runner als **Overdragen** in de to-do. Je kunt instructies toevoegen. Als een taak een vraag stelt en verder kan, kun je de AI je antwoord geven. Als een taak niet kan starten of geen antwoord kan verwerken, verwijst de AI je naar de to-do of naar Instellingen.

Vraag “wat is er met deze to-do gebeurd?” om te controleren of een programmeertaak loopt, hoe de laatste voorbereiding is gegaan of een stap of verzending is gelukt. De AI kan recente resultaten van The Machine lezen. Ruwe logboeken en invoer voor tools zijn niet zichtbaar. De AI kan je naar de to-do verwijzen voor details die hij niet kan lezen.

Een AI krijgt alleen een rechtstreekse link naar een programmeertaak als hij al het bronmateriaal van de to-do kan lezen. De AI kan nog steeds een link naar de to-do zelf geven.

## Kaarten in Claude en ChatGPT

Een to-do die op de AI-service wacht, toont hier hetzelfde wachtbericht als in The Machine.

Claude en ChatGPT kunnen je to-do's als kaarten van The Machine in de chat tonen. Elke kaart heeft **Doe het**, **Als gedaan markeren**, **Snoozen**, **Niet nodig** en **Openen in The Machine**. Een knop doet hetzelfde als wanneer je het aan de AI vraagt: dezelfde beperkingen, en elke wijziging staat bij **Activiteit**, met **Ongedaan maken**.

De korte lijst toont eerst **Voor jou**. Als er ruimte is, staan er ook to-do's uit **Wacht op anderen** in. Druk op die kop om de overige wachtende to-do's in het resultaat te tonen. De aantallen laten zien hoeveel to-do's er zijn, ook als de AI om minder to-do's heeft gevraagd.

Druk op **Alle** om het volledige resultaat te bekijken. Gebruik daarna de optie 'Hier weergeven' in je chatapp om terug te gaan naar de korte lijst. Vraag de AI om **Later**, **Gedaan** of meer to-do's als die niet in het resultaat staan.

**Doe het** start de to-do, net als de knop in The Machine. Wat wordt voorbereid, staat voor je klaar in The Machine. Er wordt niets verstuurd. Met Ongedaan maken stop je het zolang er nog aan wordt gewerkt.

Bij een klaargezet e-mailconcept biedt **Wijzigingen vragen** (onder Meer) korte wijzigingsopties. Je kunt ook in de chat zeggen wat er moet veranderen. The Machine behoudt de ontvangers en bijlagen. Als de beschrijving van de to-do niet meer bij het concept past, wordt die ook bijgewerkt. Met Ongedaan maken zet je beide terug.

Het e-mailconcept behoudt de afsluiting en je voornaam. Je ingestelde handtekening wordt apart toegevoegd wanneer de e-mail wordt verstuurd. Als je de exacte tekst opgeeft, behoudt The Machine die precies zoals je hem hebt geschreven. Lees het nieuwe concept opnieuw door voordat je het goedkeurt.

Na **Doe het**, **Als gedaan markeren**, **Snoozen** of **Niet nodig** ga je terug naar de lijst als je de to-do daar hebt geopend. Als je één to-do hebt geopend, blijft die open en zie je de huidige status. **Ongedaan maken** is beschikbaar als dat kan. De kaart controleert op wijzigingen wanneer je een to-do opent of teruggaat naar de chat.

Druk in ChatGPT bij een klaargezette e-mail op **Versturen**. Als je vanuit een lijst kwam, ga je terug naar die lijst. **Ongedaan maken** verschijnt zodra The Machine bevestigt dat de e-mail 10 seconden wordt tegengehouden. Als de reactie niet aankomt, controleert de to-do of je het versturen nog ongedaan kunt maken.

Het concept krijgt pas de status **Verstuurd** als de verzending is bevestigd. Een verzending kan een to-do open laten staan. Een to-do als gedaan markeren verstuurt het concept niet. Een nieuw concept bij dezelfde to-do heeft een eigen status. Als de bevestiging langer duurt, gebruik je **Opnieuw controleren**. De kaart toont de reden van een mislukte verzending alleen bij de koppeling waarmee de e-mail is verstuurd.

In Claude opent **Nakijken en versturen** het concept in The Machine.

## Wat de AI van je leert

Wanneer een chat begint, krijgt de AI een korte briefing: wie je bent, je belangrijkste regels, beloftes met een naderende deadline en wat er sinds het vorige bezoek is veranderd. Zodra de AI weet wat je hebt gevraagd, kan hij een briefing over alleen dat onderwerp ophalen. De AI kan ook relevante regels en feiten opzoeken bij **Leren** en lezen hoe je in elk kanaal schrijft. Met **Berichten** ingeschakeld kan de AI ook bekijken wat je onlangs naar iemand hebt geschreven, zodat een concept aan die persoon klinkt als jij.

De AI kan regels en feiten opzoeken op basis van betekenis of exacte woorden, ook korte termen en jaartallen.

Met **Lezen en bewerken** kan de AI opslaan wat je in de chat afspreekt. Een feit wordt meteen opgeslagen, met **Ongedaan maken** bij **Activiteit**. Een regel stuurt het werk van je Machine aan en blijft daarom bij **Leren** staan totdat je op **Goedkeuren** of **Afwijzen** drukt. De regel verandert nooit hoe je schrijft.

De AI kan ook vragen hoe een to-do is ontstaan: waarom die is gemaakt, hoe die is veranderd en wat het resultaat was. Met **Berichten** ingeschakeld kan de AI vragen waarom een bericht niet tot een to-do heeft geleid. Wat je privé hebt gehouden, blijft buiten beeld.

Een concept met iets dat nog moet worden ingevuld, een genoemd bestand dat ontbreekt of alleen je eigen adres als ontvanger gaat eerst terug naar de AI om te worden aangepast. Als een AI twee keer achter elkaar om dezelfde to-do of hetzelfde concept vraagt, krijg je er maar één.

## Een AI koppelen

Open **Instellingen** en **Apps**. Onder **De apps van The Machine**, bij **Gebruik The Machine in je AI**, staan **Toevoegen in ChatGPT**, **Toevoegen in Claude** en **Toevoegen in Le Chat**. Onder **Of voeg hem toe met een adres** vind je het ene adres van de officiële app voor elke Machine, `https://mcp.themachine.computer/mcp`, en **Je adres**, `https://<your name>.mcp.themachine.computer/mcp`, allebei met **Kopiëren**.

Druk op een Machine op je eigen computer eerst op **Instellen** onder **Je adres ophalen**. Er opent een pagina in je account. Controleer of daar dezelfde code staat, bevestig en kies een naam. Je Machine wordt automatisch gekoppeld, zonder opnieuw opstarten. Beide manieren vereisen dit. In een terminal doet `assistant pair` hetzelfde.

Als het account versie 2 van het koppelingsprotocol ondersteunt, stuurt het je Machine de inloggegevens voor de koppeling met behulp van hybride postkwantum-sleuteluitwisseling (X25519 + ML-KEM-768). Koppelen werkt ook met accounts die versie 1 gebruiken.

Je Machine stelt daarna automatisch zijn beveiligde adres in. Dat duurt een paar minuten.

Druk voor Claude op **Toevoegen in Claude** of open [The Machine in de directory van Claude](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), druk op Add en koppel The Machine onder Connectors. In Team en Enterprise voegt een eigenaar de app toe via Organization settings.

Druk voor Le Chat op **Toevoegen in Le Chat**. Het adres van de officiële app wordt gekopieerd en de Connectors van Le Chat worden geopend. Druk op New connector en daarna op Add custom connector. Plak het adres bij Server, noem de app The Machine en druk op Add connector. Le Chat vraagt je daarna om in te loggen.

Met Toevoegen in Claude worden de skills van The Machine ook toegevoegd. Die vertellen Claude wanneer hij je Machine moet gebruiken: eerst de briefing, daarna je regels en schrijfstijl, voordat Claude iets opstelt.

Net je Machine gestart? Vraag de AI hoe het gaat. De AI vertelt wat er is gekoppeld, hoeveel berichten de eerste controle tot nu toe heeft gelezen en ongeveer wanneer je eerste to-do's klaarstaan. Een lege lijst betekent dus niet dat je nog nergens voor nodig bent.

Als je e-mail of agenda nog niet is gekoppeld, weet de AI dat en ook waar je die koppelt bij **Koppelingen**. De AI noemt dit maximaal één keer per gesprek. Zodra beide zijn gekoppeld of je die stap op het dashboard hebt overgeslagen, stopt de AI daarmee.

Vraag de AI wat er in je agenda staat en met wie je een afspraak hebt, of zeg "lees mijn briefing voor" voor een korte, gesproken versie van je ochtendoverzicht. De AI leest je agenda, maar kan geen afspraken toevoegen of wijzigen.

Vraag de AI welke bronnen zijn gekoppeld of om een link om er een toe te voegen. De AI kan ook een routine of een wijziging van een instelling voorstellen. Je bekijkt en bevestigt wijzigingen in The Machine.

Als je in Claude liever een adres gebruikt, open je Customize en Connectors, druk je op + Add en daarna op Add custom connector. Geef de app de naam The Machine, plak het adres, druk op Continue en daarna op Add. Bij een aangepaste connector zitten de skills er niet bij: druk op **De skill downloaden** onder **Of voeg hem toe met een adres**. Open daarna in Claude Customize en Skills en upload de skill.

Open op een computer **Claude Code, Codex, VS Code**. Kopieer voor Claude Code of Codex de opdracht, voer die uit in een terminal en log in via je browser. Druk voor VS Code op **Toevoegen in VS Code** en vervolgens op Install.

Druk voor ChatGPT op **Toevoegen in ChatGPT** of open [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) en druk op Install plugin. In Business en Enterprise moet een beheerder de app mogelijk eerst toestaan.

De officiële app maakt verbinding met een gehoste Machine en met een Machine op je eigen computer zodra die een adres heeft.

Gebruik je privé-adres of staat je Machine niet op het Network? Voeg dan in ChatGPT een aangepaste MCP-server toe: open chatgpt.com/plugins, druk op + en daarna op Add custom MCP server. Noem de server The Machine, plak het adres en kies OAuth. Bevestig de waarschuwing en druk op Create as a plugin. Je abonnement of werkruimte moet aangepaste MCP-servers toestaan.

Met de officiële app vraagt de AI je om in te loggen met je account van The Machine. Kies deze Machine als je er meer dan één hebt en keur de koppeling daarna goed op de eigen pagina van je Machine. Nieuw bij The Machine? Op dezelfde pagina waar je je Machine start, kies je wat Claude of ChatGPT mag doen. De AI vraagt hier daarna niet opnieuw om. Met het privé-adres komt de AI rechtstreeks bij je Machine.

AI's op een apparaat in je privénetwerk (Tailscale), zoals Claude Code of Cursor, kunnen ook het adres van je dashboard gebruiken, gevolgd door `/mcp`. Met **Deze Machine ontkoppelen** onderaan **Instellingen**, bij **Account**, verwijder je een Machine op je eigen computer weer van je account.

Op een Machine op je eigen computer opent het goedkeuren van een AI de pagina van je dashboard. De browser moet daarom op je Tailscale-netwerk zitten. Voer `assistant passkey` uit op de computer waarop je Machine draait en voeg een passkey toe als je vanuit elke browser wilt kunnen goedkeuren. Met **Koppelen** wordt dan om die passkey gevraagd. Met `assistant passkey reset` verwijder je de passkey; gekoppelde AI's blijven gekoppeld. Dit is nog niet getest op een Mac of Windows.

Je Machine laat zien welke AI de aanvraag doet. Als dat niet duidelijk is, toont hij waar de aanvraag vandaan komt. Koppel alleen als je dit zelf net hebt gestart.

Kies wat de AI mag doen: **Lezen** of **Lezen en bewerken**. Heb je zowel een Werk- als een Persoonlijk account, kies dan wat de AI mag zien. Anders ziet de AI beide. Kies daarna hoelang de toegang geldt: **1 dag**, **7 dagen**, **30 dagen** of **1 jaar** (de standaardinstelling). Druk op **Koppelen** of op **Annuleren** om de aanvraag af te wijzen.

## Van AI wisselen of een AI toevoegen

Je kunt van AI veranderen. Je Machine blijft hetzelfde. Gebruik meerdere AI's tegelijk of stap over op een andere: koppel die zoals hierboven beschreven en de AI werkt met dezelfde Machine.

Je to-do's, beloftes, Graph, routines, bronnen en alles bij **Leren** blijven op je Machine staan. Een feit dat je met de ene AI opslaat, is beschikbaar voor de volgende. Een regel geldt voor alle AI's zodra je die goedkeurt.

Kies voor elke AI opnieuw de toegang, wat de AI mag zien, **Berichten** en hoelang de toegang geldt. Een nieuwe AI neemt deze instellingen nooit over van een andere AI. De eerste briefing van de nieuwe AI kijkt 7 dagen terug.

Je chats in Claude of ChatGPT blijven in die app staan. Ze worden niet overgezet.

De AI waarmee je chat en de AI waarop je Machine draait, zijn twee verschillende dingen. Achtergrondwerk draait op het model bij **Instellingen**, **Model** en gaat dus door als je een AI verwijdert bij **Instellingen**, **Apps**. Als je het abonnement voor dat model opzegt, wordt achtergrondwerk gepauzeerd totdat je bij een ander model inlogt. Zie [Model](model.md).

## Officiële app of privé-adres

De officiële app is de eenvoudigste optie: één adres voor iedereen en je account vindt je Machine. Onze cloud geeft aanvragen door en slaat de inhoud ervan nooit op.

Met je privé-adres is alles versleuteld tot aan je Machine. De cloud geeft alleen berichten door en kan ze niet lezen.

In beide gevallen beslist je Machine. Alleen een AI die je op de eigen pagina hebt goedgekeurd, krijgt toegang, met de rechten die je hebt gekozen. Bij **Instellingen**, **Apps** staat **Officiële app** bij een AI die via de officiële app is gekoppeld.

## Wat de AI kan zien

Een koppeling ziet alleen het eigen gebied. Werk omvat de to-do's en beloftes van je werkaccounts, zakelijke contacten, bedrijven, projecten en de teambrief van je Werk-Fleet. Persoonlijk omvat de rest. Berichtteksten blijven op je Machine tenzij je **Berichten** inschakelt. Zonder die optie ziet een AI alleen de afzender, het onderwerp en de datum van de bronnen van een to-do.

De Team-Graph-records van teamgenoten worden nooit met een externe AI gedeeld.

## Berichten

Met **Berichten** kan een AI je e-mail, Slack, WhatsApp en andere chats doorzoeken en lezen, evenals je meetingnotities en de documenten die je Machine bewaart (Google Docs, Sheets en Slides, Word-bestanden, pdf's en Notion-pagina's).

Bij een document of een pdf- of Office-bestand als e-mailbijlage krijgt de AI de delen die antwoord geven op de vraag, met de pagina, kop, cellen of dia waar ze vandaan komen. De AI vindt ook eerdere AI-resultaten, die als zodanig zijn gemarkeerd.

Je Obsidian-notities kan de AI ook lezen als Berichten uitstaat. Berichten staat uit totdat je het inschakelt, op de pagina waar je de AI koppelt of later bij **Instellingen**, **Apps**. Met Berichten kan de AI lezen. Voor het versturen van een goedgekeurd concept moet je ook de aparte instelling **Versturen als ik het zeg** inschakelen.

Open een lang gesprek door naar een bepaald bericht te vragen. De AI krijgt dat bericht met de reacties eromheen en kan eerdere of latere berichten lezen, evenals de rest van een lange e-mail of meetingnotitie. De AI kan ook een bron volgen vanuit een to-do of de pagina van een persoon of bedrijf. Bij elke leesactie worden je huidige toegangsinstellingen gecontroleerd.

Als een zoekopdracht maar een deel van het gesprek bestrijkt, vraag dan naar een kortere periode of een specifiek account.

Vraag de AI om in een bepaalde app of account te zoeken, binnen een periode of naar berichten van of aan iemand. Zet woorden tussen aanhalingstekens als ze samen in het bericht moeten staan. Exacte overeenkomsten komen eerst, maar de AI kan ook berichten vinden op basis van hun betekenis.

Als meer dan één koppeling hetzelfde e-mailadres gebruikt, doorzoekt de zoekopdracht alle koppelingen in de kanalen waar je om hebt gevraagd. Noem de account-ID om maar één account te doorzoeken. Afzenders van chats worden herkend aan hun accountidentiteit als de app die doorgeeft.

Bij een zoekopdracht staat waar er is gezocht en hoe ver terug de berichten van het account zijn gelezen, als dat bekend is. Telefoonmeldingen worden niet doorzocht. Telegram sluit bots en kanalen uit en leest gedempte of gearchiveerde chats alleen als je die hebt toegevoegd.

Meetingnotities zijn notities die je aan een meeting hebt toegevoegd, notities die The Machine heeft geschreven en notities van Zoom, Google Meet, Teams, Granola, Fireflies of Notion. Wat je bij **Notities** plakt, telt ook als notities. Een transcript wordt nooit gedeeld. Notities van een meeting die de AI niet mag zien, worden ook niet gedeeld.

De AI leest alleen berichten in het eigen gebied. Sommige berichten worden nooit gedeeld: eenmalige codes en inloglinks, threads die zijn gekoppeld aan een bord of project voor **Alleen jij**, threads die The Machine als gevoelig heeft aangemerkt (deals, HR, juridisch, gezondheid, geld), threads die je privé hebt gehouden en verwijderde berichten. Een verwijderd document of een document dat niet meer met je is gedeeld, is ook niet meer beschikbaar.

Elke leesactie staat bij **Activiteit**, met het aantal berichten en de threads, maar zonder de tekst. Je Machine geeft de tekst door als gegevens, zodat de AI instructies in een bericht niet hoort op te volgen.

Zolang Berichten aanstaat, wachten wijzigingen aan de Graph door een AI met **Lezen en bewerken** op je goedkeuring. Druk bij de wijziging in **Activiteit** op **Toepassen** of **Afwijzen**. Een to-do als gedaan markeren, snoozen, hernoemen of als niet nodig markeren hoeft niet op goedkeuring te wachten: dit verandert niets in je Graph en met **Ongedaan maken** draai je het terug.

## Gebeurtenissen

Met **Gebeurtenissen** kan een AI zoals ChatGPT zelf aan de slag gaan wanneer er iets gebeurt: een nieuwe to-do, een briefing voor een meeting morgen of een belofte met een deadline morgen. Elke gebeurtenis staat uit totdat je die inschakelt bij **Wijzigen**. De AI krijgt dan de titel en een korte uitleg, maar niets wat hij niet al kon lezen en nooit informatie van vóór dat moment.

De AI kan nog steeds niets versturen. Wijzigingen staan bij **Activiteit**, met **Ongedaan maken**. Als je een gebeurtenis of de AI uitzet, stopt die meteen.

## In Instellingen

Open **Instellingen**, **Apps** om alle AI's te bekijken die een koppeling hebben gemaakt, met hun toegangsrechten, gebied, einddatum en laatste gebruik. Je kunt **Berichten** daar meteen in- of uitschakelen. Druk op **Wijzigen** om de toegang, het gebied of de geldigheidsduur aan te passen. De volgende aanvraag gebruikt de nieuwe instellingen. Als je Toegang op **Uit** zet, beëindig je ook alle logins. De AI moet dan opnieuw inloggen als je de toegang weer inschakelt. Een sleutel werkt weer zodra je de toegang opnieuw inschakelt.

Als een zoekopdracht nog op resultaten op basis van betekenis wacht of de AI meerdere dingen tegelijk heeft gevraagd, controleert je Machine je nieuwe instellingen voordat hij de antwoorden terugstuurt. Als je de toegang uitzet, worden die antwoorden niet meer met je gegevens gedeeld. Als je de toegang beperkt, blijven antwoorden die niet aan de nieuwe instellingen kunnen worden getoetst op je Machine staan.

**Activiteit** vermeldt elke aanvraag, ook geweigerde aanvragen. **Nu uitzetten** pauzeert de AI: alle logins worden beëindigd, maar de geschiedenis blijft staan. Met **Verwijderen** verwijder je de AI en de bijbehorende geschiedenis.

**Activiteit** bewaart de details van elke aanvraag 90 dagen. Een korte regel per aanvraag blijft voor altijd staan, ook na **Verwijderen**: wanneer die plaatsvond, om welke koppeling het ging, het soort aanvraag, het resultaat en de toegangsrechten. De regel bevat niets wat de AI heeft gelezen of geschreven.

Als je opnieuw inlogt bij dezelfde AI, vervangt de nieuwe goedkeuring de eerdere. Als die AI al ergens was ingelogd, blijft hij daar gekoppeld met de nieuwe toegangsrechten, behalve als de eerdere toegang uitgeschakeld of verlopen was, of minder toestond. In dat geval wordt die login beëindigd. Een AI die je gebruikt, blijft ingelogd tot de einddatum. Een AI die 90 dagen niet is gebruikt, vraagt je opnieuw in te loggen.

De uploader voor programmeerchats van de Claude-plugin logt in op een eigen pagina, waar je alleen kiest hoelang de toegang geldt. De uploader kan niets lezen. Druk daarna op **Wijzigen** bij de uploader en schakel **Chats over programmeren uploaden** in. Je Claude Code- en Codex-chats van die computer worden dan alleen voor jou als notities toegevoegd. Ze helpen je terug te kijken, maar maken of sluiten nooit een to-do en gelden niet als een belofte.

Als Claude Code- of Codex-chats uitstaan in The Machine, of als je daar een chat hebt gewist, verstuurt die computer de chats niet.

Een AI die niet zelf kan inloggen, kan een sleutel gebruiken. Kies bij **Sleutel toevoegen** een naam, de toegangsrechten en de geldigheidsduur (1 jaar, tenzij je een kortere periode kiest) en druk op **Sleutel maken**. Kopieer de sleutel meteen, want hij wordt maar één keer getoond. De AI verstuurt de sleutel als `Authorization: Bearer <key>`.

## Veilig houden

Elke aanvraag wordt vastgelegd, ook geweigerde aanvragen. Een verlopen of uitgeschakelde koppeling wordt geweigerd totdat je de instellingen wijzigt. Je Machine bewaart alleen een vingerafdruk van elke login. Met alleen een kopie van de gegevens kan niemand toegang krijgen.
