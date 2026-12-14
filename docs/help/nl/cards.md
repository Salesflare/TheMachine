---
title: To-do's
area: cards
summary: Eén to-do voor elke zaak waarvoor je iets moet doen, klaar om door jou goed te keuren. Dit betekenen de verschillende onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 175705e6ca77ddb6
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als er iets van je nodig is. Eén to-do per zaak, hoeveel berichten er ook bij horen.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een probleem dat is afgehandeld terwijl je weg was. Hij blijft staan totdat je op **Begrepen** tikt, maximaal één dag. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles waar jij iets mee moet, met wat uiterlijk morgen moet gebeuren bovenaan. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar, en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is jouw beslissing of antwoord nodig; als het werk niet verder kan of niet kan worden gebruikt zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat er onder de titel wat dat is), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijks overzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's zonder antwoord op **Nog nodig?** (hieronder).
- **Beloftes**: wat jij anderen hebt beloofd en wat anderen jou hebben beloofd. Bekijk [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het moment waarop ze zijn afgerond, zoals '5 minuten geleden gedaan'. To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte toelichting over een keuze die je Machine heeft gemaakt, bijvoorbeeld waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen toelichting. Hij gebruikt bronnen uit het eigen gebied van de to-do en laat bronnen die privé zijn buiten beschouwing.

Na het versturen staat er een korte melding over waar de to-do naartoe is gegaan, zoals 'Verstuurd. Verplaatst naar Gedaan.' of 'Verstuurd. Verplaatst naar Later tot ma.'. Een antwoord waarin je alleen belooft het werk te doen, zoals 'Ik stuur het dinsdag', laat de to-do openstaan: 'Verstuurd. Open gelaten.' Met **Openen** ga je naar de to-do. Met Zoeken vind je een to-do op titel of op de persoon aan wie hij is gestuurd, ook in Later en Gedaan.

Bij **Voor jou** staan eerst to-do's waarvan de deadline is verstreken of die uiterlijk morgen moeten gebeuren, daarna vragen van je Fleet, vervolgens vervolgacties van een bord en daarna de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij klaar is. Alleen het label verandert. In de andere groepen met open to-do's staan to-do's waarvan de deadline is verstreken of die uiterlijk morgen moeten gebeuren bovenaan, en de rest op volgorde van nieuw naar oud. De zijbalk houdt dezelfde volgorde aan.

Na de to-do's met een naderende deadline komen de belangrijkste to-do's. To-do's die aan belang verliezen, staan onderaan. Je Machine bepaalt dit op basis van wat hij al weet: hoe belangrijk iets is, een belofte die je hebt gedaan, een deadline deze week, hoe dicht je bij de betrokkenen staat en of wachten de zaak erger of minder relevant maakt. Je hoeft niets in te stellen en het kost geen extra AI-tegoed.

Als [doelen](dashboard.md) aanstaan, staat een to-do die een van je doelen dichterbij brengt vóór andere to-do's zonder naderende deadline. Er staat **Helpt:** met daaronder het doel.

**Lijkt gedaan** betekent dat je Machine een teken heeft gevonden dat het werk klaar is. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Zodra een bericht laat zien dat het werk klaar is, wordt de to-do na één dag automatisch gesloten, met **Ongedaan maken**. Anders wacht hij op **Als gedaan markeren**.

Als een bericht laat zien dat het werk al klaar was voordat de eerste melding gepland stond, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook automatisch gesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: 'Dit is niet Sam Lee.' De afzender wordt weergegeven met zijn eigen e-mailadres, nooit met de naam die hij heeft opgegeven. Je Machine controleert zo'n bericht bij de persoon van het adres dat je al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, staat **Wacht op:** met de stap waarop je wacht. De to-do staat ingeklapt in **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem weer naar voren haalt. Hetzelfde geldt nadat je zelf een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline zelf als die later vandaag valt, of de volgende ochtend als de deadline verstreken is. Er staat bij op wie je nog wacht.

Als de to-do gaat over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, laat **Details** dat zien bij **Klaar als**. Je eigen deel versturen sluit de to-do niet. Hij blijft in **Wacht op anderen** staan totdat een bericht het resultaat laat zien. Daarna wordt hij automatisch gesloten, met het resultaat en **Ongedaan maken**. Als er niets binnenkomt tegen de tijd dat je erachteraan moet gaan, komt de to-do terug met **Schrijf een korte herinnering** in de chat. Vertel in de chat wat als afgerond moet gelden als je dat wilt aanpassen.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de conversatie is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vermeldt wat hij heeft gecontroleerd. Als er iets afwijkt, je akkoord is overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug en staat erbij waarom.

Als hun antwoord al bij een andere to-do staat, bijvoorbeeld een antwoord op een bericht aan hen, wordt de wachtende to-do gesloten en verwijst hij naar die andere to-do. Er staat **Ongedaan maken** bij, zodat één antwoord maar één to-do oplevert.

Als het resultaat op een openbare webpagina komt te staan die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Als het resultaat op de pagina staat en daar nog niet stond toen de to-do begon te wachten, wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest de pagina alleen, zoals elke bezoeker, en verstuurt nooit iets.

Als het resultaat niet op de pagina staat en de deadline nog niet is verstreken, leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met 'Gecontroleerd' of 'Kon niet worden geopend' en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, gaat van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je een paar dagen weg bent geweest. Niets nieuws betekent dat er geen nieuw bericht bij is gekomen en dat jij niets met de to-do hebt gedaan, zoals een chatbericht sturen, iets wijzigen of snoozen. Alleen de to-do bekijken telt niet mee.

Dringende to-do's, to-do's met een naderende deadline en to-do's waarvoor iets is verstuurd, blijven in Voor jou staan. Dat geldt ook voor belangrijke to-do's, to-do's die erger worden als je wacht, to-do's waar je een belofte over hebt gedaan en to-do's die een doel helpen, tenzij ze aan belang verliezen. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's in Ouder als niet nodig, net als met **Niet nodig** per to-do. Er staat **Ongedaan maken** bij. Als er iets nieuws gebeurt met een to-do, komt hij terug in Voor jou.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem, met **Ongedaan maken** erbij. Met **Houden** behoud je hem en vraagt je Machine het nooit meer. Als je een week lang niet antwoordt, wordt de to-do ingeklapt onder Komt later terug en telt hij niet meer mee op het appicoon of in het ochtendoverzicht. Als je de to-do opent, een chatbericht stuurt, iets wijzigt of snoozet, of als er een nieuw bericht binnenkomt, komt hij weer terug.

Een project waar een week niets is gebeurd en geen openstaande to-do's heeft, kan eens per week een to-do met één concrete volgende stap krijgen, maximaal drie per week. Bekijk [Projecten](projects.md).

Als je niets hoeft te doen, doet je Machine een dutje terwijl je lijst leeg blijft. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen één soort. Op je telefoon en computer staat dezelfde keuze. Als Werk of Privé is geselecteerd, ga je met **Alles tonen** terug. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook meteen over naar de andere weergave: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

In de bovenste rij van de lijst staat de naam van je laatste ochtend- of avondoverzicht en wat erin is meegeteld, zoals **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om dat overzicht opnieuw te lezen. Met **Kopiëren** kun je het ergens plakken. Zodra je het opent of op de **×** tikt, staat het op al je apparaten totdat het volgende overzicht verschijnt.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat er vandaag is afgehandeld en wat nog openstaat, voor Werk en Privé of alleen voor de weergave die je hebt geselecteerd.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Bekijk [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen waaruit hij mag lezen en waarnaar hij mag versturen, verhuizen mee. Met **Ongedaan maken** in de melding verplaats je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waar hij vandaan komt daar staan, wordt hij automatisch naar dat gebied verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan de berichten lezen waar hij vandaan komt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij daarom met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt aangemerkt, telt als Privé. Mail voor een ander bedrijf van jou hoort bij de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres schrijft, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant via WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of ingedeeld, blijft altijd waar jij hem hebt gezet. Werk of Privé bepaalt waar een to-do verschijnt en met wie hij wordt gedeeld, nooit waar hij op antwoordt. Een antwoord gaat altijd naar de plek van de conversatie, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen en verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's op je wachten, laat **Doorlopen** in de kop van Voor jou ze één voor één zien, in de volgorde van de lijst. Je ziet elk concept helemaal, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je de to-do als afgerond en ga je verder, met Ongedaan maken. Op een computer verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als afgerond, snoozet `S` hem, slaat `→` hem over en stopt Esc. In de kop staat hoelang het duurt op jouw tempo, zoals 'ongeveer 2 min'.

Met **Wijzigingen vragen** verschijnt er een invoerveld in plaats van de knoppen. Ctrl+Enter (⌘Enter op een Mac) verstuurt wat je hebt getypt. Met Esc ga je terug naar de to-do. Daarna staat er **Bezig met herschrijven…** met je tekst. Met Enter ga je verder terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, verschijnt het aan het einde van de reeks, met het label **Nieuw concept**.

Als er onder het invoerveld een wijziging wordt voorgesteld, tik erop om die wijziging meteen aan te vragen.

Een to-do met een vraag voor jou zit ook in de reeks. Met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, doen mee zodra ze klaar zijn. Aan het einde staat hoeveel er zijn verstuurd of gesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten in WhatsApp, Telegram en Signal komen binnen binnen ongeveer 15 seconden. Je Machine controleert de binnengekomen berichten zodra er 40 berichten zijn of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles onderbroken. Nieuwe berichten worden nog steeds gelezen en bewaard, en om 06:30 tegelijk gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat dan 'Onderbroken voor de nacht, wordt om 06:30 ingehaald'. Als je 's nachts in de app klikt, typt of scrolt, in de chat schrijft of op een to-do tikt, gaan controles zoals gewoonlijk door totdat je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er geen to-do's openstaan, tik je op de regel van je Machine om hem te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er wel to-do's openstaan, staat de regel bovenaan op een computer. Hij wordt alleen kort weergegeven terwijl er een controle loopt, of als een controle is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare hebben hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's een regel met wat er is gevonden in alle bronnen die zijn gelezen, zoals '13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's' of '· 2 nieuwe to-do's'. De regel gaat alleen over die controle. To-do's die al op je lijst staan, blijven zoals ze zijn. Als een nieuwe to-do op een beter moment wordt getoond, bijvoorbeeld in je ochtendoverzicht, staat erbij tot wanneer hij wordt uitgesteld: '1 to-do uitgesteld tot morgen 08:30'.

Tik op de regel om elke e-mailthread, chat en melding te bekijken, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden en de bijbehorende to-do of de reden waarom er niets nodig was, zoals 'Alleen in cc, een teamgenoot antwoordt' of 'Meeting staat al gepland voor donderdag'. Bij een thread wordt geen reden weergegeven als de controle alleen een vage reden opleverde. Tik op een bericht om het te lezen, met de omringende conversatie erbij.

De eerste 10 worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle zichtbaar.

Alleen mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Bekijk [Doe het](do-it.md) en [Snoozen](snooze.md).

Als een to-do is gekoppeld aan een conversatie in [Inbox](inbox.md), wordt die conversatie ook gesnoozed wanneer je de to-do snoozet. Als je de laatste openstaande to-do markeert als afgerond, wordt de conversatie ook als afgerond gemarkeerd. Als je de to-do heropent of het snoozen ongedaan maakt, wordt de conversatie ook teruggezet.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe de taak moet worden uitgevoerd of, zodra een concept klaarstaat, wat daarin moet veranderen. Als je de tekst gedeeltelijk hebt getypt, blijft die staan wanneer je terugkomt. Met **Annuleren** verwijder je hem.

Onder een klaargezet concept kan **Andere aanpak** staan. Open die optie om het tweede concept te lezen of het eerste te behouden. Bekijk [Doe het](do-it.md) voor informatie over het tweede concept gebruiken of een wijziging aanvragen.

**Als gedaan markeren** betekent dat de taak is afgehandeld. Op een computer staat de knop bij de andere knoppen als ze op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept of bij een to-do met een vraag voor jou. Anders staat hij bovenaan in **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis van het scherm om hem sneller te sluiten. De wijziging blijft behouden.

Heb je de taak ergens anders afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack of door naar een meeting te gaan? Tot één dag nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting met hen die je hebt bijgewoond, op de accounts van Werk of Privé. Dit wordt niet bij de to-do weergegeven. Het maakt deel uit van je [kennisexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat de taak op een andere manier wordt afgehandeld? Vertel het in de **Chat**. Het antwoord vermeldt alleen wat er is gewijzigd, zoals een snooze en tot wanneer. Als iets niet kon worden gewijzigd, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: wijs de to-do toe aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om de to-do te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel aangeven waarom: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt ook in de chat vragen om hem bijvoorbeeld 'Te hernoemen naar …'. Je titel blijft behouden.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van die persoon, maar niet bij je eigen antwoord. Er staat dan wanneer hij is teruggekomen en hij wordt als nieuw gesorteerd. De chat gaat verder waar je was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals via een automatische incasso of een opgeslagen betaalkaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld doordat de afzender bevestigt dat je betaling is ontvangen, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Een to-do die maar tot een bepaald moment relevant is, zoals een bevestiging vóór een meeting, wordt na dat moment automatisch gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding 'Niet meer nodig'. Met **Ongedaan maken** zet je hem een dag lang terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld omdat iemand erom is gevraagd en ja heeft gezegd, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Als iemand anders in dezelfde conversatie heeft geschreven nadat je concept was gemaakt, wordt **Versturen** tegengehouden: 'Niet verstuurd: nieuw bericht in de thread'. De to-do toont dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een boeking is geannuleerd, werkt The Machine de to-do's zelf bij. Een to-do die nog relevant is, volgt het nieuwe plan. Een to-do waarvoor niets meer hoeft te gebeuren, wordt verplaatst naar **Gedaan / afgewezen** met de melding 'Niet nodig'. In de chat staat 'Bijgewerkt:' met de reden. Met **Ongedaan maken** zet je hem een dag lang terug.

Bij je eerste to-do's verschijnt een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en over het feit dat er niets wordt verstuurd totdat je op **Versturen** drukt. De tip verdwijnt voorgoed zodra je de knop gebruikt of op × drukt.

Op je eerste dag begroet de bovenkant van To-do's je en staat erbij wie al het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat wanneer je aankomt.

Elke to-do begint met de titel. De regel eronder vermeldt op wie de to-do betrekking heeft, de organisatie als die relevant is (nooit alleen omdat iemand daar werkt), het project, Werk of Privé en wanneer het bericht is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam en een organisatie wordt de foto of het logo getoond als de Graph die heeft. Anders worden de initialen weergegeven. Een logo dat op klein formaat niet goed leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, wordt ook met initialen weergegeven.

Soms staat er een korte, onopvallende regel met onbekende informatie, zoals 'Laatste contact 12 dagen geleden via e-mail; sindsdien niets'. Die verschijnt als het laatste contact met iemand lang geleden of onbeantwoord is en vermeldt kanalen die niet zijn gekoppeld, zoals WhatsApp. Je Machine zegt wat hij niet weet in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, open je die koppeling met **Koppelen** ernaast.

Een titel zegt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do behoudt zijn titel, met daaronder hoe hij is afgerond, zoals 'Gedaan: Sam heeft het dinsdag ondertekend'.

Boven het concept staat een onopvallende regel met het bericht waar het vandaan komt en het logo van de dienst. Tik erop om die conversatie in hetzelfde venster als Inbox te openen. Een chat opent als chat, zodat je kunt antwoorden, met het invoerveld eronder. Een e-mail opent als thread met **Antwoorden** eronder. Het concept toont het logo van de plek waar het naartoe gaat, zodat je meteen ziet of het een Slack-antwoord of een e-mail is.

Als het concept is gebaseerd op input van iemand anders, bijvoorbeeld een suggestie van een teamgenoot in Slack, staat dat in een regel, zoals 'Gebaseerd op Sam in #ops'. Tik erop om dat bericht te lezen. De regel verdwijnt wanneer een bijgewerkt concept het vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt weergegeven als één conversatie, van oud naar nieuw: de berichten vóór het bericht waarop de to-do betrekking heeft en de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, net als in de app.

Berichten die bij de to-do horen, zijn gemarkeerd met 'Deze to-do' en worden geopend in de weergave, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen voeg je oudere berichten toe. Bij een e-mail staat de rest van de thread ingeklapt erboven en eronder. Met **Terug naar de to-do**, herkenbaar aan een terugpijl in het menu **⋮**, sluit je het bericht en ga je terug naar de to-do.

Voeg in een e-mail- of WhatsApp-conversatie een bestand toe met de paperclip, plak een screenshot in je antwoord of sleep bestanden naar de conversatie. Bekijk [Inbox](inbox.md#open-and-reply).

Als de conversatie in Inbox staat, opent **Openen in Inbox** in het menu **⋮** de conversatie op hetzelfde bericht. Gebruik de terugknop van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst zijn oudere geciteerde berichten ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als ruwe tekst zoals `<mailto:…>`.

Lees en scroll door een e-mail terwijl de afbeeldingen nog worden geladen.

Bekijk [Inbox](inbox.md#open-and-reply) voor lange titels van conversaties, namen van afzenders en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle. Het is gemarkeerd als 'Dit bericht' of 'Nieuwe berichten'.

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android wordt de Gmail-app geopend als je die hebt.

Bij **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets aan toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread wordt ook getoond wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Bij **Details** staan de naam, het project en het gebied (tik op een ervan om het te wijzigen), je laatste notitie en het resultaat van een programmeeragent. De titel opent de chat. Een afgeronde to-do blijft kort. Het bericht waar hij vandaan komt, staat onder **Details**.

Bij een to-do met 'Wacht op' wordt je laatste bericht aan de ander gekoppeld aan het bericht waarop je wacht: 'E-mail aan Pat · di'.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, met **+** op een telefoon of met `N`) voeg je een to-do voor wat dan ook toe. Er wordt niets verstuurd wanneer je er een maakt. Als je **Werk** of **Privé** niet kiest, komt de to-do terecht waar hij thuishoort, op basis van wie en waarover hij gaat. Je Machine vindt ook de e-mail op waarop de to-do een vervolg is, zelfs als die al ouder is.

Als je het venster sluit voordat je de to-do hebt toegevoegd, staan je tekst en keuzes er de volgende keer weer. Bestanden niet. Met **Weggooien** in de melding verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals 'morgen', 'volgende vr', '3 nov', '14.00 uur' of 'over 2 uur', ook in je eigen taal. Met het kalenderpictogram zie je snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Bekijk [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel maximaal 5 personen of bedrijven op wie de to-do betrekking heeft.
- Berichtpictogram: voeg het bericht toe waarop de to-do betrekking heeft: een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht waarover The Machine beschikt. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon kun je met de camera ernaast een foto maken. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (bekijk [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en The Machine leest ze wanneer hij ermee aan de slag gaat. Alleen bestanden zijn genoeg: hij vult de to-do in op basis van een PDF of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te bekijken.
