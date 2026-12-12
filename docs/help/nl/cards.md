---
title: To-do's
area: cards
summary: Eén to-do voor elk ding dat je aandacht nodig heeft, klaar om door jou goedgekeurd te worden. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 16c4c591d1581b94
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per kwestie, hoeveel berichten er ook bij horen.

## Waar to-do's staan

Op de pagina **To-do's** staan ze bij elkaar:

- **Net gedaan**: bovenaan staat de laatste stap die je hebt bevestigd, zoals een formulier of een melding die is afgehandeld terwijl je weg was. Hij blijft staan totdat je op **Begrepen** tikt, maximaal één dag. Je telefoon krijgt ook een melding.
- **Voor jou**: alles waarvoor jij aan zet bent, met eerst wat uiterlijk morgen af moet. Bij elke to-do staat **Klaargezet** (er staat een concept of resultaat klaar, en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (je moet eerst een beslissing nemen of antwoord geven; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij weet, zoals een prijs, feit of keuze, staat er onder de titel wat nodig is), **Aan het voorbereiden…** (je Machine werkt eraan) of, bij een meetingbriefing of het dagoverzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws bij is gekomen (zie verderop).
- **Wacht op anderen**: ingeklapte to-do's waarbij iemand anders aan zet is (zie verderop).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop je nog geen antwoord hebt gegeven op **Nog nodig?** (zie verderop).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: elke afgeronde to-do, met de nieuwste bovenaan en het moment waarop die is afgerond, zoals ‘Gedaan, 5 minuten geleden’. To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Na het versturen staat er kort waar de to-do naartoe is verplaatst, zoals ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Een antwoord dat alleen belooft het werk te doen, zoals ‘Ik stuur het uiterlijk dinsdag’, laat de to-do open: ‘Verstuurd. Open gelaten.’ Met **Openen** ga je naar de to-do. Je kunt op titel of ontvanger zoeken, ook in Later en Gedaan.

Bij **Voor jou** staan achterstallige to-do's en to-do's met een deadline uiterlijk morgen bovenaan, gevolgd door vragen van je Fleet, herinneringen van een bord en daarna de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en als hij is afgerond. Alleen de markering verandert. In de andere open groepen staan achterstallige to-do's en to-do's met een deadline uiterlijk morgen bovenaan, met de rest op volgorde van nieuw naar oud. De zijbalk houdt dezelfde volgorde aan.

**Lijkt gedaan** betekent dat je Machine een teken heeft gevonden dat het werk is afgerond. Zolang de to-do nog openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat het werk is afgerond, wordt de to-do na één dag vanzelf gesloten. Je kunt dat ongedaan maken met **Ongedaan maken**. In andere gevallen wacht de to-do op **Als gedaan markeren**.

Als een bericht laat zien dat het werk al was afgerond voordat de eerste geplande melding werd verstuurd, wordt de to-do gesloten. Je kunt dat ongedaan maken met **Ongedaan maken** en de melding wordt geannuleerd.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook vanzelf gesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Komt een bericht van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, dan staat dat duidelijk bij de to-do: ‘Dit is Sam Lee niet.’ De afzender wordt weergegeven met het eigen adres, nooit met de naam die diegene heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon van wie je het adres al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, staat **Wacht op:** gevolgd door die stap. De to-do staat ingeklapt in **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem terugbrengt. Dit geldt ook nadat jij een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline zelf als die later vandaag is, of de volgende ochtend als de deadline is verstreken. Er staat dan bij op wie de to-do nog wacht.

Als een to-do gaat over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, staat dat bij **Details** onder **Klaar als**. Jouw deel versturen sluit de to-do niet. Hij blijft bij **Wacht op anderen** staan totdat een bericht het resultaat laat zien. Daarna wordt hij vanzelf gesloten, met het resultaat en **Ongedaan maken**. Als er niets binnenkomt tegen de tijd dat je diegene een herinnering wilt sturen, komt de to-do terug met **Schrijf een korte herinnering** in de chat. Wil je veranderen wat als afgerond telt, vertel dat dan in de chat.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. De to-do wordt alleen gesloten als die overeenkomen, en je Machine vermeldt wat hij heeft gecontroleerd. Als er iets afwijkt, iemand je akkoord heeft overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Staat het antwoord al bij een andere to-do, bijvoorbeeld een antwoord op een bericht van jou, dan wordt de wachtende to-do gesloten en verwijst hij daarnaar. Je kunt dat ongedaan maken met **Ongedaan maken**. Zo hoort één antwoord bij één to-do.

Als het resultaat verschijnt op een openbare webpagina die in de berichten wordt genoemd, bijvoorbeeld een artikel waarin jouw naam komt te staan, leest je Machine die pagina wanneer het tijd is om diegene een herinnering te sturen. Als het resultaat op de pagina staat en er nog niet op stond toen de to-do begon te wachten, wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest de pagina alleen, zoals elke bezoeker, en verstuurt nooit iets.

Staat het resultaat niet op de pagina en is de deadline nog niet verstreken, dan leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do zoals eerder terug, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waar een week niets nieuws bij is gekomen, verplaatst van Voor jou naar **Ouder**, zodat recente to-do's bovenaan staan als je een paar dagen weg bent geweest. Niets nieuws betekent dat er geen nieuw bericht bij is gekomen en jij niets met de to-do hebt gedaan, zoals een chatbericht sturen, iets bewerken of snoozen. Alleen kijken telt niet.

Dringende to-do's, to-do's met een naderende deadline en to-do's waarvan iets wordt verstuurd, blijven bij Voor jou staan. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's onder Ouder als niet nodig, net als met **Niet nodig** per to-do. Je kunt dit ongedaan maken met **Ongedaan maken**. Als er iets nieuws bij een to-do komt, gaat hij terug naar Voor jou.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer **Nog nodig?** Met **Niet nodig** sluit je hem. Je kunt dat ongedaan maken met **Ongedaan maken**. Met **Houden** blijft hij staan en wordt de vraag niet opnieuw gesteld. Komt er nog een week geen antwoord, dan wordt de to-do ingeklapt onder Komt later terug. Het aantal op het appicoon en in het ochtendoverzicht telt hem dan niet meer mee. Als je hem opent, een chatbericht stuurt, hem bewerkt of snoozet, of als er een nieuw bericht binnenkomt, komt hij terug.

Eén keer per week kan een project dat stil is gevallen en geen openstaande to-do's heeft, een to-do krijgen met één concrete volgende stap. Dat gebeurt maximaal drie keer per week. Zie [Projecten](projects.md).

Als niets je aandacht nodig heeft, dut je Machine en is je lijst leeg. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk geef je aan of alle to-do's of maar één soort wordt weergegeven. Op je telefoon en computer staat dezelfde keuze ingesteld. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, is geen Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook meteen over naar de andere weergave. Tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De regel bovenaan de lijst vermeldt de naam van je laatste ochtend- of avondoverzicht en wat erin is meegeteld, zoals **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om dat overzicht opnieuw te lezen. Met **Kopiëren** kun je het ergens plakken. Zodra je het overzicht opent of op de **×** tikt, staat het op al je apparaten totdat het volgende overzicht verschijnt.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen de weergave die je hebt gekozen.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De berichten waaruit hij mag lezen en waar hij naartoe mag sturen, verhuizen mee. Met **Ongedaan maken** in de melding zet je de to-do terug.

Als een to-do je andere gebied nodig heeft om verder te kunnen en de berichten waaruit hij is ontstaan daar allemaal staan, wordt hij vanzelf verplaatst en gaat het werk verder. Anders staat er **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt vanzelf verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd staat er niet Werk of Privé bij en blijft de to-do privé.

Een to-do kan altijd de berichten lezen waaruit hij is ontstaan. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gemarkeerd, telt als Privé. Mail voor een ander bedrijf van jou hoort bij de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant via WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of ergens hebt neergezet, blijft altijd staan waar je hem hebt gezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie die wordt gedeeld, nooit waar het antwoord naartoe gaat. Een antwoord gaat altijd naar de plek van het gesprek, ook na een verplaatsing, tenzij je een andere manier kiest.

Een Privé-to-do die je op deze manier hebt verplaatst, antwoordt nog steeds vanaf het werkadres waarop de mail is binnengekomen. Hij wordt nooit weergegeven in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's wachten, laat **Doorlopen** in de kop van Voor jou ze één voor één zien, in de volgorde van de lijst. Elk concept wordt helemaal weergegeven, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je de to-do als afgerond en ga je verder. Je kunt dat ongedaan maken. Op een computer verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als afgerond, snoozet `S` hem, slaat `→` hem over en stopt Esc. In de kop staat hoelang het duurt op jouw tempo, zoals ‘ongeveer 2 min’.

Met **Wijzigingen vragen** verschijnt er een tekstvak in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. De to-do toont daarna **Bezig met herschrijven…** met jouw woorden. Met Enter ga je verder terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, komt het aan het einde van de reeks terug, met de markering **Nieuw concept**.

Een to-do die jou iets vraagt, staat ook in de reeks. Met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, worden toegevoegd zodra ze klaar zijn. Aan het einde zie je hoeveel er zijn verstuurd of gesloten en hoeveel nog worden voorbereid.

## Nu checken

Je Machine leest elke bron om de paar minuten, dag en nacht. Nieuwe berichten via WhatsApp, Telegram en Signal komen binnen binnen ongeveer 15 seconden. Je Machine controleert wat er is binnengekomen zodra er 40 berichten wachten of het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 tegelijk gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat ‘'s Nachts gepauzeerd, haalt de achterstand om 06:30 in’. Als je 's nachts in de app klikt, typt of scrolt, iets in de chat schrijft of op een to-do tikt, gaan de controles door zoals gewoonlijk totdat je een uur weg bent geweest. Met **Nu checken** start altijd meteen een controle.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om hem te bekijken, met **Details** om Controles onder Koppelingen te openen. Als er to-do's openstaan, staat die regel bovenaan op een computer. Een korte regel verschijnt daar alleen als er een controle bezig is of als er een is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare volgen hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat boven je to-do's een regel met wat je Machine heeft gevonden in alle gelezen bronnen, zoals ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. De regel gaat alleen over die controle. To-do's die al op je lijst stonden, blijven staan zoals ze zijn. Als een nieuwe to-do op een beter moment wordt getoond, bijvoorbeeld in je ochtendoverzicht, staat erbij tot wanneer hij wordt uitgesteld: ‘1 to-do uitgesteld tot morgen 08:30’.

Tik op de regel om elke e-mailthread, chat en melding te zien, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden en de bijbehorende nieuwe to-do of de reden waarom er geen nodig was, zoals ‘Alleen in cc, een teamgenoot antwoordt’ of ‘Afspraak staat al gepland voor donderdag’. Bij een thread staat geen reden als de controle alleen een vage reden opleverde. Tik op een bericht om het te lezen, met de berichten eromheen.

De eerste 10 worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine zelf aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of vermeld. Mail over facturering, je proefperiode of een uitnodiging wordt zoals gewoonlijk gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met daarnaast **Snoozen**. Zie [Doe het](do-it.md) en [Snoozen](snooze.md).

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe iets moet worden gedaan of, zodra er een concept klaarstaat, wat daarin moet veranderen. Als je het tekstvak niet afmaakt, staat je tekst er nog als je terugkomt. Met **Annuleren** verwijder je de tekst.

Met **Als gedaan markeren** geef je aan dat de to-do is afgehandeld. Op een computer staat de knop bij de andere knoppen als ze op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept of bij een to-do die jou iets vraagt. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis weg om hem sneller te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld door te antwoorden in Gmail of Slack of door naar een meeting te gaan? Een dag nadat je op **Als gedaan markeren** tikt, koppelt je Machine wat je elders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting met hen waar je bij was, via de accounts van de Werk- of Privékant. Dit wordt niet bij de to-do getoond. Het hoort bij je [gegevensexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je het op een andere manier afhandelen, zeg dat dan in de **Chat**. Het antwoord vermeldt alleen wat er is gewijzigd, bijvoorbeeld een snooze en tot wanneer. Als iets niet kon worden gewijzigd, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om de to-do te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert hiervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt dit ook in de chat vragen, bijvoorbeeld met ‘Hernoem naar …’. Je titel blijft behouden.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van de andere persoon, maar niet bij een antwoord van jou. Je ziet dan wanneer de to-do is teruggekomen en hij wordt behandeld als nieuw. De chat gaat verder waar je was gebleven, ook na een paar weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens van de rekening. Rekeningen die automatisch worden betaald, zoals een automatische incasso of een opgeslagen kaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender, wordt de to-do vanzelf gesloten. Je kunt hem één dag lang terughalen met **Ongedaan maken**.

Een to-do die maar tot een bepaald tijdstip relevant was, bijvoorbeeld een bevestiging vóór een meeting, wordt na dat tijdstip vanzelf gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet meer nodig’. Je kunt hem één dag lang terughalen met **Ongedaan maken**.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij totdat Slack ze heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld omdat iemand het heeft gevraagd en de ander ja heeft gezegd, wordt de to-do vanzelf gesloten. Je kunt hem één dag lang terughalen met **Ongedaan maken**.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat je concept was gemaakt, wordt **Versturen** tegengehouden: ‘Niet verstuurd: nieuw bericht in de thread’. Bij de to-do wordt dat bericht getoond met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld doordat een feest naar een andere locatie is verplaatst of een reservering is geannuleerd, werkt The Machine zijn to-do's zelf bij. Een to-do die nog relevant is, volgt het nieuwe plan. Als er niets meer hoeft te gebeuren, wordt hij verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met de reden. Je kunt de to-do één dag lang terughalen met **Ongedaan maken**.

Bij je eerste to-do's verschijnt een korte tip met de belangrijkste opties: **Wijzigingen vragen** en **Niet nodig**. De tip vermeldt ook dat er niets wordt verstuurd voordat je op **Versturen** drukt. De tip verdwijnt voorgoed zodra je de knop gebruikt of op × drukt.

Op je eerste dag heet de bovenkant van To-do's je welkom en staat erbij wie al het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat als je er bent.

Elke to-do begint met de titel. De regel eronder vermeldt om wie het gaat, de organisatie als die relevant is (niet alleen omdat iemand er werkt), het project, Werk of Privé en wanneer het bericht is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam en organisatie wordt een foto of logo getoond als de Graph die heeft, en anders de initialen. Als een logo op dat formaat niet goed leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, worden ook de initialen getoond.

Soms staat er een korte, rustige melding over wat niet bekend is, zoals ‘Laatste contact 12 dagen geleden via e-mail; sindsdien niets’. Die verschijnt als het laatste contact met iemand lang geleden was of nog geen antwoord heeft opgeleverd. Ook kan erbij staan welke kanalen niet zijn gekoppeld, zoals WhatsApp. Je Machine vertelt wat hij niet weet in plaats van iets te gokken.

Als een niet-gekoppeld kanaal wordt genoemd, open je de koppeling met **Koppelen** ernaast.

De titel vertelt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do houdt zijn titel, met daaronder hoe die is afgerond, zoals ‘Gedaan: Sam heeft dinsdag ondertekend’.

Boven het concept staat op een gedimde regel uit welk bericht het afkomstig is, met het logo van de dienst. Tik erop om het gesprek in hetzelfde venster als de Inbox te openen. Een chat kun je beantwoorden in de chat zelf, met een tekstvak. Een e-mail wordt als thread geopend met **Antwoorden** eronder. Het concept toont het logo van de bestemming, zodat je meteen ziet of het om een Slack-antwoord of een e-mail gaat.

Als het concept is gebaseerd op iemands input ergens anders, bijvoorbeeld een suggestie van een teamgenoot in Slack, staat dat erbij, zoals ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. Het verdwijnt zodra een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je eigen berichten rechts, net als in de app.

De berichten van de to-do zijn gemarkeerd als ‘Deze to-do’ en worden geopend in de weergave, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen voeg je oudere berichten toe. De rest van een e-mailthread wordt erboven en eronder ingeklapt weergegeven. Met **Terug naar de to-do**, herkenbaar aan een terugpijl in het menu **⋮**, sluit je het bericht en ga je terug naar de to-do.

Voeg in een e-mail- of WhatsApp-gesprek een bestand toe met de paperclip, plak een screenshot in je antwoord of sleep bestanden naar het gesprek. Zie [Inbox](inbox.md#open-and-reply).

Staat het gesprek in je Inbox, dan opent **Openen in Inbox** in het menu **⋮** het gesprek daar bij hetzelfde bericht. Gebruik de knop Terug van je browser om naar de to-do terug te gaan.

In een e-mail met platte tekst worden oudere geciteerde berichten ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te zien. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoorheen scrollen terwijl de afbeeldingen nog worden geladen.

Zie [Inbox](inbox.md#open-and-reply) voor lange gesprekstitels, afzendernamen en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit zoeken, de Graph, antwoorden van Ask of de laatste controle. Het is gemarkeerd als ‘Dit bericht’ of ‘Nieuwe berichten’.

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop die is binnengekomen. Op Android wordt de Gmail-app geopend als je die hebt.

Bij **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Is er niets toe te voegen, dan worden er geen details getoond.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Bij **Details** staan de naam, het project en het gebied (tik erop om iets te wijzigen), je laatste notitie en het resultaat van een coding agent. Met de titel open je de chat. Een afgeronde to-do blijft kort. Het oorspronkelijke bericht staat onder **Details**.

Een to-do met ‘Wacht op’ linkt naar je laatste bericht aan diegene, waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Een to-do maken verstuurt niets. Als je niet **Werk** of **Privé** kiest, komt de to-do terecht waar hij hoort, op basis van wie en waarover het gaat. Je Machine zoekt ook de e-mail waarop de to-do een vervolg is, zelfs als die al ouder is.

Sluit de to-do voordat je hem toevoegt en je tekst en keuzes staan er de volgende keer nog. Bestanden blijven niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14:00’ of ‘over 2 uur’. Dat kan ook in je eigen taal. Het kalenderpictogram bevat snelkeuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de mensen of bedrijven waarop de to-do betrekking heeft, maximaal 5.
- Berichtenpictogram: voeg het bericht toe waar de to-do over gaat: een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft gestuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon maakt de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en The Machine leest ze wanneer hij eraan werkt. Alleen bestanden zijn genoeg: The Machine maakt de to-do op basis van een pdf of tekstbestand. Een foto wordt als kleine afbeelding getoond. Tik erop om hem op ware grootte te bekijken.
