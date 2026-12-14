---
title: To-do's
area: cards
summary: Eén to-do voor elke zaak die je aandacht nodig heeft, klaar om door jou goedgekeurd te worden. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 07e7d10b3661a35d
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als er iets van je nodig is. Eén to-do per zaak, hoeveel berichten er ook bij horen.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een issue dat is verwerkt terwijl je weg was. De melding blijft maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles waar jij iets mee moet, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is jouw keuze of antwoord nodig; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat er onder de titel wat dat is), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt de melding weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws over is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop geen antwoord kwam op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, nieuwste eerst, met het tijdstip waarop ze zijn afgerond, zoals '5 minuten geleden gedaan'. To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Nadat je iets hebt verstuurd, staat er kort waar de to-do naartoe is gegaan, zoals 'Verstuurd. Verplaatst naar Gedaan.' of 'Verstuurd. Verplaatst naar Later tot ma.'. Een antwoord dat alleen belooft het werk te doen, zoals 'Ik stuur het dinsdag', laat de to-do open: 'Verstuurd. Open gelaten.' Met **Openen** ga je ernaartoe. Je kunt een to-do zoeken op titel of op de persoon naar wie hij is verstuurd, ook in Later en Gedaan.

Bij **Voor jou** staan eerst wat te laat is of uiterlijk morgen moet gebeuren, daarna vragen van je Fleet, vervolgens vervolgacties van een bord en dan de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en nadat hij is afgerond. Alleen de status verandert. In de andere open groepen staan wat te laat is of uiterlijk morgen moet gebeuren eerst, en de rest op volgorde van nieuw naar oud. De zijbalk houdt dezelfde volgorde aan.

Na wat binnenkort moet gebeuren, volgen de to-do's die het belangrijkst zijn. To-do's die hun nut verliezen, staan onderaan. Je Machine bepaalt dit op basis van wat hij al weet: hoe belangrijk iets is, een belofte die je hebt gedaan, een deadline deze week, hoe goed je de mensen kent en of wachten de situatie erger maakt of iets minder relevant maakt. Je hoeft niets in te stellen en er zijn geen extra AI-kosten.

Als [doelen](dashboard.md) aanstaan, staat een to-do die een van je doelen dichterbij brengt vóór andere to-do's die niet binnenkort hoeven. Daaronder staat **Helpt:** met het doel.

**Lijkt gedaan** betekent dat je Machine een aanwijzing heeft gevonden dat het werk is afgerond. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat het werk is gedaan, wordt de to-do na een dag automatisch gesloten, met **Ongedaan maken** als optie. Anders wacht hij op **Als gedaan markeren**.

Als een bericht laat zien dat het werk al was afgerond voordat de eerste geplande melding werd verstuurd, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook automatisch gesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht komt van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: 'Dit is Sam Lee niet.' De persoon wordt weergegeven met het eigen e-mailadres, nooit met de naam die de afzender heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do waarbij je nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, staat **Wacht op:** met die stap. De to-do staat ingeklapt onder **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem weer naar voren haalt. Dit gebeurt ook nadat jij een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline als die later vandaag is, of de volgende ochtend als de deadline al is verstreken. Er staat bij op wie je nog wacht.

Als een to-do draait om een resultaat dat iemand anders moet leveren, zoals een ondertekend contract, staat dat onder **Details** bij **Klaar als**. Als je jouw deel verstuurt, wordt de to-do niet gesloten. Hij blijft onder **Wacht op anderen** staan totdat een bericht het resultaat laat zien. Daarna wordt hij automatisch gesloten, met het resultaat en **Ongedaan maken**. Als er tegen de tijd dat je erachteraan moet nog niets is binnengekomen, komt de to-do terug met **Schrijf een korte herinnering** in de chat. Wil je aanpassen wat als afgerond telt, zeg dat dan in de chat.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de thread was afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. De to-do wordt alleen gesloten als die overeenkomen. Je Machine vertelt wat hij heeft gecontroleerd. Als er iets niet klopt, ze jouw goedkeuring hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Als het antwoord van de ander al bij een andere to-do staat, bijvoorbeeld een antwoord op jouw bericht, wordt de wachtende to-do gesloten en daarnaar verwezen, met **Ongedaan maken**. Zo hoort één antwoord bij één to-do.

Als het resultaat zichtbaar wordt op een openbare webpagina die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Als het resultaat op de pagina staat en er nog niet stond toen de to-do op wachten werd gezet, wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest de pagina alleen, zoals elke bezoeker, en verstuurt nooit iets.

Als het resultaat niet op de pagina staat en de deadline nog niet is verstreken, leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met 'Gecontroleerd' of 'Kon niet openen' en de pagina in de chat.

Een to-do waar een week niets nieuws over is gebeurd, wordt verplaatst van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je een paar dagen weg bent geweest. Niets nieuws betekent dat er geen nieuw bericht over is en dat je er niets mee hebt gedaan, zoals een chatbericht sturen, de to-do bewerken of snoozen. Alleen bekijken telt niet.

Dringende to-do's, to-do's die binnenkort moeten gebeuren en to-do's waarvan iets wordt verstuurd, blijven onder Voor jou staan. Dat geldt ook voor belangrijke to-do's, to-do's die erger worden als je wacht, to-do's die je hebt beloofd en to-do's die een doel helpen, tenzij ze hun nut verliezen. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's onder Ouder als niet nodig, net als met **Niet nodig** één voor één. Je kunt dit ongedaan maken met **Ongedaan maken**. Als er iets nieuws gebeurt bij een to-do, komt hij terug onder Voor jou.

Als niemand een to-do een week heeft aangeraakt, vraagt hij één keer: **Nog nodig?** Met **Niet nodig** sluit je hem, met **Ongedaan maken** als optie. Met **Houden** blijft hij staan en wordt het nooit opnieuw gevraagd. Als er nog een week geen antwoord komt, wordt de to-do ingeklapt onder Komt later terug. Hij telt dan niet meer mee op het appicoon of in het ochtendoverzicht. Als je hem opent, een chatbericht stuurt, hem bewerkt of snoozet, of als er een nieuw bericht binnenkomt, komt hij weer terug.

Een project dat een week stil heeft gelegen en geen open to-do's heeft, kan één keer per week een to-do krijgen met één concrete volgende stap. Dit gebeurt maximaal drie keer per week. Zie [Projecten](projects.md).

Als er niets is dat je aandacht nodig heeft, doet je Machine een dutje en blijft de lijst leeg. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen één soort. Op je telefoon en computer staat dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook direct naar de andere weergave. Tik onder **Alleen privé** op **Werk** of **Alles tonen**.

In de rij bovenaan de lijst staat de naam van je laatste ochtend- of avondoverzicht en wat erin is meegeteld, zoals **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om het overzicht opnieuw te lezen. Met **Kopiëren** kun je het overal plakken. Zodra je het opent of op de **×** tikt, staat het op al je apparaten, tot het volgende overzicht.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de weergave die je hebt gekozen.

Bij een to-do van een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** kun je het wijzigen of verwijderen. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De toegang tot berichten die hij mag lezen en versturen, verandert mee. Met **Ongedaan maken** in de melding zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waar hij vandaan komt daar staan, wordt hij automatisch verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen**. Er wordt niets verplaatst totdat je erop tikt. Een to-do die je toevoegt zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij bij geen van beide en blijft hij privé.

Een to-do kan de berichten lezen waar hij vandaan komt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij je om **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt ingesteld, telt als Privé. Mail voor een van je andere bedrijven hoort bij de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat je via een privéaccount bereikt, zoals een klant op WhatsApp, een bestelling in je privémailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of aangemaakt, blijft altijd staan waar je hem hebt neergezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie hij wordt gedeeld, maar niet waar hij op antwoordt. Een antwoord gaat altijd naar de plek van het gesprek, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n to-do onder Privé antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij wordt nooit weergegeven in een Werk-Fleet of Team-Graph.

Als er twee of meer to-do's wachten, laat **Doorlopen** in de kop van Voor jou je ze één voor één afwerken, in de volgorde van de lijst. Je ziet elk concept volledig, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je de to-do als afgerond en ga je verder. Je kunt dit ongedaan maken. Op een computer verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als gedaan, snoozet `S` hem, slaat `→` hem over en sluit Esc de functie. In de kop staat hoelang het op jouw tempo duurt, zoals 'ongeveer 2 min'.

Met **Wijzigingen vragen** verschijnt er een invoerveld in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. Daarna staat er **Bezig met herschrijven…** bij de to-do, met jouw woorden. Met Enter ga je verder terwijl de tekst wordt herschreven. Als het nieuwe concept klaar is, komt het aan het einde van de reeks terug met de markering **Nieuw concept**.

Als er onder het invoerveld een voorgestelde wijziging staat, tik je erop om die meteen aan te vragen.

Een to-do waarin je iets wordt gevraagd, komt ook in de reeks voor. Met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, worden toegevoegd zodra ze klaar zijn. Aan het einde staat hoeveel er zijn verstuurd of gesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten in WhatsApp, Telegram en Signal komen binnen in ongeveer 15 seconden. Je Machine controleert de binnengekomen berichten zodra er 40 klaarstaan of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen in de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, zijn controles gepauzeerd. Nieuwe berichten worden wel gelezen en bewaard, en om 06:30 samen gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht binnenkomt. Bij Controles onder Koppelingen staat 'Nachtpauze, loopt om 06:30 in'. Klik, typ of scrol in de app, schrijf in de chat of tik 's nachts op een to-do en de controles gaan weer zoals gewoonlijk door totdat je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er geen to-do's openstaan, tik je op de regel van je Machine om hem te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er wel to-do's openstaan, staat de regel bovenaan op een computer. Daar staat kort iets zolang er een controle loopt of als die is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare houden hun eigen tempo aan.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's een regel met wat er is gevonden, van elke gelezen bron. Bijvoorbeeld: '13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's' of '· 2 nieuwe to-do's'. Dit gaat alleen over die controle. To-do's die al op je lijst stonden, blijven staan zoals ze waren. Als een nieuwe to-do wordt uitgesteld tot een beter moment, zoals je ochtendoverzicht, staat erbij tot wanneer: '1 to-do uitgesteld tot morgen 08:30'.

Tik op de regel om elke e-mailthread, chat en melding te zien, met het pictogram van de bron. Je ziet wie het bericht schreef, het onderwerp of de eerste woorden en de nieuwe to-do of de reden dat er niets nodig was, zoals 'Alleen in cc, een teamgenoot antwoordt' of 'Meeting staat al voor donderdag gepland'. Als de controle alleen een vage reden opleverde, wordt er geen reden bij een thread weergegeven. Tik op een bericht om het te lezen, samen met de berichten eromheen.

De eerste 10 worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Zie [Doe het](do-it.md) en [Snoozen](snooze.md).

Als een to-do is gekoppeld aan een gesprek in [Inbox](inbox.md), wordt dat gesprek ook gesnoozed wanneer je de to-do snoozet. Als je de laatste open to-do als gedaan markeert, wordt het gesprek ook als gedaan gemarkeerd. Als je de to-do heropent of het snoozen ongedaan maakt, komt het gesprek ook terug.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe je het moet doen of, zodra een concept klaarstaat, wat daarin moet veranderen. Laat je de tekst onafgemaakt staan, dan staat die er nog als je terugkomt. Met **Annuleren** gooi je hem weg.

Onder een klaargezet concept kan **Andere aanpak** staan. Open die optie om het tweede concept te lezen of houd het eerste. Zie [Doe het](do-it.md) voor informatie over het tweede concept en het aanvragen van een wijziging.

Met **Als gedaan markeren** geef je aan dat het is afgehandeld. Op een computer staat de knop tussen de andere knoppen als ze op één regel passen. Op een telefoon is hij direct zichtbaar bij een klaargezette to-do zonder concept of bij een to-do waarin je iets wordt gevraagd. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis van het scherm om hem eerder te sluiten. De wijziging blijft bewaard.

Heb je het ergens anders gedaan, bijvoorbeeld met een antwoord in Gmail of Slack of tijdens een meeting? Tot een dag nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokken mensen, of een meeting met hen waar je bij was, op de accounts voor Werk of Privé. Dit wordt niet bij de to-do weergegeven. Het maakt deel uit van je [export van je kennis](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat het op een andere manier wordt gedaan, zeg dat dan in de **Chat** van de to-do. In het antwoord staat alleen wat er is veranderd, zoals een snooze en tot wanneer. Als er iets niet kon worden aangepast, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: geef de to-do aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om het te controleren](ask-to-review.md).
- **Herhalen…**: de to-do [komt op vaste momenten terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt het ook in de chat vragen, bijvoorbeeld met 'Hernoem dit naar …'. De titel blijft van jou.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van de ander, maar niet na jouw eigen antwoord. Dan staat erbij wanneer hij is teruggekomen en wordt hij als nieuw gesorteerd. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Automatisch betaalde rekeningen, zoals een automatische incasso of een opgeslagen kaart, niet. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** kun je hem een dag terugzetten.

Een to-do die maar tot een bepaald tijdstip relevant was, zoals een bevestiging vóór een meeting, wordt na dat tijdstip vanzelf gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding 'Niet meer nodig'. Met **Ongedaan maken** kun je hem een dag terugzetten.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokken mensen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld omdat iemand ernaar werd gevraagd en ja zei, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** kun je hem een dag terugzetten.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat je concept is gemaakt, houdt **Versturen** het tegen: 'Niet verstuurd: nieuw bericht in de thread'. Bij de to-do staat dat bericht, met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een reservering is vervallen, past The Machine zijn to-do's zelf aan. Een to-do die nog steeds relevant is, volgt het nieuwe plan. Als er niets meer te doen is, wordt de to-do verplaatst naar **Gedaan / afgewezen** met de melding 'Niet nodig'. In de chat staat 'Bijgewerkt:' met de reden. Met **Ongedaan maken** kun je hem een dag terugzetten.

Bij je eerste to-do's staat een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en over het feit dat er niets wordt verstuurd voordat je op **Versturen** drukt. Een tip verdwijnt voorgoed zodra je de knop gebruikt of op × drukt.

Op je eerste dag heet de kop van To-do's je welkom en staat er wie het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat wanneer je er bent.

Elke to-do begint met de titel. Op de regel eronder staat over wie het gaat, de organisatie als het om een organisatie gaat (niet alleen omdat iemand er werkt), het project, Werk of Privé en wanneer het bericht is binnengekomen. Tik op een naam om de pagina van die persoon in Graph te openen.

Bij namen en organisaties staat een foto of logo als Graph die heeft. Anders staan er initialen. Als een logo op dat formaat niet goed leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, worden ook de initialen getoond.

Soms staat er in een rustige melding wat niet bekend is, zoals 'Laatste contact 12 dagen geleden via e-mail; sindsdien niets.' Dit wordt getoond als het laatste contact met die persoon lang geleden of onbeantwoord is, en noemt kanalen die niet zijn gekoppeld, zoals WhatsApp. Je Machine zegt wat hij niet weet in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

Een titel zegt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do behoudt zijn titel, met eronder hoe hij is afgerond, zoals 'Gedaan: Sam heeft het dinsdag ondertekend'.

Boven het concept staat een vage regel met het bericht waar het vandaan komt en het logo van de dienst. Tik erop om het gesprek in hetzelfde venster als Inbox te openen: een chat waarin je kunt antwoorden als de chat zelf, met het invoerveld erbij, of een e-mailthread met **Antwoorden** eronder. Bij het concept staat het logo van de plek waar het naartoe gaat, zodat je meteen ziet of het om een Slack-antwoord of e-mail gaat.

Als het concept is gebaseerd op iemands bijdrage ergens anders, zoals een suggestie van een teamgenoot in Slack, staat dat op een regel, bijvoorbeeld 'Gebaseerd op Sam in #ops'. Tik erop om dat bericht te lezen. De regel verdwijnt als een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je eigen berichten rechts, net als in de app.

De berichten van de to-do zijn gemarkeerd met 'Deze to-do' en geopend in de weergave, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. De rest van een e-mailthread is boven en onder het bericht ingeklapt. **Terug naar de to-do**, met een pijl terug in het menu **⋮**, sluit het gesprek en toont de to-do.

Gebruik in een e-mail- of WhatsApp-gesprek de paperclip, plak een schermafbeelding in je antwoord of sleep bestanden naar het gesprek. Zie [Inbox](inbox.md#open-and-reply).

Als het gesprek in Inbox staat, opent **Openen in Inbox** in het menu **⋮** het gesprek daar, bij hetzelfde bericht. Gebruik de terugknop van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst worden oudere berichten die zijn geciteerd ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoorheen scrollen terwijl de afbeeldingen nog worden geladen.

Zie [Inbox](inbox.md#open-and-reply) voor informatie over lange gesprekstitels, afzendernamen en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, Graph, antwoorden van Ask of de laatste controle, en is gemarkeerd met 'Dit bericht' (of 'Nieuwe berichten').

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android wordt de Gmail-app geopend als je die hebt.

Onder **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread staat ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied (tik erop om iets te wijzigen), je laatste notitie en het resultaat van een codeeragent. De titel opent de chat. Een afgeronde to-do blijft kort. Het bericht waar hij vandaan komt, staat onder **Details**.

Bij een to-do met 'Wacht op' staat een link naar je laatste bericht aan die persoon, het bericht waarop je wacht: 'E-mail aan Pat · di'.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) maak je een to-do voor wat dan ook. Er wordt niets verstuurd als je er een maakt. Als je geen **Werk** of **Privé** kiest, komt hij terecht waar hij hoort, op basis van wie en waar het over gaat. Je Machine zoekt ook de e-mail op waar de to-do een vervolg op is, ook oudere e-mails.

Sluit de to-do voordat je hem toevoegt en je tekst en keuzes staan er de volgende keer nog. Bestanden niet. Met **Weggooien** in de melding verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals 'morgen', 'volgende vr', '3 nov', '14:00' of 'over 2 uur'. Dat kan ook in je eigen taal. Met het kalenderpictogram zie je snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt op vaste momenten terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de mensen of bedrijven waar het over gaat, maximaal 5.
- Berichtpictogram: voeg het bericht toe waar de to-do over gaat: een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een schermafbeelding of sleep bestanden naar het formulier. Op een telefoon kun je met de camera ernaast een foto maken. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en The Machine leest ze wanneer hij eraan werkt. Alleen bestanden zijn genoeg: The Machine vult de to-do in op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te bekijken.
