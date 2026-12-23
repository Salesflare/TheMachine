---
title: To-do's
area: cards
summary: Eén to-do voor alles wat je aandacht nodig heeft, klaar om door jou goedgekeurd te worden. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 36b1e29d5b3c28a5
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per onderwerp, ook als daar meerdere berichten over gaan.

Een chat waarop je al hebt gereageerd, een supportgesprek dat je team afhandelt of een voorstel waar niemand om heeft gevraagd, komt meestal niet op je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat de laatste stap die je hebt bevestigd, zoals een formulier of een melding die is verwerkt terwijl je weg was. Die blijft maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles waarop jij nog moet reageren, met eerst wat uiterlijk morgen af moet zijn. Bij elke to-do staat **Klaargezet** (er staat een concept of resultaat klaar; met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (je moet eerst een beslissing nemen of antwoord geven; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat dat onder de titel), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, dat je de to-do alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt hem weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's zonder antwoord op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het tijdstip waarop ze zijn afgerond, zoals ‘5 minuten geleden gedaan’. To-do's die al afgerond lijken, krijgen het label **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte toelichting bij een keuze die je Machine heeft gemaakt, bijvoorbeeld waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen toelichting. Hij gebruikt bronnen uit het eigen gebied van de to-do en laat bronnen die privé zijn buiten beschouwing.

Nadat je iets hebt verstuurd, staat er kort waar de to-do naartoe is gegaan, bijvoorbeeld ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Als je reactie nog moet worden gecontroleerd, staat er ‘Verstuurd. Controleren of dit klaar is…’ terwijl je Machine de reactie leest.

Een reactie waarin je alleen belooft het werk te doen, zoals ‘Ik stuur het dinsdag’, laat de to-do openstaan. In de melding na het versturen staat waarom. Met **Openen** ga je naar de to-do. Je kunt hem zoeken op titel of op de ontvanger, ook als hij onder Later of Gedaan staat.

**Voor jou** toont eerst wat te laat is of uiterlijk morgen af moet zijn, dan vragen van je Fleet, daarna vervolgacties van een bord en vervolgens de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij is afgerond. Alleen het label verandert. In de andere open groepen staan to-do's die te laat zijn of uiterlijk morgen af moeten zijn bovenaan, gevolgd door de rest, nieuwste eerst. De zijbalk gebruikt dezelfde volgorde.

Na wat binnenkort af moet zijn, volgen de to-do's die het belangrijkst zijn. To-do's die hun nut verliezen, staan onderaan. Je Machine bepaalt dit op basis van wat hij al weet: hoe belangrijk iets is, of je iets hebt beloofd, of er deze week een deadline is, hoe goed je de betrokkenen kent en of wachten het erger of minder relevant maakt. Je hoeft niets in te stellen en het kost geen extra AI-tegoed.

Als je [doelen](dashboard.md) hebt ingeschakeld, komen to-do's die een van je doelen vooruithelpen vóór andere to-do's die niet binnenkort af moeten zijn. Er staat dan **Helpt:** met daaronder het doel.

**Lijkt gedaan** betekent dat je Machine een teken heeft gevonden dat het werk klaar is. Zolang de to-do nog openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat het werk klaar is, wordt de to-do na een dag automatisch gesloten, met **Ongedaan maken**. Anders wacht hij op **Als gedaan markeren**.

Als een bericht laat zien dat het werk al was gedaan voordat de eerste melding gepland stond, wordt de to-do gesloten met **Ongedaan maken** en vervalt de melding.

Een to-do waarvoor je alleen hoeft te reageren, wordt automatisch gesloten zodra je Machine het antwoord leest dat je hebt verstuurd, bijvoorbeeld in Gmail of Slack. Een emoji alleen of een reactie waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Komt een bericht van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example voor sam@acmecorp.example, dan staat dat duidelijk bij de to-do: ‘Dit is niet Sam Lee.’ De afzender wordt weergegeven met het eigen e-mailadres, nooit met de naam die diegene heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon van wie je het adres al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een beoordeling of reactie, staat **Wacht op:** met de volgende stap. De to-do staat onder **Wacht op anderen** totdat er een nieuw bericht komt of het tijd is voor de volgende controle. Wil je alleen op een reactie wachten, vraag dan in de chat van de to-do om geen herinnering.

Een to-do die op een datum wacht, staat onder **Komt later terug** en laat zien wanneer hij terugkomt. Als je Machine heeft beloofd iets te controleren, doet hij dat dan en laat hij zien wat hij heeft gevonden. Zie [Snooze](snooze.md).

Hetzelfde geldt nadat je een vraag terug hebt gesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline zelf als die later vandaag valt, of de volgende ochtend als de deadline voorbij is. Hij laat zien op wie hij nog wacht en heeft de knop **Schrijf een herinnering**. Daarmee maak je een kort concept dat je kunt nakijken en versturen. Het eerdere overzicht staat onder **Details**.

Open het gesprek via de bronregel van de to-do om zelf een herinnering te schrijven. Zodra die is verstuurd, gaat de to-do terug naar **Wacht op anderen** tot de volgende controle. Als jij nog op de reactie moest antwoorden, kan de to-do naar **Gedaan** gaan zodra je reactie alles afhandelt. Een reactie waarin alleen wordt beloofd het werk te doen, laat de to-do openstaan.

Als de to-do gaat over een resultaat dat iemand anders moet leveren, zoals een ondertekend contract, staat het onder **Details** bij **Klaar als**. Jouw deel versturen sluit de to-do niet af. Hij blijft onder **Wacht op anderen** staan tot een bericht laat zien dat het resultaat er is. Daarna wordt hij automatisch gesloten, met het resultaat en **Ongedaan maken**. Als er niets binnenkomt vóór het tijd is om erachteraan te gaan, komt de to-do terug met **Schrijf een herinnering**. Wil je veranderen wat als klaar telt, zeg dat dan in de chat.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in het gesprek is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en laat zien wat hij heeft gecontroleerd. Als iets afwijkt, iemand je goedkeuring heeft overgeslagen of jouw deel van een afspraak nog openstaat, komt de to-do terug met uitleg.

Staat hun antwoord al bij een andere to-do, bijvoorbeeld een reactie op een bericht van jou, dan wordt de to-do waarop je wacht gesloten en verwijst hij naar die andere to-do, met **Ongedaan maken**. Zo hoort één antwoord bij één to-do.

Als het resultaat op een openbare webpagina komt te staan die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Staat het resultaat erop en stond het er nog niet toen de to-do op wachten werd gezet, dan wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest de pagina alleen zoals elke bezoeker dat zou doen en verstuurt nooit iets.

Staat het resultaat niet op de pagina en is de deadline nog niet verstreken, dan leest je Machine de pagina de volgende ochtend nog een keer. Anders komt de to-do terug zoals eerder, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waarmee een week niets nieuws is gebeurd, wordt verplaatst van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je een paar dagen weg bent geweest. Niets nieuws betekent dat er geen nieuw bericht bij staat en dat jij er niets mee hebt gedaan, zoals een chatbericht sturen, iets aanpassen of snoozen. Alleen de to-do bekijken telt niet mee.

Dringende to-do's, to-do's die binnenkort af moeten zijn en to-do's waarvan iets verstuurd gaat worden, blijven onder Voor jou staan. Dat geldt ook voor belangrijke to-do's, to-do's die verslechteren als je wacht, beloftes die je hebt gedaan en to-do's die een doel vooruithelpen, tenzij ze hun nut verliezen. **Alles afwijzen** markeert alle to-do's onder Ouder na één bevestiging als niet nodig, net als **Niet nodig** bij afzonderlijke to-do's, met **Ongedaan maken**. Als er iets nieuws gebeurt met een to-do, komt hij terug onder Voor jou.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem, met **Ongedaan maken**. **Houden** laat hem staan; daarna wordt het niet opnieuw gevraagd. Als je nog een week niet antwoordt, wordt de to-do ingeklapt onder Komt later terug en telt hij niet meer mee op het app-icoon of in het ochtendoverzicht. Als je hem opent, een chatbericht stuurt, iets aanpast, snoozet of er een nieuw bericht binnenkomt, komt hij terug.

Een project dat stil is komen te liggen en geen open to-do's meer heeft, kan één keer per week een to-do met één concrete volgende stap krijgen, maximaal drie per week. Zie [Projecten](projects.md).

Als niets je aandacht nodig heeft, doet je Machine een dutje bij een lege lijst. Terwijl hij controleert, wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen één soort. Op je telefoon en computer geldt dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook direct naar de andere weergave. Tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De rij bovenaan de lijst toont de naam van je laatste ochtend- of avondoverzicht en wat erin is meegeteld, bijvoorbeeld **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om dat overzicht opnieuw te lezen. Met **Kopiëren** kun je het overal plakken. Zodra je het opent of op de **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Als er daar meer dan drie extra items bij elkaar staan, zoals het overzicht, de installatiestappen, een mijlpaal, een aanbieding of Net gedaan, worden ze samengevouwen tot een rij met hun namen, met wat het meest je aandacht nodig heeft vooraan. Tik op een naam om dat item te openen, of op **Alle** met het aantal om ze allemaal te zien, ook items waarvan de naam niet past. Drie items of minder worden afzonderlijk getoond. Een gebruikslimiet, **Wacht op jou** en andere meldingen worden nooit samengevouwen.

Zonder recent overzicht staat er **Vandaag tot nu toe**: wat vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de weergave die je hebt gekozen.

Bij een to-do in een project staat de naam van het project onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen waaruit hij mag lezen en waarmee hij iets mag versturen, verhuizen mee. Met **Ongedaan maken** bij de melding zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te kunnen en alle berichten waarop hij is gebaseerd daar staan, wordt hij automatisch daarheen verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij hoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan de berichten waarop hij is gebaseerd altijd lezen. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij je om **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt aangeduid, telt als Privé. Mail voor een ander bedrijf van jou komt bij de to-do's van dat bedrijf terecht. Een to-do over je eigen leven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar je hem hebt neergezet. Werk of Privé bepaalt waar een to-do verschijnt en met wie hij wordt gedeeld, niet waarvandaan hij antwoordt. Een antwoord gaat altijd naar het gesprek zelf, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail binnenkwam en verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's wachten, loopt **Doorlopen** in de kop van Voor jou ze één voor één af, in de volgorde van de lijst. Je ziet elk concept volledig, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snooze**, **Niet nodig** en **Overslaan**. Op een telefoon staan Snooze en Niet nodig onder **⋯**.

Gedaan en Niet nodig sluiten de to-do en gaan verder, met Ongedaan maken. Op een computer start `O` de lijst, verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als gedaan, snoozet `S` hem, markeert `N` hem als niet nodig, slaat `→` hem over, gaat `←` terug naar een overgeslagen to-do, maakt `Z` de laatste actie ongedaan en stopt Esc. Op elke knop staat de bijbehorende toets. De knop toont hoelang de acties duren op jouw tempo, bijvoorbeeld ‘2 min’. Er wordt niets verstuurd voordat jij het goedkeurt.

Met **Wijzigingen vragen** verschijnt er een invoerveld in plaats van de knoppen. Ctrl+Enter (⌘Enter op een Mac) verstuurt wat je hebt getypt; met Esc ga je terug naar de to-do. Daarna staat er bij de to-do **Bezig met herschrijven…** met jouw woorden. Met Enter ga je verder terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, verschijnt het aan het einde van de reeks, met het label **Nieuw concept**.

Als er onder het invoerveld een wijziging wordt voorgesteld, tik je erop om die meteen aan te vragen.

Een to-do waarin je iets wordt gevraagd, staat ook in de reeks. Met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, sluiten aan zodra ze klaar zijn. Aan het einde staat hoeveel er zijn verstuurd of gesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest alle bronnen om de paar minuten, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen binnen ongeveer 15 seconden. Zodra er 40 berichten wachten of het oudste bericht van iemand al 15 minuten wacht, controleert hij de binnengekomen berichten. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 in één keer gecontroleerd. Zo staan je to-do's klaar voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat ‘'s Nachts gepauzeerd; wordt om 06:30 bijgewerkt’. Klikken, typen of scrollen in de app, iets schrijven in de chat of 's nachts op een to-do tikken, zorgt ervoor dat de controles weer zoals gewoonlijk worden uitgevoerd, totdat je een uur weg bent geweest. **Nu checken** controleert altijd meteen.

Met **Nu checken** leest je Machine meteen alle bronnen. Als er geen to-do's openstaan, tik je op de regel van je Machine om hem te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Staan er wel to-do's open, tik dan bovenaan op **Gecontroleerd om 10:03**. Je ziet wat er bij de laatste controle is gelezen en wat dat heeft opgeleverd, met **Nu checken**.

Daar staat ook wanneer een controle wordt uitgevoerd, is mislukt of te laat is. Tik er nog een keer op om de details te sluiten, ook terwijl een controle bezig is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare hebben hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's een regel met wat er is gevonden in alle gelezen bronnen, bijvoorbeeld ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. De regel gaat alleen over die controle. To-do's die al op je lijst stonden, blijven staan waar ze staan. Als een nieuwe to-do wacht op een beter moment, zoals je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do vastgehouden tot morgen 08:30’.

Tik op de regel om elk e-mailgesprek, elke chat en elke melding te zien, met het pictogram van de bron: de afzender, het onderwerp of de eerste woorden, en de nieuwe to-do of de reden waarom er niets nodig was, zoals ‘Alleen in cc, een teamgenoot antwoordt’ of ‘Meeting staat al gepland voor donderdag’. Bij een gesprek staat geen reden als de controle alleen een vage reden opleverde. Tik erop om het bericht te lezen, met de berichten eromheen.

De eerste 10 worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle staan.

Alleen e-mail aan jou wordt meegeteld. Je eigen reacties worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine zelf aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of in de lijst gezet. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met daarnaast **Snooze**. Zie [Doe het](do-it.md) en [Snooze](snooze.md).

Bij **Nakijken en versturen** laat de regel **Aan** zien waar een chatbericht naartoe gaat. Bij een groep staat dat er eerst bij, met de naam en het aantal leden, bijvoorbeeld ‘WhatsApp-groep · Team · 5 personen’. Bij een Slack-thread in een kanaal staat het kanaal onder **Waar**. Bij een privéchat staat de persoon vermeld.

Als een to-do is gekoppeld aan een e-mailgesprek in de [Inbox](inbox.md), wordt het gesprek als afgerond gemarkeerd zodra de laatste open to-do als gedaan wordt gemarkeerd. Als je de to-do heropent, wordt het gesprek ook weer geopend. Een chat blijft in de Inbox staan totdat je de chat zelf als afgerond markeert. Een to-do snoozen snoozet het gesprek nooit.

Bij **Wijzigingen vragen** staat wat je kunt aanpassen: hoe je iets doet of, zodra er een concept klaarstaat, wat je daarin wilt veranderen. Laat je tekst onafgemaakt staan, dan staat hij er nog als je terugkomt. Met **Annuleren** gooi je hem weg.

Na **Wijzigingen opslaan** blijft de to-do staan waar hij stond en blijft het huidige concept zichtbaar, vervaagd en open zoals je het hebt achtergelaten. Het invoerveld wordt gesloten en onder **Je wijziging wordt doorgevoerd…** staat wat je hebt gevraagd (**Ermee bezig…** voor een bericht uit de chat van de to-do, wat ook een vraag kan zijn). **Versturen** verschijnt weer met het nieuwe concept, dat het oude vervangt. Als de wijziging mislukt, blijft het oude concept staan met een korte reden.

Onder een klaargezet concept kan **Andere aanpak** staan. Open het om het tweede concept te lezen of houd het eerste. Zie [Doe het](do-it.md) voor uitleg over het tweede concept of het aanvragen van een wijziging.

**Als gedaan markeren** betekent dat de zaak is afgehandeld. Op een computer staat deze knop bij de andere knoppen als die op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept en bij een to-do waarin je iets wordt gevraagd. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis om de to-do eerder te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld door te reageren via Gmail of Slack of door naar een meeting te gaan? Tot een dag nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting met hen waar je bij was, via de accounts voor Werk of Privé. Dit is niet zichtbaar bij de to-do. Het wordt opgenomen in je [kennisexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat het op een andere manier wordt afgehandeld, zeg dat dan in de **Chat** van de to-do. In het antwoord staat alleen wat er is veranderd, bijvoorbeeld een snooze en tot wanneer. Als iets niet kon worden aangepast, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om een review](ask-to-review.md).
- **Herhalen…**: de to-do [komt regelmatig terug](recurring.md).
- **Pak dit op**: draag het hele resultaat over, niet alleen deze stap. De to-do wordt geopend en je kunt beschrijven hoe succes eruitziet, hoeveel tijd ervoor is en welke grenzen er zijn. Je Machine maakt een plan, zet to-do's klaar en volgt op totdat het doel is bereikt of je stopt. Je keurt elke verzending nog steeds zelf goed. Zie [Doelen](dashboard.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel kiezen waarom: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen, of vraag het in de chat, bijvoorbeeld ‘Hernoem naar …’. Je titel blijft staan.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook automatisch terug als er iets nieuws gebeurt, zoals een nieuw bericht van iemand anders, maar niet na je eigen reactie. De to-do laat dan zien wanneer hij terugkwam en wordt als nieuw gesorteerd. De chat gaat verder waar hij gebleven was, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, bijvoorbeeld via automatische incasso of een opgeslagen kaart, niet. Als je later een e-mail krijgt waarin staat dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Een to-do die maar tot een bepaalde tijd relevant was, zoals een bevestiging vóór een meeting, wordt automatisch gesloten zodra die tijd voorbij is. Hij wordt als ‘Niet langer nodig’ verplaatst naar **Gedaan / afgewezen**. Met **Ongedaan maken** zet je hem een dag lang terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en laat hij Slack die lezen. Als een later bericht laat zien dat een to-do al klaar is, bijvoorbeeld omdat iemand is gevraagd en ja heeft gezegd, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Na **Doe het** wordt het concept meteen getoond, met ‘Slack nog controleren’ totdat dat klaar is. Je kunt het alvast versturen. Als er iets in Slack verandert, wordt het concept bijgewerkt, tenzij je het hebt aangepast, geopend om te versturen of al hebt verstuurd. Blijkt dat de to-do al klaar is, dan wordt hij niet gesloten: hij krijgt het label **Lijkt gedaan**, met uitleg, en jij beslist. Een concept dat vooraf is klaargezet, wacht eerst op Slack.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat je concept is gemaakt, houdt **Versturen** het tegen: ‘Niet verstuurd: nieuw bericht in de thread’. Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Een reactie die je via **Lezen** verstuurt, hoort bij dezelfde to-do. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een reservering is geannuleerd, werkt The Machine de to-do's zelf bij. Een to-do die nog relevant is, volgt het nieuwe plan. Een to-do waarvoor niets meer hoeft te gebeuren, wordt als ‘Niet nodig’ verplaatst naar **Gedaan / afgewezen**. In de chat staat ‘Bijgewerkt:’ met de reden. Met **Ongedaan maken** zet je hem een dag lang terug.

Bij je eerste to-do's staat een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en dat er niets wordt verstuurd voordat je op **Versturen** tikt. De tip verdwijnt voorgoed zodra je de knop gebruikt of op × tikt.

Op je eerste dag heet de bovenkant van To-do's je welkom en staat erbij wie al het langst op je reactie wacht. Die reactie wordt als eerste opgesteld, zodat hij klaarstaat als je binnenkomt.

Elke to-do begint met de titel. De regel eronder laat zien waar hij staat, wanneer hij af moet zijn, hoe hij wordt herhaald, om wie hij gaat, de organisatie als die relevant is (niet alleen omdat iemand daar werkt), het project, Privé als je alle to-do's bekijkt en wanneer hij is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Onder **Details** staat dat je de to-do zelf hebt toegevoegd, het gebied en het volledige herhalingsritme. Terwijl The Machine er nog aan werkt, bijvoorbeeld ‘Aan het voorbereiden…’ of ‘3 vervolgacties schrijven…’, pulseert er zachtjes een punt naast de tekst. Als je apparaat minder beweging gebruikt, blijft de punt stil.

Een langer overzicht of concept toont de eerste regels en eindigt met ‘…’. Met **Meer tonen** open je de rest.

Een naam en organisatie krijgen een foto of logo als de Graph dat heeft; anders worden de initialen getoond. Bij een logo dat op dat formaat niet leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een brede woordafbeelding, wordt ook de beginletter getoond.

De persoon bij een to-do is degene op wie de to-do betrekking heeft: de afzender van het bericht waarop hij is gebaseerd, de gast van de meeting waarvoor hij is of iemand die in de titel of tekst wordt genoemd. Een gesprek waarin alleen een tijdstip staat, vermeldt de gast niet. Als je Machine de persoon niet kent, wordt de naam van de chat getoond of helemaal geen naam.

Soms staat er een rustige regel met wat niet bekend is, zoals ‘Laatste contact 12 dagen geleden via e-mail; sindsdien niets.’ Die wordt getoond als het laatste contact met iemand lang geleden of onbeantwoord is, en vermeldt kanalen die niet zijn gekoppeld, zoals WhatsApp. Je Machine zegt wat hij niet weet in plaats van iets te raden.

Staat er een niet-gekoppeld kanaal bij, dan opent **Koppelen** ernaast die koppeling.

De titel beschrijft wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do houdt zijn titel, met eronder hoe hij is geëindigd, bijvoorbeeld ‘Gedaan: Sam heeft het dinsdag ondertekend’.

Boven het concept staat in een lichte regel van welk bericht het afkomstig is, met het logo van die dienst. Tik erop om het gesprek in hetzelfde venster als de Inbox te openen: een chat die je kunt beantwoorden als chat, met het invoerveld, of een e-mail als thread met **Antwoorden** eronder. Het concept toont het logo van de plek waar het naartoe gaat, zodat je meteen ziet of het een Slack-reactie of een e-mail is.

Als het concept is gebaseerd op iets wat iemand anders ergens anders heeft gezegd, zoals een suggestie van een teamgenoot in Slack, staat dat erbij, bijvoorbeeld ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. De regel verdwijnt als een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt weergegeven als één gesprek, van oud naar nieuw: de berichten vóór het bericht waarop de to-do is gebaseerd en de reacties erna. In WhatsApp, Telegram of Signal staan je berichten rechts, net als in de app.

De berichten die bij de to-do horen, zijn gemarkeerd als ‘Deze to-do’ en worden zichtbaar geopend in een chat of e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, worden oudere berichten toegevoegd. De rest van een e-mailthread wordt erboven en eronder ingeklapt weergegeven. Met **Terug naar de to-do**, herkenbaar aan een terugpijl in het menu **⋮**, sluit je het gesprek en keer je terug naar de to-do.

Gebruik in een e-mail- of WhatsApp-gesprek het paperclipicoon, plak een screenshot in je reactie of sleep bestanden naar het gesprek. Zie [Inbox](inbox.md#open-and-reply).

Staat het gesprek in je Inbox, dan opent **Openen in Inbox** in het menu **⋮** het gesprek op hetzelfde bericht. Gebruik de terugknop van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst worden oudere geciteerde berichten achter **•••** ingeklapt, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoorheen scrollen terwijl de afbeeldingen nog worden geladen.

Zie [Inbox](inbox.md#open-and-reply) voor lange gesprekstitels, afzendernamen en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle, met het label ‘Dit bericht’ (of ‘Nieuwe berichten’).

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android opent hij in de Gmail-app als je die hebt.

Onder **Details** van een e-mail staat alleen wat niet al in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Is er niets toe te voegen, dan staat er niets.

Bij een reactie in een Slack-thread staat ook wat er vóór de thread is gezegd. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied (tik erop om iets te wijzigen), hoe vaak de to-do wordt herhaald, wanneer hij is binnengekomen en wie hem heeft toegevoegd, je laatste notitie en het resultaat van een programmeeragent. De titel opent de chat. Een afgeronde to-do blijft kort; het bericht waarop hij is gebaseerd, staat onder **Details**.

Waarden in aparte codevakken hebben een knop **Kopiëren**. Is de to-do ingeklapt, tik dan eerst op **Meer tonen**. Met Kopiëren zet je alleen de waarde op je klembord, inclusief regeleinden.

Bij een to-do met ‘Wacht op’ staat een link naar je laatste bericht aan die persoon, waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Er wordt niets verstuurd als je er een maakt. Zonder **Werk** of **Privé** te kiezen, komt hij terecht waar hij hoort, op basis van wie en wat het betreft. Je Machine zoekt ook de e-mail op waarop hij een vervolg is, zelfs als die ouder is.

Sluit het venster voordat je de to-do toevoegt en je tekst en keuzes staan er de volgende keer nog. Bestanden blijven niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14.00 uur’ of ‘over 2 uur’, ook in je eigen taal. Met het kalendericoon krijg je snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt regelmatig terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven op wie de to-do betrekking heeft, maximaal 5.
- Berichticoon: voeg het bericht toe waarop de to-do betrekking heeft: een e-mail, Slack-, Teams-, WhatsApp- of Telegram-bericht, of een ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon maakt de camera ernaast een foto. Net als in de chat kun je maximaal 5 bestanden toevoegen (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do staan en The Machine leest ze wanneer hij ermee aan de slag gaat. Alleen bestanden zijn genoeg: hij vult de to-do in op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding getoond. Tik erop om hem op volledig formaat te bekijken.
