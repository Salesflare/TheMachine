---
title: To-do's
area: cards
summary: Eén to-do per zaak die je aandacht nodig heeft, klaar voor jouw akkoord. Dit betekenen de verschillende onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 759b7f8b1a211129
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per zaak, hoeveel berichten er ook bij horen.

## Waar to-do's staan

Op de pagina **To-do's** staan ze bij elkaar:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een probleem dat is opgelost terwijl je weg was. De stap blijft staan tot je op **Begrepen** tikt, maximaal één dag. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles wat op jou wacht, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (er staat een concept of resultaat klaar, en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is jouw beslissing of antwoord nodig; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij weet, zoals een prijs, feit of keuze, staat dat onder de titel), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijks overzicht, een melding dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar een week lang niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (zie hieronder).
- **Komt later terug**: to-do's met snooze, berichten die [later worden verstuurd](send-later.md) en to-do's waarop niemand heeft gereageerd op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het moment waarop ze zijn afgerond, bijvoorbeeld "Gedaan 5 minuten geleden". To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Na het versturen staat er kort waar de to-do naartoe is gegaan, bijvoorbeeld "Verstuurd. Verplaatst naar Gedaan." of "Verstuurd. Verplaatst naar Later tot ma." Als een antwoord alleen belooft het werk te doen, zoals "Ik stuur het dinsdag", blijft de to-do openstaan: "Verstuurd. Open gehouden." Met **Openen** ga je naar de to-do. Zoeken vindt to-do's op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst to-do's waarvan de deadline is verstreken of die uiterlijk morgen moeten gebeuren, daarna vragen uit je Fleet, dan vervolgacties op een bord en daarna de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek terwijl je Machine hem voorbereidt en wanneer hij is afgerond. Alleen de markering verandert. Bij de andere open groepen staan eerst to-do's waarvan de deadline is verstreken of die uiterlijk morgen moeten gebeuren, daarna de rest, met de nieuwste bovenaan. De zijbalk gebruikt dezelfde volgorde.

**Lijkt gedaan** betekent dat je Machine ziet dat het werk klaar is, zoals "PR #3451 gemerged", maar dat de to-do nog niet is gesloten. Met **Heropenen** zet je hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als er een bericht bij staat, wordt de to-do na één dag automatisch gesloten, met **Ongedaan maken**. Anders wacht hij op **Als gedaan markeren**.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook automatisch gesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Komt een bericht van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, dan zegt de to-do dat duidelijk: "Dit is niet Sam Lee." De afzender wordt weergegeven met het eigen adres, nooit met de naam die diegene heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon van wie je het adres al hebt, nooit bij de afzender.

Een to-do die nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, vermeldt **Wacht op:** en de volgende stap. Hij staat ingeklapt in **Wacht op anderen**, boven Komt later terug, tot een nieuw bericht hem weer naar voren haalt. Hetzelfde geldt nadat je een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline zelf als die vandaag valt, of de volgende ochtend als de deadline al voorbij is. Er staat dan op wie de to-do nog wacht.

Gaat een to-do over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, dan zie je dat bij **Details** onder **Klaar als**. Jouw deel versturen sluit de to-do niet. Hij blijft bij **Wacht op anderen** staan tot een bericht het resultaat bevestigt. Daarna wordt hij automatisch gesloten, met het resultaat en **Ongedaan maken**. Is er niets binnen tegen de tijd dat je diegene wilt herinneren, dan komt de to-do terug met **Schrijf een korte herinnering** in de chat. Vertel in de chat wat als afgerond telt als je dat wilt aanpassen.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vermeldt wat hij heeft gecontroleerd. Als er iets afwijkt, iemand je akkoord heeft overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug en staat erbij waarom.

Staat het antwoord al bij een andere to-do, bijvoorbeeld als antwoord op een bericht aan diegene, dan wordt de wachtende to-do gesloten en daarnaar verwezen, met **Ongedaan maken**. Zo hoort één antwoord bij één to-do.

Als het resultaat op een openbare webpagina komt te staan die in de berichten wordt genoemd, bijvoorbeeld een artikel waarin jouw naam komt te staan, leest je Machine die pagina op het moment dat hij de ander wil herinneren. Als het resultaat op de pagina staat en dat nog niet zo was toen het wachten begon, controleert hij het op dezelfde manier voordat de to-do wordt gesloten. Hij leest de pagina alleen, zoals iedere bezoeker, en verstuurt nooit iets.

Staat het resultaat nog niet op de pagina en is de deadline nog niet verstreken, dan leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals hiervoor, met "Gecontroleerd" of "Kon niet openen" en de pagina in de chat.

Een to-do waar een week lang niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**. Zo staan nieuwe to-do's bovenaan als je na een paar dagen terugkomt. Niets nieuws betekent dat er geen nieuw bericht bij is gekomen en dat jij niets met de to-do hebt gedaan, zoals een chatbericht sturen, iets aanpassen of snoozen. Alleen de to-do bekijken telt niet.

Dringende to-do's, to-do's die binnenkort moeten gebeuren en to-do's waarvan iets wordt verstuurd, blijven bij Voor jou staan. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's in Ouder als niet nodig. **Niet nodig** doet dat één voor één. Je kunt dit ongedaan maken met **Ongedaan maken**. Door iets nieuws komt een to-do terug bij Voor jou.

Een to-do waar een week lang niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem, met **Ongedaan maken** om dat terug te draaien. **Houden** laat hem staan en de vraag komt nooit meer terug. Als er nog een week geen antwoord komt, wordt de to-do ingeklapt bij Komt later terug. Hij telt dan niet meer mee op het app-icoon en in het ochtendoverzicht. Als je de to-do opent, een chatbericht stuurt, iets aanpast, snoozet of er een nieuw bericht bij komt, wordt hij weer zichtbaar.

Eén keer per week kan een project waar het stil is geworden en geen open to-do's meer heeft, een to-do krijgen met één concrete volgende stap. Dit gebeurt maximaal drie keer per week. Zie [Projecten](projects.md).

Als er niets is dat je aandacht nodig heeft, doet je Machine een dutje en blijft de lijst leeg. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk geef je aan of je alle to-do's of maar één soort wilt zien. Op je telefoon en computer geldt dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, is niet Werk of Privé en staat alleen bij Alle.

Met de regel bovenaan de lijst schakel je ook direct over naar de andere optie. Tik bij **Alleen privé** op **Werk** of **Alles tonen**.

De balk bovenaan de lijst toont de naam van je laatste ochtend- of avondoverzicht en wat erin is meegeteld, bijvoorbeeld **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om het overzicht opnieuw te lezen. Met **Kopiëren** plak je het ergens anders. Zodra je het opent of op **×** tikt, staat het op al je apparaten tot het volgende overzicht.

Zonder recent overzicht zie je **Vandaag tot nu toe**: wat er vandaag is gedaan en wat nog openstaat, voor Werk en Privé of alleen voor de optie die je hebt geselecteerd.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De berichten die je Machine mag lezen en versturen, verhuizen mee. Met **Ongedaan maken** in de melding zet je de to-do terug.

Als een to-do naar je andere gebied moet om verder te kunnen en alle berichten waar hij vandaan komt daar staan, wordt hij automatisch verplaatst en gaat het werk verder. Anders zie je **Naar Werk verplaatsen** en wordt er niets verplaatst tot je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra je Machine weet waar hij thuishoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan altijd de berichten lezen waar hij vandaan komt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gemarkeerd, telt als Privé. Mail voor een ander bedrijf van je gaat naar de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant via WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of toegewezen, blijft altijd staan waar je hem hebt neergezet. Werk of Privé bepaalt waar de to-do verschijnt en met wie hij wordt gedeeld, nooit waar hij op antwoordt. Een antwoord gaat altijd naar de plek van het gesprek, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen en verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's op je wachten, doorloop je ze met **Doorlopen** in de kop van Voor jou, één voor één in de volgorde van de lijst. Je ziet elk concept helemaal, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je de to-do als afgerond en ga je verder. Je kunt dit ongedaan maken. Op een computer verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als afgerond, snoozet `S` hem, slaat `→` hem over en stopt Esc. Bovenaan staat hoelang het duurt als je jouw tempo aanhoudt, bijvoorbeeld "ongeveer 2 min".

Met **Wijzigingen vragen** verschijnt er een tekstvak in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. Daarna toont de to-do **Bezig met herschrijven…** met jouw tekst. Met Enter ga je verder terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, komt het aan het einde van de reeks terug, met de markering **Nieuw concept**.

Een to-do met een vraag voor jou staat ook in de reeks. Met **Antwoorden** geef je antwoord. To-do's die nog worden voorbereid, worden toegevoegd zodra ze klaar zijn. Aan het einde zie je hoeveel er is verstuurd of gesloten en hoeveel er nog wordt voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten in WhatsApp, Telegram en Signal komen binnen in ongeveer 15 seconden. Je Machine controleert nieuwe berichten zodra er 40 zijn of zodra het oudste bericht van iemand 15 minuten oud is. Nieuwsbrieven, meldingen en ontvangstbewijzen worden bij de volgende controle meegenomen, binnen een uur.

's Nachts pauzeren controles van 00:00 tot 06:30. Nieuwe berichten worden nog steeds gelezen en bewaard, en om 06:30 samen gecontroleerd, zodat je to-do's klaarstaan vóór je ochtendoverzicht. Bij Controles onder Koppelingen staat "'s Nachts gepauzeerd, haalt de achterstand om 06:30 in". Klik, typ of scroll in de app, schrijf in de chat of tik 's nachts op een to-do en de controles worden hervat tot je een uur weg bent geweest. Met **Nu checken** controleer je altijd direct.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om hem te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, vind je de regel op een computer bovenaan. Je ziet hem alleen zolang er een controle loopt, of als er een is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare hebben hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's wat je Machine heeft gevonden in alle gelezen bronnen, bijvoorbeeld "13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's" of "· 2 nieuwe to-do's". De melding gaat alleen over die controle. To-do's die al op je lijst staan, blijven staan zoals ze zijn. Als een nieuwe to-do op een beter moment wacht, bijvoorbeeld op je ochtendoverzicht, staat erbij tot wanneer: "1 to-do bewaard tot morgen 08:30".

Tik op de melding om alle e-mailthreads, chats en meldingen te zien, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden, en de bijbehorende to-do of waarom er niets nodig was, zoals "Alleen in cc, een teamgenoot antwoordt" of "Meeting staat al gepland voor donderdag". Bij een thread wordt geen reden getoond als de controle alleen een vage reden opleverde. Tik erop om het bericht te lezen, met de context eromheen.

De eerste 10 resultaten worden getoond. Tik onderaan om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De melding blijft 12 uur na de controle staan.

Alleen e-mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of getoond. Mail over betalingen, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met daarnaast **Snoozen**. Zie [Doe het](do-it.md) en [Snooze](snooze.md).

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe iets moet worden gedaan, of, zodra een concept klaarstaat, wat erin moet veranderen. Als je de tekst niet afmaakt, staat hij er nog als je terugkomt. Met **Annuleren** gooi je hem weg.

Met **Als gedaan markeren** geef je aan dat iets is afgehandeld. Op een computer staat de knop bij de andere knoppen als er genoeg ruimte op één regel is. Op een telefoon is de knop zichtbaar bij een klaargezette to-do zonder concept, of bij een to-do die iets aan je vraagt. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst en je ziet **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis weg om de to-do sneller te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld met een antwoord in Gmail of Slack, of tijdens een meeting? Tot één dag nadat je **Als gedaan markeren** hebt gebruikt, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting die je met hen hebt bijgewoond, in de accounts voor Werk of Privé. Dit wordt niet bij de to-do getoond. Het staat in je [export van je gegevens](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je het op een andere manier afhandelen, vertel dat dan in de **Chat** van de to-do. Je Machine noemt in het antwoord alleen wat er is veranderd, zoals een snooze en tot wanneer. Als hij iets niet kon aanpassen, zoals een deadline, zegt hij dat.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om de to-do te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt aangeven waarom: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt het ook in de chat vragen, bijvoorbeeld "Hernoem naar …". Je titel blijft staan.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook automatisch terug als er iets nieuws gebeurt, zoals een nieuw bericht van iemand anders, maar niet na je eigen antwoord. Je ziet dan wanneer de to-do is teruggekomen en hij wordt als nieuw gesorteerd. De chat gaat verder waar je gebleven was, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens van de rekening. Rekeningen die automatisch worden betaald, zoals via automatische incasso of een opgeslagen betaalkaart, niet. Zodra een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Een to-do die maar tot een bepaald tijdstip nodig is, zoals een bevestiging vóór een meeting, wordt na dat tijdstip automatisch gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de status "Niet meer nodig". Met **Ongedaan maken** zet je hem een dag lang terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, inclusief groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat iets al is gedaan, bijvoorbeeld omdat iemand erom is gevraagd en ja heeft gezegd, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Heeft iemand anders in hetzelfde gesprek geschreven nadat je concept was gemaakt, dan houdt **Versturen** het tegen: "Niet verstuurd: nieuw bericht in de thread". Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nog een keer op **Versturen** om het concept ongewijzigd te versturen.

Als een nieuw bericht het plan verandert, bijvoorbeeld omdat een feest naar een andere locatie verhuist of een boeking wordt geannuleerd, past The Machine zijn to-do's zelf aan. Een to-do die nog nodig is, volgt het nieuwe plan. Een to-do waarvoor niets meer hoeft te gebeuren, wordt verplaatst naar **Gedaan / afgewezen** met de status "Niet nodig". In de chat staat "Bijgewerkt:" met de reden. Met **Ongedaan maken** zet je hem een dag lang terug.

Bij je eerste to-do's verschijnt een korte tip met de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en de uitleg dat er niets wordt verstuurd tot je op **Versturen** drukt. Een tip verdwijnt definitief zodra je de bijbehorende knop gebruikt of op × drukt.

Op je eerste dag begroet de bovenkant van To-do's je en staat er wie al het langst op je antwoord wacht. Je Machine maakt dat antwoord als eerste, zodat het klaarstaat als je begint.

Elke to-do begint met de titel. Op de regel eronder staat over wie de to-do gaat, de organisatie als die erbij hoort (niet alleen omdat iemand daar werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam en organisatie staat een foto of logo als de Graph die heeft, en anders de initialen. Een logo dat op klein formaat niet goed leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, wordt ook met de beginletter weergegeven.

Soms staat er een korte melding met wat onbekend is, zoals "Laatste contact 12 dagen geleden via e-mail; sindsdien niets." Die verschijnt als het laatste contact met iemand lang geleden was of onbeantwoord bleef. Ook kan erin staan welke kanalen niet zijn gekoppeld, zoals WhatsApp. Je Machine zegt wat hij niet weet in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

Een titel zegt wat er moet gebeuren en verandert alleen als dat nodig is. Een afgeronde to-do houdt zijn titel. Onder de titel staat hoe hij is afgelopen, bijvoorbeeld "Gedaan: Sam heeft het dinsdag ondertekend".

Boven het concept staat in een lichtere regel van welk bericht het afkomstig is, met het logo van de dienst. Tik erop om het gesprek in hetzelfde venster als de Inbox te openen. Een chat opent als chat, zodat je kunt antwoorden, met het tekstvak erbij. Een e-mail opent als thread met **Antwoorden** eronder. Het concept toont het logo van de plek waar het naartoe gaat, zodat je meteen ziet of het een Slack-antwoord of e-mail is.

Als het concept gebaseerd is op input van iemand anders, bijvoorbeeld een suggestie van een teamgenoot in Slack, staat dat erbij, zoals "Gebaseerd op Sam in #ops". Tik erop om dat bericht te lezen. De melding verdwijnt zodra een bijgewerkt concept het vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan jouw berichten rechts, net als in de app.

De berichten die bij de to-do horen, zijn gemarkeerd als "Deze to-do" en openen in de weergave, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen voeg je oudere berichten toe. In een e-mail wordt de rest van de thread erboven en eronder ingeklapt. Met **Terug naar de to-do** in het menu **⋮** sluit je het gesprek en ga je terug naar de to-do.

In een e-mail met platte tekst worden oudere geciteerde berichten ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te zien. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Een bericht opent op dezelfde manier vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle, met de markering "Dit bericht" (of "Nieuwe berichten").

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waar hij is binnengekomen. Op Android opent hij in de Gmail-app als je die hebt.

Onder **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht vind je in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied (tik erop om iets te wijzigen), je laatste notitie en het resultaat van een codeeragent. De titel opent de chat. Een afgeronde to-do blijft kort. Het bericht waar hij vandaan komt, staat onder **Details**.

Bij een to-do met "Wacht op" staat een link naar je laatste bericht aan die persoon, het bericht waarop je wacht: "E-mail aan Pat · di".

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) maak je een to-do voor wat je maar wilt. Een to-do maken verstuurt niets. Als je niet **Werk** of **Privé** selecteert, wordt hij toegewezen aan het gebied waar hij thuishoort, op basis van wie en wat erbij hoort. Je Machine zoekt ook de e-mail waar de to-do op volgt, zelfs als die al ouder is.

Sluit de to-do voordat je hem toevoegt en je tekst en keuzes staan er de volgende keer nog. Bestanden blijven niet bewaard. Met **Weggooien** in de melding verwijder je ze.

- **Deadline**: typ een dag of tijd, bijvoorbeeld "morgen", "volgende vr", "3 nov", "14.00 uur" of "over 2 uur". Dat kan ook in je eigen taal. Met het kalendericoon zie je snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de mensen of bedrijven waar de to-do over gaat, maximaal 5.
- Berichticoon: voeg het bericht toe waar de to-do over gaat, zoals een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een schermafbeelding of sleep bestanden naar het formulier. Op een telefoon maakt de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en je Machine leest ze als hij ermee aan de slag gaat. Alleen bestanden zijn genoeg: hij vult de to-do in op basis van een PDF- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te zien.
