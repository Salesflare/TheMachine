---
title: To-do's
area: cards
summary: Eén to-do voor elke zaak die je aandacht nodig heeft, klaar zodat jij akkoord kunt geven. Wat de onderdelen van een to-do betekenen.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 847134ee9ae0ee93
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per zaak, hoeveel berichten er ook bij horen.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een kwestie die is afgehandeld terwijl je weg was. De melding blijft maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt hem ook te zien.
- **Voor jou**: alles waarvoor jij aan zet bent, met bovenaan wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is je beslissing of antwoord nodig; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat dat onder de titel), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij iemand anders aan zet is (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop nog geen antwoord is gegeven op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: elke afgeronde to-do, nieuwste eerst, met het tijdstip waarop die is afgerond, zoals ‘5 minuten geleden gedaan’. To-do's die al afgerond lijken, krijgen het label **Lijkt gedaan**.

Na het versturen staat er kort waar de to-do naartoe is gegaan, bijvoorbeeld ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Een antwoord dat alleen belooft het werk te doen, zoals ‘Ik stuur het dinsdag’, laat de to-do openstaan: ‘Verstuurd. Open gehouden.’ Met **Openen** ga je naar de to-do. Zoeken vindt een to-do op titel of op de persoon naar wie die is gestuurd, ook in Later en Gedaan.

Bij **Voor jou** staan achterstallige to-do's en to-do's met een deadline uiterlijk morgen bovenaan, gevolgd door vragen van je Fleet, vervolgacties van een bord en de rest. Binnen elke groep staan de nieuwste eerst. Een to-do blijft op dezelfde plek terwijl je Machine hem voorbereidt en wanneer die klaar is. Alleen het label verandert. In de andere open groepen staan achterstallige to-do's en to-do's met een deadline uiterlijk morgen bovenaan, gevolgd door de rest, nieuwste eerst. De zijbalk houdt dezelfde volgorde aan.

**Lijkt gedaan** betekent dat je Machine ziet dat iets is afgerond, bijvoorbeeld ‘PR #3451 samengevoegd’, maar dat de to-do nog niet is gesloten. Met **Heropenen** zet je hem terug op je lijst. Je Machine leert hiervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht de melding toont, sluit die na een dag vanzelf, met **Ongedaan maken**. Anders blijft die wachten op **Als gedaan markeren**.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook vanzelf gesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: ‘Dit is Sam Lee niet.’ De persoon wordt weergegeven met het eigen e-mailadres, nooit met de naam die diegene heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do waarvoor je nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, staat **Wacht op:** met die stap. De to-do staat ingeklapt onder **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem weer naar voren haalt. Hetzelfde geldt nadat je een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline zelf als die later vandaag is, of de volgende ochtend als de deadline al voorbij is. Er staat dan bij op wie je nog wacht.

Als een to-do gaat over een resultaat dat iemand anders moet leveren, zoals een ondertekend contract, staat dat onder **Details** bij **Klaar als**. Als jij jouw deel verstuurt, wordt de to-do niet gesloten. Hij blijft onder **Wacht op anderen** staan totdat een bericht het resultaat laat zien. Daarna wordt hij vanzelf gesloten met het resultaat en **Ongedaan maken**. Als er niets binnenkomt voordat het tijd is om diegene eraan te herinneren, komt de to-do terug met **Schrijf een korte herinnering** in de chat. Wil je aanpassen wat als afgerond telt, vertel dat dan in de chat.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. De to-do wordt alleen gesloten als die overeenkomen. Je Machine vertelt ook wat hij heeft gecontroleerd. Als er iets afwijkt, je akkoord is overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Staat het antwoord van de ander al bij een andere to-do, bijvoorbeeld een antwoord op hun bericht, dan wordt de wachtende to-do gesloten en verwijst die naar de andere to-do. Je ziet ook **Ongedaan maken**, zodat één antwoord maar één to-do oplevert.

Als het resultaat op een openbare webpagina komt te staan die in de berichten wordt genoemd, zoals een artikel waarin jij wordt genoemd, leest je Machine die pagina wanneer het tijd is om diegene eraan te herinneren. Staat het resultaat erop en stond het er nog niet toen de to-do begon te wachten, dan wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest de pagina alleen, zoals elke bezoeker dat kan, en verstuurt nooit iets.

Staat het resultaat niet op de pagina en is de deadline nog niet verstreken, dan leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do zoals eerder terug, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, verplaatst van Voor jou naar **Ouder**, zodat je na een paar dagen weg eerst de nieuwe to-do's ziet. Niets nieuws betekent dat er geen nieuw bericht over is en dat jij er niets mee hebt gedaan, zoals een chatbericht sturen, iets bewerken of de to-do snoozen. Alleen de to-do bekijken telt niet.

Dringende to-do's, to-do's die bijna een deadline hebben en to-do's waarvan iets wordt verstuurd, blijven onder Voor jou staan. Met **Alles afwijzen** markeer je alle to-do's onder Ouder in één keer als niet nodig, na één bevestiging. Dat werkt net als **Niet nodig** voor één to-do, met **Ongedaan maken**. Als er iets nieuws gebeurt, komt de to-do terug onder Voor jou.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je de to-do, met **Ongedaan maken**. Met **Houden** blijft de to-do staan en vraagt hij dit nooit meer. Als je nog een week niet antwoordt, wordt de to-do ingeklapt onder Komt later terug. De teller op het appicoon en het ochtendoverzicht tellen hem dan niet meer mee. De to-do komt terug als je hem opent, een chatbericht stuurt, iets bewerkt of snoozet, of als er een nieuw bericht binnenkomt.

Eén keer per week kan een project waar het stil is geworden en waar niets openstaat een to-do krijgen met één concrete volgende stap. Dat gebeurt maximaal drie keer per week. Zie [Projecten](projects.md).

Als je aandacht nergens voor nodig is, rust je Machine uit met een lege lijst. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk kies je of je alle to-do's ziet of alleen één soort. Op je telefoon en computer staat dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook meteen naar de andere weergave: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De rij bovenaan de lijst vermeldt je laatste ochtend- of avondoverzicht en wat erin is meegeteld, bijvoorbeeld **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om het overzicht opnieuw te lezen. Met **Kopiëren** kun je het ergens plakken. Zodra je het opent of op **×** tikt, staat het op al je apparaten tot het volgende overzicht.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat er vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de weergave die je hebt geselecteerd.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** kun je het project wijzigen of de to-do ervan verwijderen. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. Wat de to-do mag lezen en versturen, verhuist mee. Met **Ongedaan maken** bij de melding zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waar hij vandaan komt daar staan, wordt hij automatisch daarheen verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar die thuishoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan de berichten lezen waar hij vandaan komt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gelabeld, geldt als Privé. Mail voor een ander bedrijf van jou komt bij de to-do's van dat bedrijf terecht. Een to-do over je eigen leven, bijvoorbeeld familie die naar je werkadres schrijft, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of ingedeeld, blijft altijd staan waar jij hem hebt gezet. Werk of Privé bepaalt waar de to-do wordt weergegeven en met wie die wordt gedeeld, nooit waar hij op antwoordt. Een antwoord gaat altijd naar de plek van het gesprek, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail binnenkwam. Hij verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's op je wachten, leidt **Doorlopen** in de kop van Voor jou je één voor één door de lijst, in de volgorde van de lijst. Je ziet elk concept helemaal, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Snoozen** en **Overslaan**. Op een computer verstuurt Enter wat op het scherm staat, snoozet `S`, slaat `→` over en stopt Esc. In de kop staat hoelang het op jouw tempo duurt, bijvoorbeeld ‘ongeveer 2 min’.

Aan het eind zie je hoeveel to-do's zijn verstuurd of gesloten en hoeveel er nog worden voorbereid.

Een to-do die je iets vraagt, wordt overgeslagen. Daarvoor is je antwoord nodig, niet een tik.

## Nu checken

Je Machine leest elke bron om de paar minuten, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen binnen ongeveer 15 seconden. Je Machine controleert wat er is binnengekomen zodra er 40 berichten wachten of het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 tegelijk gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht er is. Bij Controles onder Koppelingen staat ‘'s Nachts gepauzeerd, haalt de achterstand om 06:30 in’. Klikken, typen of scrollen in de app, schrijven in de chat of 's nachts op een to-do tikken start de controles zoals gebruikelijk, totdat je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om hem te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, staat de regel op een computer bovenaan. Je ziet daar alleen een korte regel zolang er een controle loopt, mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare hebben hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's wat je Machine heeft gevonden, uit elke gelezen bron. Bijvoorbeeld ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. De melding gaat alleen over die controle. To-do's die al op je lijst stonden, blijven staan zoals ze zijn. Als een nieuwe to-do wacht op een beter moment, zoals je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do vastgehouden tot morgen 08:30’.

Tik op de regel om elke e-mailthread, chat en melding te bekijken, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden en de nieuwe to-do, of waarom er niets nodig was, zoals ‘Alleen in Cc, een teamgenoot antwoordt’ of ‘Meeting staat al gepland voor donderdag’. Bij een thread wordt geen reden getoond als de controle alleen een algemene reden heeft opgeleverd. Tik erop om het bericht te lezen, met de berichten eromheen.

De eerste 10 worden getoond. Tik onder die berichten om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle staan.

Alleen e-mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar zijn geen nieuwe e-mail. E-mails die The Machine zelf naar je stuurt, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of vermeld. E-mail over betalingen, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Zie [Doe het](do-it.md) en [Snooze](snooze.md).

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe iets moet worden gedaan of, zodra een concept klaar is, wat daarin moet veranderen. Als je je bericht niet afmaakt, staat het er nog wanneer je terugkomt. Met **Annuleren** verwijder je het.

Met **Als gedaan markeren** geef je aan dat iets is afgehandeld. Op een computer staat deze optie bij de andere knoppen als ze op één regel passen. Op een telefoon staat hij in beeld bij een klaargezette to-do zonder concept of bij een to-do die je iets vraagt. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis weg om hem sneller te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld met een antwoord in Gmail of Slack of tijdens een meeting? Tot een dag nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting met hen waar je bij was, op de accounts voor Werk of Privé. Dit wordt niet bij de to-do getoond. Het maakt deel uit van je [export van kennis](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat iets op een andere manier wordt gedaan, zeg dat dan in de **Chat** van de to-do. Het antwoord vermeldt alleen wat er is veranderd, bijvoorbeeld een snooze en tot wanneer. Als iets niet kon worden veranderd, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: geef de to-do aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om de to-do te controleren](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert hiervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt dit ook in de chat vragen, bijvoorbeeld ‘Hernoem dit naar …’. De titel blijft staan.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, bijvoorbeeld een nieuw bericht van de ander, maar niet bij je eigen antwoord. Je ziet dan wanneer hij is teruggekomen en hij wordt als nieuw gesorteerd. De chat gaat verder waar die was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, bijvoorbeeld via een automatische incasso of een opgeslagen kaart, worden dat niet. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Een to-do die maar tot een bepaald tijdstip nodig is, bijvoorbeeld een bevestiging vóór een meeting, wordt na dat tijdstip automatisch gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet meer nodig’. Met **Ongedaan maken** zet je hem een dag lang terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij totdat Slack die heeft gelezen. Als een later bericht laat zien dat iets al is gedaan, bijvoorbeeld omdat iemand ernaar is gevraagd en ja heeft gezegd, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat het concept is gemaakt, houdt **Versturen** het tegen: ‘Niet verstuurd: nieuw bericht in de thread’. Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een boeking is geannuleerd, werkt The Machine de bijbehorende to-do's zelf bij. Een to-do die nog nodig is, volgt het nieuwe plan. Als er niets meer te doen is, wordt die verplaatst naar **Gedaan / afgewezen** met ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met de reden. Met **Ongedaan maken** zet je hem een dag lang terug.

Bij je eerste to-do's staat een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en dat er niets wordt verstuurd totdat je op **Versturen** drukt. De tip verdwijnt definitief zodra je de bijbehorende knop gebruikt of op × drukt.

Op je eerste dag heet de bovenkant van To-do's je welkom en noemt hij wie het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat wanneer je aankomt.

Elke to-do begint met de titel. De regel eronder vermeldt op wie de to-do betrekking heeft, de organisatie als die relevant is (niet alleen omdat iemand er werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam of organisatie wordt een foto of logo getoond als die in de Graph staat. Anders worden de initialen weergegeven. Als een logo op dat formaat niet leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, worden ook de initialen getoond.

Soms staat er een gedempte regel met wat niet bekend is, zoals ‘Laatste contact 12 dagen geleden per e-mail; sindsdien niets’. Deze verschijnt als het laatste contact met iemand lang geleden of onbeantwoord is, en vermeldt kanalen die niet zijn gekoppeld, zoals WhatsApp. Je Machine zegt wat hij niet weet in plaats van iets te raden.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

De titel vermeldt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do houdt zijn titel, met daaronder hoe die is afgerond, bijvoorbeeld ‘Gedaan: Sam heeft dinsdag getekend’.

Boven het concept staat op een gedempte regel van welk bericht het afkomstig is, met het logo van de dienst. Tik erop om de thread te lezen. Bij het concept staat het logo van de plek waar het naartoe gaat, zodat je meteen ziet of het een Slack-antwoord of een e-mail is.

Als het concept is gebaseerd op input van iemand anders, bijvoorbeeld een suggestie van een teamgenoot in Slack, staat dat op een regel, zoals ‘Gebaseerd op Sam in #ops’. Tik erop om het bericht te lezen. Het verdwijnt wanneer een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, net als in de app. Bij het bericht van de to-do staat ‘Deze to-do’ en het wordt in beeld geopend. Met **Eerdere berichten tonen** voeg je oudere berichten toe. Een e-mailthread wordt erboven en eronder ingeklapt weergegeven.

Een bericht wordt op dezelfde manier geopend vanuit zoeken, de Graph, antwoorden in Ask of de laatste controle, met het label ‘Dit bericht’ (of ‘Nieuwe berichten’).

Met **Openen in Gmail** open je de e-mail in het Gmail-account waarop die is binnengekomen. Op Android wordt hij geopend in de Gmail-app als je die hebt.

Onder **Details** bij een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets aan toe te voegen is, wordt er niets getoond.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. De link van een to-do naar het bijbehorende bericht opent dat bericht hier ook, met **Openen in Slack** onderaan.

Onder **Details** staan de naam, het project en het gebied (tik erop om iets te wijzigen), je laatste notitie en het resultaat van een codeeragent. De titel opent de chat. Een afgeronde to-do blijft kort. Het oorspronkelijke bericht staat onder **Details**.

Bij een to-do met ‘Wacht op’ staat een link naar je laatste bericht aan die persoon, waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat je maar wilt. Er wordt niets verstuurd als je een to-do maakt. Als je **Werk** of **Privé** niet kiest, komt de to-do terecht waar die hoort, op basis van wie en wat de to-do betreft. Je Machine zoekt ook de e-mail op waar de to-do een vervolg op is, zelfs als die ouder is.

Als je de to-do sluit voordat je hem toevoegt, staan je tekst en keuzes er de volgende keer nog. Bestanden blijven niet bewaard. Met **Weggooien** in de melding verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14:00’ of ‘over 2 uur’, ook in je eigen taal. Het kalendericoon bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waar de to-do over gaat, maximaal 5.
- Berichticoon: voeg het bericht toe waar de to-do over gaat: een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een schermafbeelding of sleep bestanden naar het formulier. Op een telefoon maak je met de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do staan en je Machine leest ze wanneer hij eraan werkt. Alleen bestanden zijn genoeg: hij vult de to-do in op basis van een PDF- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te bekijken.
