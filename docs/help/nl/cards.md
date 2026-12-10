---
title: To-do's
area: cards
summary: Eén to-do per ding dat je aandacht nodig heeft, klaar om door jou goedgekeurd te worden. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4eb23ffe514ff9be
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per kwestie, hoe veel berichten er ook bij horen.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een probleem dat is afgehandeld terwijl je weg was. Hij blijft er maximaal een dag staan, tot je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles waar jij nog iets mee moet, met eerst wat uiterlijk morgen klaar moet zijn. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar; met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst moet je een beslissing nemen of antwoord geven; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat er onder de titel wat dat is), **Aan het voorbereiden…** (je Machine werkt eraan) of, bij een meetingbriefing of het dagelijkse overzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapt staan hier de to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapt staan hier de to-do's waarbij iemand anders aan zet is (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop je geen antwoord gaf bij **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij anderen hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het moment waarop ze zijn afgerond, zoals ‘Gedaan 5 minuten geleden’. To-do's die al afgerond lijken, hebben het label **Lijkt gedaan**.

Na het versturen staat er kort waar de to-do naartoe is gegaan, zoals ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Een antwoord waarin je alleen belooft het werk te doen, zoals ‘Ik stuur het dinsdag’, laat de to-do openstaan: ‘Verstuurd. Open gehouden.’ Met **Openen** ga je naar de to-do. Zoeken vindt to-do's op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst de to-do's die te laat zijn of uiterlijk morgen moeten gebeuren, dan vragen van je Fleet, daarna vervolgacties van een bord en dan de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij klaar is. Alleen het label verandert. In de andere open groepen staan de to-do's die te laat zijn of uiterlijk morgen moeten gebeuren eerst, met de rest op volgorde van nieuwste. In de zijbalk staan de groepen in dezelfde volgorde.

**Lijkt gedaan** betekent dat je Machine ziet dat iets klaar is, zoals ‘PR #3451 samengevoegd’, maar dat het nog niet is afgesloten. Met **Heropenen** zet je de to-do terug op je lijst. Je Machine leert ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat iets klaar is, wordt de to-do na een dag vanzelf afgesloten, met **Ongedaan maken**. Anders wacht hij op **Als gedaan markeren**.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook vanzelf afgesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet af.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: ‘Dit is Sam Lee niet.’ Je ziet die persoon onder het eigen e-mailadres, nooit onder de naam die diegene heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een review of antwoord, staat **Wacht op:** met de stap die nog moet gebeuren. De to-do staat ingeklapt in **Wacht op anderen**, boven Komt later terug, tot een nieuw bericht hem weer naar voren haalt. Hetzelfde geldt nadat je een vraag hebt teruggesteld: de to-do komt de ochtend voor de deadline terug, op de deadline als die later vandaag valt, of de volgende ochtend als de deadline voorbij is. Er staat dan ook op wie hij nog wacht.

Als een to-do gaat over een resultaat dat iemand anders moet leveren, zoals een ondertekend contract, staat dat bij **Details** als **Klaar als**. Je eigen deel versturen sluit de to-do niet af. Hij blijft in **Wacht op anderen** tot een bericht het resultaat laat zien. Daarna wordt hij vanzelf afgesloten, met het resultaat en **Ongedaan maken**. Als er niets binnenkomt tegen de tijd dat je erachteraan moet, komt de to-do terug met **Schrijf een korte herinnering** in de chat. Vertel in de chat wat als afgerond moet tellen als je dat wilt aanpassen.

Voordat de to-do wordt afgesloten, controleert je Machine het resultaat aan de hand van wat in de thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen af als die overeenkomen en vertelt wat hij heeft gecontroleerd. Als er iets afwijkt, ze jouw goedkeuring hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Staat hun antwoord al bij een andere to-do, bijvoorbeeld een antwoord dat je naar hen stuurde, dan wordt de to-do waarop je wacht afgesloten. Hij verwijst naar die andere to-do en heeft **Ongedaan maken**, zodat één antwoord maar één to-do oplevert.

Als het resultaat op een openbare webpagina komt te staan die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Als het resultaat op de pagina staat en dat nog niet zo was toen de to-do op de ander ging wachten, wordt het op dezelfde manier gecontroleerd voordat de to-do wordt afgesloten. Je Machine leest de pagina alleen, zoals elke bezoeker, en verstuurt nooit iets.

Staat het resultaat niet op de pagina en valt de deadline nog niet, dan leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je een paar dagen weg bent geweest. Niets nieuws betekent dat er geen nieuw bericht bij is gekomen en dat jij er niets mee hebt gedaan, zoals een chatbericht sturen, iets bewerken of snoozen. Alleen openen telt niet.

Dringende to-do's, to-do's die bijna moeten gebeuren en to-do's waarvoor al iets is verstuurd, blijven bij Voor jou. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's in Ouder als niet nodig, net als met **Niet nodig** voor één to-do. **Ongedaan maken** maakt dit ongedaan. Als er iets nieuws gebeurt met een to-do, komt hij terug bij Voor jou.

Een to-do die een week door niemand is aangeraakt, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem af, met **Ongedaan maken** als optie. **Houden** laat hem staan. Daarna wordt het nooit opnieuw gevraagd. Als er nog een week geen antwoord komt, wordt de to-do ingeklapt onder Komt later terug en telt hij niet meer mee op het appicoon of in het ochtendoverzicht. Als je hem opent, een chatbericht stuurt, iets bewerkt of snoozet, of als er een nieuw bericht binnenkomt, komt hij terug.

Eén keer per week kan een project waar het stil is geworden en geen open to-do's meer heeft, een to-do krijgen met één concrete volgende stap. Dat gebeurt maximaal drie keer per week. Zie [Projecten](projects.md).

Als niets je aandacht nodig heeft, doet je Machine een dutje en is de lijst leeg. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan in de zijbalk toon je alle to-do's of alleen een soort to-do. Op je telefoon en computer staat dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar de volledige lijst. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook rechtstreeks naar de andere groep. Tik bij **Alleen privé** op **Werk** of **Alles tonen**.

De regel bovenaan de lijst vermeldt je laatste ochtend- of avondoverzicht en wat daarin is meegeteld, zoals **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om dat overzicht opnieuw te lezen. Met **Kopiëren** kun je het ergens plakken. Zodra je het opent of op **×** tikt, staat het op al je apparaten tot het volgende overzicht.

Zonder recent overzicht staat er **Vandaag tot nu toe**: wat er vandaag is gedaan en wat nog openstaat, voor Werk en Privé of alleen voor de groep waarop je filtert.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. Wat je Machine mag lezen en versturen, verhuist mee. Met **Ongedaan maken** in de melding zet je de to-do terug.

Als een to-do je andere gebied nodig heeft om verder te kunnen en alle bijbehorende berichten daar staan, wordt hij vanzelf daarheen verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en wordt er niets verplaatst tot je erop tikt. Een to-do die je zelf hebt toegevoegd zonder Werk of Privé te kiezen, wordt vanzelf verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan altijd de berichten lezen waar hij bij hoort. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt aangemerkt, telt als Privé. Mail voor een van je andere bedrijven hoort bij de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres schrijft, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar je hem hebt neergezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie hij wordt gedeeld, nooit waar hij op antwoordt. Een antwoord gaat altijd naar de plek van het gesprek, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen en verschijnt nooit in een Werk-Fleet of Team-Graph.

Als er twee of meer to-do's zijn waarop je moet wachten, doorloop je ze met **Doorlopen** in de kop van Voor jou, één voor één en in de volgorde van de lijst. Je ziet elk volledig concept, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je de to-do als klaar en ga je verder. Je kunt dat ongedaan maken. Op een computer verstuurt Enter wat op het scherm staat, markeert `D` de to-do als klaar, snoozet `S` de to-do, slaat `→` hem over en stopt Esc. In de kop staat hoelang het duurt op jouw tempo, zoals ‘ongeveer 2 min’.

Aan het einde zie je hoeveel to-do's zijn verstuurd of afgesloten en hoeveel nog worden voorbereid.

Een to-do die je iets vraagt, wordt niet meegenomen. Daarvoor is je antwoord nodig, niet een tik.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen binnen ongeveer 15 seconden. Je Machine controleert de binnengekomen berichten zodra er 40 zijn of zodra het oudste bericht van een persoon 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog steeds gelezen en bewaard, en om 06:30 samen gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat ‘'s Nachts gepauzeerd, haalt om 06:30 de achterstand in’. Als je 's nachts in de app klikt, typt of scrolt, in de chat schrijft of op een to-do tikt, lopen controles zoals gewoonlijk door tot je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om die te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, staat de regel bovenaan op een computer. Er verschijnt daar alleen kort een regel als er een controle loopt, is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare hebben hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's wat er is gevonden, uit alle gelezen bronnen. Bijvoorbeeld: ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. Het gaat alleen om die controle. To-do's die al op je lijst staan, blijven gewoon staan. Als een nieuwe to-do op een beter moment wacht, zoals op je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do bewaard tot morgen 08:30’.

Tik op de regel om elke e-mailthread, chat en melding te bekijken, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden, en de nieuwe to-do of de reden waarom er niets nodig was, zoals ‘Alleen in cc, een teamgenoot antwoordt’ of ‘Meeting staat al voor donderdag gepland’. Bij een thread wordt geen reden getoond als de controle alleen een vage reden opleverde. Tik erop om het bericht te lezen, met de omliggende berichten.

De eerste 10 resultaten worden getoond. Tik eronder om de rest te bekijken. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer weergegeven. De regel blijft 12 uur na de controle staan.

Alleen e-mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar zijn geen nieuwe mail. E-mails van The Machine aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met daarnaast **Snoozen**. Zie [Doe het](do-it.md) en [Snooze](snooze.md).

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe de taak moet worden uitgevoerd of, zodra een concept klaarstaat, wat erin moet veranderen. Laat je de tekst onafgemaakt staan, dan staat hij er nog als je terugkomt. Met **Annuleren** gooi je hem weg.

Met **Als gedaan markeren** geef je aan dat de taak is afgehandeld. Op een computer staat deze optie bij de andere knoppen als ze op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept of bij een to-do die je iets vraagt. Anders staat hij bovenaan in **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis weg om hem sneller af te sluiten. De wijziging blijft staan.

Heb je de taak ergens anders afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack of door naar een meeting te gaan? De dag nadat je **Als gedaan markeren** hebt gekozen, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de mensen erbij, of een meeting met hen waar je bij was, op de accounts voor Werk of Privé. Dit wordt niet getoond bij de to-do. Het maakt deel uit van je [gegevensexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je die koppeling.

Wil je de taak op een andere manier laten uitvoeren, zeg dat dan in **Chat**. Het antwoord vermeldt alleen wat er is gewijzigd, zoals een snooze en tot wanneer. Als je Machine iets niet kon wijzigen, bijvoorbeeld een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om een review](ask-to-review.md).
- **Herhalen…**: de to-do [komt op vaste tijden terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel aangeven waarom: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt dat ook in de chat vragen, bijvoorbeeld: ‘Hernoem deze naar …’. Je titel blijft staan.

Met **Heropenen** zet je een afgesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van de ander, maar niet na je eigen antwoord. Je ziet dan wanneer hij is teruggekomen en hij staat tussen de nieuwe to-do's. De chat gaat verder waar je was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals via automatische incasso of een opgeslagen kaart, niet. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld doordat de afzender de betaling bevestigt, wordt de to-do vanzelf afgesloten. Je kunt hem een dag lang terughalen met **Ongedaan maken**.

Een to-do die maar tot een bepaald tijdstip van belang was, zoals een bevestiging vóór een meeting, wordt na dat tijdstip vanzelf afgesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet meer nodig’. Je kunt hem een dag lang terughalen met **Ongedaan maken**.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokken personen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al klaar is, bijvoorbeeld omdat iemand erom was gevraagd en ja heeft gezegd, wordt de to-do vanzelf afgesloten. Je kunt hem een dag lang terughalen met **Ongedaan maken**.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat je concept is gemaakt, wordt **Versturen** tegengehouden: ‘Niet verstuurd: nieuw bericht in de thread’. Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een boeking is geannuleerd, past The Machine de to-do's zelf aan. Een to-do die nog nodig is, volgt het nieuwe plan. Als er niets meer te doen is, wordt hij verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met de reden. Je kunt hem een dag lang terughalen met **Ongedaan maken**.

Bij je eerste to-do's staat een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en dat er pas iets wordt verstuurd als je op **Versturen** drukt. De tip verdwijnt voorgoed zodra je de knop gebruikt of op × drukt.

Op je eerste dag begroet de bovenkant van To-do's je en laat hij zien wie het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat wanneer je aankomt.

Elke to-do begint met de titel. De regel eronder vermeldt op wie de to-do betrekking heeft, de organisatie als die relevant is (niet alleen omdat iemand er werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam of organisatie staat een foto of logo als de Graph die heeft, anders staan er initialen. Als een logo op dat formaat niet goed leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, worden ook de initialen getoond.

Soms staat er een subtiele regel met wat niet bekend is, zoals ‘Laatste contact 12 dagen geleden via e-mail; sindsdien niets’. Die verschijnt als het laatste contact met die persoon al lang geleden was of onbeantwoord is gebleven. Ook worden niet-gekoppelde kanalen genoemd, zoals WhatsApp. Je Machine zegt wat hij niet weet in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

Een titel zegt wat er moet gebeuren en verandert alleen als dat ook verandert. Een afgeronde to-do behoudt zijn titel, met daaronder hoe hij is afgerond, zoals ‘Gedaan: Sam heeft het dinsdag ondertekend’.

Boven het concept staat op een lichte regel van welk bericht het afkomstig is, met het logo van die dienst. Tik erop om het gesprek in hetzelfde venster als het Postvak IN te openen. Een chat opent als chat waarop je kunt antwoorden, met een invoerveld. Een e-mail opent als thread met **Antwoorden** eronder. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of het om een Slack-antwoord of een e-mail gaat.

Als het concept voortkomt uit informatie van iemand anders, zoals een suggestie van een teamgenoot in Slack, staat dat op een regel, bijvoorbeeld ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. De regel verdwijnt als een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, met de oudste berichten eerst: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, net als in de app.

De berichten van de to-do zijn gemarkeerd als ‘Deze to-do’ en openen in de weergave, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. De rest van een e-mailthread wordt erboven en eronder ingeklapt weergegeven. Met **Terug naar de to-do** in het menu **⋮** sluit je het gesprek en ga je terug naar de to-do.

In een e-mail met platte tekst worden oudere geciteerde berichten ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als ruwe tekst `<mailto:…>`.

Een bericht opent op dezelfde manier vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle, met het label ‘Dit bericht’ of ‘Nieuwe berichten’.

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android opent hij in de Gmail-app als je die hebt.

Bij **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets aan toe te voegen is, zijn er geen details.

Bij een antwoord in een Slack-thread zie je ook wat er vóór het begin van de thread is gezegd. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied (tik erop om ze te wijzigen), je laatste notitie en het resultaat van een programmeeragent. De titel opent de chat. Een afgeronde to-do blijft kort; het oorspronkelijke bericht staat onder **Details**.

Bij een to-do met ‘Wacht op’ linkt de laatste regel naar je laatste bericht aan die persoon, waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Er wordt niets verstuurd als je er een maakt. Als je niet **Werk** of **Privé** kiest, komt de to-do terecht waar hij hoort, op basis van wie en waarover het gaat. Je Machine zoekt ook de e-mail op waarop de to-do een vervolg is, zelfs als die al ouder is.

Sluit je het venster voordat je de to-do toevoegt, dan staan je tekst en keuzes er de volgende keer nog. Bestanden blijven niet staan. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14:00’ of ‘over 2 uur’. Dat kan ook in je eigen taal. Met het kalenderpictogram kies je een snelle optie of **Kies een datum**.
- **Herhaalt**: de to-do komt op vaste tijden terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waar de to-do over gaat, maximaal 5.
- Berichtpictogram: voeg het bericht toe waar de to-do over gaat: een e-mail, bericht op Slack, Teams, WhatsApp, Telegram of een andere berichtendienst die The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een schermafbeelding of sleep bestanden naar het formulier. Op een telefoon kun je met de camera ernaast een foto maken. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je er een.

De bestanden blijven bij de to-do en je Machine leest ze wanneer hij eraan werkt. Je kunt ook alleen bestanden toevoegen. Je Machine vult de to-do dan in op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op volledig formaat te bekijken.
