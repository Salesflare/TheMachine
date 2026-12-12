---
title: To-do's
area: cards
summary: Eén to-do voor alles wat je aandacht nodig heeft, klaar om door jou goedgekeurd te worden. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: f3b3ea8b4f8d0c03
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als er iets van je nodig is. Eén to-do per onderwerp, ongeacht het aantal berichten.

## Waar to-do's staan

Op de pagina **To-do's** staan ze bij elkaar:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een probleem, en die is uitgevoerd terwijl je weg was. Hij blijft daar maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles waar jij iets mee moet, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar; met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (je moet eerst een beslissing nemen of antwoord geven; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat er onder de titel wat er nodig is), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, een regel die aangeeft dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt hem weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij iemand anders aan zet is (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop geen antwoord is gekomen op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het tijdstip waarop ze zijn afgerond, bijvoorbeeld "5 minuten geleden gedaan". To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Na het versturen verschijnt een korte melding die laat zien waar de to-do naartoe is gegaan, bijvoorbeeld "Verstuurd. Verplaatst naar Gedaan." of "Verstuurd. Verplaatst naar Later tot ma." Als een antwoord alleen belooft dat het werk wordt gedaan, zoals "Ik stuur het dinsdag", blijft de to-do open: "Verstuurd. Open gehouden." Met **Openen** ga je naar de to-do. Met Zoeken vind je een to-do op titel of op de ontvanger, ook in Later en Gedaan.

Onder **Voor jou** staan eerst de achterstallige to-do's en to-do's met een deadline uiterlijk morgen, daarna vragen van je Fleet, vervolgens opvolgacties van een bord en dan de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en als hij klaar is. Alleen de markering verandert. In de andere open groepen staan achterstallige to-do's en to-do's met een deadline uiterlijk morgen eerst, gevolgd door de rest, met de nieuwste bovenaan. De zijbalk houdt dezelfde volgorde aan.

**Lijkt gedaan** betekent dat je Machine een aanwijzing heeft gevonden dat het werk is afgerond. Zolang de to-do nog openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat het werk is afgerond, wordt de to-do na een dag automatisch gesloten, met **Ongedaan maken**. Anders wacht hij tot je op **Als gedaan markeren** tikt.

Als een bericht laat zien dat het werk al gedaan was voordat de eerste geplande melding werd verstuurd, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook automatisch gesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Komt een bericht van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, dan staat dat duidelijk bij de to-do: "Dit is Sam Lee niet." De afzender wordt weergegeven met het eigen adres, nooit met de naam die die persoon gebruikte. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do waarbij iemand anders nog aan zet is, bijvoorbeeld voor een beoordeling of antwoord, staat **Wacht op:** met die stap. De to-do staat ingeklapt onder **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem weer activeert. Dat geldt ook nadat je een vraag hebt teruggestuurd: de to-do komt terug op de ochtend voor de deadline, op de deadline zelf als die later vandaag valt, of de volgende ochtend als de deadline al voorbij is. Er staat bij op wie je nog wacht.

Als een to-do gaat om een resultaat dat iemand anders moet aanleveren, zoals een ondertekend contract, zie je dat bij **Details** als **Klaar als**. Als je jouw deel verstuurt, wordt de to-do niet gesloten. Hij blijft onder **Wacht op anderen** staan totdat een bericht het resultaat laat zien. Daarna wordt hij automatisch gesloten met het resultaat en **Ongedaan maken**. Is er niets binnen op het moment dat je die persoon moet herinneren, dan komt de to-do terug met **Schrijf een korte herinnering** in de chat. Wil je veranderen wat als afgerond telt, vertel het dan in de chat.

Voordat de to-do wordt gesloten, vergelijkt je Machine het resultaat met wat er in de thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vermeldt wat hij heeft gecontroleerd. Als er iets afwijkt, je goedkeuring is overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met een uitleg.

Staat het antwoord al bij een andere to-do, bijvoorbeeld een antwoord aan die persoon, dan wordt de wachtende to-do gesloten en daarnaar verwezen, met **Ongedaan maken**. Zo zorgt één antwoord voor één to-do.

Als het resultaat zichtbaar wordt op een openbare webpagina die in de berichten wordt genoemd, bijvoorbeeld een artikel waarin jij wordt vermeld, leest je Machine die pagina op het moment dat hij die persoon moet herinneren. Staat het erop en stond het er nog niet op toen de to-do begon te wachten, dan wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest de pagina alleen, zoals elke bezoeker, en verstuurt nooit iets.

Staat het er niet op en is de deadline nog niet voorbij, dan leest je Machine de pagina de volgende ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met "Gecontroleerd" of "Kon niet openen" en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**. Zo staan er na een paar dagen weg weer frisse to-do's bovenaan. Niets nieuws betekent dat er geen nieuw bericht over is en dat jij er niets mee hebt gedaan, zoals een chatbericht sturen, iets bewerken of snoozen. Alleen de to-do bekijken telt niet.

Dringende to-do's, to-do's met een deadline op korte termijn en to-do's waarvan iets wordt verstuurd, blijven onder Voor jou staan. Met **Alles afwijzen** markeer je alle to-do's onder Ouder na één bevestiging als niet nodig. Dat werkt net als **Niet nodig** bij één to-do, met **Ongedaan maken**. Als er iets nieuws gebeurt, komt de to-do weer onder Voor jou te staan.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem, met **Ongedaan maken**. **Houden** laat hem staan en de vraag verschijnt nooit meer. Als er nog een week geen antwoord komt, wordt hij ingeklapt onder Komt later terug. Hij telt dan niet meer mee voor het aantal op het appicoon of het ochtendoverzicht. Als je de to-do opent, een chatbericht stuurt, iets bewerkt, snoozet of er een nieuw bericht binnenkomt, wordt hij weer actief.

Een project waar al een tijdje niets gebeurt en waar geen open to-do's bij staan, kan eens per week een to-do krijgen met één concrete volgende stap. Dat gebeurt maximaal drie keer per week. Zie [Projecten](projects.md).

Als er niets is wat jij moet doen, rust je Machine en is je lijst leeg. Terwijl hij controleert, wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen één soort. Op je telefoon en computer zie je dezelfde keuze. Als Werk of Privé is geselecteerd, ga je met **Alles tonen** terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, is niet Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook direct over naar de andere keuze. Tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De rij bovenaan de lijst vermeldt de naam van je laatste ochtend- of avondoverzicht en hoeveel to-do's erin zijn meegeteld, zoals **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om het overzicht opnieuw te lezen. Met **Kopiëren** kun je het ergens plakken. Zodra je het opent of op **×** tikt, staat het op al je apparaten totdat het volgende overzicht verschijnt.

Heb je geen recent overzicht, dan zie je **Vandaag tot nu toe**: wat er vandaag is gedaan en wat nog openstaat, voor Werk en Privé of alleen voor de geselecteerde filter.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** kun je het project wijzigen of verwijderen. Zie [De to-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. Wat de to-do daar mag lezen en versturen, verhuist mee. Met **Ongedaan maken** in de melding zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle bijbehorende berichten daar staan, wordt hij automatisch verplaatst en gaat hij verder. Anders zie je **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd staat er geen Werk of Privé bij en blijft hij privé.

Een to-do kan de berichten lezen waar hij vandaan komt. Heeft hij andere berichten uit je andere gebied nodig, dan vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt aangeduid, telt als Privé. Mail voor een ander bedrijf van jou hoort bij de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar jij hem hebt neergezet. Werk of Privé bepaalt waar een to-do verschijnt en met wie hij wordt gedeeld, nooit waar hij op antwoordt. Een antwoord gaat altijd naar de plek van het gesprek, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen en verschijnt nooit in een Werk-Fleet of Team-Graph.

Als er twee of meer to-do's op je wachten, loopt **Doorlopen** in de kop van Voor jou ze één voor één langs, in de volgorde van de lijst. Je ziet telkens het volledige concept, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je de to-do als afgerond en ga je verder. Je kunt dit ongedaan maken. Op een computer verstuurt Enter wat er op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als afgerond, snoozet `S` hem, slaat `→` hem over en stopt Esc. Bovenaan staat hoelang de to-do's op jouw tempo duren, bijvoorbeeld "ongeveer 2 min".

Met **Wijzigingen vragen** verschijnt er een tekstvak in plaats van de knoppen. Ctrl+Enter (⌘Enter op een Mac) verstuurt wat je hebt getypt. Met Esc ga je terug naar de to-do. De to-do toont daarna **Bezig met herschrijven…** met je tekst. Met Enter ga je verder terwijl je Machine de tekst herschrijft. Zodra het nieuwe concept klaar is, verschijnt het aan het einde van de reeks, met de markering **Nieuw concept**.

Een to-do die je iets vraagt, hoort er ook bij: met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, worden toegevoegd zodra ze klaar zijn. Aan het einde zie je hoeveel er zijn verstuurd of gesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten in WhatsApp, Telegram en Signal komen binnen binnen ongeveer 15 seconden. Hij controleert wat er is binnengekomen zodra er 40 berichten klaarstaan of het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden bij de volgende controle meegenomen, binnen een uur.

's Nachts, tussen 00:00 en 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 tegelijk gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controleren onder Koppelingen staat "'s Nachts gepauzeerd, haalt om 06:30 de achterstand in". Klik, typ of scroll je in de app, schrijf je in de chat of tik je 's nachts op een to-do, dan worden controles weer normaal uitgevoerd totdat je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Staat er niets open, tik dan op de regel van je Machine om hem te bekijken, met **Details**. Daarmee open je Controleren onder Koppelingen. Staan er to-do's open, dan staat de regel bovenaan op een computer. Een korte melding verschijnt daar alleen als er een controle loopt, mislukt is of te laat is. Je kunt er ook naar vragen in de chat.

LinkedIn, X en Salesflare volgen hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's een regel met wat er is gevonden uit elke gelezen bron, bijvoorbeeld "13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's" of "· 2 nieuwe to-do's". De regel gaat alleen over die controle. To-do's die al op je lijst stonden, blijven staan. Als een nieuwe to-do op een beter moment wordt getoond, bijvoorbeeld in je ochtendoverzicht, staat erbij tot wanneer: "1 to-do uitgesteld tot morgen 08:30".

Tik op de regel om elke e-mailthread, chat en melding te zien, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden, en de nieuwe to-do of waarom er niets nodig was, bijvoorbeeld "Alleen in cc, een teamgenoot antwoordt" of "Meeting staat al op donderdag". Bij een thread staat geen reden als de controle alleen een vage reden opleverde. Tik erop om het bericht te lezen, met de berichten eromheen.

De eerste 10 worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, verschijnt maar één keer. De regel blijft 12 uur na de controle staan.

Alleen e-mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of getoond. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Zie [Doe het](do-it.md) en [Snoozen](snooze.md).

Als een to-do is gekoppeld aan een gesprek in [Inbox](inbox.md), wordt het gesprek ook gesnoozed als je de to-do snoozet. Als je de laatste open to-do als gedaan markeert, wordt het gesprek ook als gedaan gemarkeerd. Als je de to-do heropent of het snoozen ongedaan maakt, komt het gesprek ook terug.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe je iets moet doen of, zodra een concept klaarstaat, wat erin moet veranderen. Laat je tekst half af, dan staat hij er nog als je terugkomt. Met **Annuleren** verwijder je hem.

**Als gedaan markeren** betekent dat de to-do is afgehandeld. Op een computer staat deze knop tussen de andere knoppen als ze op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept en bij een to-do die je iets vraagt. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst en de melding bevat **Ongedaan maken**. Veeg de melding weg of sleep hem met de muis van het scherm om hem eerder te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld door te antwoorden in Gmail of Slack of door een meeting bij te wonen? Tot een dag nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokken personen, of een meeting met hen die je hebt bijgewoond, op de accounts aan de Werk- of Privé-kant. Dit wordt niet getoond bij de to-do. Het maakt deel uit van je [gegevensexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je de to-do op een andere manier laten afhandelen, zeg dat dan in de **Chat**. Het antwoord vermeldt alleen wat er is veranderd, zoals het snoozen en tot wanneer. Als iets niet kon worden aangepast, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast patroon terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt dat ook in de chat vragen, bijvoorbeeld "Hernoem dit naar …". Je titel blijft staan.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van die persoon, maar niet als jij zelf antwoordt. Je ziet dan wanneer hij is teruggekomen en hij wordt gesorteerd als nieuw. De chat gaat verder waar hij gebleven was, ook na een paar weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals via een automatische incasso of een opgeslagen kaart, worden dat niet. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag terug.

Een to-do die maar tot een bepaald tijdstip relevant was, zoals een bevestiging vóór een meeting, wordt na dat tijdstip automatisch gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding "Niet meer nodig". Met **Ongedaan maken** zet je hem een dag terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokken personen, ook groepschats, en wacht hij tot Slack die heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld omdat iemand ernaar is gevraagd en ja heeft gezegd, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag terug.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat je concept is gemaakt, houdt **Versturen** het tegen: "Niet verstuurd: nieuw bericht in de thread". Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht de plannen verandert, bijvoorbeeld doordat een feest naar een andere locatie verhuist of een boeking wordt geannuleerd, past The Machine de to-do's zelf aan. Een to-do die nog relevant is, volgt het nieuwe plan. Een to-do waarvoor niets meer hoeft te gebeuren, wordt verplaatst naar **Gedaan / afgewezen** met de melding "Niet nodig". In de chat staat "Bijgewerkt:" met de reden. Met **Ongedaan maken** zet je hem een dag terug.

Bij je eerste to-do's verschijnt een korte tip met de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en de melding dat er niets wordt verstuurd totdat je op **Versturen** drukt. De tip verdwijnt voorgoed zodra je de knop gebruikt of op × drukt.

Op je eerste dag begroet de bovenkant van To-do's je en wordt vermeld wie het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat wanneer je begint.

Elke to-do begint met de titel. De regel eronder vermeldt op wie hij betrekking heeft, de organisatie als die relevant is (niet alleen omdat iemand daar werkt), het project, Werk of Privé en wanneer hij is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam en organisatie wordt een foto of logo getoond als de Graph die heeft. Anders worden de initialen getoond. Een logo dat op dat formaat niet leesbaar is, zoals witte tekst op een transparante achtergrond of een breed woordlogo, wordt ook met initialen weergegeven.

Soms vermeldt een subtiele regel wat niet bekend is, zoals "Laatste contact 12 dagen geleden via e-mail; sindsdien niets." Die regel verschijnt als het laatste contact met die persoon oud is of onbeantwoord bleef. Ook worden kanalen genoemd die niet zijn gekoppeld, zoals WhatsApp. Je Machine vertelt wat hij niet weet in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

Een titel vermeldt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do houdt zijn titel, met daaronder hoe hij is afgerond, bijvoorbeeld "Gedaan: Sam heeft het dinsdag ondertekend".

Boven het concept staat een vage regel met het bericht waar het vandaan komt en het logo van de dienst. Tik erop om het gesprek te openen in hetzelfde venster als Inbox: een chat die je rechtstreeks kunt beantwoorden, met het invoerveld, of een e-mailthread met **Antwoorden** eronder. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of het om een Slack-antwoord of e-mail gaat.

Als het concept is gebaseerd op input van iemand anders, bijvoorbeeld een suggestie van een teamgenoot in Slack, staat dat erbij, zoals "Gebaseerd op Sam in #ops". Tik erop om dat bericht te lezen. De regel verdwijnt als een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, met de oudste berichten eerst: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, net als in de app.

Berichten die bij de to-do horen, zijn gemarkeerd met "Deze to-do". Ze worden geopend in de weergave, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. De rest van een e-mailthread wordt erboven en eronder ingeklapt weergegeven. Met **Terug naar de to-do**, te herkennen aan een terugpijl in het menu **⋮**, sluit je het gesprek en ga je terug naar de to-do.

Gebruik in een e-mail- of WhatsApp-gesprek de paperclip, plak een screenshot in je antwoord of sleep bestanden naar het gesprek. Zie [Inbox](inbox.md#open-and-reply).

Staat het gesprek in Inbox, dan opent **Openen in Inbox** in het menu **⋮** het gesprek daar bij hetzelfde bericht. Gebruik de terugknop van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst worden oudere geciteerde berichten ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te zien. Links en adressen worden als links weergegeven, nooit als ruwe tekst zoals `<mailto:…>`.

Lees en scroll door een e-mail terwijl de afbeeldingen nog laden.

Zie [Inbox](inbox.md#open-and-reply) voor lange gesprekstitels, namen van afzenders en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle. Het is gemarkeerd met "Dit bericht" (of "Nieuwe berichten").

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android wordt hij geopend in de Gmail-app als die op je apparaat staat.

Onder **Details** bij een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Is er niets toe te voegen, dan wordt er niets getoond.

Bij een antwoord in een Slack-thread wordt ook getoond wat er vóór de thread is gezegd. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied (tik erop om iets te wijzigen), je laatste notitie en het resultaat van een codeerassistent. De titel opent de chat. Een afgeronde to-do blijft beknopt. Het oorspronkelijke bericht staat onder **Details**.

Een to-do met de status "Wacht op" linkt naar je laatste bericht aan die persoon, het bericht waarop je wacht: "E-mail aan Pat · di".

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) maak je voor alles een to-do. Er wordt niets verstuurd als je er een maakt. Als je geen **Werk** of **Privé** kiest, komt hij terecht waar hij thuishoort, op basis van wie en waarover het gaat. De functie vindt ook de e-mail op waarop de to-do een vervolg is, zelfs als die al ouder is.

Sluit de to-do voordat je hem toevoegt, dan blijven je tekst en keuzes bewaard voor de volgende keer. Bestanden blijven niet bewaard. Met **Weggooien** in de melding verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals "morgen", "volgende vr", "3 nov", "14:00" of "over 2 uur", ook in je eigen taal. Het kalenderpictogram bevat snelkeuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast patroon terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waar de to-do over gaat, maximaal 5.
- Berichtenpictogram: voeg het bericht toe waar de to-do over gaat, zoals een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat je Machine heeft. Zoek op tekst of afzender. Bij elk resultaat zie je waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon maakt de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do staan en je Machine leest ze wanneer hij ermee aan de slag gaat. Alleen bestanden zijn genoeg: je Machine vult de to-do in op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op volledige grootte te bekijken.
