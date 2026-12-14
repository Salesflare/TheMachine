---
title: To-do's
area: cards
summary: Eén to-do per zaak waarvoor je iets moet doen, klaar voor jouw akkoord. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 535edd221e88a5a2
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als er iets van je nodig is. Eén to-do per zaak, ongeacht hoeveel berichten erbij horen.

Een chat waarop je al hebt geantwoord, een supportgesprek dat je team afhandelt of een voorstel waar niemand om heeft gevraagd, komt meestal niet op je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze bij elkaar:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een probleem, dat is afgehandeld terwijl je weg was. Deze blijft maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles wat op jou wacht, met bovenaan wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is jouw beslissing of antwoord nodig; als het werk niet verder kan of niet kan worden gebruikt zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat er onder de titel wat nodig is), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop geen antwoord is gegeven bij **Nog nodig?** (hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Bekijk [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, nieuwste eerst, met het tijdstip waarop ze zijn afgerond, zoals "5 minuten geleden afgerond". To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte uitleg over een keuze van je Machine, bijvoorbeeld waarom hij een ander tijdstip heeft gekozen. Tik op de uitleg om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen uitleg. Hij gebruikt bronnen uit het eigen gebied van de to-do en laat bronnen weg die privé zijn gehouden.

Na het versturen staat er kort waar de to-do naartoe is gegaan, bijvoorbeeld "Verstuurd. Verplaatst naar Gedaan." of "Verstuurd. Verplaatst naar Later tot ma." Een antwoord dat alleen belooft dat het werk wordt gedaan, zoals "Ik stuur het dinsdag", laat de to-do open: "Verstuurd. Open gelaten." Met **Openen** ga je naar de to-do. Je kunt een to-do zoeken op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst to-do's die te laat zijn of uiterlijk morgen moeten gebeuren, daarna vragen uit je Fleet, vervolgens vervolgacties van een bord en dan de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij klaar is: alleen de markering verandert. In de andere open groepen staan eerst to-do's die te laat zijn of uiterlijk morgen moeten gebeuren, daarna de rest, nieuwste eerst. De zijbalk houdt dezelfde volgorde aan.

Na wat binnenkort moet gebeuren, komen de to-do's die het belangrijkst zijn. To-do's die aan belang verliezen, komen onderaan. Je Machine beoordeelt dit op basis van wat hij al weet: hoe belangrijk het is, of je iets hebt beloofd, of er deze week een deadline is, hoe close je bent met de betrokkenen en of wachten het erger of minder relevant maakt. Je hoeft niets in te stellen en er zijn geen extra AI-kosten.

Als [doelen](dashboard.md) zijn ingeschakeld, komt een to-do die een van je doelen dichterbij brengt vóór andere to-do's die niet binnenkort moeten gebeuren. Er staat dan **Helpt:** met het doel eronder.

**Lijkt gedaan** betekent dat je Machine een aanwijzing heeft gevonden dat het werk klaar is. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat getoond. Als een bericht laat zien dat het werk klaar is, wordt de to-do na een dag automatisch gesloten, met **Ongedaan maken**. Anders wacht hij op **Als gedaan markeren**.

Als een bericht laat zien dat het werk al klaar was voordat de eerste melding gepland stond, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do waarvoor alleen een antwoord nodig is, wordt automatisch gesloten zodra je Machine het antwoord leest dat je hebt verstuurd, bijvoorbeeld in Gmail of Slack. Alleen een emoji of een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: "Dit is Sam Lee niet." De afzender wordt getoond met het eigen adres, nooit met de naam die die persoon heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een review of antwoord, staat **Wacht op:** met die stap. De to-do staat ingeklapt onder **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem weer naar voren haalt. Hetzelfde geldt nadat je zelf een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline als die later vandaag is, of de volgende ochtend als de deadline al voorbij is. Er staat dan op wie hij nog wacht.

Als een to-do gaat over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, toont **Details** dit bij **Klaar als**. Je eigen deel versturen sluit de to-do niet: hij blijft onder **Wacht op anderen** staan totdat een bericht het resultaat bevestigt. Daarna wordt hij automatisch gesloten met het resultaat en **Ongedaan maken**. Als er niets binnenkomt voordat het tijd is om die persoon eraan te herinneren, komt de to-do terug met **Schrijf een korte herinnering** in de chat. Vertel in de chat wat als afgerond moet tellen als je dat wilt wijzigen.

Voordat hij wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als alles overeenkomt en laat zien wat hij heeft gecontroleerd. Als er iets afwijkt, ze jouw akkoord hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Als het antwoord al bij een andere to-do staat, bijvoorbeeld bij een antwoord aan die persoon, wordt de wachtende to-do gesloten en daarnaar verwezen, met **Ongedaan maken**. Zo hoort één antwoord bij één to-do.

Als het resultaat verschijnt op een openbare webpagina die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om die persoon eraan te herinneren. Als het resultaat op de pagina staat en dat nog niet zo was toen de to-do begon te wachten, wordt het resultaat op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest de pagina alleen, zoals elke bezoeker dat zou doen, en verstuurt nooit iets.

Als het resultaat niet op de pagina staat en de deadline nog niet is verstreken, leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met "Gecontroleerd" of "Kon niet openen" en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**, zodat recente to-do's bovenaan staan als je een paar dagen weg bent geweest. Niets nieuws betekent dat er geen nieuw bericht is en dat je zelf niets met de to-do hebt gedaan, zoals een chatbericht sturen, iets bewerken of snoozen. Alleen de to-do bekijken telt niet.

Dringende to-do's, to-do's die binnenkort moeten gebeuren en to-do's waarvan iets wordt verstuurd, blijven onder Voor jou staan. Dat geldt ook voor belangrijke to-do's, to-do's die erger worden als je wacht, to-do's die je hebt beloofd en to-do's die een doel helpen, tenzij ze aan belang verliezen. **Alles afwijzen** markeert na één bevestiging elke to-do onder Ouder als niet nodig. Je kunt ze ook één voor één als **Niet nodig** markeren, met **Ongedaan maken**. Als er iets nieuws gebeurt, komt de to-do terug onder Voor jou.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je de to-do, met **Ongedaan maken**. **Houden** laat hem staan en de vraag wordt niet opnieuw gesteld. Als er nog een week geen antwoord komt, wordt de to-do ingeklapt onder Komt later terug. Hij telt dan niet meer mee voor het aantal op het appicoon en in het ochtendoverzicht. Als je de to-do opent, een chatbericht stuurt, iets bewerkt, snoozet of er een nieuw bericht binnenkomt, komt hij terug.

Eén keer per week kan een project dat stil is gevallen en geen open to-do's heeft, een to-do krijgen met één specifieke volgende stap. Dat gebeurt maximaal drie keer per week. Bekijk [Projecten](projects.md).

Als er niets van je nodig is, wacht je Machine tot er iets op de lijst komt. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk kun je alle to-do's of één soort bekijken. Op je telefoon en computer wordt dezelfde keuze gebruikt. Als Werk of Privé is geselecteerd, ga je met **Alles tonen** terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst kun je ook meteen naar de andere selectie gaan: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De rij bovenaan de lijst vermeldt je laatste ochtend- of avondoverzicht en wat erin is meegeteld, bijvoorbeeld **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om het overzicht opnieuw te lezen. Met **Kopiëren** kun je het overal plakken. Zodra je het opent of op **×** tikt, staat het op al je apparaten totdat het volgende overzicht verschijnt.

Zonder recent overzicht staat er **Vandaag tot nu toe**: wat er vandaag is gedaan en wat nog openstaat, voor Werk en Privé of alleen voor de selectie die je hebt gemaakt.

Bij een to-do van een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** kun je het project wijzigen of de to-do ervan loskoppelen. Bekijk [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen die de to-do mag lezen en van waaruit hij mag versturen, veranderen mee. Met **Ongedaan maken** bij de melding verplaats je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waaruit hij is ontstaan daar staan, wordt hij vanzelf verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij bij geen van beide en blijft hij privé.

Een to-do kan altijd de berichten lezen waaruit hij is ontstaan. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gemarkeerd, telt als Privé. Mail voor een ander bedrijf van jou hoort bij de to-do's van dat bedrijf. Een to-do over je eigen leven, zoals familie die naar je werkadres schrijft, is vanaf het begin Privé.

Werk dat je via een privéaccount bereikt, zoals een klant op WhatsApp, een bestelling in je privémailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar jij hem hebt gezet. Werk of Privé bepaalt waar een to-do verschijnt en met wie hij wordt gedeeld, nooit waarvandaan hij antwoordt: een antwoord gaat altijd naar de plek waar het gesprek plaatsvindt, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n privéto-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's wachten, doorloopt **Doorlopen** in de kop van Voor jou ze één voor één, in de volgorde van de lijst. Je ziet elk concept helemaal, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je de to-do als afgerond en ga je verder, met Ongedaan maken. Op een computer verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als afgerond, snoozet `S` de to-do, slaat `→` hem over en stopt Esc. In de kop staat hoelang het duurt als je jouw tempo aanhoudt, bijvoorbeeld "ongeveer 2 min".

Met **Wijzigingen vragen** verschijnt er een invoerveld in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. De to-do toont daarna **Bezig met herschrijven…** met jouw woorden. Met Enter ga je verder terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, verschijnt het aan het einde van de reeks, gemarkeerd als **Nieuw concept**.

Als er onder het invoerveld een wijziging wordt voorgesteld, tik je erop om die meteen aan te vragen.

Ook een to-do met een vraag voor jou komt in de reeks: met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, doen mee zodra ze klaar zijn. Aan het einde staat hoeveel er zijn verstuurd of gesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen ongeveer 15 seconden binnen. Je Machine controleert de binnengekomen berichten zodra er 40 wachten of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 samen gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat: "'s Nachts gepauzeerd, haalt om 06:30 in". Als je 's nachts in de app klikt, typt of scrolt, in de chat schrijft of op een to-do tikt, worden de controles weer zoals gewoonlijk uitgevoerd totdat je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om hem te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, vind je deze optie bovenaan op een computer. Daar verschijnt alleen een korte regel als er een controle plaatsvindt of als die is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare houden hun eigen tempo aan.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's wat er is gevonden in alle gelezen bronnen, bijvoorbeeld "13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's" of "· 2 nieuwe to-do's". Dit gaat alleen over die controle: to-do's die al op je lijst staan, blijven staan zoals ze zijn. Als een nieuwe to-do wacht op een beter moment, zoals je ochtendoverzicht, staat erbij tot wanneer: "1 to-do uitgesteld tot morgen 08:30".

Tik op de regel om alle e-mailthreads, chats en meldingen te zien, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden, en de nieuwe to-do of de reden waarom er niets nodig was, zoals "Alleen in cc, een teamgenoot antwoordt" of "Meeting staat al gepland voor donderdag". Bij een thread staat geen reden als de controle alleen een vage reden opleverde. Tik erop om het bericht te lezen, met de berichten eromheen.

De eerste 10 worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails die je Machine zelf naar je verstuurt, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of getoond. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Bekijk [Doe het](do-it.md) en [Snoozen](snooze.md).

Als een to-do is gekoppeld aan een gesprek in [Inbox](inbox.md), wordt het gesprek ook gesnoozed als je de to-do snoozet. Als je de laatste open to-do afrondt, wordt het gesprek afgerond. Als je de to-do heropent of het snoozen ongedaan maakt, komt het gesprek ook terug.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe het moet worden gedaan of, zodra een concept klaar is, wat daarin moet veranderen. Als je het bericht nog niet af hebt, staat het er wanneer je terugkomt. Met **Annuleren** gooi je het weg.

Bij een klaargezet concept kan **Andere aanpak** eronder staan. Open deze optie om het tweede concept te lezen, of houd het eerste. In [Doe het](do-it.md) lees je hoe je het tweede concept gebruikt of een wijziging aanvraagt.

**Als gedaan markeren** betekent dat het is afgehandeld. Op een computer staat de knop tussen de andere knoppen als die op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept of bij een to-do die je iets vraagt. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in het bericht. Veeg het bericht weg of sleep het met de muis van het scherm om het eerder te sluiten. De wijziging blijft behouden.

Heb je het ergens anders gedaan, bijvoorbeeld door te antwoorden in Gmail of Slack of door een meeting te hebben? Tot een dag nadat je **Als gedaan markeren** hebt gebruikt, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting met hen die je hebt bijgewoond, via de accounts voor Werk of Privé. Dit verschijnt niet bij de to-do. Het is onderdeel van je [export van kennis](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Als je wilt dat het op een andere manier wordt gedaan, zeg dat dan in de **Chat** van de to-do. In het antwoord staat alleen wat er is veranderd, zoals dat de to-do is gesnoozed en tot wanneer. Als iets niet kon worden aangepast, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: wijs de to-do toe aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om een review](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel aangeven waarom: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert hiervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt het ook in de chat vragen, bijvoorbeeld: "Hernoem naar …". De titel blijft van jou.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van die persoon, maar niet na je eigen antwoord. Je ziet dan wanneer hij is teruggekomen en hij wordt gesorteerd als nieuw. De chat gaat verder waar je gebleven was, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de vervaldatum en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals via automatische incasso of een opgeslagen kaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender dat de betaling is ontvangen, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** zet je hem een dag terug.

Een to-do die maar tot een bepaalde tijd relevant was, zoals een bevestiging vóór een meeting, wordt na die tijd vanzelf gesloten. Hij wordt onder **Gedaan / afgewezen** gezet als "Niet langer nodig". Met **Ongedaan maken** zet je hem een dag terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij totdat Slack ze heeft gelezen. Als een later bericht laat zien dat het al is afgehandeld, bijvoorbeeld omdat iemand iets heeft gevraagd en een bevestigend antwoord kreeg, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** zet je hem een dag terug.

Als iemand anders iets in hetzelfde gesprek heeft geschreven nadat het concept is gemaakt, wordt **Versturen** tegengehouden: "Niet verstuurd: nieuw bericht in de thread". Bij de to-do wordt dat bericht getoond met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld doordat een feest naar een andere locatie verhuist of een boeking wordt geannuleerd, werkt The Machine zijn to-do's automatisch bij. Een to-do die nog relevant is, volgt het nieuwe plan. Als er niets meer te doen is, wordt hij onder **Gedaan / afgewezen** gezet als "Niet nodig". In de chat staat "Bijgewerkt:" met de reden en met **Ongedaan maken** zet je hem een dag terug.

Bij je eerste to-do's krijg je een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en over het feit dat er niets wordt verstuurd totdat je op **Versturen** drukt. De tip verdwijnt voorgoed zodra je de knop gebruikt of op × drukt.

Op je eerste dag heet de bovenkant van To-do's je welkom en staat er wie het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat zodra je er bent.

Elke to-do begint met de titel. De regel eronder geeft aan over wie de to-do gaat, welke organisatie erbij hoort als die relevant is (niet alleen omdat iemand daar werkt), het project, Werk of Privé en wanneer het bericht is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam en organisatie wordt een foto of logo getoond als de Graph die heeft. Anders worden initialen getoond. Een logo dat op dat formaat niet goed leesbaar is, zoals witte tekst op een transparante achtergrond of een breed woordmerk, wordt ook met initialen weergegeven.

Soms staat er een subtiele regel met informatie die niet bekend is, zoals "Laatste contact 12 dagen geleden via e-mail; sindsdien niets." Deze verschijnt als het laatste contact lang geleden of onbeantwoord is, en vermeldt kanalen die niet zijn gekoppeld, zoals WhatsApp. Je Machine zegt wat hij niet weet, in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

De titel beschrijft wat er moet gebeuren en verandert alleen als dat nodig is. Een afgeronde to-do houdt zijn titel, met daaronder hoe hij is afgerond, bijvoorbeeld "Gedaan: Sam heeft het dinsdag ondertekend".

Boven het concept staat op een subtiele regel uit welk bericht het afkomstig is, met het logo van de bijbehorende dienst. Tik erop om het gesprek te openen in hetzelfde venster als Inbox: een chat die je kunt beantwoorden als chat, met een invoerveld, of een e-mail als thread met **Antwoorden** eronder. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of het een Slack-antwoord of e-mail is.

Als het concept is gebaseerd op iemands bijdrage ergens anders, zoals een suggestie van een teamgenoot in Slack, staat dat erbij, bijvoorbeeld "Gebaseerd op Sam in #ops". Tik erop om dat bericht te lezen. De melding verdwijnt wanneer een bijgewerkt concept hem vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, net als in de app.

De berichten die bij de to-do horen, zijn gemarkeerd als "Deze to-do" en worden open weergegeven in een chat of e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, zie je oudere berichten. Bij een e-mail wordt de rest van de thread erboven en eronder ingeklapt weergegeven. Met **Terug naar de to-do**, te vinden onder het pijltje terug in het menu **⋮**, sluit je het gesprek en ga je terug naar de to-do.

Gebruik in een e-mail- of WhatsApp-gesprek de paperclip, plak een screenshot in je antwoord of sleep bestanden naar het gesprek. Bekijk [Inbox](inbox.md#open-and-reply).

Staat het gesprek in je Inbox? Met **Openen in Inbox** in het menu **⋮** open je het daar bij hetzelfde bericht. Gebruik de knop Terug van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst worden oudere berichten die worden geciteerd ingeklapt achter **•••**, zoals in Gmail. Klik erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoor scrollen terwijl de afbeeldingen nog laden.

Bekijk [Inbox](inbox.md#open-and-reply) voor lange gesprekstitels, afzendernamen en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle. Het is gemarkeerd als "Dit bericht" of "Nieuwe berichten".

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop die is binnengekomen. Op Android wordt de Gmail-app geopend als je die hebt.

Onder **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets toe te voegen is, wordt er niets getoond.

Bij een antwoord in een Slack-thread staat ook wat er vóór het begin van de thread is gezegd. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project, het gebied (tik erop om dit te wijzigen), je laatste notitie en het resultaat van een codeeragent. De titel opent de chat. Een afgeronde to-do blijft kort; het bericht waaruit hij is ontstaan, staat onder **Details**.

Bij een to-do met "Wacht op" staat een link naar je laatste bericht aan die persoon en het bericht waarop je wacht: "E-mail aan Pat · di".

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Een to-do maken verstuurt niets. Als je geen **Werk** of **Privé** kiest, komt hij terecht waar hij thuishoort, op basis van wie en wat de to-do betreft. Je Machine zoekt ook de e-mail op waar de to-do bij hoort, zelfs als die al ouder is.

Sluit het venster voordat je de to-do toevoegt en je tekst en keuzes staan er de volgende keer nog. Bestanden blijven niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals "morgen", "volgende vr", "3 nov", "14:00" of "over 2 uur". Je kunt dit ook in je eigen taal doen. Het kalenderpictogram bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Bekijk [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waarop de to-do betrekking heeft, maximaal 5.
- Berichtenpictogram: voeg het bericht toe waar de to-do over gaat: een e-mail, Slack-, Teams-, WhatsApp- of Telegram-bericht, of een ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon kun je met de camera ernaast een foto maken. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en The Machine leest ze wanneer hij ermee aan de slag gaat. Alleen bestanden toevoegen is genoeg: The Machine vult de to-do in op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op volledig formaat te bekijken.
