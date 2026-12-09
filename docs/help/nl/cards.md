---
title: To-do's
area: cards
summary: Eén to-do voor elke taak die op jou wacht, klaar om door jou goed te keuren. Wat de onderdelen van een to-do betekenen.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 2ddc97b38d5ebec8
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als er iets van jou nodig is. Eén to-do per onderwerp, hoeveel berichten er ook bij horen.

## Waar to-do's staan

Op de pagina **To-do's** staan ze bij elkaar:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een probleem, en die is uitgevoerd terwijl je weg was. Die blijft er maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles wat op jou wacht, met wat uiterlijk morgen moet gebeuren bovenaan. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar, en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (je moet eerst een beslissing nemen of antwoord geven; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij weet, zoals een prijs, feit of keuze, staat dat onder de titel), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, een regel die aangeeft dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapt staan hier to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapt staan hier to-do's waarbij iemand anders aan zet is (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop geen antwoord is gekomen op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, de nieuwste eerst, met het moment waarop ze zijn afgerond, zoals "Gedaan 5 minuten geleden". To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Na het versturen staat er kort waar de to-do naartoe is gegaan, zoals "Verstuurd. Verplaatst naar Gedaan." of "Verstuurd. Verplaatst naar Later tot ma." Een antwoord dat alleen belooft het werk te doen, zoals "Ik stuur het dinsdag", houdt de to-do open: "Verstuurd. Open gehouden." Met **Openen** ga je naar de to-do. Zoeken vindt een to-do op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan to-do's die te laat zijn of uiterlijk morgen moeten gebeuren bovenaan, gevolgd door vragen van je Fleet, vervolgacties van een bord en daarna de rest. Binnen elke groep staan de nieuwste eerst. Een to-do blijft op dezelfde plek staan terwijl je Machine die voorbereidt en wanneer hij is afgerond. Alleen de markering verandert. In de andere open groepen staan to-do's die te laat zijn of uiterlijk morgen moeten gebeuren bovenaan, gevolgd door de rest, met de nieuwste eerst. De zijbalk houdt dezelfde volgorde aan.

**Lijkt gedaan** betekent dat je Machine ziet dat iets klaar is, zoals "PR #3451 samengevoegd", maar dat het nog niet is afgesloten. Met **Heropenen** zet je de to-do terug op je lijst, en je Machine leert ervan. Deze to-do's worden nooit als te laat weergegeven. Als dit bij een bericht staat, wordt de to-do na een dag vanzelf afgesloten, met **Ongedaan maken**. Anders wacht hij op **Als gedaan markeren**.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook vanzelf afgesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet af.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: "Dit is niet Sam Lee." De persoon wordt weergegeven met het eigen e-mailadres, nooit met de naam die is gebruikt. Je Machine controleert dit soort berichten bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, staat **Wacht op:** met de volgende stap. De to-do staat ingeklapt onder **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem terugzet. Dat geldt ook nadat jij een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline zelf als die later vandaag is, of de volgende ochtend als de deadline al voorbij is. Er staat dan bij op wie hij nog wacht.

Als de to-do gaat over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, staat dat bij **Details** onder **Klaar als**. Je eigen deel versturen sluit de to-do niet af: hij blijft onder **Wacht op anderen** staan totdat een bericht het resultaat laat zien. Daarna wordt hij automatisch afgesloten met het resultaat en **Ongedaan maken**. Is er niets binnengekomen tegen de tijd dat je die persoon moet herinneren, dan komt de to-do terug met **Schrijf een korte herinnering** in de chat. Vertel in de chat wat als afgerond telt als je dat wilt aanpassen.

Voordat de to-do wordt afgesloten, controleert je Machine het resultaat aan de hand van wat in de conversatie is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen af als die overeenkomen, en vermeldt wat hij heeft gecontroleerd. Als er iets afwijkt, ze je goedkeuring hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Als hun antwoord al bij een andere to-do staat, bijvoorbeeld als antwoord op een bericht van jou, wordt de wachtende to-do afgesloten en verwijst hij naar die andere to-do, met **Ongedaan maken**. Zo zorgt één antwoord voor één to-do.

Als het resultaat op een openbare webpagina komt te staan die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om die persoon te herinneren. Als het resultaat erop staat en dat nog niet zo was toen de to-do begon te wachten, wordt het op dezelfde manier gecontroleerd voordat de to-do wordt afgesloten. Je Machine leest alleen de pagina, zoals elke bezoeker, en verstuurt nooit iets.

Als het resultaat niet op de pagina staat en de deadline nog niet is verstreken, leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met "Gecontroleerd" of "Kon niet openen" en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je een paar dagen weg bent geweest. Niets nieuws betekent dat er geen nieuw bericht bij is gekomen en dat jij er niets mee hebt gedaan, zoals een chatbericht sturen, iets wijzigen of snoozen. Alleen bekijken telt niet mee.

Dringende to-do's, to-do's die binnenkort moeten gebeuren en to-do's waarvan iets onderweg is, blijven onder Voor jou staan. Met **Alles afwijzen** markeer je alle to-do's onder Ouder na één bevestiging als niet nodig, net zoals **Niet nodig** dat per stuk doet, met **Ongedaan maken**. Als er iets nieuws gebeurt met een to-do, komt hij terug onder Voor jou.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem af, met **Ongedaan maken**. Met **Houden** blijft hij staan en wordt de vraag niet nog een keer gesteld. Als er nog een week geen antwoord komt, wordt de to-do ingeklapt onder Komt later terug. Het aantal op het appicoon en in het ochtendoverzicht telt hem dan niet meer mee. Als je de to-do opent, een chatbericht stuurt, iets wijzigt of snoozet, of als er een nieuw bericht binnenkomt, komt hij terug.

Eens per week kan een project waar niets meer gebeurt en geen open to-do's heeft een to-do krijgen met één specifieke volgende stap. Dat gebeurt maximaal drie keer per week. Zie [Projecten](projects.md).

Als er niets op jou wacht, dut je Machine in terwijl de lijst leeg blijft. Tijdens het controleren wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk geef je alle to-do's of alleen één soort weer. Op je telefoon en computer zie je dezelfde selectie. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook meteen over naar de andere selectie: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De rij bovenaan de lijst noemt je laatste ochtend- of avondoverzicht en wat daarin is geteld, zoals **Avondoverzicht van gisteren** · 12 afgerond, 3 open. Tik erop om dat overzicht opnieuw te lezen, met **Kopiëren** om het ergens te plakken. Zodra je het opent of op de **×** tikt, staat het op al je apparaten totdat het volgende overzicht verschijnt.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de geselecteerde categorie.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De toegang tot berichten die je Machine mag lezen en versturen, verhuist mee. Met **Ongedaan maken** bij de melding zet je de to-do terug.

Als een to-do je andere gebied nodig heeft om verder te kunnen en alle bijbehorende berichten daar staan, wordt hij automatisch daarheen verplaatst en gaat het werk verder. Anders staat er **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan altijd de berichten lezen waar hij vandaan komt. Als je Machine andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt ingesteld, telt als Privé. Mail voor een ander bedrijf van jou hoort bij de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, valt vanaf het begin onder Privé.

Werk dat je via een privéaccount bereikt, zoals een klant op WhatsApp, een bestelling in je privémailbox of een [belofte](promises.md) over werk, valt vanaf het begin onder Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar je hem hebt neergezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie hij wordt gedeeld, nooit waar hij antwoordt. Een antwoord gaat altijd naar de plek waar de conversatie plaatsvindt, ook na een verplaatsing, tenzij je iets anders kiest.

Zo'n to-do onder Privé antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij wordt nooit weergegeven in een Werk-Fleet of Team-Graph.

Als er twee of meer to-do's wachten, doorloopt **Doorlopen** in de kop van Voor jou ze één voor één, in de volgorde van de lijst. Je ziet elk concept helemaal, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je de to-do als afgerond en ga je verder, met Ongedaan maken. Op een computer verstuurt Enter wat op het scherm staat, markeert `D` de to-do als afgerond, snoozet `S` de to-do, slaat `→` hem over en stopt Esc. In de kop staat hoelang het duurt op jouw tempo, zoals "ongeveer 2 min".

Aan het einde staat hoeveel er zijn verstuurd of afgesloten en hoeveel nog worden voorbereid.

Een to-do met een vraag voor jou wordt niet meegenomen: daarvoor is een antwoord nodig, geen tik.

## Nu checken

Je Machine leest elke bron om de paar minuten, dag en nacht. Nieuwe berichten in WhatsApp, Telegram en Signal komen binnen ongeveer 15 seconden binnen. Hij controleert nieuwe berichten zodra er 40 klaarstaan of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden bij de volgende controle meegenomen, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 tegelijk gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat dan "'s Nachts gepauzeerd, haalt de achterstand om 06:30 in". Als je 's nachts in de app klikt, typt of scrolt, in de chat schrijft of op een to-do tikt, worden controles zoals gewoonlijk uitgevoerd totdat je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om die te bekijken, met **Details**. Dat opent Controles onder Koppelingen. Als er to-do's openstaan, staat de regel bovenaan op een computer. Daar staat kort iets zolang er een controle loopt, of als er een is mislukt of te laat is. Je kunt er ook naar vragen in de chat.

LinkedIn, X en Salesflare houden hun eigen tempo aan.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's een regel met wat er is gevonden, van elke gelezen bron. Bijvoorbeeld "13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's" of "· 2 nieuwe to-do's". De regel gaat alleen over die controle: to-do's die al op je lijst stonden, blijven staan zoals ze zijn. Als een nieuwe to-do moet wachten op een beter moment, zoals je ochtendoverzicht, staat erbij tot wanneer: "1 to-do uitgesteld tot morgen 08:30".

Tik op de regel om elke e-mailthread, chat en melding te bekijken, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden en de nieuwe to-do of de reden waarom er niets nodig was, zoals "Alleen in cc, een teamgenoot antwoordt" of "Meeting staat al voor donderdag gepland". Bij een thread staat geen reden als de controle alleen een algemene reden opleverde. Tik op een bericht om het te lezen, samen met de berichten eromheen.

De eerste 10 worden getoond. Tik eronder om de rest te bekijken. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer weergegeven. De regel blijft 12 uur na de controle staan.

Alleen e-mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar zijn geen nieuwe e-mail. E-mails van The Machine aan jou, zoals je ochtendoverzicht of een melding over een probleem, worden nooit gelezen of weergegeven. E-mail over facturering, je proefperiode of een uitnodiging wordt zoals gewoonlijk gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Zie [Doe het](do-it.md) en [Snooze](snooze.md).

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe iets moet worden gedaan, of, zodra een concept klaarstaat, wat daarin moet veranderen. Laat je de tekst onafgemaakt staan, dan vind je die terug als je later terugkomt. Met **Annuleren** verwijder je hem.

Met **Als gedaan markeren** geef je aan dat het is afgehandeld. Op een computer staat de knop bij de andere knoppen als ze op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept, of bij een to-do die je iets vraagt. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in de melding. Veeg het bericht weg of sleep het met de muis van de lijst om het sneller af te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld met een antwoord in Gmail of Slack of tijdens een meeting? Tot een dag nadat je **Als gedaan markeren** hebt gekozen, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting met hen die je hebt bijgewoond, op de accounts voor Werk of Privé. Dit wordt niet op de to-do weergegeven. Het is onderdeel van je [export van kennis](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Vertel in de **Chat** hoe je het anders wilt doen. Het antwoord noemt alleen wat er is veranderd, zoals snoozen en tot wanneer. Als je Machine iets niet kon wijzigen, zoals een deadline, zegt hij dat.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt het ook in de chat vragen, bijvoorbeeld "Hernoem dit naar …". Je titel blijft staan.

Met **Heropenen** zet je een afgesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van die persoon, maar niet bij je eigen antwoord. Je ziet dan wanneer hij is teruggekomen en hij wordt gesorteerd als nieuw. De chat gaat verder waar hij was gebleven, ook na een paar weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals een automatische incasso of een opgeslagen betaalkaart, worden dat niet. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender dat je betaling is ontvangen, wordt de to-do vanzelf afgesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Een to-do die alleen tot een bepaald moment van belang was, zoals een bevestiging vóór een meeting, wordt na dat moment vanzelf afgesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** als "Niet langer nodig". Met **Ongedaan maken** zet je hem een dag lang terug.

Voordat een bericht of overdracht voor iemand als klaargezet wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld omdat iemand is gevraagd en ja heeft gezegd, wordt de to-do vanzelf afgesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Als iemand anders in dezelfde conversatie heeft geschreven nadat je het concept hebt gemaakt, houdt **Versturen** het tegen: "Niet verstuurd: nieuw bericht in de thread". Bij de to-do staat dat bericht, met **Lezen** en **Opnieuw voor dit bericht**. Druk nog een keer op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld als een feest naar een andere locatie is verplaatst of een reservering is geannuleerd, werkt The Machine de to-do's zelf bij. Een to-do die nog relevant is, volgt het nieuwe plan. Als er niets meer te doen is, wordt hij verplaatst naar **Gedaan / afgewezen** als "Niet nodig". In de chat staat "Bijgewerkt:" met uitleg. Met **Ongedaan maken** zet je hem een dag lang terug.

Bij je eerste to-do's staat een korte tip met de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en de uitleg dat er niets wordt verstuurd totdat je op **Versturen** drukt. Een tip verdwijnt definitief zodra je de bijbehorende knop gebruikt of op × drukt.

Op je eerste dag begroet de bovenkant van To-do's je en wordt genoemd wie het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat zodra je er bent.

Elke to-do begint met de titel. De regel eronder geeft aan over wie het gaat, welke organisatie erbij hoort als de to-do over een organisatie gaat, het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam en organisatie wordt een foto of logo getoond als de Graph er een heeft. Anders worden de initialen weergegeven. Bij een logo dat op dat formaat niet leesbaar is, zoals witte tekst op een transparante achtergrond of een breed woordmerk, worden ook de initialen getoond.

Soms staat er een korte, grijze regel met wat niet bekend is, zoals "Laatste contact 12 dagen geleden via e-mail; sindsdien niets." Deze verschijnt als het laatste contact met die persoon oud is of onbeantwoord bleef. Ook niet-gekoppelde kanalen, zoals WhatsApp, worden genoemd. Je Machine zegt wat hij niet weet in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

De titel vermeldt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do behoudt zijn titel, met daaronder hoe hij is afgerond, zoals "Gedaan: Sam heeft het dinsdag ondertekend".

Boven het concept staat in een lichtgrijze regel van welk bericht het afkomstig is, met het logo van de dienst. Tik erop om de thread te lezen. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of het om een Slack-antwoord of e-mail gaat.

Als het concept is gebaseerd op iemands inbreng ergens anders, zoals een suggestie van een teamgenoot in Slack, staat dat erbij, bijvoorbeeld "Gebaseerd op Sam in #ops". Tik erop om dat bericht te lezen. Het verdwijnt zodra een update het concept vervangt.

Een chat, zoals Slack, WhatsApp, Telegram of Intercom, wordt als één conversatie weergegeven, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram en Signal staan je berichten rechts, net als in de app. Het bericht van de to-do is gemarkeerd als "Deze to-do" en wordt in beeld geopend. Met **Eerdere berichten tonen** voeg je oudere berichten toe. Bij een e-mail staat de rest van de thread ingeklapt erboven en eronder.

Bij een e-mail zonder opmaak worden oudere geciteerde berichten ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als ruwe tekst zoals `<mailto:…>`.

Een bericht wordt op dezelfde manier geopend vanuit zoeken, de Graph, antwoorden in Ask of de laatste controle. Het is gemarkeerd als "Dit bericht" of "Nieuwe berichten".

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop die is binnengekomen. Op Android wordt de Gmail-app geopend als je die hebt.

Bij **Details** van een e-mail staat alleen wat niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets aan toe te voegen is, wordt er niets weergegeven.

Bij een antwoord in een Slack-thread staat ook wat er is gezegd voordat de thread begon. De link van een to-do naar het bijbehorende bericht opent het hier ook, met **Openen in Slack** in het menu **⋮**.

Bij **Details** staan de naam, het project en het gebied (tik erop om ze te wijzigen), je laatste notitie en het resultaat van een codeeragent. De titel opent de chat. Een afgeronde to-do blijft kort. Het bericht waar de to-do vandaan komt, staat onder **Details**.

Een to-do met de status "Wacht op" linkt naar je laatste bericht aan die persoon, waarop je wacht: "E-mail aan Pat · di".

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Een to-do maken verstuurt niets. Als je geen **Werk** of **Privé** kiest, komt de to-do terecht waar hij hoort, op basis van wie en wat erbij hoort. Je Machine vindt ook de e-mail waarop de to-do een vervolg is, zelfs als die al ouder is.

Sluit het venster voordat je iets toevoegt, dan blijven je tekst en keuzes bewaard voor de volgende keer. Bestanden worden niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals "morgen", "volgende vr", "3 nov", "14.00 uur" of "over 2 uur". Dat kan ook in je eigen taal. Het kalenderpictogram bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waar het over gaat, maximaal 5.
- Berichtenpictogram: voeg het bericht toe waar de to-do over gaat, zoals een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon maakt de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en je Machine leest ze wanneer hij eraan werkt. Alleen bestanden zijn genoeg: je Machine vult de to-do in op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op volledige grootte te bekijken.
