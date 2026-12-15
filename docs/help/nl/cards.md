---
title: To-do's
area: cards
summary: Eén to-do per ding waarvoor je nodig bent, klaar om door jou goed te keuren. Wat de onderdelen van een to-do betekenen.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: c0eb7f4797d44259
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als je ergens voor nodig bent. Eén to-do per onderwerp, hoeveel berichten er ook bij horen.

Een chat waarop je al hebt geantwoord, een supportgesprek dat je team afhandelt of een pitch waar niemand om heeft gevraagd, blijft meestal buiten je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze bij elkaar:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een probleem dat is afgehandeld terwijl je weg was. Deze blijft maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles wat op jou wacht, met als eerste wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar; met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is je beslissing of antwoord nodig; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat er onder de titel wat dat is), **Aan het voorbereiden…** (je Machine werkt eraan) of, bij een meetingbriefing of het dagelijkse overzicht, een regel die aangeeft dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws bij is gekomen (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop niemand heeft geantwoord op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het moment waarop ze zijn afgerond, zoals ‘Gedaan 5 minuten geleden’. To-do's die al afgerond lijken, krijgen het label **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte toelichting op een keuze van je Machine, bijvoorbeeld waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen toelichting. Je Machine gebruikt bronnen uit het eigen gebied van de to-do en laat privé gehouden bronnen buiten beschouwing.

Na het versturen staat er kort waar de to-do naartoe is verplaatst, bijvoorbeeld ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Een antwoord dat alleen belooft het werk te doen, zoals ‘Ik stuur het dinsdag’, laat de to-do openstaan: ‘Verstuurd. Open gelaten.’ Met **Openen** ga je naar de to-do. Je kunt een to-do zoeken op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst to-do's waarvan de deadline is verstreken of uiterlijk morgen valt, daarna vragen uit je Fleet, vervolgens vervolgacties van een bord en dan de rest. Binnen elke groep staat de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine eraan werkt en wanneer hij is afgerond. Alleen het label verandert. In de andere open groepen staan to-do's waarvan de deadline is verstreken of uiterlijk morgen valt eerst, daarna de rest, nieuwste bovenaan. De zijbalk houdt dezelfde volgorde aan.

Na wat binnenkort moet gebeuren, staan de belangrijkste to-do's. To-do's die hun nut verliezen, staan onderaan. Je Machine bepaalt dit op basis van wat hij al weet: hoe belangrijk iets is, of je iets hebt beloofd, of de deadline deze week valt, hoe goed je de betrokkenen kent en of wachten het erger of minder relevant maakt. Je hoeft niets in te stellen en er zijn geen extra AI-kosten.

Als [doelen](dashboard.md) aanstaan, komt een to-do die een van je doelen vooruithelpt vóór andere to-do's zonder naderende deadline. Er staat dan **Helpt:** met daaronder het doel.

**Lijkt gedaan** betekent dat je Machine een aanwijzing heeft gevonden dat het werk is afgerond. Zolang de to-do nog openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat iets is afgerond, wordt de to-do na een dag vanzelf gesloten. Je kunt dit ongedaan maken met **Ongedaan maken**. Anders wacht de to-do op **Als gedaan markeren**.

Als een bericht laat zien dat het werk al was afgerond voordat de eerste geplande melding zou komen, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do waarvoor alleen een antwoord nodig is, wordt vanzelf gesloten zodra je Machine het antwoord leest dat je hebt verstuurd, bijvoorbeeld in Gmail of Slack. Alleen een emoji, of een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Komt een bericht van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, dan staat dat duidelijk bij de to-do: ‘Dit is niet Sam Lee.’ De afzender wordt weergegeven met het eigen adres, nooit met de naam die diegene heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon van wie je het adres al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, staat **Wacht op:** met de volgende stap. De to-do staat ingeklapt in **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem weer naar voren haalt. Hetzelfde geldt nadat je een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline zelf als die later vandaag valt, of de volgende ochtend als die al voorbij is. Er staat dan op wie hij nog wacht.

Gaat een to-do over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, dan staat dat bij **Details** onder **Klaar als**. Je eigen deel versturen sluit de to-do niet af. Hij blijft in **Wacht op anderen** staan totdat een bericht het resultaat laat zien. Daarna wordt hij vanzelf gesloten met het resultaat en **Ongedaan maken**. Is er niets binnen op het moment dat je diegene moet herinneren, dan komt de to-do terug met **Schrijf een korte herinnering** in de chat. Vertel in de chat wat als afgerond moet gelden als je dat wilt veranderen.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vertelt wat hij heeft gecontroleerd. Als er iets afwijkt, iemand je goedkeuring heeft overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Staat het antwoord al bij een andere to-do, bijvoorbeeld een antwoord op je bericht, dan wordt de to-do waarop je wachtte gesloten en daarnaartoe verwezen, met **Ongedaan maken**. Zo leidt één antwoord tot één to-do.

Als het resultaat op een openbare webpagina komt te staan waar de berichten naar verwijzen, bijvoorbeeld een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om de ander eraan te herinneren. Als het resultaat erop staat en dat nog niet zo was toen de to-do begon te wachten, wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest de pagina alleen, zoals elke bezoeker dat zou doen, en verstuurt nooit iets.

Staat het resultaat niet op de pagina en is de deadline nog niet verstreken, dan leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals hiervoor, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waar een week niets nieuws bij komt, verhuist van Voor jou naar **Ouder**. Zo staan nieuwe to-do's bovenaan als je een paar dagen weg bent geweest. Niets nieuws betekent geen nieuw bericht en geen actie van jou, zoals een chatbericht, bewerking of snooze. Alleen de to-do bekijken telt niet mee.

Dringende to-do's, to-do's die binnenkort moeten gebeuren en to-do's die onderweg zijn om verstuurd te worden, blijven in Voor jou. Dat geldt ook voor belangrijke to-do's, to-do's die verslechteren als je wacht, to-do's die je hebt beloofd en to-do's die een doel helpen, tenzij ze hun nut verliezen. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's in Ouder als niet nodig, net zoals **Niet nodig** dat één voor één doet. Je kunt dit ongedaan maken met **Ongedaan maken**. Als er iets nieuws bij een to-do komt, gaat hij terug naar Voor jou.

Een to-do waar een week lang niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem, en met **Ongedaan maken** kun je dat terugdraaien. **Houden** laat hem staan en de vraag wordt nooit meer gesteld. Komt er nog een week geen antwoord, dan wordt de to-do ingeklapt onder Komt later terug. Hij telt dan niet meer mee voor het getal op het appicoon en het ochtendoverzicht. De to-do bekijken, een chatbericht sturen, iets bewerken, snoozen of een nieuw bericht ontvangen, haalt hem weer terug.

Eén keer per week kan er een to-do verschijnen met één specifieke volgende stap voor een project dat stil is gevallen en geen open to-do's meer heeft. Dit gebeurt maximaal drie keer per week. Zie [Projecten](projects.md).

Als je nergens voor nodig bent, dut je Machine op een lege lijst. Terwijl hij controleert, wordt hij wakker en laat hij dat weten. Is een controle mislukt of te laat, dan staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen één soort. Op je telefoon en computer geldt dezelfde keuze. Als Werk of Privé aanstaat, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, bijvoorbeeld een onderdeel dat steeds opnieuw opstart, is geen Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst kun je ook meteen naar de andere weergave: tik bij **Alleen privé** op **Werk** of **Alles tonen**.

De bovenste rij van de lijst toont je laatste ochtend- of avondoverzicht en wat erin stond, bijvoorbeeld **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om het overzicht opnieuw te lezen en gebruik **Kopiëren** om het ergens te plakken. Zodra je het opent of op de **×** tikt, verschijnt het op al je apparaten tot het volgende overzicht.

Zonder recent overzicht staat er **Vandaag tot nu toe**: wat er vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de weergave die je hebt gekozen.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** kun je het project aanpassen of de koppeling verwijderen. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen die je Machine mag lezen en waaruit hij mag versturen, verhuizen mee. Met **Ongedaan maken** op de melding verplaats je de to-do terug.

Als een to-do je andere gebied nodig heeft om verder te kunnen en alle berichten waar hij vandaan komt daar staan, wordt hij automatisch daarheen verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt vanzelf verplaatst zodra je Machine weet waar hij thuishoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan altijd de berichten lezen waar hij vandaan komt. Heeft hij andere berichten uit je andere gebied nodig, dan vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gemarkeerd, telt als Privé. Mail voor een van je andere bedrijven hoort bij de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar je hem hebt gezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie hij wordt gedeeld, nooit waarvandaan hij antwoordt. Een antwoord gaat altijd naar de plek van het gesprek, ook nadat je de to-do hebt verplaatst, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail binnenkwam. Hij verschijnt nooit in een Werk-Fleet of Team-Graph.

Als er twee of meer to-do's op je wachten, kun je met **Doorlopen** in de kop van Voor jou stap voor stap door de lijst gaan, in de volgorde waarin de to-do's staan. Je ziet elk concept helemaal, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je de to-do als afgerond en ga je verder. Je kunt dit ongedaan maken. Op een computer verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als gedaan, snoozet `S` de to-do, slaat `→` hem over en stopt Esc. Op de knop staat hoe lang het bij jouw tempo duurt, bijvoorbeeld ‘2 min’. Er wordt niets verstuurd voordat je akkoord geeft.

Met **Wijzigingen vragen** verschijnt er een tekstvak in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. De to-do toont dan **Bezig met herschrijven…** met je woorden erbij. Met Enter ga je verder terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, verschijnt het aan het einde van de reeks met het label **Nieuw concept**.

Staat er onder het tekstvak een voorgestelde bewerking, tik er dan op om die wijziging meteen aan te vragen.

Een to-do met een vraag voor jou zit ook in de reeks. Met **Antwoorden** geef je je antwoord. To-do's die nog worden klaargezet, worden toegevoegd zodra ze klaar zijn. Aan het einde zie je hoeveel er zijn verstuurd of gesloten en hoeveel er nog worden klaargezet.

## Nu checken

Je Machine leest elke paar minuten, dag en nacht, alle bronnen uit. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen in ongeveer 15 seconden. Je Machine controleert wat er is binnengekomen zodra er 40 berichten wachten of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden bij de volgende controle meegenomen, binnen een uur.

's Nachts, tussen 00:00 en 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog steeds gelezen en bewaard, en om 06:30 samen gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat dan ‘'s Nachts gepauzeerd, haalt de achterstand om 06:30 in’. Klikken, typen of scrollen in de app, iets schrijven in de chat of 's nachts op een to-do tikken, laat de controles doorgaan zoals gewoonlijk totdat je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om hem te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Staan er to-do's open, tik dan bovenaan op **Gecontroleerd 10:03**. Je ziet wat de laatste controle heeft gelezen en wat daaruit is gekomen, met **Nu checken**. Daar staat ook wanneer een controle wordt uitgevoerd, is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare hebben hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's wat je Machine heeft gevonden, van elke gelezen bron. Bijvoorbeeld ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. Dit gaat alleen over die controle. To-do's die al op je lijst stonden, blijven staan. Als een nieuwe to-do op een beter moment wacht, bijvoorbeeld op je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do bewaard tot morgen 08:30’.

Tik op de regel om alle e-mailthreads, chats en meldingen te zien, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden en de bijbehorende to-do of reden waarom er geen nodig was, zoals ‘Alleen in cc, een teamgenoot antwoordt’ of ‘Meeting staat al gepland voor donderdag’. Bij een thread staat geen reden als de controle alleen een vage reden opleverde. Tik erop om het bericht en de context eromheen te lezen.

De eerste 10 resultaten worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou telt mee. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails die The Machine zelf naar je stuurt, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of vermeld. Mail over facturering, je proefperiode of een uitnodiging wordt wel gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, bijvoorbeeld **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Zie [Doe het](do-it.md) en [Snoozen](snooze.md).

Bij **Nakijken en versturen** toont de regel **Aan** waar een chatbericht naartoe gaat. Bij een groep staat dat er eerst bij, met de naam en het aantal leden, zoals ‘WhatsApp-groep · Team · 5 personen’. Bij een Slack-thread in een kanaal staat het kanaal onder **Waar**. Bij een privéchat staat de persoon.

Als een to-do is gekoppeld aan een gesprek in [Inbox](inbox.md), wordt het gesprek ook gesnoozed wanneer je de to-do snoozet. Als je de laatste open to-do als gedaan markeert, wordt het gesprek ook als gedaan gemarkeerd. Als je de to-do heropent of het snoozen ongedaan maakt, komt het gesprek terug.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe iets moet gebeuren of, zodra er een concept klaarstaat, wat daarin moet veranderen. Laat je de tekst onafgemaakt staan, dan staat die er nog wanneer je terugkomt. Met **Annuleren** verwijder je de tekst.

Onder een klaargezet concept kan **Andere aanpak** staan. Open het om het tweede concept te lezen of houd het eerste. Zie [Doe het](do-it.md) voor uitleg over het tweede concept of het aanvragen van een bewerking.

**Als gedaan markeren** betekent dat het is afgehandeld. Op een computer staat de knop tussen de andere knoppen als ze op één regel passen. Op een telefoon staat hij in beeld bij een klaargezette to-do zonder concept of bij een to-do die je iets vraagt. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen uit de lijst en er verschijnt een melding met **Ongedaan maken**. Veeg de melding weg of sleep hem met de muis opzij om hem eerder te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, zoals antwoorden in Gmail of Slack of een meeting bijwonen? Gedurende een dag nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je elders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting met hen die je hebt bijgewoond, op de accounts van Werk of Privé. Dit wordt niet bij de to-do getoond. Het maakt deel uit van je [kennisexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat de to-do op een andere manier wordt afgehandeld, zeg dat dan in de **Chat**. Het antwoord noemt alleen wat er is veranderd, zoals een snooze en tot wanneer. Als iets niet kon worden aangepast, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: geef de to-do aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt regelmatig terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel aangeven waarom: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt dit ook in de chat vragen, bijvoorbeeld: ‘Hernoem dit naar …’. De door jou gekozen titel blijft staan.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van de ander, maar niet bij je eigen antwoord. Je ziet dan wanneer de to-do is teruggekomen en hij wordt gesorteerd als nieuw. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals via een automatische incasso of een opgeslagen kaart, worden geen to-do. Als een latere e-mail laat zien dat er is betaald, bijvoorbeeld een bevestiging van de afzender, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** kun je hem een dag lang terugzetten.

Een to-do die alleen tot een bepaald tijdstip nodig was, zoals een bevestiging vóór een meeting, wordt na dat tijdstip vanzelf gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet meer nodig’. Met **Ongedaan maken** kun je hem een dag lang terugzetten.

Voordat een bericht of overdracht aan iemand als klaar wordt weergegeven, controleert je Machine recente chats met de betrokkenen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is afgehandeld, bijvoorbeeld omdat iemand erom was gevraagd en ja heeft gezegd, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** kun je hem een dag lang terugzetten.

Heeft iemand anders iets in hetzelfde gesprek geschreven nadat het concept was gemaakt, dan houdt **Versturen** het tegen: ‘Niet verstuurd: nieuw bericht in de thread’. Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld doordat een feest naar een andere locatie verhuist of een reservering vervalt, werkt The Machine zijn to-do's zelf bij. Een to-do die nog relevant is, volgt het nieuwe plan. Als er niets meer hoeft te gebeuren, wordt hij verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met de reden. Met **Ongedaan maken** kun je hem een dag lang terugzetten.

Bij je eerste to-do's krijg je een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en de uitleg dat er niets wordt verstuurd totdat je op **Versturen** drukt. Een tip verdwijnt voorgoed zodra je de knop gebruikt of op × drukt.

Op je eerste dag heet de bovenkant van To-do's je welkom en staat er wie het langst op je antwoord wacht. Je antwoord wordt als eerste klaargezet, zodat het op je wacht wanneer je aankomt.

Elke to-do begint met de titel. Op de regel eronder staat op wie hij betrekking heeft, de organisatie als het om een organisatie gaat (niet alleen omdat iemand er werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam en organisatie staat een foto of logo als de Graph die heeft, anders staan er initialen. Als een logo op dat formaat niet leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordlogo, worden ook initialen getoond.

Soms staat er een subtiele regel met wat nog niet bekend is, zoals ‘Laatste contact 12 dagen geleden via e-mail; sindsdien niets’. Dit wordt getoond als het laatste contact oud is of onbeantwoord bleef, en vermeldt kanalen die niet zijn gekoppeld, zoals WhatsApp. Je Machine zegt wat hij niet weet in plaats van het te raden.

Staat er een niet-gekoppeld kanaal bij, tik dan op **Koppelen** ernaast om die koppeling te maken.

De titel zegt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do houdt zijn titel, met daaronder hoe hij is afgelopen, zoals ‘Gedaan: Sam heeft het dinsdag ondertekend’.

Boven het concept staat een subtiele regel met het bericht waar het uit voortkomt en het logo van de dienst. Tik erop om het gesprek in hetzelfde venster als Inbox te openen. Een chat opent als chat, met een tekstvak om in te antwoorden. Een e-mail opent als thread, met **Antwoorden** eronder. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of het een Slack-antwoord of e-mail is.

Als het concept is gebaseerd op iets wat iemand ergens anders heeft gezegd, zoals een suggestie van een teamgenoot in Slack, staat dat erbij, bijvoorbeeld ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. De verwijzing verdwijnt zodra een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt weergegeven als één gesprek, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, net als in de app.

Berichten bij de to-do hebben het label ‘Deze to-do’ en worden volledig getoond in de weergave, een chat en een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. Bij een e-mail is de rest van de thread boven en onder het bericht ingeklapt. Met **Terug naar de to-do**, herkenbaar aan een terugpijl in het menu **⋮**, sluit je het bericht en ga je terug naar de to-do.

Gebruik in een e-mail of WhatsApp-gesprek de paperclip, plak een screenshot in je antwoord of sleep bestanden naar het gesprek. Zie [Inbox](inbox.md#open-and-reply).

Staat het gesprek in Inbox, dan opent **Openen in Inbox** in het menu **⋮** het gesprek daar bij hetzelfde bericht. Gebruik de knop Vorige van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst zijn oudere berichten die worden geciteerd ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst van `<mailto:…>`.

Je kunt een e-mail lezen en erdoorheen scrollen terwijl de afbeeldingen nog worden geladen.

Zie [Inbox](inbox.md#open-and-reply) voor lange gesprekstitels, namen van afzenders en brede tabellen.

Een bericht opent op dezelfde manier vanuit zoeken, de Graph, antwoorden van Ask of de laatste controle, met het label ‘Dit bericht’ (of ‘Nieuwe berichten’).

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android opent hij in de Gmail-app als je die hebt.

Bij **Details** van een e-mail staat alleen wat niet in de koptekst staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets aan toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread wordt ook getoond wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Bij **Details** staan de naam, het project en het gebied (tik erop om ze te wijzigen), je laatste notitie en het resultaat van een codeeragent. Tik op de titel om de chat te openen. Een afgeronde to-do blijft kort; het oorspronkelijke bericht staat onder **Details**.

Bij een to-do met ‘Wacht op’ staat een link naar je laatste bericht aan die persoon, waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) maak je een to-do voor wat dan ook. Als je er een maakt, wordt er niets verstuurd. Kies je geen **Werk** of **Privé**, dan komt de to-do terecht op de plek waar hij thuishoort, op basis van wie en wat erbij hoort. Je Machine zoekt ook de e-mail waarop de to-do een vervolg is, zelfs als die al ouder is.

Sluit de to-do voordat je hem toevoegt en je tekst en keuzes staan er de volgende keer nog. Bestanden worden niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14.00 uur’ of ‘over 2 uur’. Dat kan ook in je eigen taal. Het kalendericoon bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt regelmatig terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel maximaal 5 personen of bedrijven waarop de to-do betrekking heeft.
- Berichtenpictogram: voeg het bericht toe waar de to-do over gaat. Dat kan een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht zijn dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon kun je met de camera ernaast een foto maken. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en je Machine leest ze wanneer hij eraan werkt. Alleen bestanden zijn genoeg: je Machine vult de to-do in op basis van een PDF of tekstbestand. Een foto wordt als kleine afbeelding getoond. Tik erop om hem op ware grootte te bekijken.
