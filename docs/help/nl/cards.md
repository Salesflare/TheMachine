---
title: To-do's
area: cards
summary: Eén to-do per zaak die je aandacht nodig heeft, klaar voor jouw akkoord. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 45c17ccf8e8c68d6
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als er iets van je nodig is. Eén to-do per zaak, ook als die over meerdere berichten gaat.

## Waar to-do's staan

Op de pagina **To-do's** staan ze bij elkaar:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een probleem, en die is afgerond terwijl je weg was. De to-do blijft hier maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles wat op jou wacht, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat staat klaar en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (je moet eerst een beslissing nemen of antwoord geven; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat er onder de titel wat dat is), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop geen antwoord is gekomen op **Nog nodig?** (hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Bekijk [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, nieuwste eerst, met het moment waarop ze zijn afgerond, zoals ‘5 minuten geleden gedaan’. To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Na het versturen staat er kort waar de to-do naartoe is gegaan, bijvoorbeeld ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Een antwoord waarin alleen wordt beloofd dat het werk wordt gedaan, zoals ‘Ik stuur het dinsdag’, laat de to-do openstaan: ‘Verstuurd. Open gehouden.’ Met **Openen** ga je ernaartoe. Met Zoeken vind je een to-do op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst achterstallige to-do's en to-do's met een deadline uiterlijk morgen, daarna vragen van je Fleet, vervolgens vervolgacties van een bord en dan de rest. Binnen elke groep staan de nieuwste eerst. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij is afgerond. Alleen de markering verandert. In de andere open groepen staan achterstallige to-do's en to-do's met een deadline uiterlijk morgen eerst, gevolgd door de rest, nieuwste eerst. De zijbalk houdt dezelfde volgorde aan.

**Lijkt gedaan** betekent dat je Machine ziet dat iets is afgerond, zoals ‘PR #3451 samengevoegd’, maar dat de to-do nog niet is gesloten. Met **Heropenen** zet je hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat iets is afgerond, wordt de to-do na een dag vanzelf gesloten, met **Ongedaan maken**. Anders wacht hij op **Als gedaan markeren**.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook vanzelf gesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example voor sam@acmecorp.example, staat dat duidelijk bij de to-do: ‘Dit is Sam Lee niet.’ De afzender wordt weergegeven met het eigen adres, nooit met de naam die diegene heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon van wie je het adres al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een review of antwoord, staat **Wacht op:** met die stap. De to-do staat ingeklapt bij **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem weer terugzet. Hetzelfde gebeurt nadat jij een vraag hebt teruggesteld: de to-do komt de ochtend vóór de deadline terug, op de deadline als die later vandaag valt, of de volgende ochtend als de deadline al is verstreken. Er staat dan op wie hij nog wacht.

Als een to-do gaat over een resultaat dat iemand anders oplevert, zoals een ondertekend contract, staat dat bij **Details** onder **Klaar als**. Als jij jouw deel verstuurt, wordt de to-do niet gesloten. Hij blijft bij **Wacht op anderen** totdat een bericht laat zien dat het resultaat er is. Daarna wordt hij vanzelf gesloten, met het resultaat en **Ongedaan maken**. Als er niets binnenkomt tegen de tijd dat je erachteraan moet, komt de to-do terug met **Schrijf een korte herinnering** in de chat. Wil je wijzigen wat als afgerond telt? Zeg dat dan in de chat.

Voordat een to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vertelt wat hij heeft gecontroleerd. Als er iets anders is, ze jouw akkoord hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Als het resultaat zichtbaar wordt op een openbare webpagina die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Als de pagina het resultaat toont en dat niet zo was toen de to-do op iemand anders begon te wachten, wordt het resultaat op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest de pagina alleen, zoals elke bezoeker dat kan, en verstuurt nooit iets.

Als het resultaat niet op de pagina staat en de deadline nog niet is verstreken, leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met ‘Gecontroleerd’ of ‘Kon niet worden geopend’ en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**, zodat er na een paar dagen weg zijn weer nieuwe to-do's bovenaan staan. Niets nieuws betekent dat er geen nieuw bericht is en dat jij er niets mee hebt gedaan, zoals een chatbericht sturen, iets bewerken of snoozen. Alleen bekijken telt niet mee.

Dringende to-do's, to-do's met een naderende deadline en to-do's waarvan een bericht onderweg is, blijven bij Voor jou staan. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's bij Ouder als niet nodig, net als met **Niet nodig** voor één to-do. Je kunt dit ongedaan maken met **Ongedaan maken**. Als er iets nieuws gebeurt met een to-do, komt die terug bij Voor jou.

Als niemand een to-do een week heeft aangeraakt, vraagt hij één keer: **Nog nodig?** Met **Niet nodig** sluit je hem, met **Ongedaan maken** als je dat wilt terugdraaien. Met **Houden** houd je de to-do en wordt het nooit opnieuw gevraagd. Als je nog een week niet antwoordt, wordt hij ingeklapt bij Komt later terug. Hij telt dan niet meer mee op het appicoon en in het ochtendoverzicht. Als je de to-do opent, een chatbericht stuurt, iets bewerkt, snoozet of als er een nieuw bericht komt, wordt hij weer zichtbaar.

Eén keer per week kan er voor een project waar niets meer gebeurt en geen openstaande to-do's zijn, een to-do met één concrete volgende stap bijkomen. Maximaal drie per week. Bekijk [Projecten](projects.md).

Als er niets is wat je aandacht nodig heeft, doet je Machine een dutje en is je lijst leeg. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of vertraging heeft, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen één soort. Op je telefoon en computer zie je dezelfde selectie. Als Werk of Privé is geselecteerd, ga je met **Alles tonen** terug. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en is alleen zichtbaar bij Alle.

Met de regel bovenaan de lijst schakel je ook direct naar de andere weergave: tik bij **Alleen privé** op **Werk** of **Alles tonen**.

De rij bovenaan de lijst toont de naam van je laatste ochtend- of avondoverzicht en wat erin is meegeteld, zoals **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om dat overzicht opnieuw te lezen. Met **Kopiëren** plak je het ergens anders. Zodra je het opent of op × tikt, staat het op al je apparaten tot het volgende overzicht.

Zonder recent overzicht zie je **Vandaag tot nu toe**: wat er vandaag is gedaan en wat nog openstaat, voor Werk en Privé of alleen voor de weergave die je hebt geselecteerd.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Bekijk [De to-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De informatie die hij mag lezen en versturen, verhuist mee. Met **Ongedaan maken** op de melding zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waar hij vandaan komt daar staan, wordt hij vanzelf verplaatst en gaat hij verder. Anders zie je **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt vanzelf verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij bij Werk noch Privé en blijft hij privé.

Een to-do kan altijd de berichten lezen waar hij vandaan komt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gemarkeerd, telt als Privé. Mail voor een van je andere bedrijven hoort bij de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat je via een privéaccount bereikt, zoals een klant op WhatsApp, een bestelling in je privé-inbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of ingedeeld, blijft altijd staan waar je hem hebt gezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie hij wordt gedeeld, nooit waar hij op antwoordt. Een antwoord gaat altijd naar de plek van het gesprek, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen en wordt nooit weergegeven in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's op je wachten, loop je er met **Doorlopen** in de kop van Voor jou één voor één doorheen, in de volgorde van de lijst. Elk concept wordt volledig getoond, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Snoozen** en **Overslaan**. Op een computer verstuurt Enter wat op het scherm staat, met `S` snooze je, met `→` sla je over en met Esc stop je. In de kop staat hoe lang het duurt als je je eigen tempo aanhoudt, bijvoorbeeld ‘ongeveer 2 min’.

Aan het eind zie je hoeveel er zijn verstuurd of gesloten en hoeveel er nog worden voorbereid.

Een to-do die je iets vraagt, wordt niet meegenomen. Hij wacht op jouw antwoord, niet op een tik.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Hij controleert nieuwe berichten zodra er 40 klaarstaan of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden bij de volgende controle meegenomen, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 in één keer gecontroleerd. Zo zijn je to-do's klaar voordat je ochtendoverzicht verschijnt. Bij Koppelingen staat onder Controles: ‘'s Nachts gepauzeerd, wordt om 06:30 bijgewerkt’. Als je 's nachts in de app klikt, typt of scrolt, in de chat schrijft of op een to-do tikt, worden controles weer zoals gewoonlijk uitgevoerd totdat je een uur weg bent. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** leest je Machine meteen alle bronnen. Als er niets openstaat, tik je op de regel van je Machine om die te zien, met **Details**, waarmee Controles onder Koppelingen wordt geopend. Als er to-do's openstaan, staat de regel bovenaan op een computer. Er staat alleen kort iets als er een controle bezig is, is mislukt of vertraging heeft. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare hebben hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's een regel met wat er is gevonden in alle gelezen bronnen, bijvoorbeeld ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. De regel gaat alleen over die controle. To-do's die al op je lijst stonden, blijven staan zoals ze zijn. Als een nieuwe to-do wordt bewaard voor een beter moment, zoals je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do bewaard tot morgen 08:30’.

Tik op de regel om alle e-mailthreads, chats en meldingen te bekijken, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden, en de nieuwe to-do of waarom er niets nodig was, zoals ‘Alleen in Cc, een teamgenoot antwoordt’ of ‘Meeting staat al voor donderdag gepland’. Bij een thread staat geen reden als de controle alleen een vage reden gaf. Tik erop om het bericht te lezen, met de berichten eromheen.

De eerste 10 worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle zichtbaar.

Alleen e-mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe e-mail. E-mails van The Machine zelf, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. E-mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Bekijk [Doe het](do-it.md) en [Snooze](snooze.md).

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe iets moet worden gedaan of, zodra een concept klaarstaat, wat er in het concept moet veranderen. Laat je het half afgemaakt staan, dan staat het er nog als je terugkomt. Met **Annuleren** verwijder je het.

**Als gedaan markeren** betekent dat het is afgehandeld. Op een computer staat deze optie tussen de andere knoppen als ze op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept of bij een to-do die je iets vraagt. Anders staat hij bovenaan bij **…**. De to-do verdwijnt meteen uit de lijst en er verschijnt een bericht met **Ongedaan maken**. Veeg het bericht weg of sleep het met de muis van de lijst om de to-do eerder te sluiten. De wijziging blijft bewaard.

Heb je het ergens anders gedaan, bijvoorbeeld met een antwoord in Gmail of Slack of tijdens een meeting? De dag nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je elders hebt gedaan aan de to-do: je eigen e-mail- of chatbericht aan de betrokkenen, of een meeting met hen waar je bij was, op de accounts van Werk of Privé. Dit wordt niet op de to-do weergegeven. Het maakt deel uit van je [export van je kennis](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat het op een andere manier wordt afgehandeld? Zeg dat dan in de **Chat** van de to-do. Het antwoord noemt alleen wat er is veranderd, zoals een snooze en tot wanneer. Als iets niet kon worden gewijzigd, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om een review](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel aangeven waarom: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt dit ook in de chat vragen, bijvoorbeeld ‘Hernoem naar …’. De titel blijft van jou.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van iemand anders, maar niet als jij zelf antwoordt. Je ziet dan wanneer de to-do is teruggekomen en hij wordt gesorteerd als nieuw. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens die op de rekening staan. Rekeningen die automatisch worden betaald, zoals via automatische incasso of een opgeslagen kaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender dat de betaling binnen is, wordt de to-do vanzelf gesloten. Je kunt hem een dag lang terughalen met **Ongedaan maken**.

Een to-do die alleen tot een bepaald moment relevant was, zoals een bevestiging vóór een meeting, wordt na dat moment vanzelf gesloten. Hij wordt bij **Gedaan / afgewezen** gezet als ‘Niet langer nodig’. Je kunt hem een dag lang terughalen met **Ongedaan maken**.

Voordat een bericht of overdracht voor iemand als klaargezet wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij tot Slack die heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld omdat iemand ernaar is gevraagd en ja heeft gezegd, wordt de to-do vanzelf gesloten. Je kunt hem een dag lang terughalen met **Ongedaan maken**.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat het concept is gemaakt, wordt **Versturen** tegengehouden: ‘Niet verstuurd: nieuw bericht in de thread’. Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept te versturen zoals het is.

Als een nieuwer bericht het plan wijzigt, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een boeking is geannuleerd, past The Machine zijn to-do's zelf aan. Een to-do die nog relevant is, volgt het nieuwe plan. Als er niets meer hoeft te gebeuren, wordt hij bij **Gedaan / afgewezen** gezet als ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met de reden. Je kunt de to-do een dag lang terughalen met **Ongedaan maken**.

Bij je eerste to-do's zie je een korte tip met de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en de uitleg dat er niets wordt verstuurd voordat je op **Versturen** drukt. De tip verdwijnt voorgoed zodra je de knop gebruikt of op × drukt.

Op je eerste dag zie je bovenaan To-do's een begroeting en de naam van degene die het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat wanneer je aankomt.

Elke to-do begint met de titel. De regel eronder vermeldt om wie het gaat, de organisatie als die relevant is (niet alleen omdat iemand daar werkt), het project, Werk of Privé en wanneer het bericht is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij namen en organisaties wordt een foto of logo getoond als dat in de Graph beschikbaar is. Anders zie je de initialen. Een logo dat op dat formaat niet goed leesbaar is, bijvoorbeeld witte tekst op een doorzichtige achtergrond of een brede woordmarkering, wordt ook als initiaal weergegeven.

Soms staat er een korte, rustige melding over wat niet bekend is, zoals ‘Laatste contact 12 dagen geleden via e-mail; sindsdien niets’. Die verschijnt als het laatste contact met iemand lang geleden was of onbeantwoord bleef. Ook kan erin staan welke kanalen niet zijn gekoppeld, zoals WhatsApp. Je Machine zegt wat hij niet weet, in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

De titel geeft aan wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do behoudt zijn titel, met eronder hoe hij is afgerond, zoals ‘Gedaan: Sam heeft dinsdag getekend’.

Boven het concept staat op een lichte regel uit welk bericht het komt, met het logo van de dienst. Tik erop om de thread te lezen. Het concept toont het logo van de plek waar het naartoe gaat, zodat je meteen ziet of het om een Slack-antwoord of een e-mail gaat.

Als het concept is gebaseerd op iemands bijdrage ergens anders, zoals een suggestie van een teamgenoot in Slack, staat dat op een regel, bijvoorbeeld ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. De regel verdwijnt wanneer een update dat concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, met de oudste berichten eerst: berichten van vóór het bericht waarop de to-do betrekking heeft en de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, net als in de app. Het bericht bij de to-do is gemarkeerd als ‘Deze to-do’ en wordt in beeld geopend. Met **Eerdere berichten tonen** voeg je oudere berichten toe. Een e-mailthread wordt erboven en eronder ingeklapt weergegeven.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle. Het is gemarkeerd als ‘Dit bericht’ of ‘Nieuwe berichten’.

Met **Openen in Gmail** open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android opent hij in de Gmail-app als je die hebt.

Onder **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets aan toe te voegen is, worden er geen details weergegeven.

Bij een antwoord in een Slack-thread zie je ook wat er vóór het begin van de thread is gezegd. Met de link bij een to-do open je ook hier het bijbehorende bericht, met **Openen in Slack** onderaan.

Onder **Details** staan de naam, het project en het gebied (tik erop om het te wijzigen), je laatste notitie en het resultaat van een codeeragent. Met de titel open je de chat. Een afgeronde to-do blijft kort. Het oorspronkelijke bericht staat onder **Details**.

Een to-do met ‘Wacht op’ linkt naar je laatste bericht aan die persoon en het bericht waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Als je een to-do maakt, wordt er niets verstuurd. Als je geen **Werk** of **Privé** kiest, komt de to-do terecht waar hij thuishoort, op basis van wie en wat erbij hoort. Je Machine zoekt ook de e-mail op waar de to-do op volgt, zelfs als die al ouder is.

Sluit het venster voordat je de to-do toevoegt en je tekst en keuzes staan er de volgende keer nog. Bestanden blijven niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14:00’ of ‘over 2 uur’. Dat kan ook in je eigen taal. Het kalenderpictogram toont snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Bekijk [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waar het om gaat, maximaal 5.
- Berichtpictogram: voeg het bericht toe waar het om gaat: een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon maak je met de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en je Machine leest ze wanneer hij eraan werkt. Alleen bestanden toevoegen is genoeg: je Machine vult de to-do in op basis van een PDF- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op volledige grootte te bekijken.
