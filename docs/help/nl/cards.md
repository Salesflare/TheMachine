---
title: To-do's
area: cards
summary: Eén to-do voor elke zaak waarvoor je iets moet doen, klaar om jouw akkoord te krijgen. Lees wat de verschillende onderdelen van een to-do betekenen.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: bdd24291e4f8b73e
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als er iets van je nodig is. Eén to-do per zaak, hoeveel berichten daar ook over gaan.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een probleem, die is afgerond terwijl je weg was. Hij blijft er maximaal een dag staan, tot je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles wat op jou wacht, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (er staat een concept of resultaat klaar en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (je moet eerst iets beslissen of beantwoorden; als het werk niet verder kan of niet gebruikt kan worden zonder iets dat alleen jij weet, zoals een prijs, feit of keuze, staat dat onder de titel), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop niemand antwoord heeft gegeven op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het tijdstip waarop ze zijn afgerond, zoals ‘5 minuten geleden afgerond’. To-do's die al afgerond lijken, krijgen het label **Lijkt gedaan**.

Na het versturen staat er kort waar de to-do naartoe is gegaan, bijvoorbeeld ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Als je antwoord alleen belooft dat je het werk doet, zoals ‘Ik stuur het dinsdag’, blijft de to-do open: ‘Verstuurd. Open gelaten.’ Met **Openen** ga je naar de to-do. Zoeken vindt een to-do op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst de to-do's waarvan de deadline is verstreken of uiterlijk morgen is, dan vragen van je Fleet, daarna vervolgacties van een bord en dan de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek terwijl je Machine hem voorbereidt en wanneer hij is afgerond. Alleen het label verandert. In de andere open groepen staan to-do's waarvan de deadline is verstreken of uiterlijk morgen is bovenaan, gevolgd door de rest, met de nieuwste bovenaan. De zijbalk houdt dezelfde volgorde aan.

**Lijkt gedaan** betekent dat je Machine ziet dat iets is afgerond, bijvoorbeeld ‘PR #3451 samengevoegd’, maar dat het nog niet is afgesloten. Met **Heropenen** zet je de to-do terug op je lijst. Je Machine leert daarvan. Deze to-do's worden nooit als te laat weergegeven. Als het label bij een bericht staat, wordt de to-do na een dag automatisch afgesloten. Je kunt dat ongedaan maken met **Ongedaan maken**. Anders blijft hij staan tot je op **Als gedaan markeren** tikt.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook automatisch afgesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet af.

Als een bericht komt van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example voor sam@acmecorp.example, staat dat duidelijk bij de to-do: ‘Dit is niet Sam Lee.’ De afzender wordt weergegeven met het eigen e-mailadres, nooit met de naam die diegene heeft opgegeven. Je Machine controleert zo'n bericht bij de persoon van wie je het adres al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een controle of antwoord, staat **Wacht op:** gevolgd door die stap. De to-do staat ingeklapt in **Wacht op anderen**, boven Komt later terug, tot een nieuw bericht hem weer opent. Dit geldt ook nadat je zelf een vraag hebt teruggesteld: de to-do komt de ochtend voor de deadline terug, op de deadline als die later vandaag is, of de volgende ochtend zodra de deadline is verstreken. Er staat bij op wie hij nog wacht.

Als je to-do wacht op een resultaat dat iemand anders moet leveren, zoals een ondertekend contract, staat dat bij **Details** onder **Klaar als**. Je eigen deel versturen sluit de to-do niet af. Hij blijft staan in **Wacht op anderen** tot een bericht het resultaat laat zien. Daarna wordt de to-do automatisch afgesloten met het resultaat en **Ongedaan maken**. Als er niets binnenkomt tegen de tijd dat je diegene eraan moet herinneren, komt de to-do terug met **Schrijf een korte herinnering** in de chat. Vertel in de chat wat als afgerond telt als je dat wilt aanpassen.

Voordat de to-do wordt afgesloten, controleert je Machine het resultaat aan de hand van wat in de thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen af als die overeenkomen, en vermeldt wat hij heeft gecontroleerd. Als er iets anders is, ze je akkoord hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Als het antwoord al bij een andere to-do staat, bijvoorbeeld een antwoord aan diegene, wordt de wachtende to-do afgesloten en verwijst hij naar de andere to-do. Je kunt dit ongedaan maken met **Ongedaan maken**. Zo levert één antwoord één to-do op.

Als het resultaat op een openbare webpagina komt die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina zodra het tijd is om diegene eraan te herinneren. Als het resultaat erop staat en dat nog niet zo was toen de to-do begon te wachten, wordt het resultaat op dezelfde manier gecontroleerd voordat de to-do wordt afgesloten. Je Machine leest de pagina alleen, zoals elke bezoeker, en verstuurt nooit iets.

Als het resultaat nog niet op de pagina staat en de deadline nog niet is verstreken, leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**. Zo staan er na een paar dagen afwezigheid eerst weer verse to-do's. Er is niets nieuws gebeurd als er geen nieuw bericht over is en jij er niets mee hebt gedaan, zoals een chatbericht sturen, iets bewerken of snoozen. Alleen de to-do bekijken telt niet.

Dringende to-do's, to-do's met een naderende deadline en to-do's waarvoor iets onderweg is, blijven in Voor jou staan. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's onder Ouder als niet nodig. Dat werkt net als **Niet nodig**, maar dan voor één to-do tegelijk, en je kunt het ongedaan maken met **Ongedaan maken**. Als er iets nieuws gebeurt met een to-do, komt hij terug in Voor jou.

Een to-do waar een week lang niemand iets mee heeft gedaan, vraagt één keer **Nog nodig?** Met **Niet nodig** sluit je hem af. Je kunt dat ongedaan maken met **Ongedaan maken**. Met **Houden** laat je hem staan. Daarna vraagt je Machine het nooit meer. Als er nog een week geen antwoord komt, wordt de to-do ingeklapt onder Komt later terug. Het aantal op het appicoon en in het ochtendoverzicht telt hem dan niet meer mee. Als je hem opent, een chatbericht stuurt, iets bewerkt of snoozet, of als er een nieuw bericht binnenkomt, komt hij terug.

Eén keer per week kan een project dat stil is gevallen en geen open to-do's heeft, een to-do krijgen met één concrete volgende stap. Dat gebeurt maximaal drie keer per week. Zie [Projecten](projects.md).

Als je niets hoeft te doen, rust je Machine uit en is je lijst leeg. Tijdens een controle wordt hij actief en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk kies je of alle to-do's worden getoond of maar één soort. Op je telefoon en computer staat dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar de volledige lijst. Een melding over je Machine zelf, bijvoorbeeld een onderdeel dat steeds opnieuw opstart, is geen Werk- of Privé-to-do en staat alleen onder Alle.

Met de regel bovenaan de lijst kun je ook meteen naar de andere selectie gaan. Tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De rij bovenaan de lijst toont de naam van je laatste ochtend- of avondoverzicht en wat erin is meegeteld, bijvoorbeeld **Avondoverzicht van gisteren** · 12 afgerond, 3 open. Tik erop om dat overzicht opnieuw te lezen. Met **Kopiëren** plak je het ergens anders. Zodra je het opent of op de **×** tikt, staat het op al je apparaten tot het volgende overzicht.

Zonder recent overzicht staat er **Vandaag tot nu toe**: wat er vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de selectie die je hebt gemaakt.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eraf. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De toegang tot berichten om te lezen en te versturen verhuist mee. Met **Ongedaan maken** in de melding zet je de to-do terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waarop hij is gebaseerd daar staan, wordt hij automatisch verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en gebeurt er niets tot je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan altijd de berichten lezen waarop hij is gebaseerd. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gemarkeerd, telt als Privé. Mail voor een van je andere bedrijven komt bij de to-do's van dat bedrijf terecht. Een to-do over je privéleven, zoals familie die naar je werkadres schrijft, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of aangemaakt, blijft altijd staan waar jij hem hebt neergezet. Werk of Privé bepaalt waar de to-do wordt weergegeven en met wie hij wordt gedeeld, nooit waarvandaan hij antwoordt. Een antwoord gaat altijd naar de plek van het gesprek, ook nadat je de to-do hebt verplaatst, tenzij je een andere manier kiest.

Een Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij verschijnt nooit in een Werk-Fleet of Team-Graph.

Als er twee of meer to-do's op je wachten, doorloop je ze met **Doorlopen** in de kop van Voor jou, één voor één in de volgorde van de lijst. Je ziet elk concept volledig, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Snoozen** en **Overslaan**. Op een computer verstuurt Enter wat op het scherm staat, met `S` snooze je, met `→` sla je over en met Esc stop je. In de kop staat hoelang het duurt als je je eigen tempo aanhoudt, bijvoorbeeld ‘ongeveer 2 min.’

Aan het einde zie je hoeveel to-do's zijn verstuurd of afgesloten en hoeveel nog worden voorbereid.

Een to-do met een vraag aan jou wordt overgeslagen. Je moet die beantwoorden, niet alleen ergens op tikken.

## Nu checken

Je Machine leest elke bron om de paar minuten, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen na ongeveer 15 seconden. Je Machine controleert de binnengekomen berichten zodra er 40 zijn of zodra het oudste bericht van iemand 15 minuten oud is. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen in de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 samen gecontroleerd. Zo staan je to-do's klaar voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat ‘'s Nachts gepauzeerd, haalt de achterstand om 06:30 in’. Als je 's nachts in de app klikt, typt of scrolt, in de chat schrijft of op een to-do tikt, worden controles zoals gewoonlijk uitgevoerd tot je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er geen open to-do's zijn, tik je op de regel van je Machine om die te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er open to-do's zijn, staat de regel bovenaan op een computer. Je ziet er alleen een korte melding zolang er een controle bezig is, of als die is mislukt of te laat is. Je kunt er ook naar vragen in de chat.

LinkedIn, X en Salesflare houden hun eigen tempo aan.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's wat je Machine heeft gevonden, uit elke bron die hij heeft gelezen. Bijvoorbeeld: ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. De melding gaat alleen over die controle. To-do's die al op je lijst staan, blijven staan zoals ze zijn. Als een nieuwe to-do op een geschikter moment wacht, zoals op je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do uitgesteld tot morgen 08:30’.

Tik op de melding om elke e-mailthread, chat en melding te zien, met het icoon van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden en de bijbehorende to-do of de reden waarom er niets nodig was, zoals ‘Alleen in cc, een collega antwoordt’ of ‘Meeting staat al voor donderdag gepland’. Als de controle alleen een vage reden opleverde, staat er geen reden bij de thread. Tik erop om het bericht te lezen, samen met de berichten eromheen.

De eerste 10 resultaten worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De melding blijft 12 uur na de controle staan.

Alleen e-mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar zijn geen nieuwe mail. E-mails die je Machine zelf naar jou verstuurt, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Zie [Doe het](do-it.md) en [Snooze](snooze.md).

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe je het moet aanpakken of, zodra er een concept klaarstaat, wat daarin moet veranderen. Laat je tekst onafgemaakt staan en dan staat hij er nog als je terugkomt. Met **Annuleren** gooi je hem weg.

**Als gedaan markeren** betekent dat het is afgehandeld. Op een computer staat deze knop bij de andere knoppen als ze op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept en bij een to-do met een vraag aan jou. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst en je kunt dat ongedaan maken met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis van het scherm om hem sneller te sluiten. De wijziging blijft staan.

Heb je de to-do ergens anders afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack of tijdens een meeting? Tot een dag nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je elders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting met hen die je hebt bijgewoond, via de accounts voor Werk of Privé. Je ziet dit niet bij de to-do. Het wordt opgenomen in je [kennisexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Vertel in de **Chat** als je wilt dat het op een andere manier wordt afgehandeld. Het antwoord noemt alleen wat er is veranderd, zoals de snooze en tot wanneer. Als iets niet kon worden gewijzigd, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: geef de to-do aan een collega, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te controleren](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast schema terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert daarvan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt het ook in de chat vragen, bijvoorbeeld: ‘Hernoem naar …’. Je titel blijft staan.

Met **Heropenen** zet je een afgesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van diegene, maar niet bij je eigen antwoord. Je ziet dan wanneer hij is teruggekomen en hij wordt als nieuw gesorteerd. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals via een automatische incasso of een opgeslagen kaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender, wordt de to-do automatisch afgesloten. Je kunt hem een dag lang terugzetten met **Ongedaan maken**.

Een to-do die maar tot een bepaald tijdstip belangrijk is, zoals een bevestiging voor een meeting, wordt na dat tijdstip automatisch afgesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet meer nodig’. Je kunt hem een dag lang terugzetten met **Ongedaan maken**.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is afgehandeld, bijvoorbeeld omdat iemand erom is gevraagd en ja heeft gezegd, wordt de to-do automatisch afgesloten. Je kunt hem een dag lang terugzetten met **Ongedaan maken**.

Als iemand anders iets in hetzelfde gesprek heeft geschreven nadat het concept is gemaakt, houdt **Versturen** het tegen: ‘Niet verstuurd: nieuw bericht in de thread’. De to-do toont dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept zo te versturen.

Als een nieuwer bericht het plan wijzigt, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een reservering is vervallen, werkt The Machine zijn to-do's zelf bij. Een to-do die nog nodig is, volgt het nieuwe plan. Een to-do waarvoor niets meer hoeft te gebeuren, wordt verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met de reden. Je kunt de to-do een dag lang terugzetten met **Ongedaan maken**.

Bij je eerste to-do's zie je een korte uitleg over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en dat er niets wordt verstuurd tot je op **Versturen** drukt. De uitleg verdwijnt definitief zodra je de bijbehorende knop gebruikt of op × drukt.

Op je eerste dag begroet de bovenkant van To-do's je en zie je wie het langst op je antwoord wacht. Dat antwoord wordt als eerste voorbereid, zodat het klaarstaat zodra je er bent.

Elke to-do begint met een titel. De regel eronder vermeldt om wie het gaat, de organisatie als die erbij hoort (niet alleen omdat iemand er werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in Graph te openen.

Als Graph een foto of logo heeft, wordt dat bij een naam of organisatie getoond. Anders zie je de initialen. Een logo dat op die grootte niet goed leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een brede woordafbeelding, wordt ook vervangen door de initiaal.

Soms staat er een korte, grijze regel met iets wat niet bekend is, zoals ‘Laatste contact 12 dagen geleden via e-mail; sindsdien niets.’ Die verschijnt als het laatste contact met iemand lang geleden is of nog geen antwoord heeft gekregen. Ook niet-gekoppelde kanalen, zoals WhatsApp, worden vermeld. Je Machine vertelt wat hij niet weet in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

De titel vermeldt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do houdt zijn titel, met daaronder hoe hij is afgerond, bijvoorbeeld ‘Afgerond: Sam heeft het dinsdag ondertekend’.

Boven het concept staat een vage regel met het bericht waarop het is gebaseerd, met het logo van de dienst. Tik erop om de thread te lezen. Bij het concept staat het logo van de plek waar het naartoe gaat, zodat je meteen ziet of het om een Slack-antwoord of een e-mail gaat.

Als het concept is gebaseerd op informatie van iemand anders, bijvoorbeeld een suggestie van een collega in Slack, staat dat op een regel, zoals ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. De regel verdwijnt zodra een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt weergegeven als één gesprek, van oud naar nieuw: de berichten vóór het bericht waarop de to-do is gebaseerd en de antwoorden erna. In WhatsApp, Telegram en Signal staan je berichten rechts, net als in de app. Het bericht van de to-do is gemarkeerd met ‘Deze to-do’ en wordt geopend. Met **Eerdere berichten tonen** zie je oudere berichten. Bij een e-mail staat de rest van de thread ingeklapt erboven en eronder.

In een e-mail met platte tekst staan oudere berichten die zijn geciteerd ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst `<mailto:…>`.

Een bericht wordt op dezelfde manier geopend vanuit zoeken, Graph, antwoorden van Ask of de laatste controle. Het is gemarkeerd met ‘Dit bericht’ of ‘Nieuwe berichten’.

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android wordt de Gmail-app geopend als je die hebt.

Bij **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets aan toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. Met de link van een to-do naar het eigen bericht open je het bericht hier ook. In het menu **⋮** staat **Openen in Slack**.

Bij **Details** staan de naam, het project en het gebied van de to-do (tik erop om ze te wijzigen), je laatste notitie en het resultaat van een programmeeragent. Met de titel open je de chat. Een afgeronde to-do blijft kort. Het bericht waarop hij is gebaseerd, staat onder **Details**.

Bij een to-do met ‘Wacht op’ staat een link naar je laatste bericht aan diegene, waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) maak je een to-do voor wat dan ook. Als je een to-do maakt, wordt er niets verstuurd. Als je geen **Werk** of **Privé** kiest, komt de to-do terecht op de plek waar hij thuishoort, op basis van wie en wat erbij hoort. Je Machine vindt ook de e-mail waar de to-do op volgt, zelfs als die al ouder is.

Als je de to-do sluit voordat je hem toevoegt, staan je tekst en keuzes er de volgende keer nog. Bestanden niet. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, bijvoorbeeld ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14:00’ of ‘over 2 uur’. Dat kan ook in je eigen taal. Met het kalendericoon zie je snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast schema terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waarop de to-do betrekking heeft, maximaal 5.
- Berichtenicoon: voeg het bericht toe waarop de to-do betrekking heeft, zoals een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat je Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon maakt de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat. Zie [Bestanden toevoegen](card-chat.md#add-files). Met × verwijder je een bestand.

De bestanden blijven bij de to-do. Je Machine leest ze als hij eraan werkt. Alleen bestanden zijn al genoeg: hij vult de to-do in op basis van een pdf of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te bekijken.
