---
title: To-do's
area: cards
summary: Eén to-do per zaak die je aandacht nodig heeft, klaar om door jou goedgekeurd te worden. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6be41160097731b5
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per zaak, hoeveel berichten er ook bij horen.

## Waar to-do's staan

Op de pagina **To-do's** staan ze bij elkaar:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een verzoek dat tijdens je afwezigheid is verwerkt. Dit blijft maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles wat op jou wacht, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is je beslissing of antwoord nodig; als het werk niet verder kan of niet kan worden gebruikt zonder iets dat alleen jij hebt, zoals een prijs, feit of keuze, staat er onder de titel wat dat is), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop je niet hebt gereageerd met **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Bekijk [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het tijdstip waarop ze zijn afgerond, zoals '5 minuten geleden gedaan'. To-do's die al afgerond lijken, krijgen het label **Lijkt gedaan**.

Na het versturen staat er kort waar de to-do naartoe is gegaan, bijvoorbeeld 'Verstuurd. Verplaatst naar Gedaan.' of 'Verstuurd. Verplaatst naar Later tot ma.'. Als je alleen belooft het werk te doen, zoals 'Ik stuur het dinsdag', blijft de to-do open: 'Verstuurd. Open gelaten.' Met **Openen** ga je naar de to-do. Zoeken vindt to-do's op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst wat te laat is of uiterlijk morgen moet gebeuren, daarna vragen van je Fleet, vervolgens follow-ups van een bord en dan de rest. Binnen elke groep staat de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij is afgerond. Alleen het label verandert. In de andere open groepen staan wat te laat is of uiterlijk morgen moet gebeuren bovenaan, en de rest op volgorde van nieuw naar oud. De zijbalk heeft dezelfde volgorde.

Na wat binnenkort moet gebeuren, komen eerst de belangrijkste to-do's. To-do's die hun nut verliezen, staan onderaan. Je Machine bepaalt dit op basis van wat hij al weet: hoe belangrijk iets is, een belofte die je hebt gedaan, een deadline deze week, hoe goed je de mensen kent en of wachten de situatie erger of minder relevant maakt. Je hoeft niets in te stellen en er zijn geen extra AI-kosten.

Als [doelen](dashboard.md) zijn ingeschakeld, staat een to-do die een van je doelen vooruithelpt boven andere to-do's die niet binnenkort moeten gebeuren. Er staat **Helpt:** met daaronder het doel.

**Lijkt gedaan** betekent dat je Machine een aanwijzing heeft gevonden dat het werk is afgerond. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat het werk is afgerond, sluit de to-do na een dag vanzelf en kun je **Ongedaan maken** kiezen. Anders wacht de to-do tot je hem **Als gedaan markeren**.

Als een bericht laat zien dat het werk al klaar was vóór de geplande eerste melding, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook vanzelf gesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: 'Dit is Sam Lee niet.' De afzender wordt weergegeven met het eigen adres, nooit met de naam die diegene heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do waarbij je nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, staat **Wacht op:** met die stap. De to-do staat ingeklapt onder **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem weer naar voren haalt. Dat gebeurt ook nadat je zelf een vraag hebt teruggestuurd: de to-do komt terug op de ochtend vóór de deadline, op de deadline als die later vandaag is, of de volgende ochtend zodra de deadline is verstreken. Er staat bij op wie je nog wacht.

Als een to-do gaat over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, zie je dat bij **Details** onder **Klaar als**. Als jij jouw deel verstuurt, wordt de to-do niet gesloten. Hij blijft onder **Wacht op anderen** staan totdat een bericht het resultaat laat zien. Daarna wordt de to-do vanzelf gesloten met het resultaat en **Ongedaan maken**. Als er niets binnenkomt op het moment dat je diegene eraan moet herinneren, komt de to-do terug met **Schrijf een korte herinnering** in de chat. Vertel in de chat wat als afgerond moet tellen als je dat wilt veranderen.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de conversatie is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vermeldt wat hij heeft gecontroleerd. Als er iets afwijkt, iemand je goedkeuring heeft overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug en staat erbij waarom.

Als het antwoord al bij een andere to-do staat, bijvoorbeeld als antwoord op een bericht aan diegene, wordt de to-do waarop je wacht gesloten en verwijst hij daarnaar, met **Ongedaan maken**. Zo leidt één antwoord tot één to-do.

Als het resultaat zichtbaar wordt op een openbare webpagina die in de berichten wordt genoemd, zoals een artikel waarin je wordt vermeld, leest je Machine die pagina wanneer het tijd is om diegene eraan te herinneren. Als het resultaat erop staat en dat niet zo was toen de to-do op Wacht op anderen kwam te staan, wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest de pagina alleen, zoals elke bezoeker dat zou doen, en verstuurt nooit iets.

Staat het resultaat niet op de pagina en is de deadline nog niet verstreken, dan leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals hierboven, met 'Gecontroleerd' of 'Kon niet openen' en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, verhuist van Voor jou naar **Ouder**. Zo staan nieuwe to-do's bovenaan als je een paar dagen weg bent geweest. Er is niets nieuws gebeurd als er geen nieuw bericht is en jij er niets mee hebt gedaan, zoals een chatbericht sturen, iets bewerken of snoozen. Alleen openen telt niet.

Dringende to-do's, to-do's die binnenkort moeten gebeuren en to-do's waarvan iets wordt verstuurd, blijven bij Voor jou staan. Dat geldt ook voor belangrijke to-do's, to-do's die verslechteren als je wacht, to-do's die je hebt beloofd en to-do's die een doel vooruithelpen, tenzij ze hun nut verliezen. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's onder Ouder als niet nodig. Je kunt dit ook per to-do doen met **Niet nodig**, en met **Ongedaan maken** terugdraaien. Als er iets nieuws gebeurt, komt de to-do terug bij Voor jou.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer **Nog nodig?** Met **Niet nodig** sluit je de to-do, en met **Ongedaan maken** draai je dat terug. **Houden** laat de to-do staan. De vraag wordt dan niet opnieuw gesteld. Als er nog een week geen antwoord komt, wordt de to-do ingeklapt onder Komt later terug en telt hij niet meer mee op het appicoon of in het ochtendoverzicht. Als je hem opent, een chatbericht stuurt, iets bewerkt, snoozet of er een nieuw bericht binnenkomt, komt hij weer terug.

Een project waar een week niets is gebeurd en geen open to-do's meer bij staan, kan één keer per week een to-do krijgen met één concrete volgende stap. Dat gebeurt maximaal drie keer per week. Bekijk [Projecten](projects.md).

Als je aandacht nergens voor nodig is, dut je Machine in met een lege lijst. Terwijl hij controleert, wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen één soort. Op je telefoon en computer wordt dezelfde keuze getoond. Als Werk of Privé is geselecteerd, ga je met **Alles tonen** terug. Een melding over je Machine zelf, bijvoorbeeld een onderdeel dat steeds opnieuw opstart, is niet Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook rechtstreeks over naar de andere optie: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

In de bovenste rij staat je laatste ochtend- of avondoverzicht en wat daarin is opgenomen, bijvoorbeeld **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om het overzicht opnieuw te lezen. Met **Kopiëren** kun je het ergens plakken. Zodra je het opent of op de **×** tikt, staat het op al je apparaten totdat het volgende overzicht verschijnt.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat er vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de optie die je hebt gekozen.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Bekijk [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De toegang tot wat je Machine kan lezen en versturen verhuist mee. Met **Ongedaan maken** in het bericht verplaats je de to-do terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waar hij vandaan komt daar staan, wordt hij vanzelf daarheen verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je zelf hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd staat er geen Werk of Privé bij en blijft de to-do privé.

Een to-do kan altijd de berichten lezen waar hij vandaan komt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gelabeld, telt als Privé. Mail voor een ander bedrijf van je komt bij de to-do's van dat bedrijf terecht. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat via een persoonlijk account bij je binnenkomt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of aangemaakt, blijft altijd staan waar je hem hebt neergezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie hij wordt gedeeld, maar nooit waar hij op antwoordt. Een antwoord gaat altijd naar de plek van de conversatie, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij verschijnt nooit in een Werk-Fleet of Team-Graph.

Als er twee of meer to-do's wachten, kun je met **Doorlopen** in de kop van Voor jou één voor één door de to-do's gaan, in de volgorde van de lijst. Je ziet elk concept volledig, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je een to-do als afgerond en ga je verder. Je kunt dit ongedaan maken. Op een computer verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als gedaan, snoozet `S` de to-do, slaat `→` hem over en stopt Esc. In de kop staat hoelang het duurt in jouw tempo, bijvoorbeeld 'ongeveer 2 min'.

Met **Wijzigingen vragen** vervang je de knoppen door een invoerveld. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. Daarna staat er **Bezig met herschrijven…** met jouw woorden. Met Enter ga je verder terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, komt de to-do aan het einde van de reeks terug, met het label **Nieuw concept**.

Een to-do die je iets vraagt, doet ook mee: met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, doen mee zodra ze klaar zijn. Aan het einde zie je hoeveel to-do's zijn verstuurd of gesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest elke bron om de paar minuten, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen in ongeveer 15 seconden. Hij controleert de binnengekomen berichten zodra er 40 berichten klaarstaan of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden bij de volgende controle meegenomen, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden wel gelezen en bewaard, en om 06:30 in één keer gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat 'Nachtpauze, inhalen om 06:30'. Als je 's nachts in de app klikt, typt of scrolt, in de chat schrijft of op een to-do tikt, worden controles zoals gewoonlijk uitgevoerd totdat je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om die te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, staat de regel bovenaan op een computer. Je ziet hem daar alleen tijdens een controle, of als een controle is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare hebben hun eigen tempo.

## Laatste check

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's een regel met de resultaten van elke gelezen bron, bijvoorbeeld '13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's' of '· 2 nieuwe to-do's'. De regel gaat alleen over die controle. To-do's die al op je lijst staan, blijven staan zoals ze zijn. Als een nieuwe to-do op een beter moment wacht, bijvoorbeeld op je ochtendoverzicht, staat erbij tot wanneer: '1 to-do uitgesteld tot morgen 08:30'.

Tik op de regel om elke e-mailthread, chat en melding te bekijken, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden en de nieuwe to-do of waarom er niets nodig was, bijvoorbeeld 'Alleen in cc, een teamgenoot antwoordt' of 'Meeting staat al gepland voor donderdag'. Als de controle alleen een algemene reden opleverde, staat er geen reden bij de thread. Tik erop om het bericht te lezen, met de berichten eromheen.

De eerste 10 resultaten worden getoond. Tik eronder om de rest te bekijken. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten er in die chat staan. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer weergegeven. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar zijn geen nieuwe mail. E-mails die je Machine zelf aan je stuurt, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Bekijk [Doe het](do-it.md) en [Snoozen](snooze.md).

Als een to-do is gekoppeld aan een conversatie in [Inbox](inbox.md), wordt die conversatie ook gesnoozed wanneer je de to-do snoozet. Als je de laatste open to-do als gedaan markeert, wordt de conversatie ook als gedaan gemarkeerd. Als je de to-do heropent of de snooze opheft, komt de conversatie ook terug.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe de to-do moet worden uitgevoerd of, zodra een concept klaarstaat, wat daarin moet worden aangepast. Als je je tekst nog niet hebt afgemaakt, staat die er nog als je terugkomt. Met **Annuleren** verwijder je de tekst.

Met **Als gedaan markeren** geef je aan dat de to-do is afgehandeld. Op een computer staat de knop tussen de andere knoppen als ze op één regel passen. Op een telefoon staat de knop in beeld bij een klaargezette to-do zonder concept of bij een to-do die je iets vraagt. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst en je kunt dit ongedaan maken via het bericht. Veeg het bericht weg of sleep het met de muis opzij om het eerder te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld met een antwoord in Gmail of Slack of tijdens een meeting? Tot een dag nadat je **Als gedaan markeren** hebt gekozen, koppelt je Machine wat je elders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting met hen die je hebt bijgewoond, op accounts van de Werk- of Privé-kant. Dit wordt niet bij de to-do getoond. Het maakt deel uit van je [export van kennis](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Als je wilt dat de to-do op een andere manier wordt afgehandeld, vertel dat dan in de **Chat**. Het antwoord vermeldt alleen wat er is gewijzigd, zoals een snooze en tot wanneer. Als iets niet kan worden gewijzigd, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om een beoordeling](ask-to-review.md).
- **Herhalen…**: de to-do [komt op vaste momenten terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert hiervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt dit ook in de chat vragen, bijvoorbeeld 'Hernoem dit naar …'. Je titel blijft staan.

Met **Heropenen** haal je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van diegene, maar niet als jij zelf antwoordt. Er staat dan wanneer de to-do is teruggekomen en hij wordt gesorteerd als nieuw. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals een automatische incasso of een opgeslagen kaart, worden dat niet. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender dat je betaling is binnengekomen, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** haal je hem binnen een dag terug.

Een to-do die alleen tot een bepaald moment relevant was, zoals een bevestiging vóór een meeting, wordt na dat moment vanzelf gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de status 'Niet meer nodig'. Met **Ongedaan maken** haal je hem binnen een dag terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij totdat Slack ze heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld omdat iemand ernaar is gevraagd en ja heeft gezegd, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** haal je hem binnen een dag terug.

Als iemand anders in dezelfde conversatie heeft geschreven nadat je concept is gemaakt, wordt **Versturen** tegengehouden: 'Niet verstuurd: nieuw bericht in de thread'. Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan wijzigt, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een boeking is vervallen, past The Machine zijn to-do's zelf aan. Een to-do die nog relevant is, volgt het nieuwe plan. Als er niets meer te doen is, wordt de to-do verplaatst naar **Gedaan / afgewezen** met de status 'Niet nodig'. In de chat staat 'Bijgewerkt:' met de reden. Met **Ongedaan maken** haal je de to-do binnen een dag terug.

Bij je eerste to-do's verschijnt een korte tip met de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**. Ook staat erin dat er niets wordt verstuurd totdat je op **Versturen** drukt. De tip verdwijnt voorgoed zodra je de bijbehorende knop gebruikt of op × drukt.

Op je eerste dag begroet de bovenkant van To-do's je en staat erbij wie het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat wanneer je aankomt.

Elke to-do begint met de titel. Op de regel eronder staat op wie de to-do betrekking heeft, de organisatie als die relevant is (niet alleen omdat iemand daar werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in Graph te openen.

Bij een naam of organisatie wordt de foto of het logo weergegeven als Graph die heeft. Anders staan er initialen. Een logo dat op dat formaat niet leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, wordt ook met initialen weergegeven.

Soms staat er een korte regel met wat onbekend is, zoals 'Laatste contact 12 dagen geleden via e-mail, sindsdien niets meer.' Dit wordt getoond als het laatste contact met die persoon lang geleden was of nog geen antwoord heeft opgeleverd. Ook kan er staan welke kanalen niet zijn gekoppeld, zoals WhatsApp. Je Machine zegt wat hij niet weet, in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, open je die koppeling met **Koppelen** ernaast.

De titel geeft aan wat er moet gebeuren en verandert alleen als dat ook verandert. Een afgeronde to-do behoudt zijn titel, met daaronder hoe hij is afgerond, bijvoorbeeld 'Gedaan: Sam heeft dinsdag ondertekend'.

Boven het concept staat een lichte regel met het bericht waar het vandaan komt, met het logo van de bijbehorende dienst. Tik erop om die conversatie te openen in hetzelfde venster als Inbox: een chat waarop je kunt antwoorden in de chat zelf, met het invoerveld erbij, of een e-mailthread met **Antwoorden** eronder. Bij het concept staat het logo van de plek waar het naartoe gaat. Zo zie je meteen of het een Slack-antwoord of e-mail is.

Als het concept voortbouwt op iemands inbreng elders, zoals een suggestie van een teamgenoot in Slack, staat dat op een regel, bijvoorbeeld 'Gebaseerd op Sam in #ops'. Tik erop om dat bericht te lezen. De regel verdwijnt zodra een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt weergegeven als één conversatie, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je eigen berichten rechts, zoals in de app.

De berichten die bij de to-do horen, zijn gemarkeerd met 'Deze to-do' en worden in beeld geopend, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. De rest van een e-mailthread wordt erboven en eronder ingeklapt weergegeven. Met **Terug naar de to-do**, herkenbaar aan een terugpijl in het menu **⋮**, sluit je het bericht en ga je terug naar de to-do.

Gebruik in een e-mail of WhatsApp-conversatie de paperclip, plak een screenshot in je antwoord of sleep bestanden naar de conversatie. Bekijk [Inbox](inbox.md#open-and-reply).

Als de conversatie in Inbox staat, opent **Openen in Inbox** in het menu **⋮** de conversatie daar, bij hetzelfde bericht. Gebruik de terugknop van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst worden oudere geciteerde berichten ingeklapt achter **•••**, zoals in Gmail. Klik erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Lees en scroll door een e-mail terwijl de afbeeldingen nog worden geladen.

Bekijk [Inbox](inbox.md#open-and-reply) voor lange titels van conversaties, namen van afzenders en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit zoeken, Graph, antwoorden van Ask of de laatste check. Het is gemarkeerd met 'Dit bericht' (of 'Nieuwe berichten').

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android wordt de Gmail-app geopend als je die hebt.

Onder **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets extra's is, blijft dit leeg.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied (tik erop om iets te wijzigen), je laatste notitie en het resultaat van een codeeragent. Tik op de titel om de chat te openen. Een afgeronde to-do blijft beknopt. Het oorspronkelijke bericht staat onder **Details**.

Een to-do met 'Wacht op' linkt naar je laatste bericht aan die persoon, het bericht waarop je wacht: 'E-mail aan Pat · di'.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) maak je een to-do voor wat dan ook. Als je de to-do maakt, wordt er niets verstuurd. Als je **Werk** of **Privé** niet selecteert, komt de to-do terecht waar hij thuishoort, op basis van wie en wat erin wordt genoemd. Je Machine vindt ook de e-mail waarop de to-do een vervolg is, zelfs als het om oudere mail gaat.

Als je het formulier sluit voordat je een to-do hebt toegevoegd, staan je tekst en keuzes er de volgende keer nog. Bestanden blijven niet staan. Met **Weggooien** in het bericht verwijder je de ingevulde gegevens.

- **Deadline**: typ een dag of tijd, bijvoorbeeld 'morgen', 'volgende vr', '3 nov', '14:00' of 'over 2 uur'. Dat kan ook in je eigen taal. Met het kalenderpictogram kies je een datum uit de snelle opties of via **Kies een datum**.
- **Herhaalt**: de to-do komt op vaste momenten terug. Bekijk [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waar de to-do over gaat, maximaal 5.
- Berichtpictogram: voeg het bericht toe waar de to-do over gaat. Dat kan een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht zijn dat je Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon kun je met de camera ernaast een foto maken. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (bekijk [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en je Machine leest ze wanneer hij eraan werkt. Alleen bestanden toevoegen is genoeg: je Machine vult de to-do in op basis van een PDF- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te bekijken.
