---
title: To-do's
area: cards
summary: Eén to-do per zaak die aandacht van je vraagt, klaar voor jouw akkoord. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: a73eddb3a3be4e59
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als iets je aandacht vraagt. Eén to-do per zaak, hoeveel berichten die ook omvat.

Een chat waarop je al hebt gereageerd, een supportgesprek dat je team afhandelt of een pitch waar niemand om heeft gevraagd, blijft meestal van je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een melding die is verwerkt terwijl je weg was. Die blijft maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles wat op jou wacht, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar, en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is jouw beslissing of antwoord nodig; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat er een regel onder de titel met uitleg), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarvoor geen antwoord is op **Nog nodig?** (hieronder).
- **Beloftes**: wat jij anderen hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, nieuwste eerst, met het moment waarop ze zijn afgerond, zoals "Gedaan 5 minuten geleden". To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte toelichting op een keuze die je Machine heeft gemaakt, bijvoorbeeld waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen toelichting. Je Machine gebruikt bronnen uit het eigen gebied van de to-do en laat bronnen die privé zijn buiten beschouwing.

Na het versturen staat er kort waar de to-do naartoe is verplaatst, zoals "Verstuurd. Verplaatst naar Gedaan." of "Verstuurd. Verplaatst naar Later tot ma.". Een antwoord dat alleen belooft het werk te doen, zoals "Ik stuur het dinsdag", laat de to-do openstaan: "Verstuurd. Open gelaten." Met **Openen** ga je naar de to-do. Met Zoeken vind je een to-do op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst to-do's waarvan de deadline is verstreken of die uiterlijk morgen moeten gebeuren, daarna vragen uit je Fleet, vervolgens opvolgacties van een bord en daarna de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en als hij is afgerond: alleen de status verandert. In de andere open groepen staan to-do's waarvan de deadline is verstreken of die uiterlijk morgen moeten gebeuren bovenaan, en daarna de nieuwste. De zijbalk gebruikt dezelfde volgorde.

Na wat binnenkort moet gebeuren, komen eerst de belangrijkste to-do's. To-do's die steeds minder relevant worden, staan onderaan. Je Machine beoordeelt dit op basis van wat hij al weet: hoe belangrijk iets is, een belofte die je hebt gedaan, een deadline deze week, hoe goed je de mensen kent en of wachten de situatie erger of minder relevant maakt. Je hoeft niets in te stellen en er zijn geen extra AI-kosten.

Als [doelen](dashboard.md) zijn ingeschakeld, komt een to-do die een van je doelen dichterbij brengt vóór andere to-do's zonder naderende deadline te staan. Er staat dan **Helpt:** met het doel eronder.

**Lijkt gedaan** betekent dat je Machine een aanwijzing heeft gevonden dat het werk is afgerond. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat het werk is afgerond, wordt de to-do na een dag automatisch gesloten, met **Ongedaan maken**. Anders wacht hij op **Als gedaan markeren**.

Als een bericht laat zien dat het werk al is gedaan voordat de eerste geplande melding werd verstuurd, wordt de to-do gesloten met **Ongedaan maken** en geannuleerd.

Een to-do waarvoor alleen een antwoord nodig is, wordt automatisch gesloten zodra je Machine je verzonden antwoord leest, bijvoorbeeld in Gmail of Slack. Alleen een emoji of een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: "Dit is Sam Lee niet." Je Machine vermeldt die persoon met het eigen e-mailadres, nooit met de naam die diegene heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, staat **Wacht op:** met die stap. De to-do staat ingeklapt onder **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem weer terugbrengt.

Hetzelfde geldt nadat jij een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline als die later vandaag valt, of de volgende ochtend als die al voorbij is. Er staat bij op wie hij nog wacht en de knop is **Schrijf een herinnering**: een kort concept dat je kunt nakijken en versturen. De eerdere samenvatting staat onder **Details**.

Als een to-do gaat over een resultaat dat iemand anders moet leveren, zoals een ondertekend contract, staat dat onder **Details** bij **Klaar als**. Je eigen deel versturen sluit de to-do niet af: hij blijft onder **Wacht op anderen** staan totdat een bericht het resultaat laat zien. Daarna wordt de to-do automatisch gesloten, met het resultaat en **Ongedaan maken**. Als er niets binnenkomt voordat het tijd is om erachteraan te gaan, komt hij terug met **Schrijf een herinnering**. Vertel in de chat wat als afgerond moet tellen als je dat wilt wijzigen.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de conversatie is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vermeldt wat hij heeft gecontroleerd. Als iets afwijkt, ze jouw akkoord hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug en staat erbij waarom.

Als hun antwoord al bij een andere to-do staat, bijvoorbeeld een antwoord op een bericht aan hen, wordt de to-do waarop je wacht gesloten en verwijst die naar de andere to-do, met **Ongedaan maken**. Zo leidt één antwoord tot één to-do.

Als het resultaat op een openbare webpagina komt te staan die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Als het resultaat erop staat en dat nog niet zo was toen de to-do begon te wachten, wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest de pagina alleen zoals elke bezoeker dat zou doen en verstuurt nooit iets.

Als het resultaat niet op de pagina staat en de deadline nog niet is verstreken, leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals hiervoor, met "Gecontroleerd" of "Kon niet openen" en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**, zodat recente to-do's bovenaan staan als je een paar dagen weg bent geweest. Er is niets nieuws gebeurd als er geen nieuw bericht bij staat en jij er niets mee hebt gedaan, zoals een chatbericht sturen, iets bewerken of snoozen. Alleen kijken telt niet.

Dringende to-do's, to-do's met een naderende deadline en to-do's waarvoor iets wordt verstuurd, blijven onder Voor jou staan. Dat geldt ook voor belangrijke to-do's, to-do's die erger worden als je wacht, to-do's die je hebt beloofd en to-do's die een doel helpen, behalve als ze steeds minder relevant worden. **Alles afwijzen** markeert alle to-do's onder Ouder na één bevestiging als niet nodig, net zoals **Niet nodig** dat één voor één doet, met **Ongedaan maken**. Als er iets nieuws gebeurt, komt de to-do terug onder Voor jou.

Als niemand een to-do een week heeft aangeraakt, vraagt hij één keer: **Nog nodig?** Met **Niet nodig** sluit je hem, met **Ongedaan maken**. Met **Houden** blijft hij staan en stelt hij de vraag nooit meer. Komt er nog een week geen antwoord, dan wordt de to-do ingeklapt onder Komt later terug. Het aantal op het appicoon en het ochtendoverzicht telt hem dan niet meer mee. Als je de to-do opent, een chatbericht stuurt, iets bewerkt, snoozet of een nieuw bericht binnenkomt, komt hij terug.

Eén keer per week kan een project dat stil is komen te liggen en geen open to-do's meer heeft, een to-do krijgen met één specifieke volgende stap. Dat gebeurt hoogstens drie keer per week. Zie [Projecten](projects.md).

Als niets je aandacht vraagt, dut je Machine bij een lege lijst. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat op de regel, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk kies je of je alle to-do's ziet of alleen één soort. Op je telefoon en computer wordt dezelfde keuze gebruikt. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, is niet Werk of Privé en verschijnt alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook direct naar de andere weergave: onder **Alleen privé** tik je op **Werk** of **Alles tonen**.

De regel bovenaan de lijst vermeldt je laatste ochtend- of avondoverzicht en wat erin is meegeteld, zoals **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om het overzicht opnieuw te lezen, met **Kopiëren** om het ergens te plakken. Zodra je het opent of op **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Als er daar meer dan drie extra's bij elkaar staan, zoals het overzicht, de installatiestappen, een mijlpaal, een aanbieding of Net gedaan, worden ze samengevouwen in één regel met hun namen, met wat het belangrijkst voor je is voorop. Tik op een naam om die te openen, of op **Alle** met het aantal om ze allemaal te openen, ook de items waarvan de naam niet past. Bij drie of minder worden ze gewoon weergegeven. Een gebruikslimiet, **Wacht op jou** en andere meldingen worden nooit samengevouwen.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat er vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de weergave die je hebt geselecteerd.

Bij een to-do van een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen waaruit hij kan lezen en waaruit hij kan versturen, veranderen mee. Met **Ongedaan maken** op de melding zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waar hij vandaan komt daar staan, wordt hij automatisch daarheen verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en gebeurt er niets totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd staat er niet bij of hij Werk of Privé is, en blijft hij privé.

Een to-do kan altijd de berichten lezen waar hij vandaan komt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gemarkeerd, telt als Privé. Mail voor een ander bedrijf van je komt bij de to-do's van dat bedrijf terecht. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat je via een privéaccount bereikt, zoals een klant op WhatsApp, een bestelling in je privé-inbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar jij hem hebt neergezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie hij wordt gedeeld, nooit waar hij op antwoordt: een antwoord gaat altijd naar de plek van de conversatie, ook na een verplaatsing, tenzij je een andere manier kiest.

Ook een Privé-to-do antwoordt vanaf het werkadres waarop de e-mail is binnengekomen. Hij verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's wachten, doorloop je ze met **Doorlopen** in de kop van Voor jou, één voor één in de volgorde van de lijst. Je ziet elk volledig concept, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen**, **Niet nodig** en **Overslaan**. Op een telefoon staan Snoozen en Niet nodig onder **⋯**.

Met Gedaan en Niet nodig sluit je de to-do en ga je verder, met Ongedaan maken. Op een computer start `O` de to-do, verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als gedaan, snoozet `S` hem, markeert `N` hem als niet nodig, slaat `→` hem over, ga je met `←` terug naar een overgeslagen to-do, maak je met `Z` de vorige actie ongedaan en stop je met Esc. Bij elke knop staat de bijbehorende toets. De knop laat zien hoelang de acties duren op jouw tempo, bijvoorbeeld "2 min". Er wordt niets verstuurd voordat je het goedkeurt.

Met **Wijzigingen vragen** vervang je de knoppen door een invoerveld. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt; met Esc ga je terug naar de to-do. De to-do toont vervolgens **Bezig met herschrijven…** met jouw woorden. Met Enter ga je door terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, komt de to-do aan het einde van de reeks terug, met de markering **Nieuw concept**.

Als er onder het invoerveld een wijziging wordt voorgesteld, tik je erop om die wijziging meteen aan te vragen.

Een to-do met een vraag aan jou zit ook in de reeks: met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, doen mee zodra ze klaar zijn. Aan het einde staat hoeveel er is verstuurd of gesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten in WhatsApp, Telegram en Signal komen binnen na ongeveer 15 seconden. Je Machine controleert de binnengekomen berichten zodra er 40 berichten klaarstaan of het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen gaan mee met de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 tegelijk gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat "'s Nachts gepauzeerd, inhalen om 06:30". Als je 's nachts in de app klikt, typt of scrolt, in de chat schrijft of op een to-do tikt, lopen de controles gewoon door totdat je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** leest je Machine meteen alle bronnen. Als er niets openstaat, tik je op de regel van je Machine om hem te bekijken, met **Details** om Controles onder Koppelingen te openen. Als er to-do's openstaan, tik je bovenaan op **Gecontroleerd 10:03**. Daar zie je wat de laatste controle heeft gelezen en wat daarvan is gekomen, met **Nu checken**. Op die plek staat ook wanneer een controle wordt uitgevoerd, is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare volgen hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's wat er is gevonden, van elke bron die is gelezen. Bijvoorbeeld: "13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's" of "· 2 nieuwe to-do's". Deze regel gaat alleen over die controle: to-do's die al op je lijst stonden, blijven staan zoals ze zijn. Als een nieuwe to-do op een beter moment wacht, bijvoorbeeld op je ochtendoverzicht, staat erbij tot wanneer: "1 to-do uitgesteld tot morgen 08:30".

Tik op de regel om alle e-mailthreads, chats en meldingen te zien, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden, en de bijbehorende nieuwe to-do of waarom er niets nodig was, zoals "Alleen in cc, een teamgenoot antwoordt" of "Meeting staat al voor donderdag gepland". Bij een thread wordt geen reden weergegeven als de controle alleen een vage reden opleverde. Tik erop om het bericht te lezen, samen met de context.

De eerste 10 worden weergegeven. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat bevat. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle zichtbaar.

Alleen mail aan jou telt mee. Je eigen antwoorden worden gelezen voor context en beloftes, maar gelden niet als nieuwe mail. E-mails van The Machine zelf, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. Mail over facturering, je proefperiode of een uitnodiging wordt zoals gewoonlijk gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Zie [Doe het](do-it.md) en [Snooze](snooze.md).

Bij **Nakijken en versturen** staat op de regel **Aan** waar een chatbericht naartoe gaat. Bij een groep staat eerst dat het om een groep gaat, met de naam en de grootte, zoals "WhatsApp-groep · Team · 5 mensen". Bij een Slack-thread in een kanaal staat het kanaal onder **Waar**. Bij een privéchat staat de persoon.

Als een to-do is gekoppeld aan een e-mailgesprek in de [Inbox](inbox.md), wordt het gesprek als afgerond gemarkeerd zodra de laatste open to-do als gedaan is gemarkeerd. Als je de to-do heropent, komt het gesprek terug. Een chat blijft in de Inbox staan totdat je de chat zelf als afgerond markeert. Als je een to-do snoozet, wordt het gesprek nooit gesnoozed.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe je iets wilt laten doen of, zodra een concept klaar is, wat daarin moet veranderen. Als je je tekst niet afmaakt, staat die er nog als je terugkomt. Met **Annuleren** verwijder je de tekst.

Na **Wijzigingen opslaan** blijft de to-do op dezelfde plek staan en is het huidige concept nog zichtbaar, vervaagd en open zoals je het hebt achtergelaten. Onder **Je wijziging wordt doorgevoerd…** staat wat je hebt gevraagd, op de plek waar je het hebt getypt. **Versturen** komt terug met het nieuwe concept, dat het oude vervangt. Als de wijziging mislukt, blijft het oude concept staan, met een korte uitleg.

Onder een klaargezet concept kan **Andere aanpak** staan. Open dit om het tweede concept te lezen of houd het bij het eerste. Zie [Doe het](do-it.md) voor uitleg over het tweede concept of het aanvragen van een wijziging.

**Als gedaan markeren** betekent dat het is afgehandeld. Op een computer staat de knop tussen de andere knoppen als ze op één regel passen. Op een telefoon staat hij goed zichtbaar bij een klaargezette to-do zonder concept of bij een to-do die je iets vraagt. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen uit de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis weg om hem eerder te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld door te antwoorden in Gmail of Slack, of door naar een meeting te gaan? Een dag nadat je **Als gedaan markeren** hebt gekozen, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de mensen in de to-do, of een meeting met hen die je hebt bijgewoond, in de accounts voor Werk of Privé. Dit wordt niet bij de to-do weergegeven. Het is onderdeel van je [kennisexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat het op een andere manier wordt gedaan, zeg dat dan in de **Chat** van de to-do. Het antwoord vermeldt alleen wat er is veranderd, zoals een snooze en tot wanneer. Als je Machine iets niet kon wijzigen, zoals een deadline, zegt hij dat.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om de to-do te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert hiervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt dit ook in de chat vragen, bijvoorbeeld met "Hernoem dit naar …". Je titel blijft staan.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, bijvoorbeeld als er een nieuw bericht van hen binnenkomt, maar niet bij je eigen antwoord. Er staat dan wanneer de to-do is teruggekomen en hij wordt gesorteerd als nieuw. De chat gaat verder waar die was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de vervaldatum en de betaalgegevens van de rekening. Rekeningen die automatisch worden betaald, zoals via automatische incasso of een opgeslagen kaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Een to-do die maar tot een bepaald moment belangrijk was, zoals een bevestiging vóór een meeting, wordt na dat moment automatisch gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** als "Niet langer nodig". Met **Ongedaan maken** zet je hem een dag lang terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de mensen die erbij betrokken zijn, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld doordat iemand was gevraagd en ja heeft gezegd, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Als iemand anders een bericht heeft geschreven in dezelfde conversatie nadat je concept is gemaakt, houdt **Versturen** het tegen: "Niet verstuurd: nieuw bericht in de thread". Bij de to-do staat dat bericht, met **Lezen** en **Opnieuw voor dit bericht**. Tik nogmaals op **Versturen** om je concept te versturen zoals het is.

Als een nieuwer bericht het plan verandert, bijvoorbeeld doordat een feest naar een andere locatie is verplaatst of een boeking is vervallen, werkt The Machine zijn to-do's zelf bij. Een to-do die nog relevant is, volgt het nieuwe plan. Als er niets meer te doen is, wordt de to-do verplaatst naar **Gedaan / afgewezen** als "Niet nodig". In de chat staat "Bijgewerkt:" met de reden. Met **Ongedaan maken** zet je hem een dag lang terug.

Bij je eerste to-do's krijg je een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en over het feit dat er niets wordt verstuurd voordat je op **Versturen** drukt. Een tip verdwijnt voorgoed zodra je de knop gebruikt of op × drukt.

Op je eerste dag heet de bovenkant van To-do's je welkom en wordt vermeld wie het langst op jouw antwoord wacht. Je antwoord wordt als eerste opgesteld, zodat het klaarstaat als je aankomt.

Elke to-do begint met de titel. Op de regel eronder staat over wie de to-do gaat, de organisatie als die relevant is (niet alleen omdat iemand er werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam en organisatie staat de foto of het logo als de Graph die heeft, anders staan er initialen. Als een logo op klein formaat niet goed leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, wordt ook de beginletter weergegeven.

Soms staat er een korte, gedempte regel met wat niet bekend is, zoals "Laatste contact 12 dagen geleden via e-mail; sindsdien niets." Deze verschijnt als het laatste contact met die persoon lang geleden was of onbeantwoord bleef. Ook niet-gekoppelde kanalen, zoals WhatsApp, worden vermeld. Je Machine zegt wat hij niet weet in plaats van te gissen.

Als er een niet-gekoppeld kanaal wordt genoemd, opent Koppelen ernaast die koppeling.

Een titel beschrijft wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do behoudt zijn titel, met daaronder hoe hij is afgerond, zoals "Gedaan: Sam heeft het dinsdag ondertekend".

Boven het concept staat een vage regel met het bericht waar het vandaan komt, met het logo van de betreffende dienst. Tik erop om die conversatie te openen in hetzelfde venster als de Inbox: een chat waarop je kunt antwoorden als in de chat zelf, met een tekstvak, of een e-mailthread met **Antwoorden** eronder. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of het om een Slack-antwoord of een e-mail gaat.

Als het concept voortkomt uit de input van iemand anders, bijvoorbeeld een suggestie van een teamgenoot in Slack, staat dat op een regel, zoals "Gebaseerd op Sam in #ops". Tik erop om dat bericht te lezen. De regel verdwijnt als een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één conversatie weergegeven, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram en Signal staan je berichten rechts, net als in de app.

De berichten van de to-do zijn gemarkeerd als "Deze to-do" en staan open in de weergave, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. De rest van een e-mailthread wordt erboven en eronder ingeklapt weergegeven. Met **Terug naar de to-do**, met een pijl terug in het menu **⋮**, sluit je het bericht en ga je terug naar de to-do.

Gebruik in een e-mail- of WhatsApp-conversatie de paperclip, plak een screenshot in je antwoord of sleep bestanden naar de conversatie. Zie [Inbox](inbox.md#open-and-reply).

Als de conversatie in je Inbox staat, opent **Openen in Inbox** in het menu **⋮** hem daar bij hetzelfde bericht. Gebruik de knop Terug van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst worden oudere geciteerde berichten ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoorheen scrollen terwijl de afbeeldingen nog laden.

Zie [Inbox](inbox.md#open-and-reply) voor lange conversatietitels, namen van afzenders en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden in Ask of de laatste controle. Het is gemarkeerd als "Dit bericht" of "Nieuwe berichten".

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop die is binnengekomen. Op Android wordt de Gmail-app geopend als je die hebt.

Onder **Details** van een e-mail staat alleen wat niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread staat ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied (tik erop om het te wijzigen), je laatste notitie en het resultaat van een programmeeragent. Met de titel open je de chat. Een afgeronde to-do blijft kort; het bericht waar hij vandaan komt, staat onder **Details**.

Bij een to-do met "Wacht op" staat een link naar je laatste bericht aan die persoon, het bericht waarop je wacht: "E-mail aan Pat · di".

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) maak je een to-do voor wat dan ook. Als je er een maakt, wordt er niets verstuurd. Zonder **Werk** of **Privé** wordt de to-do geplaatst waar hij thuishoort, op basis van wie en wat erbij betrokken is. Je Machine vindt ook de e-mail op waarop de to-do een vervolg is, zelfs als het om oudere mail gaat.

Sluit de to-do voordat je hem toevoegt. Je tekst en keuzes staan er dan de volgende keer nog, maar bestanden niet. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals "morgen", "volgende vr", "3 nov", "14:00" of "over 2 uur", ook in je eigen taal. Het kalenderpictogram bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de mensen of bedrijven op wie de to-do betrekking heeft, maximaal 5.
- Berichtenpictogram: voeg het bericht toe waar de to-do over gaat: een e-mail, Slack-, Teams-, WhatsApp- of Telegram-bericht of een ander bericht dat je Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon kun je met de camera ernaast een foto maken. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en je Machine leest ze als hij eraan werkt. Alleen bestanden zijn genoeg: je Machine vult de to-do in op basis van een PDF- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op volledig formaat te bekijken.
