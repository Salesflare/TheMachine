---
title: To-do's
area: cards
summary: Eén to-do per zaak die je aandacht nodig heeft, klaar voor jouw akkoord. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 1ea4d89ae3368946
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per zaak, hoeveel berichten er ook bij horen.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een kwestie die is afgehandeld terwijl je weg was. Hij blijft maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles waar jij iets mee moet, met bovenaan wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (je moet eerst een keuze maken of antwoorden; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat eronder wat dat is), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het Dagoverzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij iemand anders aan zet is (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop geen antwoord is gekomen op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: elke afgeronde to-do, met de nieuwste bovenaan en het tijdstip waarop die is afgerond, zoals "Gedaan: 5 minuten geleden". To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Na het versturen staat er kort waar de to-do naartoe is gegaan, bijvoorbeeld "Verstuurd. Verplaatst naar Gedaan." of "Verstuurd. Verplaatst naar Later tot ma." Een antwoord dat alleen belooft dat het werk wordt gedaan, zoals "Ik stuur het dinsdag", laat de to-do open: "Verstuurd. Open gelaten." Met **Openen** ga je naar de to-do. Zoeken vindt to-do's op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst wat te laat is of uiterlijk morgen moet gebeuren, dan vragen van je Fleet, daarna vervolgacties van een bord en vervolgens de rest. Binnen elke groep staat het nieuwste bovenaan. Een to-do blijft op dezelfde plek terwijl je Machine hem voorbereidt en wanneer hij klaar is: alleen het label verandert. In de andere open groepen staat wat te laat is of uiterlijk morgen moet gebeuren bovenaan, gevolgd door de rest, nieuwste eerst. De zijbalk houdt dezelfde volgorde aan.

**Lijkt gedaan** betekent dat je Machine aanwijzingen heeft gevonden dat het werk is afgerond. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Zodra een bericht laat zien dat het werk klaar is, wordt de to-do na een dag automatisch gesloten. Je kunt dat ongedaan maken met **Ongedaan maken**. Anders wacht de to-do op **Als gedaan markeren**.

Als een bericht laat zien dat het werk al klaar was voordat de eerste geplande melding werd verstuurd, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook automatisch gesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Komt een bericht van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, dan staat dat duidelijk bij de to-do: "Dit is Sam Lee niet." De afzender wordt weergegeven met het eigen adres, nooit met de naam die diegene heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, staat **Wacht op:** met de volgende stap. De to-do staat ingeklapt in **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem terugzet. Dat gebeurt ook nadat jij een vraag hebt teruggesteld: de to-do komt terug op de ochtend voor de deadline, op de deadline als die later vandaag is, of de volgende ochtend zodra de deadline voorbij is. Er staat bij op wie de to-do nog wacht.

Als een to-do gaat over een resultaat dat iemand anders moet leveren, zoals een ondertekend contract, zie je dat onder **Details** bij **Klaar als**. Als jij jouw deel verstuurt, wordt de to-do niet gesloten. Hij blijft in **Wacht op anderen** staan totdat een bericht het resultaat laat zien. Daarna wordt hij automatisch gesloten, met het resultaat en **Ongedaan maken**. Is er niets binnen op het moment dat je de ander moet herinneren, dan komt de to-do terug met **Schrijf een korte herinnering** in de chat. Vertel in de chat wat als afgerond moet gelden als je dat wilt wijzigen.

Voordat de to-do wordt gesloten, vergelijkt je Machine het resultaat met wat er in de conversatie is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vermeldt wat hij heeft gecontroleerd. Als er iets niet overeenkomt, ze jouw akkoord hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug en staat erbij waarom.

Als het antwoord al bij een andere to-do staat, bijvoorbeeld een antwoord op een bericht aan hen, wordt de wachtende to-do gesloten en verwijst hij naar die andere to-do, met **Ongedaan maken**. Zo leidt één antwoord tot één to-do.

Als het resultaat op een openbare webpagina komt die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina op het moment dat het tijd is om de ander te herinneren. Staat het resultaat erop en stond het er nog niet toen de to-do begon te wachten, dan wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest de pagina alleen, zoals elke bezoeker, en verstuurt nooit iets.

Staat het resultaat niet op de pagina en is de deadline nog niet voorbij, dan leest je Machine de pagina de volgende ochtend nog een keer. Anders komt de to-do terug zoals hierboven, met "Gecontroleerd" of "Kon niet openen" en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**. Zo staan er na een paar dagen afwezigheid weer nieuwe to-do's bovenaan. Niets nieuws betekent geen nieuw bericht en geen actie van jou, zoals een chatbericht, wijziging of snooze. Alleen de to-do bekijken telt niet.

Dringende to-do's, to-do's die bijna verlopen en to-do's waarvoor iets wordt verstuurd, blijven in Voor jou staan. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's in Ouder als niet nodig. Dat is hetzelfde als elke to-do afzonderlijk op **Niet nodig** zetten. Je kunt dit ongedaan maken met **Ongedaan maken**. Door iets nieuws komt een to-do weer in Voor jou te staan.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem. Je kunt dat ongedaan maken met **Ongedaan maken**. Met **Houden** blijft de to-do staan en vraagt hij dit nooit meer. Komt er de week daarna geen antwoord, dan wordt de to-do ingeklapt onder Komt later terug. Het aantal op het appicoon en in het ochtendoverzicht telt hem dan niet meer mee. Door de to-do te openen, een chatbericht te sturen, iets te wijzigen, te snoozen of een nieuw bericht komt hij weer terug.

Eén keer per week kan een project dat stil is gevallen en geen open to-do's heeft, een to-do krijgen met één concrete volgende stap. Dat gebeurt hooguit drie keer per week. Zie [Projecten](projects.md).

Als niets je aandacht nodig heeft, dut je Machine op een lege lijst. Terwijl hij controleert, wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken**.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen één soort. Op je telefoon en computer geldt dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar de volledige lijst. Een melding over je Machine zelf, bijvoorbeeld een onderdeel dat steeds opnieuw wordt opgestart, is geen Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook rechtstreeks naar de andere weergave. Tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De rij bovenaan de lijst vermeldt je laatste ochtend- of avondoverzicht en wat het bevatte, bijvoorbeeld **Avondoverzicht van gisteren** · 12 afgerond, 3 open. Tik erop om het overzicht opnieuw te lezen en met **Kopiëren** ergens te plakken. Zodra je het opent of op de **×** tikt, staat het op al je apparaten totdat het volgende overzicht verschijnt.

Zonder recent overzicht zie je **Vandaag tot nu toe**: wat er vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen de weergave die je hebt gekozen.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of verwijder je het. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. Wat de to-do daar mag lezen en versturen, verhuist mee. Met **Ongedaan maken** in het bericht zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle bijbehorende berichten daar staan, wordt hij automatisch daarheen verplaatst en gaat hij verder. Anders zie je **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd staat hij niet onder Werk of Privé en blijft hij privé.

Een to-do kan altijd de berichten lezen waar hij bij hoort. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gemarkeerd, telt als Privé. Mail voor een ander bedrijf van jou hoort bij de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, valt vanaf het begin onder Privé.

Werk dat je via een privéaccount bereikt, zoals een klant op WhatsApp, een bestelling in je privé-inbox of een [belofte](promises.md) over werk, valt vanaf het begin onder Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar je hem hebt gezet. Werk of Privé bepaalt waar een to-do verschijnt en met wie hij wordt gedeeld, nooit waar hij op antwoordt. Een antwoord gaat altijd naar de plek van de conversatie, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n to-do onder Privé antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij verschijnt nooit in een Werk-Fleet of Team-Graph.

Als er twee of meer to-do's wachten, doorloopt **Doorlopen** in de kop van Voor jou ze één voor één, in de volgorde van de lijst. Je ziet elk concept volledig, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je de to-do als afgerond en ga je verder. Je kunt dit ongedaan maken. Op een computer verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als afgerond, snoozet `S` hem, slaat `→` hem over en stopt Esc. Bovenaan staat hoelang het duurt als je je eigen tempo aanhoudt, bijvoorbeeld "ongeveer 2 min".

Met **Wijzigingen vragen** verschijnt er een invoerveld in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. Daarna staat bij de to-do **Bezig met herschrijven…** met jouw tekst. Met Enter ga je verder terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, verschijnt het aan het einde van de reeks, met het label **Nieuw concept**.

Een to-do die je iets vraagt, staat ook in de reeks. Met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, worden toegevoegd zodra ze klaar zijn. Aan het einde zie je hoeveel er is verstuurd of gesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten elke bron, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen binnen ongeveer 15 seconden. Je Machine controleert de binnengekomen berichten zodra er 40 zijn of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 samen gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat "'s Nachts gepauzeerd, haalt om 06:30 in". Als je 's nachts in de app klikt, typt of scrolt, in de chat schrijft of op een to-do tikt, worden de controles zoals gewoonlijk hervat totdat je een uur weg bent geweest. Met **Nu checken** wordt altijd direct gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om hem te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, vind je die optie bovenaan op een computer. Een korte regel verschijnt alleen terwijl er een controle bezig is, is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare volgen hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's wat je Machine heeft gevonden in alle gelezen bronnen, bijvoorbeeld "13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's" of "· 2 nieuwe to-do's". De regel gaat alleen over die controle. To-do's die al op je lijst stonden, blijven staan zoals ze stonden. Als een nieuwe to-do op een beter moment wacht, zoals je ochtendoverzicht, staat erbij tot wanneer: "1 to-do bewaard tot morgen 08:30".

Tik op de regel om alle e-mailthreads, chats en meldingen te zien, met het pictogram van de bron: wie het bericht heeft geschreven, het onderwerp of de eerste woorden en de nieuwe to-do of de reden waarom niets nodig was, zoals "Alleen in cc, een teamgenoot antwoordt" of "Meeting staat al gepland voor donderdag". Bij een thread staat geen reden als de controle alleen een vage reden opleverde. Tik erop om het bericht en de context eromheen te lezen.

De eerste 10 resultaten worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat bevat. Een Android-melding over een bericht dat al in de lijst staat, verschijnt maar één keer. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor de context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of vermeld. Berichten over facturering, je proefperiode of een uitnodiging worden gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met daarnaast **Snoozen**. Zie [Doe het](do-it.md) en [Snooze](snooze.md).

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe het moet worden gedaan of, zodra een concept klaarstaat, wat je daarin wilt wijzigen. Laat je de tekst staan zonder hem af te maken, dan staat hij er nog als je terugkomt. Met **Annuleren** gooi je hem weg.

**Als gedaan markeren** betekent dat de to-do is afgehandeld. Op een computer staat deze knop bij de andere knoppen als ze op één regel passen. Op een telefoon is hij direct zichtbaar bij een klaargezette to-do zonder concept, of bij een to-do die jou iets vraagt. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst en je kunt dit ongedaan maken via het bericht. Veeg het bericht weg of sleep het met de muis weg om het sneller te sluiten. De wijziging blijft behouden.

Heb je de taak ergens anders afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack of tijdens een meeting? Een dag lang nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting met hen waar je bij was, op de accounts van Werk of Privé. Dit is niet zichtbaar op de to-do. Het maakt deel uit van je [kennisexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat de to-do op een andere manier wordt afgehandeld, zeg dat dan in de **Chat**. In het antwoord staat alleen wat er is veranderd, zoals een snooze en tot wanneer. Als iets niet kon worden gewijzigd, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt het ook in de chat vragen, bijvoorbeeld "Hernoem dit naar …". Je titel blijft behouden.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van de ander, maar niet als jij zelf antwoordt. Je ziet dan wanneer de to-do is teruggekomen en hij wordt behandeld als nieuw. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals via automatische incasso of een opgeslagen kaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender dat de betaling is ontvangen, wordt de to-do automatisch gesloten. Je kunt hem een dag lang terugzetten met **Ongedaan maken**.

Een to-do die alleen tot een bepaald tijdstip relevant was, zoals een bevestiging vóór een meeting, wordt na dat tijdstip automatisch gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding "Niet meer nodig". Je kunt hem een dag lang terugzetten met **Ongedaan maken**.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, inclusief groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is afgehandeld, bijvoorbeeld omdat iemand iets heeft gevraagd en een ja heeft gekregen, wordt de to-do automatisch gesloten. Je kunt hem een dag lang terugzetten met **Ongedaan maken**.

Als iemand anders iets in dezelfde conversatie heeft geschreven nadat je concept was gemaakt, houdt **Versturen** het tegen: "Niet verstuurd: nieuw bericht in de thread". Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een reservering is vervallen, werkt The Machine zijn to-do's automatisch bij. Een to-do die nog relevant is, volgt het nieuwe plan. Is er niets meer te doen, dan wordt hij verplaatst naar **Gedaan / afgewezen** met de melding "Niet nodig". In de chat staat "Bijgewerkt:" met de reden. Je kunt de to-do een dag lang terugzetten met **Ongedaan maken**.

Bij je eerste to-do's verschijnt een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**. Ook staat erin dat er niets wordt verstuurd totdat je op **Versturen** drukt. De tip verdwijnt definitief zodra je de knop gebruikt of op × drukt.

Op je eerste dag heet de bovenkant van To-do's je welkom en staat er wie het langst op jouw antwoord wacht. Dat antwoord wordt als eerste voorbereid, zodat het klaarstaat wanneer je aankomt.

Elke to-do begint met de titel. De regel eronder vermeldt op wie de to-do betrekking heeft, de organisatie als die relevant is (nooit alleen omdat iemand daar werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in Graph te openen.

Bij een naam en organisatie wordt de foto of het logo weergegeven als Graph die heeft. Anders zie je de initialen. Een logo dat op dat formaat niet goed leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, wordt ook als initiaal weergegeven.

Soms staat er een korte, gedempte regel met informatie die ontbreekt, zoals "Laatste contact 12 dagen geleden per e-mail; sindsdien niets." Die verschijnt als het laatste contact met die persoon oud is of onbeantwoord bleef. Ook niet-gekoppelde kanalen, zoals WhatsApp, worden genoemd. Je Machine zegt wat hij niet weet, in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

De titel zegt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do houdt zijn titel. Eronder staat hoe hij is afgelopen, zoals "Gedaan: Sam heeft dinsdag getekend".

Boven het concept staat in een vage regel uit welk bericht het komt, met het logo van die dienst. Tik erop om de conversatie in hetzelfde venster als Inbox te openen. Een chat wordt geopend als chat, met een tekstvak om te antwoorden. Een e-mail wordt geopend als thread met **Antwoorden** eronder. Het concept toont het logo van de plek waar het naartoe gaat, zodat je meteen ziet of het een Slack-antwoord of een e-mail is.

Als het concept is gebaseerd op iemands input elders, zoals een suggestie van een teamgenoot in Slack, staat dat in een regel, bijvoorbeeld "Gebaseerd op Sam in #ops". Tik erop om dat bericht te lezen. De regel verdwijnt als een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één conversatie weergegeven, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan jouw berichten rechts, zoals in de app.

De berichten die bij de to-do horen, zijn gemarkeerd met "Deze to-do" en openen in de weergave, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. De rest van een e-mailthread wordt erboven en eronder ingeklapt weergegeven. Met **Terug naar de to-do**, herkenbaar aan een pijl terug in het menu **⋮**, sluit je het bericht en ga je terug naar de to-do.

Gebruik in een e-mail- of WhatsApp-conversatie de paperclip, plak een schermafbeelding in je antwoord of sleep bestanden naar de conversatie. Zie [Inbox](inbox.md#open-and-reply).

Staat de conversatie in Inbox, dan opent **Openen in Inbox** in het menu **⋮** hem daar bij hetzelfde bericht. Gebruik de knop Terug van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst worden oudere geciteerde berichten ingeklapt achter **•••**, zoals in Gmail. Druk erop om ze te zien. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoorheen scrollen terwijl de afbeeldingen nog laden.

Een bericht opent op dezelfde manier vanuit Zoeken, Graph, de antwoorden van Ask of de laatste controle. Het is gemarkeerd met "Dit bericht" of "Nieuwe berichten".

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop die is binnengekomen. Op Android opent hij in de Gmail-app als je die hebt.

Onder **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Staat er niets extra's, dan wordt er niets weergegeven.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied (tik erop om ze te wijzigen), je laatste notitie en het resultaat van een codeeragent. De titel opent de chat. Een afgeronde to-do blijft kort; het bericht waar hij vandaan komt staat onder **Details**.

Een to-do met de status "Wacht op" linkt naar je laatste bericht aan de ander, het bericht waarop je wacht: "E-mail aan Pat · di".

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) maak je een to-do voor wat dan ook. Er wordt niets verstuurd als je er een maakt. Kies je geen **Werk** of **Privé**, dan komt de to-do terecht waar hij thuishoort, op basis van wie en wat erbij hoort. Je Machine vindt ook de e-mail waarop de to-do een vervolg is, zelfs als die al ouder is.

Sluit het venster voordat je de to-do toevoegt, dan staan je tekst en keuzes er de volgende keer nog. Bestanden worden niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals "morgen", "volgende vr", "3 nov", "14:00" of "over 2 uur". Dat kan ook in je eigen taal. Het kalenderpictogram bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de mensen of bedrijven waar de to-do over gaat, maximaal 5.
- Berichtpictogram: voeg het bericht toe waar de to-do over gaat, zoals een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft gestuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een schermafbeelding of sleep bestanden naar het formulier. Op een telefoon maak je met de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en The Machine leest ze wanneer hij ermee aan de slag gaat. Alleen bestanden zijn genoeg: The Machine vult de to-do in op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te zien.
