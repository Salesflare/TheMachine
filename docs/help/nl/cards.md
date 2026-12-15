---
title: To-do's
area: cards
summary: Eén to-do voor alles wat je aandacht nodig heeft, klaar om door jou goedgekeurd te worden. Lees wat de onderdelen van een to-do betekenen.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: c9763afd4876ec72
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per onderwerp, hoe veel berichten er ook bij horen.

Een chat waarop je al hebt geantwoord, een supportgesprek dat je team afhandelt of een aanbod waar niemand om heeft gevraagd, blijft meestal van je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan zie je een laatste stap die je hebt bevestigd, zoals een formulier of een melding die is verwerkt terwijl je weg was. Hij blijft maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt hier ook een melding van.
- **Voor jou**: alles waar jij aan zet bent, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar, en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (je moet eerst een beslissing nemen of antwoord geven; als het werk niet verder kan of gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat er onder de titel wat er nodig is), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingoverzicht of het dagelijkse overzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** verwijdert het).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarvoor iemand anders aan zet is (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop je geen antwoord hebt gegeven op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Lees meer bij [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het tijdstip waarop ze zijn afgerond, zoals ‘5 minuten geleden gedaan’. To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte toelichting op een keuze van je Machine, bijvoorbeeld waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen toelichting. Je Machine gebruikt bronnen uit het eigen gebied van de to-do en laat bronnen weg die privé zijn gehouden.

Na het versturen staat er kort waar de to-do naartoe is gegaan, bijvoorbeeld ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Een antwoord dat alleen belooft dat het werk wordt gedaan, zoals ‘Ik stuur het dinsdag’, laat de to-do open: ‘Verstuurd. Open gelaten.’ Met **Openen** ga je naar de to-do. Zoeken vindt een to-do op basis van de titel of de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst to-do's die te laat zijn of uiterlijk morgen moeten gebeuren, dan vragen uit je Fleet, daarna vervolgacties van een bord en dan de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij is afgerond. Alleen de markering verandert. In de andere open groepen staan to-do's die te laat zijn of uiterlijk morgen moeten gebeuren bovenaan, gevolgd door de rest, nieuwste eerst. De zijbalk houdt dezelfde volgorde aan.

Na wat binnenkort moet gebeuren, volgen de to-do's die het belangrijkst zijn. To-do's die hun nut verliezen, staan onderaan. Je Machine bepaalt dit op basis van wat hij al weet: hoe belangrijk iets is, een belofte die je hebt gedaan, een deadline deze week, hoe goed je de betrokkenen kent en of wachten het erger of minder relevant maakt. Je hoeft niets in te stellen en het kost geen extra AI.

Als [doelen](dashboard.md) zijn ingeschakeld, staat een to-do die een van je doelen dichterbij brengt vóór andere to-do's zonder nabije deadline. Er staat **Helpt:** met het doel eronder.

**Lijkt gedaan** betekent dat je Machine een aanwijzing heeft gevonden dat het werk is afgerond. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat het werk is afgerond, wordt de to-do na een dag vanzelf gesloten, met **Ongedaan maken**. Anders blijft hij wachten tot je op **Als gedaan markeren** tikt.

Als een bericht laat zien dat het werk al was gedaan vóór de eerste geplande melding, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do waarvoor alleen een antwoord nodig is, wordt vanzelf gesloten zodra je Machine het antwoord leest dat je hebt verstuurd, bijvoorbeeld in Gmail of Slack. Alleen een emoji of een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example voor sam@acmecorp.example, staat dat duidelijk bij de to-do: ‘Dit is niet Sam Lee.’ De afzender wordt weergegeven met het eigen adres, nooit met de naam die is gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do waarvoor iemand anders nog iets moet doen, zoals een beoordeling of antwoord, staat **Wacht op:** met die stap. De to-do staat ingeklapt in **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem weer naar voren haalt.

Hetzelfde gebeurt nadat je zelf een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline als die later vandaag is, of de volgende ochtend als de deadline al verstreken is. Er staat op wie de to-do nog wacht en de knop is **Schrijf een herinnering**: een kort concept dat je kunt controleren en versturen. De eerdere samenvatting staat onder **Details**.

Gaat een to-do over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, dan staat het onder **Details** bij **Klaar als**. Je eigen deel versturen sluit de to-do niet: hij blijft in **Wacht op anderen** staan totdat een bericht het resultaat laat zien. Daarna wordt hij vanzelf gesloten, met het resultaat en **Ongedaan maken**. Als er niets binnenkomt tegen de tijd dat je erachteraan moet gaan, komt de to-do terug met **Schrijf een herinnering**. Vertel in de chat wat als voltooid moet tellen als je dat wilt aanpassen.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de conversatie is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als alles overeenkomt en vertelt wat hij heeft gecontroleerd. Als er iets afwijkt, je akkoord is overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met een toelichting.

Staat het antwoord al bij een andere to-do, bijvoorbeeld een antwoord aan die persoon, dan wordt de wachtende to-do gesloten en verwijst hij naar die andere to-do. Er staat **Ongedaan maken** bij, zodat één antwoord één to-do oplevert.

Als het resultaat op een openbare webpagina komt te staan die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Als het resultaat op de pagina staat en dat niet zo was toen de to-do begon te wachten, wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest alleen de pagina, zoals elke bezoeker, en verstuurt nooit iets.

Staat het resultaat niet op de pagina en is de deadline nog niet verstreken, dan leest je Machine de pagina de volgende ochtend nog een keer. Anders komt de to-do terug zoals hiervoor, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, verhuist van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je een paar dagen weg bent geweest. Er is niets nieuws gebeurd als er geen nieuw bericht is en jij niets met de to-do hebt gedaan, zoals een chatbericht sturen, iets wijzigen of snoozen. Alleen de to-do bekijken telt niet.

Dringende to-do's, to-do's die binnenkort moeten gebeuren en to-do's waarvan iets onderweg is, blijven in Voor jou staan. Belangrijke to-do's, to-do's die erger worden als je wacht, to-do's die je hebt beloofd en to-do's die een doel helpen, blijven er ook staan, tenzij ze hun nut verliezen. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's in Ouder als niet nodig, net als met **Niet nodig** voor één to-do. Je kunt dit ongedaan maken met **Ongedaan maken**. Zodra er iets nieuws met een to-do gebeurt, komt hij terug in Voor jou.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** wordt hij gesloten. Je kunt dit ongedaan maken met **Ongedaan maken**. Met **Houden** blijft de to-do staan en vraagt hij het nooit meer. Als je nog een week niet antwoordt, wordt de to-do ingeklapt onder Komt later terug en telt hij niet meer mee voor het aantal op het appicoon of in het ochtendoverzicht. Als je hem opent, een chatbericht stuurt, iets wijzigt of snoozet, of als er een nieuw bericht binnenkomt, komt hij terug.

Een project waar al een tijdje niets gebeurt en geen open to-do's heeft, kan eenmaal per week een to-do krijgen met één specifieke volgende stap. Dat gebeurt maximaal drie keer per week. Lees meer bij [Projecten](projects.md).

Als je niets nodig hebt, doet je Machine een dutje en blijft je lijst leeg. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk kies je of je alle to-do's of maar één soort wilt zien. Op je telefoon en computer geldt dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, bijvoorbeeld over een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook direct naar de andere weergave: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De rij bovenaan de lijst vermeldt je laatste ochtend- of avondoverzicht en wat erin is meegeteld, bijvoorbeeld **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om het overzicht opnieuw te lezen en gebruik **Kopiëren** om het ergens te plakken. Zodra je het opent of op **×** tikt, is het op al je apparaten te vinden tot het volgende overzicht.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de weergave die je hebt gekozen.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Lees meer bij [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen waaruit de to-do mag lezen en waarnaar hij mag versturen, verhuizen mee. Met **Ongedaan maken** in de melding zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en de berichten waar hij vandaan komt daar allemaal staan, verhuist hij vanzelf naar dat gebied en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en verhuist er niets totdat je erop tikt. Een to-do die je zelf hebt toegevoegd zonder Werk of Privé te kiezen, verhuist vanzelf zodra duidelijk is waar hij thuishoort. Tot die tijd staat hij niet onder Werk of Privé en blijft hij privé.

Een to-do kan altijd de berichten lezen waar hij vandaan komt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij je om **Deze mail voor deze to-do gebruiken** te kiezen. Een werkmailbox die je als Privé hebt gemarkeerd, telt als Privé. Mail voor een ander bedrijf van je hoort bij de to-do's van dat bedrijf. Een to-do over je eigen leven, zoals familie die naar je werkadres schrijft, is vanaf het begin Privé.

Werk dat je via een privéaccount bereikt, zoals een klant op WhatsApp, een bestelling in je privé-inbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar jij hem hebt neergezet. Werk of Privé bepaalt waar een to-do verschijnt en met wie hij wordt gedeeld, nooit waar hij antwoordt: een antwoord gaat altijd naar de plek van de conversatie, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's wachten, loopt **Doorlopen** in de kop van Voor jou ze één voor één langs, in de volgorde van de lijst. Elk concept wordt volledig getoond, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je de to-do als afgerond en ga je verder. Je kunt dit ongedaan maken. Op een computer verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als gedaan, snoozet `S` hem, slaat `→` hem over en stopt Esc. De knop laat zien hoe lang het op jouw tempo duurt, bijvoorbeeld ‘2 min’. Er wordt niets verstuurd voordat je het goedkeurt.

Met **Wijzigingen vragen** verschijnt er een invoervak in plaats van de knoppen. Ctrl+Enter (⌘Enter op een Mac) verstuurt wat je hebt getypt. Met Esc ga je terug naar de to-do. De to-do toont vervolgens **Bezig met herschrijven…** met jouw woorden. Enter gaat verder terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, verschijnt het aan het einde van de reeks, met de markering **Nieuw concept**.

Als er onder het invoervak een wijziging wordt voorgesteld, tik je erop om die meteen aan te vragen.

Een to-do die je iets vraagt, staat ook in de reeks: met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, worden toegevoegd zodra ze klaar zijn. Aan het einde zie je hoeveel er zijn verstuurd of gesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest elke bron om de paar minuten, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen na ongeveer 15 seconden. Je Machine controleert de binnengekomen berichten zodra er 40 berichten wachten of het oudste bericht van een persoon 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden wel gelezen en bewaard, en om 06:30 tegelijk gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht binnenkomt. Bij Controles onder Koppelingen staat ‘'s Nachts gepauzeerd, haalt om 06:30 de achterstand in’. Als je 's nachts in de app klikt, typt of scrolt, iets in de chat schrijft of op een to-do tikt, lopen controles zoals gewoonlijk door totdat je een uur weg bent. Met **Nu checken** wordt er altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om hem te bekijken, met **Details**, waarmee Controles onder Koppelingen wordt geopend. Als er to-do's openstaan, tik je bovenaan op **Gecontroleerd 10:03**. Je ziet dan wat er bij de laatste controle is gelezen en wat dat heeft opgeleverd, met **Nu checken** erbij. Op die plek staat ook wanneer een controle plaatsvindt, is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare volgen hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's een regel met wat er is gevonden in elke gelezen bron, bijvoorbeeld ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. De regel gaat alleen over die controle. To-do's die al op je lijst staan, blijven staan zoals ze zijn. Als een nieuwe to-do op een beter moment wacht, zoals op je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do uitgesteld tot morgen 08:30’.

Tik op de regel om elke e-mailthread, chat en melding te bekijken, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden, en de nieuwe to-do of waarom er niets nodig was, zoals ‘Alleen in cc, een teamgenoot antwoordt’ of ‘Meeting staat al gepland voor donderdag’. Bij een thread wordt geen reden getoond als de controle er alleen een algemene reden voor gaf. Tik erop om het bericht en de context eromheen te lezen.

De eerste 10 worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor de context en beloftes, maar gelden niet als nieuwe mail. E-mails die je Machine zelf naar jou stuurt, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of in de lijst gezet. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Een to-do toont de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Lees meer bij [Doe het](do-it.md) en [Snoozen](snooze.md).

Bij **Nakijken en versturen** laat de regel **Aan** zien naar wie een chatbericht gaat. Bij een groep staat dat er eerst bij, met de naam en grootte, zoals ‘WhatsApp-groep · Team · 5 personen’. Bij een Slack-thread in een kanaal staat het kanaal onder **Waar**. Bij een privéchat staat de naam van de persoon.

Als een to-do is gekoppeld aan een conversatie in [Inbox](inbox.md), wordt die conversatie ook gesnoozed als je de to-do snoozet. Als je de laatste open to-do als gedaan markeert, wordt de conversatie als gedaan gemarkeerd. Als je de to-do heropent of het snoozen ongedaan maakt, komt de conversatie terug.

Bij **Wijzigingen vragen** staat wat je kunt wijzigen: hoe je het moet aanpakken of, zodra er een concept klaarstaat, wat je daarin wilt veranderen. Laat je tekst onafgemaakt staan, dan staat die er nog als je terugkomt. Met **Annuleren** gooi je hem weg.

Na **Wijzigingen opslaan** blijft de to-do op dezelfde plek staan en zie je het huidige concept nog, vervaagd en open zoals je het hebt achtergelaten. Wat je hebt gevraagd staat onder **Je wijziging wordt doorgevoerd…**, op de plek waar je het hebt getypt. **Versturen** verschijnt weer zodra het nieuwe concept klaar is en vervangt dan het oude. Als de wijziging mislukt, blijft het oude concept staan met een korte reden.

Onder een klaargezet concept kan **Andere aanpak** staan. Open dit om het tweede concept te lezen of houd het bij het eerste. Bij [Doe het](do-it.md) lees je hoe je het tweede concept gebruikt of een wijziging aanvraagt.

**Als gedaan markeren** betekent dat het is afgehandeld. Op een computer staat deze knop tussen de andere knoppen als die op één regel passen. Op een telefoon is hij meteen zichtbaar bij een klaargezette to-do zonder concept of bij een to-do die je iets vraagt. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst en er verschijnt een melding met **Ongedaan maken**. Veeg de melding weg of sleep hem met de muis weg om hem eerder te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld met een antwoord in Gmail of Slack of tijdens een meeting? Tot een dag nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting met hen die je hebt bijgewoond, in de accounts van de Werk- of Privé-kant. Dit wordt niet bij de to-do getoond. Het staat in je [export van je kennis](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat het op een andere manier wordt afgehandeld, zeg dat dan in de **Chat** van de to-do. Je Machine vermeldt alleen wat er is gewijzigd, zoals een snooze en tot wanneer. Als hij iets niet kon aanpassen, zoals een deadline, zegt hij dat.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt op vaste momenten terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt ook een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de to-do een andere naam te geven. Je kunt het ook in de chat vragen, bijvoorbeeld ‘Noem hem …’. De naam blijft staan.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van die persoon, maar niet als jij zelf antwoordt. Je ziet dan wanneer hij is teruggekomen en hij wordt behandeld als een nieuwe to-do. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens van de rekening. Rekeningen die automatisch worden betaald, zoals via automatische incasso of een opgeslagen kaart, worden geen to-do. Als een latere e-mail laat zien dat je hebt betaald, bijvoorbeeld een bevestiging van de afzender dat de betaling is ontvangen, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Een to-do die maar tot een bepaald tijdstip relevant is, zoals een bevestiging vóór een meeting, wordt na dat tijdstip vanzelf gesloten. Hij komt onder **Gedaan / afgewezen** te staan als ‘Niet meer nodig’. Met **Ongedaan maken** zet je hem een dag lang terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld omdat iemand erom is gevraagd en ja heeft gezegd, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Als iemand anders in dezelfde conversatie heeft geschreven nadat je concept is gemaakt, houdt **Versturen** het bericht tegen: ‘Niet verstuurd: nieuw bericht in de thread’. Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept te versturen zoals het is.

Als een nieuwer bericht de plannen verandert, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een reservering is geannuleerd, past The Machine zijn to-do's zelf aan. Een to-do die nog relevant is, volgt de nieuwe plannen. Als er niets meer te doen is, wordt hij verplaatst naar **Gedaan / afgewezen** als ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met de reden. Met **Ongedaan maken** zet je hem een dag lang terug.

Bij je eerste to-do's staat een korte tip met de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en de uitleg dat er niets wordt verstuurd voordat je op **Versturen** drukt. Een tip verdwijnt voorgoed zodra je de bijbehorende knop gebruikt of op × drukt.

Op je eerste dag heet de kop van To-do's je welkom en noemt hij degene die het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat als je aankomt.

Elke to-do begint met de titel. De regel eronder vermeldt op wie de to-do betrekking heeft, de organisatie als het daarover gaat (niet alleen omdat iemand er werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in Graph te openen.

Bij een naam en organisatie wordt de foto of het logo getoond als Graph die heeft. Anders worden de initialen getoond. Een logo dat op dat formaat niet goed leesbaar is, zoals witte tekst op een transparante achtergrond of een breed woordmerk, wordt ook vervangen door de beginletter.

Soms staat er een korte, gedempte regel met wat onbekend is, zoals ‘Laatste contact 12 dagen geleden per e-mail; sindsdien niets’. Deze verschijnt als het laatste contact al een tijd geleden was of onbeantwoord bleef. Ook niet-gekoppelde kanalen, zoals WhatsApp, worden genoemd. Je Machine geeft aan wat hij niet weet, in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

Een titel zegt wat er moet gebeuren en verandert alleen als dat ook verandert. Een afgeronde to-do houdt zijn titel, met daaronder hoe hij is afgelopen, bijvoorbeeld ‘Gedaan: Sam heeft het dinsdag ondertekend’.

Boven het concept staat een vage regel met het bericht waar het concept vandaan komt en het logo van de dienst. Tik erop om de conversatie in hetzelfde venster als Inbox te openen: een chat die je kunt beantwoorden als de chat zelf, met een invoerveld, of een e-mail als thread met **Antwoorden** eronder. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of het om een Slack-antwoord of e-mail gaat.

Als het concept voortbouwt op input van iemand anders, bijvoorbeeld een suggestie van een teamgenoot in Slack, staat dat erbij, zoals ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. Het verdwijnt zodra een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt weergegeven als één conversatie, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, net als in de app.

Berichten over de to-do zijn gemarkeerd met ‘Deze to-do’ en worden geopend in de weergave, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. Bij een e-mail staan de rest van de thread en de berichten eronder ingeklapt. Met **Terug naar de to-do**, herkenbaar aan een terugpijl in het menu **⋮**, sluit je het bericht en ga je terug naar de to-do.

Voeg in een e-mail- of WhatsApp-conversatie een bestand toe met de paperclip, plak een screenshot in je antwoord of sleep bestanden naar de conversatie. Lees meer bij [Inbox](inbox.md#open-and-reply).

Staat de conversatie in Inbox, dan opent **Openen in Inbox** in het menu **⋮** hem daar bij hetzelfde bericht. Gebruik de knop Terug van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst worden oudere berichten die erin zijn geciteerd ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Lees en scroll door een e-mail terwijl de afbeeldingen nog worden geladen.

Lees meer bij [Inbox](inbox.md#open-and-reply) over lange gesprekstitels, namen van afzenders en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit zoeken, Graph, antwoorden van Ask of de laatste controle. Het is gemarkeerd met ‘Dit bericht’ (of ‘Nieuwe berichten’).

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android wordt hij geopend in de Gmail-app als die op je telefoon staat.

Bij **Details** van een e-mail staat alleen wat niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets aan toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread staat ook wat er vóór het begin van de thread is gezegd. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied van de to-do (tik erop om ze te wijzigen), je laatste notitie en het resultaat van een codeeragent. Met de titel open je de chat. Een afgeronde to-do blijft kort; het bericht waar hij vandaan komt, staat onder **Details**.

Een to-do die ergens op wacht, linkt naar je laatste bericht aan die persoon en het bericht waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Een to-do maken verstuurt niets. Als je niet **Werk** of **Privé** kiest, komt hij terecht waar hij thuishoort, op basis van wie en waarover hij gaat. Je Machine vindt ook de e-mail waar de to-do een vervolg op is, zelfs als die al ouder is.

Sluit het venster voordat je de to-do toevoegt en je tekst en keuzes staan er de volgende keer nog. Bestanden worden niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14:00’ of ‘over 2 uur’. Dat kan ook in je eigen taal. Het kalenderpictogram heeft snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt op vaste momenten terug. Lees meer bij [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel maximaal 5 personen of bedrijven op wie de to-do betrekking heeft.
- Berichtpictogram: voeg het bericht toe waar de to-do over gaat: een e-mail, Slack-, Teams-, WhatsApp- of Telegram-bericht, of een ander bericht dat je Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon maak je met de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je er één.

De bestanden blijven bij de to-do en je Machine leest ze wanneer hij eraan werkt. Alleen bestanden zijn al genoeg: hij vult de to-do in op basis van een pdf of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te bekijken.
