---
title: To-do's
area: cards
summary: Eén to-do per kwestie die je aandacht nodig heeft, klaar om door jou goedgekeurd te worden. Wat de onderdelen van een to-do betekenen.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4e30b1f0ec21e727
---
Je Machine leest alle nieuwe berichten en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per kwestie, hoeveel berichten er ook bij horen.

## Waar to-do's staan

Op de pagina **To-do's** staan ze bij elkaar:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een probleem dat is opgelost terwijl je weg was. Hij blijft daar staan totdat je op **Begrepen** tikt, maximaal één dag, en je telefoon krijgt er ook een melding van.
- **Voor jou**: alles waar jij iets mee moet, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (er is eerst een keuze of antwoord van jou nodig; als het werk niet verder kan of niet kan worden gebruikt zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat er onder de titel wat dat is), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, een regel die zegt dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapt staan hier to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapt staan hier to-do's waarbij de volgende stap bij iemand anders ligt (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarvoor nog geen antwoord is op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, nieuwste eerst, met het moment waarop ze zijn afgerond, zoals '5 minuten geleden gedaan'. To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Na het versturen staat er kort waar de to-do naartoe is verplaatst, zoals 'Verstuurd. Verplaatst naar Gedaan.' of 'Verstuurd. Verplaatst naar Later tot ma.' Als je alleen belooft het werk te doen, zoals 'Ik stuur het dinsdag', blijft de to-do open: 'Verstuurd. Opengehouden.' Met **Openen** ga je naar de to-do. Zoeken vindt een to-do op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst to-do's met een verstreken deadline of een deadline uiterlijk morgen, dan vragen van je Fleet, daarna vervolgacties van een bord en vervolgens de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij klaar is. Alleen de markering verandert. In de andere open groepen staan to-do's met een verstreken deadline of een deadline uiterlijk morgen eerst, daarna de rest, nieuwste bovenaan. De zijbalk houdt dezelfde volgorde aan.

**Lijkt gedaan** betekent dat je Machine ziet dat iets klaar is, zoals 'PR #3451 samengevoegd', maar dat het nog niet is afgesloten. Met **Heropenen** zet je het terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat iets klaar is, wordt de to-do na een dag automatisch afgesloten, met **Ongedaan maken**. Anders wacht hij op **Als gedaan markeren**.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook automatisch afgesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet af.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, zegt de to-do dat duidelijk: 'Dit is niet Sam Lee.' De afzender wordt weergegeven met diens eigen adres, nooit met de naam die diegene heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon van wie je het adres al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, zoals een beoordeling of antwoord, staat **Wacht op:** met de volgende stap. Hij staat ingeklapt in **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem weer naar voren haalt. Hetzelfde geldt nadat je een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline zelf als die later vandaag is, of de volgende ochtend als de deadline al verstreken is. Er staat dan nog steeds op wie de to-do wacht.

Als een to-do gaat over een resultaat dat iemand anders moet leveren, zoals een ondertekend contract, toont **Details** dit als **Klaar als**. Als jij jouw deel verstuurt, wordt de to-do niet afgesloten. Hij blijft bij **Wacht op anderen** staan totdat een bericht het resultaat laat zien. Daarna wordt hij automatisch afgesloten, met het resultaat en **Ongedaan maken**. Als er niets binnenkomt tegen de tijd dat je diegene een herinnering moet sturen, komt de to-do terug met **Schrijf een korte herinnering** in de chat. Wil je aanpassen wat als afgerond telt, vertel dat dan in de chat.

Voordat de to-do wordt afgesloten, vergelijkt je Machine het resultaat met wat in de conversatie was afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen af als die overeenkomen en zegt wat hij heeft gecontroleerd. Als er iets afwijkt, iemand jouw goedkeuring heeft overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Als het antwoord al bij een andere to-do staat, bijvoorbeeld een antwoord aan diegene, wordt de wachtende to-do afgesloten en verwijst hij naar de andere to-do. Je kunt dit **Ongedaan maken**, zodat één antwoord maar één to-do oplevert.

Als het resultaat op een openbare webpagina komt te staan die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om diegene eraan te herinneren. Staat het resultaat op de pagina en stond het er nog niet toen de to-do begon te wachten, dan wordt het op dezelfde manier gecontroleerd voordat de to-do wordt afgesloten. Je Machine leest alleen de pagina, zoals iedere bezoeker dat zou doen, en verstuurt nooit iets.

Staat het resultaat niet op de pagina en is de deadline nog niet verstreken, dan leest je Machine de pagina de volgende ochtend nog een keer. Anders komt de to-do terug zoals hiervoor, met 'Gecontroleerd' of 'Kon niet openen' en de pagina in de chat.

Een to-do waar een week lang niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je een paar dagen weg bent geweest. Niets nieuws betekent dat er geen nieuw bericht is en dat jij er niets mee hebt gedaan, zoals een chatbericht sturen, iets wijzigen of snoozen. Alleen bekijken telt niet.

Dringende to-do's, to-do's met een deadline die nadert en to-do's waarvan iets wordt verstuurd, blijven bij Voor jou staan. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's in Ouder als niet nodig. **Niet nodig** doet dat één voor één. Je kunt dit **Ongedaan maken**. Als er iets nieuws gebeurt met een to-do, komt hij terug bij Voor jou.

Een to-do waar een week lang niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem af. Je kunt dit **Ongedaan maken**. **Houden** houdt de to-do open en hij vraagt het nooit meer. Als er nog een week geen antwoord komt, wordt de to-do ingeklapt in Komt later terug. Het aantal op het appicoon en het ochtendoverzicht tellen hem dan niet meer mee. Als je de to-do opent, een chatbericht stuurt, iets wijzigt of snoozet, of als er een nieuw bericht binnenkomt, komt hij weer terug.

Eén keer per week kan een project waar het stil is geworden en geen open to-do's heeft, een to-do krijgen met één concrete volgende stap. Dat gebeurt maximaal drie keer per week. Zie [Projecten](projects.md).

Als niets je aandacht nodig heeft, doet je Machine een dutje met een lege lijst. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te lang duurt, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen één soort. Op je telefoon en computer staat dezelfde optie aan. Als Werk of Privé is geselecteerd, ga je met **Alles tonen** terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en wordt alleen bij Alle weergegeven.

Met de regel bovenaan de lijst schakel je ook rechtstreeks over naar de andere selectie. Tik bij **Alleen privé** op **Werk** of **Alles tonen**.

De rij bovenaan de lijst vermeldt je laatste ochtend- of avondoverzicht en wat het bevatte, zoals **Avondoverzicht van gisteren** · 12 afgerond, 3 open. Tik erop om dat overzicht opnieuw te lezen en met **Kopiëren** ergens te plakken. Zodra je het opent of op de **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Als er geen recent overzicht is, zie je **Vandaag tot nu toe**: wat er vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de selectie die je hebt gemaakt.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De toegang tot berichten om te lezen en te versturen verhuist mee. Met **Ongedaan maken** in de melding verplaats je de to-do terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle bijbehorende berichten daar staan, verhuist hij er automatisch naartoe en gaat hij verder. Anders zie je **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je zelf hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan de berichten lezen waar hij uit is voortgekomen. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gemarkeerd, telt als Privé. Mail voor een ander bedrijf van jou komt bij de to-do's van dat bedrijf terecht. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of ingesteld, blijft altijd staan waar je hem hebt gezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie hij wordt gedeeld, nooit waar hij op een bericht antwoordt. Een antwoord gaat altijd naar de plek van de conversatie, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail binnenkwam en wordt nooit weergegeven in een Werk-Fleet of Team-Graph.

Als er twee of meer to-do's op je wachten, doorloop je ze met **Doorlopen** in de kop van Voor jou, één voor één in de volgorde van de lijst. Je ziet elk volledig concept, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snooze** en **Overslaan**.

Met Gedaan markeer je de to-do als afgerond en ga je verder. Je kunt dit ongedaan maken. Op een computer verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als afgerond, snoozet `S` de to-do, slaat `→` hem over en stopt Esc. In de kop staat hoelang het ongeveer duurt op jouw tempo, zoals 'ongeveer 2 min'.

Met **Wijzigingen vragen** verschijnt er een invoerveld in plaats van de knoppen. Ctrl+Enter (⌘Enter op een Mac) verstuurt wat je hebt getypt en met Esc ga je terug naar de to-do. De to-do toont dan **Bezig met herschrijven…** met je tekst. Met Enter ga je verder terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, verschijnt het aan het eind van de reeks, gemarkeerd als **Nieuw concept**.

Een to-do met een vraag aan jou staat ook in de reeks. Met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, worden toegevoegd zodra ze klaar zijn. Aan het eind zie je hoeveel er zijn verstuurd of afgesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen binnen ongeveer 15 seconden. Hij controleert de binnengekomen berichten zodra er 40 berichten klaarstaan of het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 samen gecontroleerd, zodat je to-do's klaarstaan vóór je ochtendoverzicht. Bij Controles onder Koppelingen staat 'Nachtpauze, haalt om 06:30 alles in'. Klik, typ of scroll in de app, schrijf in de chat of tik 's nachts op een to-do en de controles gaan verder zoals gewoonlijk totdat je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om die te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, staat die regel bovenaan op een computer. Een korte melding wordt daar alleen getoond zolang er een controle bezig is, of als er een is mislukt of te lang duurt. Je kunt er ook naar vragen in de chat.

LinkedIn, X en Salesflare hebben hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's een regel met wat er is gevonden in alle gelezen bronnen, zoals '13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's' of '· 2 nieuwe to-do's'. De regel gaat alleen over die controle. To-do's die al op je lijst staan, blijven gewoon staan. Als een nieuwe to-do wordt bewaard voor een beter moment, zoals je ochtendoverzicht, staat erbij tot wanneer: '1 to-do bewaard tot morgen 08:30'.

Tik op de regel om elke e-mailconversatie, chat en melding te bekijken, met het pictogram van de bron. Je ziet wie er schreef, het onderwerp of de eerste woorden en de nieuwe to-do of de reden waarom er geen nodig was, zoals 'Alleen in cc, een collega antwoordt' of 'Meeting staat al op donderdag gepland'. Als de controle alleen een vage reden opleverde, staat er geen reden bij de conversatie. Tik erop om het bericht te lezen, samen met wat eromheen is gezegd.

De eerste 10 worden weergegeven. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat bevat. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine zelf, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met daarnaast **Snooze**. Zie [Doe het](do-it.md) en [Snooze](snooze.md).

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe iets moet worden gedaan of, als er een concept klaarstaat, wat daarin moet veranderen. Als je je tekst niet afmaakt, staat hij er weer als je terugkomt. Met **Annuleren** verwijder je hem.

**Als gedaan markeren** betekent dat je het hebt afgehandeld. Op een computer staat deze knop tussen de andere knoppen als ze op één regel passen. Op een telefoon is hij meteen zichtbaar bij een klaargezette to-do zonder concept of bij een to-do met een vraag aan jou. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen uit de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis weg om hem sneller af te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld met een antwoord in Gmail of Slack of tijdens een meeting? Een dag lang nadat je **Als gedaan markeren** hebt gebruikt, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting met hen waar je bij was, op de accounts van Werk of Privé. Het wordt niet weergegeven bij de to-do. Het maakt deel uit van je [kennisexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat het op een andere manier wordt gedaan, zeg dat dan in de **Chat** van de to-do. Het antwoord vermeldt alleen wat er is gewijzigd, zoals een snooze en tot wanneer. Als iets niet kon worden gewijzigd, zoals een deadline, zegt je Machine dat.

Onder **…**:

- **Overdragen…**: geef de to-do aan een collega, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel kiezen waarom: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt ook iets vragen in de chat, zoals 'Hernoem dit naar …'. Je titel blijft behouden.

Met **Heropenen** zet je een afgesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van iemand anders, maar niet na je eigen antwoord. Je ziet dan wanneer de to-do is teruggekomen en hij wordt als nieuw gesorteerd. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals via automatische incasso of een opgeslagen kaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender dat de betaling is ontvangen, wordt de to-do automatisch afgesloten. Je kunt hem een dag lang terugzetten met **Ongedaan maken**.

Een to-do die maar tot een bepaald moment nodig was, zoals een bevestiging vóór een meeting, wordt na dat moment automatisch afgesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** als 'Niet meer nodig'. Je kunt hem een dag lang terugzetten met **Ongedaan maken**.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al geregeld is, bijvoorbeeld omdat iemand ernaar vroeg en een bevestigend antwoord kreeg, wordt de to-do automatisch afgesloten. Je kunt hem een dag lang terugzetten met **Ongedaan maken**.

Als iemand anders in dezelfde conversatie heeft geschreven nadat het concept is gemaakt, houdt **Versturen** het tegen: 'Niet verstuurd: nieuw bericht in de conversatie'. Bij de to-do zie je dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht de plannen verandert, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een boeking is geannuleerd, past The Machine zijn to-do's zelf aan. Een to-do die nog nodig is, volgt het nieuwe plan. Als er niets meer hoeft te gebeuren, wordt hij verplaatst naar **Gedaan / afgewezen** als 'Niet nodig'. In de chat staat 'Bijgewerkt:' met uitleg. Je kunt hem een dag lang terugzetten met **Ongedaan maken**.

Bij je eerste to-do's verschijnt een korte tip met de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**. Ook staat erin dat er niets wordt verstuurd totdat je op **Versturen** drukt. De tip verdwijnt voorgoed zodra je de knop gebruikt of op × drukt.

Op je eerste dag heet de bovenkant van To-do's je welkom en vertelt hij wie al het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat als je aankomt.

Elke to-do begint met de titel. De regel eronder vermeldt op wie de to-do betrekking heeft, de organisatie als die relevant is (niet alleen omdat iemand daar werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam en organisatie staat een foto of logo als de Graph die heeft, anders staan er initialen. Als een logo op dat formaat niet goed leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, worden ook de initialen weergegeven.

Soms staat er een stille melding met informatie die ontbreekt, zoals 'Laatste contact 12 dagen geleden via e-mail, sindsdien niets.' Die wordt getoond als het laatste contact oud of onbeantwoord is en vermeldt kanalen die niet zijn gekoppeld, zoals WhatsApp. Je Machine vertelt wat hij niet weet in plaats van te gokken.

Staat er een niet-gekoppeld kanaal bij, dan opent **Koppelen** ernaast die koppeling.

De titel zegt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do behoudt zijn titel, met daaronder hoe hij is afgerond, zoals 'Gedaan: Sam heeft het dinsdag ondertekend'.

Boven het concept staat een lichte regel met het bericht waar het uit voortkomt en het logo van de bijbehorende dienst. Tik erop om de conversatie te openen in hetzelfde venster als Inbox. Een chat kun je beantwoorden in de chat zelf, met een invoerveld. Een e-mail wordt als conversatie weergegeven, met **Antwoorden** eronder. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of het om een antwoord in Slack of een e-mail gaat.

Als het concept voortkomt uit input van iemand anders, bijvoorbeeld een suggestie van een collega in Slack, staat dat erbij, zoals 'Gebaseerd op Sam in #ops'. Tik erop om het bericht te lezen. Het verdwijnt zodra een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één conversatie weergegeven, oudste eerst: de berichten van vóór het bericht waar de to-do over gaat en de antwoorden daarna. In WhatsApp, Telegram of Signal staan je eigen berichten rechts, net als in de app.

De berichten die bij de to-do horen, zijn gemarkeerd als 'Deze to-do' en worden geopend in de weergave, in een chat en in een e-mailconversatie. Met **Eerdere berichten tonen** of door omhoog te scrollen voeg je oudere berichten toe. De rest van een e-mailconversatie wordt erboven en eronder ingeklapt weergegeven. Met **Terug naar de to-do**, gemarkeerd met een pijl terug in het menu **⋮**, sluit je de conversatie en ga je terug naar de to-do.

Staat de conversatie in je Inbox, dan opent **Openen in Inbox** in het menu **⋮** de conversatie daar, bij hetzelfde bericht. Gebruik de terugknop van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst worden oudere geciteerde berichten ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als ruwe `<mailto:…>`-tekst.

Je kunt een e-mail lezen en erdoorheen scrollen terwijl de afbeeldingen nog worden geladen.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle. Het is gemarkeerd als 'Dit bericht' (of 'Nieuwe berichten').

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android wordt de Gmail-app geopend als je die hebt.

Onder **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige cc-adressen, bcc of een ander antwoordadres. Als er niets toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

**Details** toont de naam, het project en het gebied (tik erop om iets te wijzigen), je laatste notitie en het resultaat van een codeerassistent. De titel opent de chat. Een afgeronde to-do blijft kort; het bericht waar hij uit voortkomt staat onder **Details**.

Bij een to-do met 'Wacht op' staat een link naar je laatste bericht aan die persoon, waarop je wacht: 'E-mail aan Pat · di'.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Als je er een maakt, wordt er niets verstuurd. Als je geen **Werk** of **Privé** kiest, komt de to-do terecht waar hij thuishoort, op basis van wie en wat de to-do betreft. Je Machine vindt ook de e-mail waarop de to-do een vervolg is, zelfs als die ouder is.

Sluit de to-do voordat je hem toevoegt. Je tekst en keuzes staan er dan de volgende keer weer, maar bestanden niet. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals 'morgen', 'volgende vr', '3 nov', '14:00' of 'over 2 uur'. Dat kan ook in je eigen taal. Met het kalendericoon zie je snelle opties en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de mensen of bedrijven waar de to-do over gaat, maximaal 5.
- Berichtenicoon: voeg het bericht toe waar de to-do over gaat, zoals een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon maakt de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do staan en The Machine leest ze wanneer hij eraan werkt. Alleen bestanden toevoegen is genoeg: je Machine vult de to-do in op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te bekijken.
