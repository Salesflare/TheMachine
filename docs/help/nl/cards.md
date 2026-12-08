---
title: To-do's
area: cards
summary: Eén to-do per ding dat je aandacht nodig heeft, klaar voor jouw akkoord. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6f74043e9d608e5b
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per kwestie, hoeveel berichten er ook bij horen.

## Waar to-do's staan

Op de pagina **To-do's** staan ze per groep:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een kwestie die is afgehandeld terwijl je weg was. Hij blijft staan totdat je op **Begrepen** tikt, maximaal een dag lang. Je telefoon krijgt er ook bericht van.
- **Voor jou**: alles wat op jou wacht, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar, en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is je beslissing of antwoord nodig; als het werk niet verder kan of gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat er onder de titel wat nodig is), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagoverzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapt staan hier to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapt staan hier to-do's waarbij iemand anders aan zet is (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop geen antwoord is gekomen op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het tijdstip waarop ze zijn afgerond, zoals ‘5 minuten geleden gedaan’. To-do's die al afgerond lijken, hebben het label **Lijkt gedaan**.

Nadat je iets hebt verstuurd, staat er kort waar de to-do naartoe is verplaatst, zoals ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Als een antwoord alleen belooft dat het werk wordt gedaan, zoals ‘Ik stuur het dinsdag’, blijft de to-do open: ‘Verstuurd. Opengehouden.’ Met **Openen** ga je naar de to-do. Zoeken vindt to-do's op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst achterstallige to-do's en to-do's met een deadline uiterlijk morgen, daarna vragen van je Fleet, vervolgens vervolgacties van een bord en dan de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en als hij klaar is: alleen het label verandert. In de andere open groepen staan achterstallige to-do's en to-do's met een deadline uiterlijk morgen eerst, gevolgd door de rest, met de nieuwste bovenaan. De zijbalk houdt dezelfde volgorde aan.

**Lijkt gedaan** betekent dat je Machine ziet dat iets klaar is, zoals ‘PR #3451 samengevoegd’, maar dat het nog niet is afgesloten. Met **Heropenen** zet je de to-do terug op je lijst. Je Machine leert ervan. Deze to-do's worden nooit als te laat weergegeven. Als dit label bij een bericht staat, wordt de to-do na een dag vanzelf gesloten, met **Ongedaan maken**. Anders wacht hij op **Als gedaan markeren**.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook vanzelf gesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: ‘Dit is Sam Lee niet.’ De persoon wordt weergegeven met het eigen e-mailadres, nooit met de naam die is gebruikt. Je Machine controleert zo'n bericht bij de persoon van wie je het adres al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, staat **Wacht op:** met de stap die nog moet gebeuren. De to-do staat ingeklapt onder **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem weer naar voren haalt. Hetzelfde geldt nadat je een vraag terug hebt gesteld: de to-do komt terug op de ochtend voor de deadline, op de deadline zelf als die later vandaag is, of de volgende ochtend als de deadline al voorbij is. Er staat dan op wie de to-do nog wacht.

Als een to-do gaat over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, toont **Details** dat als **Klaar als**. Je eigen deel versturen sluit de to-do niet af: hij blijft onder **Wacht op anderen** staan totdat een bericht het resultaat laat zien. Daarna wordt de to-do automatisch gesloten, met het resultaat en **Ongedaan maken**. Als er niets binnenkomt tegen de tijd dat je diegene moet herinneren, komt de to-do terug met **Schrijf een korte herinnering** in de chat. Vertel in de chat wat als afgerond telt als je dat wilt veranderen.

Voordat je Machine de to-do sluit, controleert hij het resultaat aan de hand van wat in de thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vermeldt wat hij heeft gecontroleerd. Als er iets afwijkt, de ander je akkoord heeft overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Staat het antwoord al bij een andere to-do, bijvoorbeeld een antwoord aan die persoon, dan wordt de wachtende to-do gesloten en verwijst hij daarnaar, met **Ongedaan maken**. Zo leidt één antwoord tot één to-do.

Als het resultaat zichtbaar wordt op een openbare webpagina die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om de ander te herinneren. Staat het resultaat op de pagina en stond het er nog niet toen de to-do begon te wachten, dan wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest alleen de pagina, zoals iedere bezoeker, en verstuurt nooit iets.

Staat het resultaat niet op de pagina en is de deadline nog niet voorbij, dan leest je Machine de pagina de volgende ochtend nog een keer. Anders komt de to-do terug zoals hiervoor, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je een paar dagen weg bent geweest. Niets nieuws betekent dat er geen nieuw bericht is en dat jij niets met de to-do hebt gedaan, zoals een chatbericht sturen, iets aanpassen of snoozen. Alleen de to-do bekijken telt niet mee.

Dringende to-do's, to-do's met een naderende deadline en to-do's waarvan iets wordt verstuurd, blijven onder Voor jou staan. Met **Alles afwijzen** markeer je alle to-do's onder Ouder in één keer als niet nodig, na één bevestiging. Dat doet hetzelfde als **Niet nodig**, waarmee je ze één voor één afwijst. Je kunt dit ongedaan maken met **Ongedaan maken**. Als er iets nieuws gebeurt met een to-do, komt die terug onder Voor jou.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je de to-do, met **Ongedaan maken** als je dat wilt terugdraaien. **Houden** houdt de to-do open. De vraag wordt dan niet opnieuw gesteld. Komt er nog een week geen antwoord, dan wordt de to-do ingeklapt onder Komt later terug en tellen het aantal op het appicoon en het ochtendoverzicht hem niet meer mee. De to-do komt terug als je hem opent, een chatbericht stuurt, iets aanpast, snoozet of als er een nieuw bericht binnenkomt.

Een project waar een week niets is gebeurd en geen openstaande to-do's heeft, kan één keer per week een to-do krijgen met één concrete volgende stap. Dat gebeurt maximaal drie keer per week. Zie [Projecten](projects.md).

Als niets je aandacht nodig heeft, staat je Machine op een lege lijst te wachten. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk kies je of je alle to-do's of één soort to-do's ziet. Op je telefoon en computer geldt dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst ga je ook direct naar de andere groep: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De rij bovenaan de lijst toont de naam van je laatste ochtend- of avondoverzicht en wat daarin is meegeteld, zoals **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om dat overzicht opnieuw te lezen. Met **Kopiëren** kun je het ergens plakken. Zodra je het opent of op de **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Zonder recent overzicht staat er **Vandaag tot nu toe**: wat vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de groep die je hebt geselecteerd.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of verwijder je het. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. Wat de to-do mag lezen en versturen, verhuist mee. Met **Ongedaan maken** in het bericht zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waarop hij is gebaseerd daar staan, wordt hij automatisch daarheen verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en gebeurt er niets totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan altijd de berichten lezen waarop hij is gebaseerd. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij je om **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gelabeld, telt als Privé. Mail voor een ander bedrijf van jou hoort bij de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar je hem hebt gezet. Werk of Privé bepaalt waar een to-do verschijnt en met wie hij wordt gedeeld, nooit waar het antwoord naartoe gaat. Een antwoord gaat altijd naar de plek van het gesprek, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's op je wachten, doorloopt **Doorlopen** in de kop van Voor jou ze één voor één, in de volgorde van de lijst. Je ziet elk concept helemaal, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Snoozen** en **Overslaan**. Op een computer verstuurt Enter wat op het scherm staat, snoozet `S`, slaat `→` over en stopt Esc. In de kop staat hoe lang het duurt op jouw tempo, bijvoorbeeld ‘ongeveer 2 min’.

Aan het einde staat hoeveel to-do's zijn verstuurd of gesloten en hoeveel nog worden voorbereid.

Een to-do die je iets vraagt, wordt overgeslagen. Daarvoor is je antwoord nodig, niet een tik.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Hij controleert wat is binnengekomen zodra er 40 berichten wachten of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden bij de volgende controle meegenomen, binnen een uur.

's Nachts, van 00:00 tot 06:30, pauzeren controles. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 samen gecontroleerd, zodat je to-do's klaarstaan vóór je ochtendoverzicht. Bij Controles onder Koppelingen staat ‘'s Nachts gepauzeerd, wordt om 06:30 bijgewerkt’. Klik, typ of scroll in de app, schrijf in de chat of tik 's nachts op een to-do en de controles lopen zoals gewoonlijk door totdat je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om die te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, staat de regel bovenaan op een computer. Een korte regel is daar alleen zichtbaar als er een controle bezig is, mislukt is of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare volgen hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er een regel boven je to-do's met wat er is gevonden in alle gelezen bronnen, zoals ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. De regel gaat alleen over die controle: to-do's die al op je lijst staan, blijven staan zoals ze zijn. Als een nieuwe to-do op een beter moment wacht, zoals je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do bewaard tot morgen 08:30’.

Tik op de regel om elke e-mailthread, chat en melding te zien, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden en de nieuwe to-do of de reden waarom er niets nodig was, zoals ‘Alleen in cc, een teamgenoot antwoordt’ of ‘Meeting staat al gepland voor donderdag’. Bij een thread staat geen reden als de controle alleen een vage reden opleverde. Tik op een bericht om het te lezen, met de berichten eromheen.

De eerste 10 worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of in de lijst gezet. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Zie [Doe het](do-it.md) en [Snooze](snooze.md).

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe iets moet worden gedaan of, zodra een concept klaarstaat, wat erin moet veranderen. Laat je de tekst onafgemaakt staan, dan staat die er nog als je terugkomt. Met **Annuleren** gooi je hem weg.

Met **Als gedaan markeren** geef je aan dat het is afgehandeld. Op een computer staat de knop bij de andere knoppen als die op één regel passen. Op een telefoon is de knop zichtbaar bij een klaargezette to-do zonder concept en bij een to-do die je iets vraagt. In andere gevallen staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in het bericht. Veeg het bericht weg of sleep het met de muis om het sneller te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, zoals met een antwoord in Gmail of Slack of tijdens een meeting? Een dag lang na **Als gedaan markeren** koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de mensen in de to-do, of een meeting met hen die je hebt bijgewoond, via de accounts voor Werk of Privé. Het wordt niet op de to-do getoond. Het maakt deel uit van je [export van je kennis](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat het op een andere manier wordt gedaan, zeg dat dan in de **Chat** van de to-do. Het antwoord vermeldt alleen wat er is veranderd, zoals dat de to-do is gesnoozed en tot wanneer. Als iets niet kon worden aangepast, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: wijs de to-do toe aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om de to-do te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast patroon terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt dit ook in de chat vragen, bijvoorbeeld ‘Hernoem dit naar …’. Je titel blijft behouden.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van die persoon, maar niet na je eigen antwoord. De to-do laat dan zien wanneer hij is teruggekomen en wordt behandeld als nieuw. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betalingsgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals een automatische incasso of een opgeslagen kaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld doordat de afzender bevestigt dat de betaling is ontvangen, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Een to-do die alleen tot een bepaald moment relevant is, zoals een bevestiging vóór een meeting, wordt na dat moment automatisch gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de status ‘Niet meer nodig’. Met **Ongedaan maken** zet je hem een dag lang terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de mensen erin, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld omdat iemand erom was gevraagd en ja heeft gezegd, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat je concept was gemaakt, houdt **Versturen** het tegen: ‘Niet verstuurd: nieuw bericht in de thread’. Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld als een feest naar een andere locatie is verplaatst of een boeking is geannuleerd, past The Machine de to-do's zelf aan. Een to-do die nog nodig is, volgt het nieuwe plan. Als er niets meer te doen is, wordt de to-do verplaatst naar **Gedaan / afgewezen** met de status ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met de reden. Met **Ongedaan maken** zet je de to-do een dag lang terug.

Bij je eerste to-do's verschijnt een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en dat er niets wordt verstuurd totdat je op **Versturen** drukt. De tip verdwijnt voorgoed zodra je de bijbehorende knop gebruikt of op × drukt.

Op je eerste dag heet de bovenkant van To-do's je welkom en staat erbij wie het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat als je begint.

Elke to-do begint met een titel. De regel eronder vermeldt op wie de to-do betrekking heeft, de organisatie als het daarover gaat (niet alleen omdat iemand er werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam of organisatie staat een foto of logo als de Graph die heeft. Anders staan er initialen. Bij een logo dat op dat formaat niet goed leesbaar is, zoals witte tekst op een transparante achtergrond of een breed woordlogo, worden ook initialen getoond.

Soms staat er een rustige melding met iets wat niet bekend is, zoals ‘Laatste contact 12 dagen geleden via e-mail; sindsdien niets.’ Die verschijnt als het laatste contact met iemand lang geleden was of onbeantwoord bleef. Ook kan erin staan welke kanalen niet zijn gekoppeld, zoals WhatsApp. Je Machine vertelt wat hij niet weet in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

Een titel zegt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do houdt zijn titel, met eronder hoe hij is afgerond, zoals ‘Gedaan: Sam heeft het dinsdag ondertekend’.

Boven het concept staat een lichtgekleurde regel met het bericht waarop het is gebaseerd en het logo van de bijbehorende dienst. Tik erop om de thread te lezen. Het concept toont het logo van de bestemming, zodat je meteen ziet of het een Slack-antwoord of een e-mail is.

Als het concept voortkomt uit iemands input ergens anders, zoals een suggestie van een teamgenoot in Slack, staat dat erbij, bijvoorbeeld ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. Het verdwijnt zodra een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt weergegeven als één gesprek, met de oudste berichten eerst: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, zoals in de app. Het bericht waar de to-do over gaat, heeft het label ‘Deze to-do’ en wordt geopend. Met **Eerdere berichten tonen** voeg je oudere berichten toe. Een e-mailthread wordt erboven en eronder ingeklapt weergegeven.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden in Ask of de laatste controle. Het krijgt het label ‘Dit bericht’ (of ‘Nieuwe berichten’).

Met **Openen in Gmail** open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android wordt de Gmail-app geopend als je die hebt.

Bij **Details** van een e-mail zie je alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets aan toe te voegen is, wordt er niets weergegeven.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. De link van een to-do naar het bijbehorende bericht opent het hier ook, met **Openen in Slack** onderaan.

Bij **Details** staan de naam, het project en het gebied (tik erop om het te wijzigen), je laatste notitie en het resultaat van een codeeragent. Met de titel open je de chat. Een afgeronde to-do blijft kort; het bericht waarop hij is gebaseerd staat onder **Details**.

Een to-do met ‘Wacht op’ linkt naar je laatste bericht aan die persoon, waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Als je een to-do maakt, wordt er niets verstuurd. Als je geen **Werk** of **Privé** kiest, komt de to-do terecht waar hij thuishoort, afhankelijk van op wie en wat hij betrekking heeft. Je Machine vindt ook de e-mail waarop de to-do een vervolg is, zelfs als die ouder is.

Sluit het venster voordat je de to-do toevoegt en je tekst en keuzes staan er de volgende keer nog. Bestanden blijven niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14:00’ of ‘over 2 uur’, ook in je eigen taal. Met het kalendericoon zie je snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast patroon terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de mensen of bedrijven waar de to-do over gaat, maximaal 5.
- Berichtenicoon: voeg het bericht toe waar de to-do over gaat: een e-mail, Slack-, Teams-, WhatsApp- of Telegram-bericht, of een ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat van welke bron het komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een schermafbeelding of sleep bestanden naar het formulier. Op een telefoon maak je met de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en je Machine leest ze wanneer hij eraan werkt. Alleen bestanden zijn al genoeg: je Machine vult de to-do in op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op volledig formaat te bekijken.
