---
title: To-do's
area: cards
summary: Eén to-do voor alles waarvoor je nodig bent, klaar om door jou goed te keuren. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 118b39b7c0a34f3d
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als er iets is waarvoor je nodig bent. Eén to-do per kwestie, hoeveel berichten er ook bij horen.

Een chat waarop je al hebt geantwoord, een supportgesprek dat je team afhandelt of een pitch waar niemand om heeft gevraagd, komt meestal niet op je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een kwestie die tijdens je afwezigheid is afgehandeld. Die blijft er maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook bericht van.
- **Voor jou**: alles wat op jou wacht, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (er is eerst een beslissing of antwoord van je nodig; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat dat onder de titel), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws op is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop geen antwoord is gekomen op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, nieuwste eerst, met wanneer ze zijn afgerond, zoals "5 minuten geleden afgerond". To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte toelichting op een keuze die je Machine heeft gemaakt, zoals waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen toelichting. Hij gebruikt bronnen uit het eigen gebied van de to-do en laat privé gehouden bronnen weg.

Nadat je iets hebt verstuurd, staat er kort waar de to-do naartoe is gegaan, zoals "Verstuurd. Verplaatst naar Gedaan." of "Verstuurd. Verplaatst naar Later tot ma." Een reactie die alleen belooft het werk te doen, zoals "Ik stuur het dinsdag", houdt de to-do open: "Verstuurd. Opengehouden." Met **Openen** ga je naar de to-do. Zoeken vindt een to-do op basis van de titel of de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst de to-do's die over tijd zijn of uiterlijk morgen moeten gebeuren, daarna vragen uit je Fleet, vervolgens vervolgacties op een bord en daarna de rest. Binnen elke groep staan de nieuwste eerst. Een to-do blijft op dezelfde plek staan terwijl je Machine eraan werkt en wanneer hij klaar is. Alleen de markering verandert. In de andere open groepen staan to-do's die over tijd zijn of uiterlijk morgen moeten gebeuren eerst, gevolgd door de rest, nieuwste eerst. De zijbalk houdt dezelfde volgorde aan.

Na wat binnenkort moet gebeuren, komen de to-do's die het belangrijkst zijn. De to-do's die hun nut verliezen, staan onderaan. Je Machine bepaalt dit op basis van wat hij al weet: hoe belangrijk iets is, een belofte die je hebt gedaan, een deadline deze week, hoe goed je de mensen kent en of wachten het erger of minder relevant maakt. Je hoeft niets in te stellen en er zijn geen extra AI-kosten.

Als [doelen](dashboard.md) zijn ingeschakeld, komen to-do's die een van je doelen dichterbij brengen vóór andere to-do's die niet binnenkort hoeven te gebeuren. Er staat **Helpt:** met het doel eronder.

**Lijkt gedaan** betekent dat je Machine een aanwijzing heeft gevonden dat het werk klaar is. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat getoond. Als een bericht laat zien dat iets klaar is, wordt de to-do na een dag automatisch gesloten, met **Ongedaan maken**. Anders blijft hij wachten tot je op **Als gedaan markeren** tikt.

Als een bericht laat zien dat het werk al gedaan was voordat de eerste melding gepland stond, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do waarvoor alleen een antwoord nodig is, wordt automatisch gesloten zodra je Machine het antwoord leest dat je hebt verstuurd, bijvoorbeeld in Gmail of Slack. Alleen een emoji of een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: "Dit is niet Sam Lee." De afzender wordt weergegeven met het eigen adres, nooit met de naam die diegene heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, zoals een review of antwoord, staat **Wacht op:** met die stap. De to-do staat ingeklapt in **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem terugbrengt.

Hetzelfde geldt nadat je zelf een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline als die later vandaag valt, of de volgende ochtend als die al voorbij is. Er staat op wie hij nog wacht en de knop is **Schrijf een herinnering**: een kort concept dat je kunt nakijken en versturen. De eerdere samenvatting staat onder **Details**.

Als een to-do gaat over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, staat dat onder **Details** bij **Klaar als**. Je eigen deel versturen sluit de to-do niet. Hij blijft staan in **Wacht op anderen** totdat een bericht het resultaat bevestigt. Daarna wordt hij automatisch gesloten met het resultaat en **Ongedaan maken**. Als er niets binnen is tegen de tijd dat je diegene wilt herinneren, komt de to-do terug met **Schrijf een herinnering**. Vertel in de chat wat als klaar telt als je dat wilt aanpassen.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vertelt wat hij heeft gecontroleerd. Als er iets anders is, ze je goedkeuring hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Als het antwoord al bij een andere to-do staat, bijvoorbeeld als antwoord aan diegene, wordt de wachtende to-do gesloten en verwijst hij daarnaar, met **Ongedaan maken**. Zo maakt één antwoord maar één to-do af.

Als het resultaat op een openbare webpagina komt te staan die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om diegene te herinneren. Als het resultaat erop staat en dat nog niet zo was toen de to-do ging wachten, wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest de pagina alleen, zoals elke bezoeker, en verstuurt nooit iets.

Als het resultaat niet op de pagina staat en de deadline nog niet is verstreken, leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met "Gecontroleerd" of "Kon niet openen" en de pagina in de chat.

Een to-do waarop een week niets nieuws is gebeurd, verplaatst van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je na een paar dagen terugkomt. Niets nieuws betekent dat er geen nieuw bericht bij is gekomen en dat jij er niets mee hebt gedaan, zoals een chatbericht, wijziging of snooze. Alleen bekijken telt niet.

Dringende to-do's, to-do's die binnenkort moeten gebeuren en to-do's waarvan iets onderweg is, blijven in Voor jou staan. Dat geldt ook voor belangrijke to-do's, to-do's die slechter worden als je wacht, to-do's die je hebt beloofd en to-do's die een doel dichterbij brengen, tenzij ze hun nut verliezen. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's in Ouder als niet nodig. **Niet nodig** doet dit per to-do. Je kunt dit ongedaan maken met **Ongedaan maken**. Als er iets nieuws gebeurt, komt de to-do terug bij Voor jou.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem, met **Ongedaan maken** als optie. Met **Houden** houd je de to-do en vraagt hij dit nooit meer. Als er nog een week geen antwoord komt, wordt hij ingeklapt bij Komt later terug. Hij telt dan niet meer mee op het app-icoon of in het ochtendoverzicht. Als je de to-do opent, een chatbericht stuurt, iets wijzigt, snoozet of er een nieuw bericht binnenkomt, komt hij terug.

Een project waar al een tijdje niets gebeurt en geen openstaande to-do's heeft, kan één keer per week een to-do met één specifieke volgende stap krijgen. Dit gebeurt maximaal drie keer per week. Zie [Projecten](projects.md).

Als er niets is waarvoor je nodig bent, doet je Machine een dutje en blijft je lijst leeg. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen één soort. Op je telefoon en computer staat dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, is noch Werk noch Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook meteen naar de andere optie: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De regel bovenaan de lijst vermeldt de naam van je laatste ochtend- of avondoverzicht en wat het bevatte, bijvoorbeeld **Avondoverzicht van gisteren** · 12 afgerond, 3 open. Tik erop om dat overzicht opnieuw te lezen. Met **Kopiëren** kun je het overal plakken. Zodra je het opent of op **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Als er daar meer dan drie extra's tegelijk staan, zoals het overzicht, de installatiestappen, een mijlpaal, een aanbod of Net gedaan, worden ze samengevouwen tot één regel met hun namen. Wat het meest aandacht van je nodig heeft, staat eerst. Tik op een naam om die te openen, of op **Alle** met het aantal om ze allemaal te bekijken, ook als niet alle namen passen. Bij drie of minder worden ze gewoon getoond. Een gebruikslimiet, **Wacht op jou** en andere meldingen worden nooit samengevouwen.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat vandaag is afgerond en wat nog openstaat, voor Werk en Privé, of alleen voor de optie die je hebt gekozen.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je het weg. Zie [to-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. Wat je Machine daar mag lezen en versturen, verhuist mee. Met **Ongedaan maken** in de melding verplaats je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle bijbehorende berichten daar staan, verplaatst hij zichzelf en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt zelf verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd staat er geen Werk of Privé bij en blijft hij privé.

Een to-do kan de berichten lezen waar hij vandaan komt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij toestemming met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt ingesteld, telt als Privé. Mail voor een ander bedrijf van jou gaat naar de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres schrijft, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of ingesteld, blijft altijd staan waar je hem hebt gezet. Werk of Privé bepaalt waar een to-do verschijnt en met wie hij wordt gedeeld, nooit waar hij op antwoordt. Een antwoord gaat altijd naar de plek van het gesprek, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen en verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's wachten, doorloopt **Doorlopen** in de kop van Voor jou ze één voor één, in de volgorde van de lijst. Elk concept wordt volledig getoond, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen**, **Niet nodig** en **Overslaan**. Op een telefoon staan Snoozen en Niet nodig onder **⋯**.

Met Gedaan en Niet nodig sluit je de to-do en ga je verder. Dit kun je ongedaan maken. Op een computer start `O` het doorlopen. Met Enter verstuur je wat op het scherm staat, met `C` vraag je om wijzigingen, met `D` markeer je de to-do als gedaan, met `S` snoozet je hem, met `N` markeer je hem als niet nodig, met `→` sla je hem over, met `←` ga je terug naar een overgeslagen to-do, met `Z` maak je een actie ongedaan en met Esc stop je. Bij elke knop staat de bijbehorende toets. Op de knop staat hoelang de taken duren als je ze in jouw tempo uitvoert, zoals "2 min". Er wordt niets verstuurd voordat je het goedkeurt.

Met **Wijzigingen vragen** verschijnt er een tekstvak in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. Daarna staat er bij de to-do **Bezig met herschrijven…** met jouw woorden. Met Enter ga je verder terwijl de tekst wordt herschreven. Als het nieuwe concept klaar is, komt het aan het einde van de reeks terug met de markering **Nieuw concept**.

Als er onder het tekstvak een wijziging wordt voorgesteld, tik erop om die meteen aan te vragen.

Een to-do met een vraag aan jou wordt ook meegenomen: met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, worden toegevoegd zodra ze klaar zijn. Aan het einde staat hoeveel er zijn verstuurd of gesloten en hoeveel nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen in ongeveer 15 seconden. De controle begint zodra er 40 berichten klaarstaan of het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden wel gelezen en bewaard, en om 06:30 samen gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht er is. Bij Controles onder Koppelingen staat "Nachtpauze. Inhalen om 06:30". Klik, typ of scroll in de app, schrijf in de chat of tik 's nachts op een to-do en de controles gaan zoals gewoonlijk verder totdat je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om de controle te zien, met **Details** om Controles onder Koppelingen te openen. Als er to-do's openstaan, tik je bovenaan op **Gecheckt om 10:03**. Je ziet dan wat de laatste controle heeft gelezen en wat eruit kwam, met **Nu checken**. Daar staat ook wanneer een controle wordt uitgevoerd, is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare volgen hun eigen tempo.

## Laatste controle

Na een controle die nieuwe berichten heeft gelezen, staat er een regel boven je to-do's met wat er is gevonden uit elke gelezen bron, bijvoorbeeld "13 berichten gecheckt om 16:11 · geen nieuwe to-do's" of "· 2 nieuwe to-do's". De regel gaat alleen over die controle. To-do's die al op je lijst staan, blijven gewoon staan. Als een nieuwe to-do op een beter moment wacht, zoals je ochtendoverzicht, staat erbij tot wanneer: "1 to-do uitgesteld tot morgen 08:30".

Tik op de regel om elke e-mailthread, chat en melding te bekijken, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden, en de nieuwe to-do of waarom niets nodig was, zoals "Alleen in cc, een teamgenoot antwoordt" of "Meeting staat al gepland voor donderdag". Bij een thread wordt geen reden getoond als de controle alleen een algemene reden gaf. Tik erop om het bericht te lezen, met de bijbehorende berichten eromheen.

De eerste 10 worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou telt mee. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails die The Machine zelf naar je stuurt, zoals je ochtendoverzicht of een melding over een probleem, worden nooit gelezen of weergegeven. Mail over facturering, je proefperiode of een uitnodiging wordt zoals gewoonlijk gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met daarnaast **Snoozen**. Zie [Doe het](do-it.md) en [Snoozen](snooze.md).

Bij **Nakijken en versturen** laat de regel **Aan** zien waar een chatbericht naartoe gaat. Bij een groep staat dat er eerst bij, met de naam en groepsgrootte, zoals "WhatsApp-groep · Team · 5 personen". Bij een Slack-thread in een kanaal staat het kanaal onder **Waar**. Bij een privéchat staat de persoon.

Als een to-do is gekoppeld aan een gesprek in [Inbox](inbox.md), wordt het gesprek ook gesnoozed als je de to-do snoozet. Als je de laatste open to-do als gedaan markeert, wordt het gesprek ook als gedaan gemarkeerd. Als je de to-do heropent of de snooze ongedaan maakt, komt het gesprek terug.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe iets moet worden gedaan of, zodra er een concept klaarstaat, wat daarin moet veranderen. Als je het half hebt getypt, staat het er nog als je terugkomt. Met **Annuleren** verwijder je het.

Na **Wijzigingen opslaan** blijft de to-do staan waar hij staat en blijft het huidige concept zichtbaar, vervaagd en open zoals je het hebt achtergelaten. Wat je hebt gevraagd, staat onder **Je wijziging wordt doorgevoerd…**, op de plek waar je het hebt getypt. **Versturen** verschijnt weer met het nieuwe concept, dat het oude vervangt. Als de wijziging mislukt, blijft het oude concept staan met een korte uitleg.

Bij een klaargezet concept kan **Andere aanpak** eronder staan. Open die optie om het tweede concept te lezen, of houd het eerste. Zie [Doe het](do-it.md) voor uitleg over het tweede concept of het aanvragen van een wijziging.

**Als gedaan markeren** betekent dat het is afgehandeld. Op een computer staat deze knop tussen de andere knoppen als ze op één regel passen. Op een telefoon staat hij duidelijk in beeld bij een klaargezette to-do zonder concept of een to-do met een vraag aan jou. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met je muis weg om hem sneller te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld door te antwoorden in Gmail of Slack of door een meeting bij te wonen? Tot een dag nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je elders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokken personen, of een meeting met hen die je hebt bijgewoond, op de accounts van Werk of Privé. Dit wordt niet bij de to-do getoond. Het maakt deel uit van je [export van kennis](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Als je wilt dat het op een andere manier wordt gedaan, zeg dat dan in de **Chat** van de to-do. In het antwoord staat alleen wat is veranderd, zoals een snooze en tot wanneer. Als iets niet kon worden aangepast, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: geef de to-do aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om een review](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert hiervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt er ook in de chat om vragen, zoals "Hernoem naar …". Je titel blijft staan.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van iemand anders, maar niet als jij zelf antwoordt. Er staat dan wanneer hij is teruggekomen en hij wordt als nieuw gesorteerd. De chat gaat verder waar hij gebleven was, ook na een paar weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals een automatische incasso of een opgeslagen kaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld doordat de afzender bevestigt dat je betaling is ontvangen, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag terug.

Een to-do die maar tot een bepaalde tijd van belang was, zoals een bevestiging vóór een meeting, wordt automatisch gesloten nadat die tijd voorbij is. Hij wordt verplaatst naar **Gedaan / afgewezen** als "Niet meer nodig". Met **Ongedaan maken** zet je hem een dag terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokken personen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld omdat iemand is gevraagd en ja heeft gezegd, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag terug.

Als iemand anders iets in hetzelfde gesprek heeft geschreven nadat het concept is gemaakt, houdt **Versturen** het tegen: "Niet verstuurd: nieuw bericht in de thread". Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld doordat een feest naar een andere locatie is verplaatst of een reservering is vervallen, werkt The Machine zijn to-do's zelf bij. Een to-do die nog steeds relevant is, volgt het nieuwe plan. Een to-do waarvoor niets meer hoeft te gebeuren, wordt verplaatst naar **Gedaan / afgewezen** als "Niet nodig". In de chat staat "Bijgewerkt:" met uitleg. Met **Ongedaan maken** zet je hem een dag terug.

Bij je eerste to-do's verschijnt een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en dat er niets wordt verstuurd voordat je op **Versturen** drukt. Een tip verdwijnt voorgoed zodra je de knop gebruikt of op × drukt.

Op je eerste dag heet de bovenkant van To-do's je welkom en wordt vermeld wie het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat als je aankomt.

Elke to-do begint met de titel. De regel eronder vermeldt op wie de to-do betrekking heeft, de organisatie als die relevant is (niet alleen omdat iemand er werkt), het project, Werk of Privé en wanneer het bericht is binnengekomen. Tik op een naam om de pagina ervan in de Graph te openen.

Bij een naam en organisatie staat een foto of logo als de Graph die heeft, en anders de initialen. Als een logo op dat formaat niet goed leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, worden ook de initialen getoond.

Soms staat er een korte toelichting met wat niet bekend is, zoals "Laatste contact 12 dagen geleden via e-mail; sindsdien niets." Die verschijnt als het laatste contact met iemand al lang geleden is of onbeantwoord bleef. Ook niet-gekoppelde kanalen, zoals WhatsApp, worden genoemd. Je Machine zegt wat hij niet weet in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

De titel geeft aan wat er moet gebeuren en verandert alleen als dat ook verandert. Een afgeronde to-do houdt zijn titel, met daaronder hoe hij is afgelopen, zoals "Gedaan: Sam heeft dinsdag ondertekend".

Boven het concept staat een vage regel met het bericht waar het uit voortkomt en het logo van de dienst. Tik erop om het gesprek in hetzelfde venster als Inbox te openen: een chat die je kunt beantwoorden als chat, met een tekstvak, of een e-mail als thread met **Antwoorden** eronder. Bij het concept staat het logo van de plek waar het naartoe gaat, zodat je meteen ziet of het een Slack-antwoord of een e-mail is.

Als het concept gebaseerd is op iemands bijdrage ergens anders, zoals een suggestie van een teamgenoot in Slack, staat dat erbij, zoals "Gebaseerd op Sam in #ops". Tik erop om dat bericht te lezen. De regel verdwijnt als een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram en Signal staan jouw berichten rechts, net als in de app.

Berichten die bij de to-do horen, zijn gemarkeerd als "Deze to-do" en worden in beeld geopend, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. De rest van een e-mailthread wordt erboven en eronder ingeklapt. Met **Terug naar de to-do**, aangegeven met een pijl terug in het menu **⋮**, sluit je het gesprek en verschijnt de to-do weer.

Gebruik in een e-mail- of WhatsApp-gesprek de paperclip, plak een screenshot in je antwoord of sleep bestanden naar het gesprek. Zie [Inbox](inbox.md#open-and-reply).

Als het gesprek in Inbox staat, opent **Openen in Inbox** in het menu **⋮** het gesprek daar bij hetzelfde bericht. Gebruik de terugknop van je browser om terug te gaan naar de to-do.

In een e-mail zonder opmaak worden oudere geciteerde berichten achter **•••** ingeklapt, zoals in Gmail. Druk erop om ze te zien. Links en adressen worden als links weergegeven, nooit als ruwe tekst `<mailto:…>`.

Lees en scroll door een e-mail terwijl de afbeeldingen nog worden geladen.

Zie [Inbox](inbox.md#open-and-reply) voor lange gesprekstitels, namen van afzenders en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle. Het is gemarkeerd als "Dit bericht" (of "Nieuwe berichten").

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android wordt de Gmail-app geopend als je die hebt.

Bij **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread staat ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied (tik erop om ze te wijzigen), je laatste notitie en het resultaat van een programmeeragent. De titel opent de chat. Een afgeronde to-do blijft kort; het bericht waar hij uit voortkomt, staat onder **Details**.

Bij een to-do met "Wacht op" staat een link naar je laatste bericht aan diegene, het bericht waarop je wacht: "E-mail aan Pat · di".

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do voor wat dan ook toe. Er wordt niets verstuurd als je er een maakt. Als je **Werk** of **Privé** niet kiest, komt de to-do terecht waar hij thuishoort, op basis van wie en wat erbij horen. Hij zoekt ook de e-mail op waar hij op volgt, zelfs oudere e-mail.

Sluit het venster voordat je de to-do toevoegt en je tekst en keuzes staan er de volgende keer nog. Bestanden niet. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals "morgen", "volgende vr", "3 nov", "14:00" of "over 2 uur", ook in je eigen taal. Met het kalenderpictogram zie je snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waarop de to-do betrekking heeft, maximaal 5.
- Berichtpictogram: voeg het bericht toe waar de to-do over gaat: een e-mail, bericht op Slack, Teams, WhatsApp, Telegram of een andere plek met berichten die The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon kun je met de camera ernaast een foto maken. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en The Machine leest ze als hij eraan werkt. Alleen bestanden zijn al genoeg: op basis van een pdf of tekstbestand vult hij de to-do in. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te zien.
