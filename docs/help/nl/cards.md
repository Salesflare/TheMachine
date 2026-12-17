---
title: To-do's
area: cards
summary: Eén to-do per zaak die je aandacht nodig heeft, klaar om door jou goedgekeurd te worden. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: aee5e2085e3da453
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per zaak, ook als daar meerdere berichten bij horen.

Een chat waarop je al hebt gereageerd, een supportgesprek dat je team afhandelt of een voorstel waar niemand om heeft gevraagd, blijft meestal buiten je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een issue, en die is uitgevoerd terwijl je weg was. De melding blijft maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt die ook te horen.
- **Voor jou**: alles waar jij iets mee moet, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat staat klaar en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is je beslissing of antwoord nodig; als het werk niet verder kan of niet gebruikt kan worden zonder iets dat alleen jij weet, zoals een prijs, feit of keuze, staat dat onder de titel), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, een melding dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar een week lang niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop geen antwoord is gekomen op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Bekijk [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, nieuwste eerst, met het tijdstip waarop ze zijn afgerond, zoals "5 minuten geleden gedaan". To-do's die al afgerond lijken, zijn gemarkeerd met **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte toelichting op een keuze van je Machine, bijvoorbeeld waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen toelichting. Hij gebruikt bronnen uit het eigen gebied van de to-do en laat bronnen die privé zijn buiten beschouwing.

Na het versturen staat er kort waar de to-do naartoe is verplaatst, zoals "Verstuurd. Verplaatst naar Gedaan." of "Verstuurd. Verplaatst naar Later tot ma." Een antwoord dat alleen belooft dat het werk wordt gedaan, zoals "Ik stuur het dinsdag", houdt de to-do open: "Verstuurd. Open gehouden." Met **Openen** ga je naar de to-do. Zoeken vindt een to-do op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst to-do's die te laat zijn of uiterlijk morgen moeten gebeuren, daarna vragen van je Fleet, dan follow-ups van een bord en daarna de rest. Binnen elke groep staan de nieuwste eerst. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij klaar is. Alleen de markering verandert. In de andere open groepen staan to-do's die te laat zijn of uiterlijk morgen moeten gebeuren eerst, daarna de rest, nieuwste eerst. De zijbalk houdt dezelfde volgorde aan.

Na wat binnenkort moet gebeuren, komen de to-do's die het belangrijkst zijn. To-do's die hun nut verliezen, komen onderaan. Je Machine bepaalt dit op basis van wat hij al weet: hoe belangrijk het is, of je iets hebt beloofd, of er deze week een deadline is, hoe goed je de mensen kent en of wachten de zaak erger of minder relevant maakt. Je hoeft niets in te stellen en er zijn geen extra AI-kosten.

Als [doelen](dashboard.md) aanstaan, komt een to-do die een van je doelen vooruithelpt vóór andere to-do's zonder deadline op korte termijn. Er staat **Helpt:** met daaronder het doel.

**Lijkt gedaan** betekent dat je Machine aanwijzingen heeft gevonden dat het werk klaar is. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat het werk klaar is, wordt de to-do na een dag automatisch gesloten, met **Ongedaan maken**. Anders wacht hij op **Als gedaan markeren**.

Als een bericht laat zien dat het werk al klaar was voordat de eerste melding gepland stond, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do waarvoor alleen een antwoord nodig is, wordt automatisch gesloten wanneer je Machine het antwoord leest dat je hebt verstuurd, bijvoorbeeld in Gmail of Slack. Alleen een emoji of een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example voor sam@acmecorp.example, staat dat duidelijk bij de to-do: "Dit is Sam Lee niet." De afzender wordt weergegeven met zijn eigen adres, nooit met de naam die hij heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, zoals een beoordeling of antwoord, staat **Wacht op:** met de volgende stap. De to-do staat ingeklapt in **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem terugbrengt.

Hetzelfde gebeurt nadat je een vraag terug hebt gesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline zelf als die later vandaag is, of de volgende ochtend als de deadline voorbij is. Er staat op wie de to-do nog wacht en de knop is **Schrijf een herinnering**: een kort concept dat je kunt controleren en versturen. De eerdere samenvatting staat onder **Details**.

Open het gesprek via de bronregel van de to-do om zelf een herinnering te schrijven. Zodra die is verstuurd, gaat de to-do terug naar **Wacht op anderen** tot de volgende controle. Als jij degene was die moest antwoorden, kan de to-do naar **Gedaan** gaan zodra het antwoord de zaak afhandelt. Een antwoord dat alleen belooft het werk te doen, houdt de to-do open.

Als de to-do gaat over een resultaat dat iemand anders oplevert, zoals een ondertekend contract, staat dat onder **Details** bij **Klaar als**. Je eigen deel versturen sluit de to-do niet: hij blijft in **Wacht op anderen** tot een bericht het resultaat laat zien. Daarna wordt hij automatisch gesloten, met het resultaat en **Ongedaan maken**. Als er niets binnenkomt wanneer het tijd is om erachteraan te gaan, komt de to-do terug met **Schrijf een herinnering**. Vertel in de chat wat als afgerond moet tellen als je dat wilt aanpassen.

Voordat hij wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de bijbehorende thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vermeldt wat hij heeft gecontroleerd. Als er iets niet klopt, ze je goedkeuring hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met een toelichting.

Als het resultaat al bij een andere to-do staat, zoals een antwoord aan hen, wordt de to-do die erop wacht gesloten en verwijst hij naar die andere to-do. Je ziet **Ongedaan maken**, zodat één antwoord maar één to-do oplevert.

Als het resultaat zichtbaar wordt op een openbare webpagina die in de berichten wordt genoemd, zoals een artikel waarin je wordt vermeld, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Als het resultaat erop staat en dat nog niet zo was toen de to-do begon te wachten, wordt het op dezelfde manier gecontroleerd voordat de to-do sluit. Je Machine leest de pagina alleen, zoals elke bezoeker dat zou doen, en verstuurt nooit iets.

Als het resultaat niet op de pagina staat en de deadline nog niet is verstreken, leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met "Gecontroleerd" of "Kon niet openen" en de pagina in de chat.

Een to-do waar een week lang niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je een paar dagen weg bent geweest. Niets nieuws betekent dat er geen nieuw bericht bij is gekomen en dat je er zelf niets mee hebt gedaan, zoals een chatbericht sturen, iets bewerken of snoozen. Alleen de to-do bekijken telt niet.

Dringende to-do's, to-do's die binnenkort moeten gebeuren en to-do's waarvan iets wordt verstuurd, blijven in Voor jou staan. Dat geldt ook voor belangrijke to-do's, to-do's die erger worden als je wacht, to-do's die je hebt beloofd en to-do's die een doel helpen, tenzij ze hun nut verliezen. Met **Alles afwijzen** markeer je alle to-do's in Ouder in één keer als niet nodig na één bevestiging. Met **Niet nodig** doe je dat één voor één. Je ziet **Ongedaan maken**. Als er iets nieuws gebeurt bij een to-do, komt hij terug in Voor jou.

Een to-do waar een week lang niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem, met **Ongedaan maken** als optie. Met **Houden** blijft hij staan en vraagt hij het nooit meer. Als je nog een week niet antwoordt, wordt de to-do ingeklapt onder Komt later terug en tellen het aantal op het appicoon en het ochtendoverzicht hem niet meer mee. Als je hem opent, er een chatbericht bij komt, je iets bewerkt of snoozet, of er een nieuw bericht binnenkomt, komt hij terug.

Eén keer per week kan een project dat stil is gevallen en geen open to-do's heeft, een to-do krijgen met één concrete volgende stap. Dat gebeurt maximaal drie keer per week. Bekijk [Projecten](projects.md).

Als er niets is dat je aandacht nodig heeft, doet je Machine een dutje en blijft de lijst leeg. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen één soort. Op je telefoon en computer zie je dezelfde keuze. Als Werk of Privé aanstaat, brengt **Alles tonen** je terug naar de volledige lijst. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, is niet Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook direct naar de andere weergave: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De regel bovenaan de lijst toont de naam van je laatste ochtend- of avondoverzicht en wat erin is meegeteld, bijvoorbeeld **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om het overzicht opnieuw te lezen. Met **Kopiëren** kun je het overal plakken. Zodra je het opent of op de **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Als er meer dan drie extra items tegelijk bovenaan staan, zoals het overzicht, de installatiestappen, een mijlpaal, een aanbod of Net gedaan, worden ze samengevouwen in één regel met hun namen, met wat de meeste aandacht nodig heeft eerst. Tik op een naam om dat item te openen, of op **Alle** met het aantal om ze allemaal te openen, ook items waarvan de naam niet past. Bij drie of minder worden ze gewoon weergegeven. Een gebruikslimiet, **Wacht op jou** en andere meldingen worden nooit samengevouwen.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen het gebied dat je hebt gekozen.

Bij een to-do in een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Bekijk [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen die hij mag lezen en waaruit hij mag versturen, veranderen mee. Met **Ongedaan maken** op de melding zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waar hij vandaan komt daar staan, wordt hij automatisch verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij bij geen van beide en blijft hij privé.

Een to-do kan altijd de berichten lezen waar hij vandaan komt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt ingesteld, telt als Privé. Mail voor een van je andere bedrijven hoort bij de to-do's van dat bedrijf. Een to-do over je eigen leven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar je hem hebt gezet. Werk of Privé bepaalt waar een to-do verschijnt en met wie hij wordt gedeeld, nooit waar hij op antwoordt. Een antwoord gaat altijd naar het gesprek waar het bij hoort, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's wachten, doorloopt **Doorlopen** in de kop van Voor jou ze één voor één, in de volgorde van de lijst. Je ziet elk concept helemaal, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen**, **Niet nodig** en **Overslaan**. Op een telefoon staan Snoozen en Niet nodig onder **⋯**.

Met Gedaan en Niet nodig sluit je de to-do en ga je verder, met Ongedaan maken als optie. Op een computer start je met `O`. Met Enter verstuur je wat op het scherm staat, met `C` vraag je om wijzigingen, met `D` markeer je de to-do als gedaan, met `S` snooze je hem, met `N` markeer je hem als niet nodig, met `→` sla je hem over, met `←` ga je terug naar een to-do die je hebt overgeslagen, met `Z` maak je een actie ongedaan en met Esc stop je. Bij elke knop staat de bijbehorende toets. Op de knop staat hoelang de stappen duren op jouw tempo, zoals "2 min". Er wordt niets verstuurd voordat je het goedkeurt.

Met **Wijzigingen vragen** verschijnt er een invoerveld in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. Daarna staat er **Bezig met herschrijven…** bij de to-do en je woorden. Met Enter ga je verder terwijl de tekst wordt herschreven. Als het nieuwe concept klaar is, verschijnt het aan het einde van de reeks, met de markering **Nieuw concept**.

Als er onder het invoerveld een wijziging wordt voorgesteld, tik erop om die wijziging meteen aan te vragen.

Een to-do waarin je iets wordt gevraagd, staat ook in de reeks: met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, komen erbij zodra ze klaar zijn. Aan het einde staat hoeveel er is verstuurd of gesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten in WhatsApp, Telegram en Signal komen binnen na ongeveer 15 seconden. Je Machine controleert wat er is binnengekomen zodra er 40 berichten klaarstaan of het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, staan controles stil. Nieuwe berichten worden nog steeds gelezen en bewaard. Om 06:30 worden ze samen gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat: "'s Nachts gepauzeerd, inhalen om 06:30". Klikken, typen of scrollen in de app, iets schrijven in de chat of 's nachts op een to-do tikken, zorgt ervoor dat controles weer gewoon lopen totdat je een uur weg bent geweest. Met **Nu checken** voer je altijd meteen een controle uit.

Met **Nu checken** leest je Machine alle bronnen meteen. Als er niets openstaat, tik je op de regel van je Machine om die te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, tik je bovenaan op **Gecontroleerd 10:03**. Daar zie je wat de laatste controle heeft gelezen en wat daarvan kwam, met **Nu checken**. Op die plek staat ook wanneer een controle wordt uitgevoerd, is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare hebben hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's wat er is gevonden, uit elke gelezen bron. Bijvoorbeeld: "13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's" of "· 2 nieuwe to-do's". De melding gaat alleen over die controle. To-do's die al op je lijst stonden, blijven staan zoals ze zijn. Als een nieuwe to-do op een beter moment wacht, zoals op je ochtendoverzicht, staat erbij tot wanneer: "1 to-do bewaard tot morgen 08:30".

Tik op de regel om elke e-mailthread, chat en melding te bekijken, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden, en de nieuwe to-do of waarom er niets nodig was, zoals "Alleen in cc, een teamgenoot antwoordt" of "Meeting staat al gepland voor donderdag". Bij een thread staat geen reden als de controle alleen een algemene reden gaf. Tik erop om het bericht en de omliggende berichten te lezen.

De eerste 10 worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer weergegeven. De regel blijft 12 uur na de controle staan.

Alleen e-mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar zijn geen nieuwe mail. E-mails van The Machine zelf aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met daarnaast **Snoozen**. Bekijk [Doe het](do-it.md) en [Snooze](snooze.md).

Bij **Nakijken en versturen** laat de regel **Aan** zien waar een chatbericht naartoe gaat. Bij een groep staat dat er eerst bij, met de naam en het aantal leden, zoals "WhatsApp-groep · Team · 5 personen". Bij een Slack-thread in een kanaal staat het kanaal onder **Waar**. Bij een privéchat staat de persoon.

Als een to-do is gekoppeld aan een e-mailgesprek in de [Inbox](inbox.md), wordt het gesprek als gedaan gemarkeerd zodra je de laatste open to-do als gedaan markeert. Als je de to-do heropent, wordt het gesprek ook opnieuw geopend. Een chat blijft in de Inbox totdat je de chat zelf als gedaan markeert. Als je een to-do snoozet, wordt het gesprek nooit gesnoozed.

Met **Wijzigingen vragen** geef je aan wat je wilt veranderen: hoe iets moet gebeuren of, zodra er een concept klaarstaat, wat je daarin wilt aanpassen. Als je tekst laat staan zonder hem te versturen, staat die er nog als je terugkomt. Met **Annuleren** verwijder je hem.

Na **Wijzigingen opslaan** blijft de to-do op dezelfde plek staan en blijft het huidige concept zichtbaar, vervaagd en open zoals je het hebt achtergelaten. Het invoerveld sluit en je verzoek staat onder **Je wijziging wordt doorgevoerd…**. **Versturen** verschijnt weer met het nieuwe concept, dat het oude vervangt. Als de wijziging mislukt, blijft het oude concept staan met een korte toelichting.

Onder een klaargezet concept kan **Andere aanpak** staan. Open deze optie om het tweede concept te lezen of houd het eerste. Bekijk [Doe het](do-it.md) voor uitleg over het tweede concept of het aanvragen van een wijziging.

**Als gedaan markeren** betekent dat het is afgehandeld. Op een computer staat deze knop bij de andere knoppen als ze op één regel passen. Op een telefoon staat hij zichtbaar bij een klaargezette to-do zonder concept of bij een to-do waarin je iets wordt gevraagd. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis van het scherm om hem eerder te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, zoals antwoorden in Gmail of Slack of naar een meeting gaan? Tot een dag nadat je **Als gedaan markeren** hebt gekozen, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de mensen in kwestie, of een meeting met hen die je hebt bijgewoond, op de accounts van Werk of Privé. Dit wordt niet op de to-do weergegeven. Het maakt deel uit van je [kennisexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat het op een andere manier gebeurt? Zeg dat in de **Chat** van de to-do. Het antwoord noemt alleen wat er is veranderd, zoals snoozen en tot wanneer. Als iets niet gewijzigd kon worden, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te controleren](ask-to-review.md).
- **Herhalen…**: de to-do [komt regelmatig terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt dit ook in de chat vragen, bijvoorbeeld: "Hernoem dit naar …". Je titel blijft staan.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook automatisch terug als er iets nieuws gebeurt, zoals een nieuw bericht van die persoon, maar niet als jij zelf antwoordt. Je ziet dan wanneer hij is teruggekomen en hij wordt gesorteerd als nieuw. De chat gaat verder waar hij gebleven was, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals via automatische incasso of een opgeslagen kaart, niet. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld doordat de afzender bevestigt dat je betaling is ontvangen, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag terug.

Een to-do die alleen tot een bepaald tijdstip relevant was, zoals een bevestiging vóór een meeting, wordt na dat tijdstip automatisch gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** als "Niet meer nodig". Met **Ongedaan maken** zet je hem een dag terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld omdat iemand erom is gevraagd en ja heeft gezegd, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag terug.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat je concept is gemaakt, houdt **Versturen** het tegen: "Niet verstuurd: nieuw bericht in de thread". Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een reservering is vervallen, werkt The Machine zijn to-do's zelf bij. Een to-do die nog relevant is, volgt het nieuwe plan. Een to-do waarvoor niets meer hoeft te gebeuren, wordt verplaatst naar **Gedaan / afgewezen** als "Niet nodig". In de chat staat "Bijgewerkt:" met de reden. Met **Ongedaan maken** zet je hem een dag terug.

Bij je eerste to-do's staat een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**. Ook staat erin dat er niets wordt verstuurd voordat je op **Versturen** drukt. Een tip verdwijnt voorgoed zodra je de bijbehorende knop gebruikt of op × drukt.

Op je eerste dag begroet de bovenkant van To-do's je en staat er wie al het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat als je terugkomt.

Elke to-do begint met de titel. De regel eronder vermeldt op wie de to-do betrekking heeft, de organisatie als die relevant is (niet alleen omdat iemand er werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij namen en organisaties wordt een foto of logo weergegeven als die in de Graph beschikbaar is. Anders worden initialen getoond. Een logo dat op dat formaat niet leesbaar is, zoals witte tekst op een transparante achtergrond of een brede woordmarkering, wordt ook vervangen door initialen.

Soms staat er een rustige melding met wat niet bekend is, zoals "Laatste contact via e-mail was 12 dagen geleden; sindsdien niets." Die verschijnt als het laatste contact met iemand lang geleden was of onbeantwoord bleef. Ook niet-gekoppelde kanalen, zoals WhatsApp, worden genoemd. Je Machine vertelt wat hij niet weet in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, open je die koppeling met Koppelen ernaast.

De titel zegt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do houdt zijn titel, met daaronder hoe hij is afgelopen, zoals "Gedaan: Sam heeft het dinsdag ondertekend".

Boven het concept staat een vage regel met het bericht waar het vandaan komt en het logo van de bijbehorende dienst. Tik erop om het gesprek te openen in hetzelfde venster als de Inbox: een chat die je rechtstreeks kunt beantwoorden met het invoerveld, of een e-mail als thread met **Antwoorden** eronder. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of het om een Slack-antwoord of een e-mail gaat.

Als het concept voortkomt uit input van iemand anders, zoals een suggestie van een teamgenoot in Slack, staat dat erbij, bijvoorbeeld "Op basis van Sam in #ops". Tik erop om dat bericht te lezen. De regel verdwijnt wanneer een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, met de oudste berichten eerst: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan jouw berichten rechts, net als in de app.

Berichten die bij de to-do horen, zijn gemarkeerd met "Deze to-do" en worden geopend in de weergave, een chat en een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, laad je oudere berichten. In een e-mail staan de overige berichten in de thread ingeklapt erboven en eronder. Met **Terug naar de to-do**, herkenbaar aan een pijl-terug in het menu **⋮**, sluit je het gesprek en ga je terug naar de to-do.

Gebruik in een e-mail- of WhatsApp-gesprek de paperclip, plak een screenshot in je antwoord of sleep bestanden naar het gesprek. Bekijk [Inbox](inbox.md#open-and-reply).

Als het gesprek in je Inbox staat, opent **Openen in Inbox** in het menu **⋮** het gesprek daar bij hetzelfde bericht. Gebruik de terugknop van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst worden oudere berichten die worden geciteerd ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als gewone tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoorheen scrollen terwijl de afbeeldingen nog worden geladen.

Bekijk [Inbox](inbox.md#open-and-reply) voor lange gesprekstitels, afzendernamen en brede tabellen.

Je opent een bericht op dezelfde manier vanuit Zoeken, de Graph, antwoorden in Ask of de laatste controle. Het is gemarkeerd met "Dit bericht" of "Nieuwe berichten".

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android opent hij in de Gmail-app als je die hebt.

Bij **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets aan toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread wordt ook getoond wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Bij **Details** staan de naam, het project en het gebied (tik erop om iets te wijzigen), je laatste notitie en het resultaat van een coding-agent. Met de titel open je de chat. Een afgeronde to-do blijft kort; het oorspronkelijke bericht staat onder **Details**.

Bij een to-do met "Wacht op" staat een link naar je laatste bericht aan die persoon, waarop je wacht: "E-mail aan Pat · di".

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat je maar wilt. Door een to-do te maken, wordt niets verstuurd. Als je geen **Werk** of **Privé** kiest, komt de to-do terecht waar hij thuishoort, op basis van wie en wat erbij hoort. Je Machine vindt ook de e-mail waarop de to-do een vervolg is, zelfs als die ouder is.

Als je het venster sluit voordat je de to-do toevoegt, staan je tekst en keuzes er de volgende keer nog. Bestanden blijven niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals "morgen", "volgende vr", "3 nov", "14:00" of "over 2 uur". Dat kan ook in je eigen taal. Met het kalendericoon open je snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt regelmatig terug. Bekijk [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de mensen of bedrijven waarop de to-do betrekking heeft, maximaal 5.
- Berichtenicoon: voeg het bericht toe waar de to-do over gaat: een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon kun je met de camera ernaast een foto maken. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do staan en The Machine leest ze wanneer hij eraan werkt. Alleen bestanden zijn genoeg: hij vult de to-do in op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te bekijken.
