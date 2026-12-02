---
title: To-do's
area: cards
summary: Eén to-do voor elke zaak die je aandacht nodig heeft, klaar om door jou goedgekeurd te worden. Lees wat de onderdelen van een to-do betekenen.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4471cfb0ee7f553f
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per zaak, ongeacht hoeveel berichten erbij horen.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, bijvoorbeeld een formulier of een probleem, en die is afgerond terwijl je weg was. Hij blijft er staan totdat je op **Begrepen** tikt, maximaal één dag. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles wat op jou wacht, met wat uiterlijk morgen moet gebeuren bovenaan. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar, en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is jouw beslissing of antwoord nodig; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij weet, zoals een prijs, feit of keuze, staat dat onder de titel), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, dat het alleen bedoeld is om te lezen en er niets hoeft te gebeuren (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop je **Nog nodig?** niet hebt beantwoord (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Lees meer bij [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, nieuwste eerst, met het tijdstip waarop ze zijn afgerond, zoals "Gedaan 5 minuten geleden". To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Nadat je iets hebt verstuurd, staat er kort waar de to-do naartoe is verplaatst, bijvoorbeeld "Verstuurd. Verplaatst naar Gedaan." of "Verstuurd. Verplaatst naar Later tot ma." Een antwoord waarin je alleen belooft het werk te doen, zoals "Ik stuur het dinsdag", laat de to-do openstaan: "Verstuurd. Open gelaten." Met **Openen** ga je ernaartoe. Zoeken vindt to-do's op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst to-do's waarvan de deadline is verstreken of die uiterlijk morgen af moeten, dan vragen van je Fleet, vervolgens vervolgacties van een bord en daarna de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek terwijl je Machine eraan werkt en nadat hij is afgerond. Alleen de markering verandert. In de andere open groepen staan to-do's waarvan de deadline is verstreken of die uiterlijk morgen af moeten bovenaan, gevolgd door de rest, nieuwste eerst. De zijbalk houdt dezelfde volgorde aan.

**Lijkt gedaan** betekent dat je Machine ziet dat iets is afgerond, zoals "PR #3451 samengevoegd", maar dat het nog niet is gesloten. Met **Heropenen** zet je het terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat gemarkeerd. Als een bericht laat zien dat iets is afgerond, wordt de to-do na een dag vanzelf gesloten, met **Ongedaan maken**. In andere gevallen wacht hij op **Als gedaan markeren**.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook vanzelf gesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Komt een bericht van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example? Dan zegt de to-do dat duidelijk: "Dit is niet Sam Lee." De afzender wordt weergegeven met het eigen e-mailadres, nooit met de naam die die persoon heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Een to-do die nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, vermeldt bij **Wacht op:** welke stap dat is. Hij staat ingeklapt onder **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem weer naar voren haalt. Dat geldt ook nadat je een wedervraag hebt gesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline zelf als die later die dag valt, of de volgende ochtend als de deadline voorbij is. Er staat dan op wie hij nog wacht.

Als een to-do gaat over een resultaat dat iemand anders moet leveren, zoals een ondertekend contract, staat dat bij **Details** onder **Klaar als**. Je eigen deel versturen sluit de to-do niet. Hij blijft bij **Wacht op anderen** staan totdat een bericht het resultaat laat zien. Daarna wordt hij vanzelf gesloten, met het resultaat en **Ongedaan maken**. Als er niets binnenkomt tegen de tijd dat je de ander moet herinneren, komt de to-do terug met **Schrijf een korte herinnering** in de chat. Vertel in de chat wat als afgerond moet tellen als je dat wilt aanpassen.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de thread is afgesproken, zoals de prijs, tekst of link die je hebt gestuurd. Hij sluit de to-do alleen als alles overeenkomt en vertelt wat hij heeft gecontroleerd. Als iets afwijkt, je goedkeuring is overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug en staat erbij waarom.

Als het resultaat op een openbare webpagina komt die in de berichten wordt genoemd, bijvoorbeeld een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om de ander eraan te herinneren. Staat het resultaat erop en stond het er nog niet toen de to-do begon te wachten, dan wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest alleen de pagina, zoals elke bezoeker dat zou doen, en verstuurt nooit iets.

Staat het resultaat niet op de pagina en is de deadline nog niet verstreken, dan leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met "Gecontroleerd" of "Kon niet openen" en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, gaat van Voor jou naar **Ouder**. Zo staan nieuwe to-do's bovenaan als je na een paar dagen terugkomt. Niets nieuws betekent dat er geen nieuw bericht is en dat jij niets met de to-do hebt gedaan, zoals een chatbericht sturen, iets bewerken of snoozen. Alleen de to-do bekijken telt niet.

Dringende to-do's, to-do's met een naderende deadline en to-do's waarvan iets onderweg is, blijven bij Voor jou staan. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's onder Ouder als niet nodig. Dat werkt net als **Niet nodig**, waarmee je ze één voor één afwijst, en je kunt het met **Ongedaan maken** terugdraaien. Door iets nieuws komt een to-do weer bij Voor jou te staan.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem, met **Ongedaan maken** om dat terug te draaien. Met **Houden** laat je hem staan. De vraag komt dan niet meer terug. Als je nog een week niet antwoordt, wordt de to-do ingeklapt onder Komt later terug en telt hij niet meer mee voor het aantal op het appicoon of het ochtendoverzicht. Als je hem opent, een chatbericht stuurt, hem bewerkt of snoozet, of als er een nieuw bericht binnenkomt, komt hij terug.

Een project waar niets meer gebeurt en geen openstaande to-do's heeft, kan één keer per week een to-do krijgen met één concrete volgende stap. Dat gebeurt maximaal drie keer per week. Lees meer bij [Projecten](projects.md).

Als niets je aandacht nodig heeft, rust je Machine uit op een lege lijst. Terwijl hij controleert, wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk kies je of je alle to-do's of alleen één soort ziet. Op je telefoon en computer zie je dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, bijvoorbeeld een onderdeel dat steeds opnieuw opstart, is geen Werk- of Privéto-do en verschijnt alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook meteen over naar de andere weergave. Tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De regel bovenaan de lijst vermeldt je laatste ochtend- of avondoverzicht en wat erin is meegeteld, bijvoorbeeld **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om het overzicht opnieuw te lezen. Met **Kopiëren** kun je het overal plakken. Zodra je het opent of op de **×** tikt, staat het op al je apparaten, tot het volgende overzicht.

Als er geen recent overzicht is, zie je **Vandaag tot nu toe**: wat er vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de weergave die je hebt gekozen.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Lees meer bij [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De berichten die hij mag lezen en versturen verhuizen mee. Met **Ongedaan maken** bij de melding zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle bijbehorende berichten daar staan, wordt hij daar vanzelf naartoe verplaatst en gaat hij verder. Anders zie je **Naar Werk verplaatsen**. Er wordt pas iets verplaatst als je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij bij geen van beide en blijft hij privé.

Een to-do kan altijd de berichten lezen waaruit hij is ontstaan. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gemarkeerd, telt als Privé. Mail voor een ander bedrijf van jou hoort bij de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres schrijft, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar je hem hebt neergezet. Werk of Privé bepaalt waar een to-do verschijnt en met wie hij wordt gedeeld, maar niet waar hij op antwoordt. Een antwoord gaat altijd naar de plek van het gesprek, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's op je wachten, doorloop je ze met **Doorlopen** bovenaan Voor jou, één voor één in de volgorde van de lijst. Je ziet elk concept volledig, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Snoozen** en **Overslaan**. Op een computer verstuur je met Enter wat op het scherm staat, snooze je met `S`, sla je over met `→` en stop je met Esc. Bovenaan staat hoelang het duurt als je je eigen tempo aanhoudt, bijvoorbeeld "ongeveer 2 min".

Aan het einde zie je hoeveel to-do's zijn verstuurd of gesloten en hoeveel er nog worden voorbereid.

Een to-do die je iets vraagt, wordt overgeslagen. Hij wacht op je antwoord, niet op een tik.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Hij controleert nieuwe berichten zodra er 40 zijn of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen gaan mee met de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, staan controles stil. Nieuwe berichten worden wel gelezen en bewaard, en om 06:30 tegelijk gecontroleerd, zodat je to-do's klaarstaan vóór je ochtendoverzicht. Bij Koppelingen staat onder Controles: "'s Nachts gepauzeerd, haalt berichten om 06:30 in". Klik, typ of scroll je in de app, schrijf je in de chat of tik je 's nachts op een to-do, dan verlopen controles zoals gewoonlijk totdat je een uur weg bent geweest. Met **Nu checken** wordt er altijd meteen gecontroleerd.

Met **Nu checken** leest je Machine meteen alle bronnen. Als er niets openstaat, tik je op de regel van je Machine om die te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, staat de regel bovenaan op een computer. Je ziet hem alleen als er een controle bezig is, is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare bepalen zelf hoe vaak ze worden gecontroleerd.

## Laatste check

Na een controle waarbij nieuwe berichten zijn gelezen, staat boven je to-do's wat er is gevonden in alle gecontroleerde bronnen, bijvoorbeeld "13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's" of "· 2 nieuwe to-do's". De melding gaat alleen over die controle. To-do's die al op je lijst staan, blijven gewoon staan. Als een nieuwe to-do op een beter moment wacht, bijvoorbeeld op je ochtendoverzicht, staat erbij tot wanneer: "1 to-do bewaard tot morgen 08:30".

Tik op de regel om elke e-mailthread, chat en melding te bekijken, met het icoon van de bijbehorende bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden, en de nieuwe to-do of waarom die niet nodig was, zoals "Alleen in cc, een teamgenoot antwoordt" of "Meeting staat al gepland voor donderdag". Bij een thread staat geen reden als de controle alleen een algemene reden gaf. Tik erop om het bericht te lezen, samen met de berichten eromheen.

De eerste 10 resultaten worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat bevat. Een Android-melding over een bericht dat al in de lijst staat, verschijnt maar één keer. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails die je Machine zelf naar je stuurt, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of getoond. Berichten over facturering, je proefperiode of een uitnodiging worden zoals gewoonlijk gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het** of **Nakijken en versturen**, met **Snoozen** ernaast. Lees meer bij [Doe het](do-it.md) en [Snooze](snooze.md).

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe iets moet worden gedaan of, zodra een concept klaarstaat, wat je eraan wilt wijzigen. Laat je de tekst staan zonder hem te versturen, dan staat hij er nog als je terugkomt. Met **Annuleren** gooi je hem weg.

Met **Als gedaan markeren** geef je aan dat iets is afgehandeld. Op een computer staat de knop tussen de andere knoppen als die op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept en bij een to-do die je iets vraagt. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen uit de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis weg om de to-do sneller te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld met een antwoord in Gmail of Slack of tijdens een meeting? Tot een dag nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokken personen, of een meeting met hen die je hebt bijgewoond, op de accounts voor Werk of Privé. Dit is niet zichtbaar op de to-do. Het maakt deel uit van je [kennisexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat iets op een andere manier wordt afgehandeld, zeg dat dan in de **Chat** van de to-do. In het antwoord staat alleen wat er is gewijzigd, bijvoorbeeld dat de to-do is gesnoozed en tot wanneer. Als iets niet kon worden gewijzigd, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: geef de to-do aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om de to-do te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt op vaste momenten terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel aangeven waarom: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt het ook in de chat vragen, bijvoorbeeld: "Hernoem dit naar …". De titel blijft behouden.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van de ander, maar niet na je eigen antwoord. Je ziet dan wanneer de to-do is teruggekomen en hij staat tussen de nieuwe to-do's. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals een automatische incasso of een opgeslagen betaalkaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld doordat de afzender bevestigt dat je betaling is ontvangen, wordt de to-do vanzelf gesloten. Je kunt hem één dag lang terugzetten met **Ongedaan maken**.

Een to-do die maar tot een bepaald tijdstip van belang was, zoals een bevestiging vóór een meeting, wordt na dat tijdstip vanzelf gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding "Niet meer nodig". Je kunt hem één dag lang terugzetten met **Ongedaan maken**.

Voordat een bericht of overdracht voor iemand als klaargezet wordt weergegeven, controleert je Machine je recente chats met de betrokken personen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat iets al is afgehandeld, bijvoorbeeld omdat iemand erom was gevraagd en ja heeft gezegd, wordt de to-do vanzelf gesloten. Je kunt hem één dag lang terugzetten met **Ongedaan maken**.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat het concept is gemaakt, houdt **Versturen** het tegen: "Niet verstuurd: nieuw bericht in de thread". Bij de to-do staat dat bericht, met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld omdat een feest op een andere locatie is of een boeking is vervallen, werkt The Machine zijn to-do's zelf bij. Een to-do die nog van belang is, volgt het nieuwe plan. Als er niets meer te doen is, wordt hij verplaatst naar **Gedaan / afgewezen** met de melding "Niet nodig". In de chat staat "Bijgewerkt:" met de reden. Je kunt hem één dag lang terugzetten met **Ongedaan maken**.

Bij je eerste to-do's verschijnt een korte tip met de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**. Ook staat erin dat er niets wordt verstuurd voordat je op **Versturen** drukt. De tip verdwijnt definitief zodra je de knop gebruikt of op × drukt.

Op je eerste dag heet de bovenkant van To-do's je welkom en staat erbij wie het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat wanneer je aankomt.

Elke to-do begint met een titel. De regel eronder vermeldt op wie de to-do betrekking heeft, de organisatie als die relevant is (niet alleen omdat iemand er werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam of organisatie staat een foto of logo als de Graph die heeft, en anders de initialen. Als een logo op dat formaat niet goed leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, worden ook de initialen getoond.

Soms staat er een rustige melding over wat niet bekend is, zoals "Laatste contact 12 dagen geleden per e-mail; sindsdien niets." Die verschijnt als het laatste contact met iemand al lang geleden was of onbeantwoord bleef. Er staan ook kanalen bij die niet zijn gekoppeld, zoals WhatsApp. Je Machine vertelt wat hij niet weet in plaats van iets te raden.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast de bijbehorende koppeling.

Een titel vermeldt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do behoudt zijn titel, met daaronder hoe hij is afgerond, zoals "Gedaan: Sam heeft het dinsdag ondertekend".

Boven het concept staat een gedimde regel met het bericht waarop het is gebaseerd, met het logo van de dienst. Tik erop om de thread te lezen. Het concept toont het logo van de bestemming, zodat je meteen ziet of het om een antwoord in Slack of een e-mail gaat.

Als het concept is gebaseerd op wat iemand anders ergens heeft gezegd, bijvoorbeeld een suggestie van een teamgenoot in Slack, staat dat erbij, zoals "Gebaseerd op Sam in #ops". Tik erop om dat bericht te lezen. De melding verdwijnt wanneer een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, zoals in de app. Bij het bericht waar de to-do over gaat, staat "Deze to-do". Dat bericht wordt geopend weergegeven. Met **Eerdere berichten tonen** voeg je oudere berichten toe. Bij een e-mail staat de rest van de thread ingeklapt erboven en eronder.

Een bericht wordt op dezelfde manier geopend vanuit zoeken, de Graph, antwoorden van Ask of de laatste controle, met de markering "Dit bericht" (of "Nieuwe berichten").

Met **Openen in Gmail** open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android wordt hij geopend in de Gmail-app als je die hebt.

Bij **Details** van een e-mail staat alleen informatie die niet in de koptekst staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets aan toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. De link van een to-do naar het bijbehorende bericht opent het hier ook, met **Openen in Slack** onderaan.

Bij **Details** staan de naam, het project en het gebied (tik erop om iets te wijzigen), je laatste notitie en het resultaat van een codeeragent. Met de titel open je de chat. Een afgeronde to-do blijft compact. Het bericht waarop hij is gebaseerd, staat onder **Details**.

Een to-do met "Wacht op" linkt naar je laatste bericht aan de ander, waarop je wacht: "E-mail aan Pat · di".

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Er wordt niets verstuurd als je een to-do maakt. Als je **Werk** of **Privé** niet kiest, komt de to-do terecht waar hij thuishoort, afhankelijk van wie en wat erbij hoort. Je Machine vindt ook de e-mail waarop de to-do een vervolg is, zelfs als die al ouder is.

Sluit het venster voordat je de to-do toevoegt en je tekst en keuzes staan er de volgende keer nog. Bestanden worden niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals "morgen", "volgende vr", "3 nov", "14:00" of "over 2 uur". Dat kan ook in je eigen taal. Het kalendericoon bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt op vaste momenten terug. Lees meer bij [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven op wie de to-do betrekking heeft, maximaal 5.
- Berichtenicoon: voeg het bericht toe waarop de to-do betrekking heeft. Dat kan een e-mail, Slack-, Teams-, WhatsApp- of Telegram-bericht zijn, of een ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat van welke bron het komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon maak je met de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en je Machine leest ze wanneer hij eraan werkt. Alleen bestanden toevoegen is genoeg. Je Machine vult de to-do aan met informatie uit een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te bekijken.
