---
title: To-do's
area: cards
summary: Eén to-do voor elke zaak die je aandacht nodig heeft, klaar voor jouw akkoord. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 89216e783d12a640
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per zaak, hoeveel berichten er ook bij horen.

Een chat waarop je al hebt gereageerd, een supportgesprek dat je team afhandelt of een aanbod waar niemand om heeft gevraagd, blijft meestal buiten je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een kwestie die is afgehandeld terwijl je weg was. Hij blijft staan tot je op **Begrepen** tikt, maximaal een dag. Je telefoon krijgt dit ook te horen.
- **Voor jou**: alles wat op jou wacht, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is je beslissing of antwoord nodig; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat eronder wat dat is), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws op is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij iemand anders aan zet is (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop geen antwoord kwam op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Bekijk [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, nieuwste eerst, met het tijdstip waarop ze zijn afgerond, zoals ‘5 minuten geleden gedaan’. To-do's die al afgerond lijken, zijn gemarkeerd met **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte toelichting op een keuze van je Machine, bijvoorbeeld waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen toelichting. Hij gebruikt bronnen uit het eigen gebied van de to-do en laat bronnen die privé zijn buiten beschouwing.

Nadat je iets hebt verstuurd, staat er kort waar de to-do naartoe is gegaan, zoals ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Een reactie die alleen belooft het werk te doen, zoals ‘Ik stuur het dinsdag’, houdt de to-do open: ‘Verstuurd. Opengehouden.’ Met **Openen** ga je ernaartoe. Zoeken vindt to-do's op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst to-do's die te laat zijn of uiterlijk morgen moeten gebeuren, daarna vragen van je Fleet, vervolgens vervolgacties van een bord en daarna de rest. Binnen elke groep staan de nieuwste eerst. Een to-do blijft op dezelfde plek terwijl je Machine hem voorbereidt en wanneer hij klaar is. Alleen de status verandert. In de andere open groepen staan to-do's die te laat zijn of uiterlijk morgen moeten gebeuren eerst, gevolgd door de rest, nieuwste eerst. De zijbalk houdt dezelfde volgorde aan.

Na wat binnenkort moet gebeuren, komen de to-do's die het belangrijkst zijn. To-do's die hun nut verliezen, staan onderaan. Je Machine bepaalt dit op basis van wat hij al weet: hoe belangrijk iets is, een belofte die je hebt gedaan, een deadline deze week, hoe goed je de mensen kent en of wachten het erger of minder relevant maakt. Je hoeft niets in te stellen en het kost geen extra AI.

Als je [doelen](dashboard.md) hebt ingeschakeld, komt een to-do die een van je doelen dichterbij brengt vóór andere to-do's die niet binnenkort af moeten zijn. Daaronder staan **Helpt:** en het doel.

**Lijkt gedaan** betekent dat je Machine een teken heeft gevonden dat het werk klaar is. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat het werk klaar is, sluit de to-do na een dag vanzelf, met **Ongedaan maken**. Zo niet, dan wacht hij tot je **Als gedaan markeren** kiest.

Als een bericht laat zien dat het werk al klaar was voordat de eerste melding gepland stond, sluit de to-do met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do waarvoor alleen een antwoord nodig is, sluit vanzelf zodra je Machine het antwoord leest dat je hebt verstuurd, bijvoorbeeld in Gmail of Slack. Alleen een emoji of een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example voor sam@acmecorp.example, staat dat duidelijk bij de to-do: ‘Dit is Sam Lee niet.’ De afzender wordt weergegeven met zijn eigen adres, nooit met de naam die hij heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon van wie je het adres al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, staat **Wacht op:** gevolgd door de stap. De to-do staat ingeklapt in **Wacht op anderen**, boven Komt later terug, tot een nieuw bericht hem weer naar voren haalt.

Hetzelfde geldt nadat je een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline zelf als die later vandaag is, of de volgende ochtend als de deadline al voorbij is. Er staat nog op wie hij wacht en de knop is **Schrijf een herinnering**: een korte concepttekst die je kunt nakijken en versturen. De eerdere samenvatting staat onder **Details**.

Open het gesprek via de bronregel van de to-do om zelf een herinnering te schrijven. Zodra die is verstuurd, gaat de to-do terug naar **Wacht op anderen** tot de volgende controle. Als jij degene was die nog moest antwoorden, kan de to-do naar **Gedaan** gaan zodra het antwoord de zaak afhandelt. Een antwoord dat alleen belooft het werk te doen, houdt de to-do open.

Als een to-do gaat over een resultaat dat iemand anders moet leveren, zoals een ondertekend contract, staat dat onder **Details** bij **Klaar als**. Jouw deel versturen sluit de to-do niet af: hij wacht in **Wacht op anderen** tot een bericht het resultaat laat zien. Daarna sluit hij vanzelf, met het resultaat en **Ongedaan maken**. Als er niets binnenkomt tegen de tijd dat je die persoon moet aansporen, komt de to-do terug met **Schrijf een herinnering**. Vertel in de chat wat als klaar moet gelden als je dat wilt veranderen.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in het gesprek is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vermeldt wat hij heeft gecontroleerd. Als er iets afwijkt, iemand je akkoord heeft overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met een toelichting.

Als hun antwoord al bij een andere to-do staat, bijvoorbeeld een antwoord op hen, wordt in plaats daarvan de wachtende to-do gesloten. Die verwijst naar de andere to-do en bevat **Ongedaan maken**, zodat één antwoord maar één to-do oplevert.

Als het resultaat op een openbare webpagina komt die in de berichten wordt genoemd, zoals een artikel waarin jij wordt genoemd, leest je Machine die pagina op het moment dat hij die persoon moet aansporen. Als het resultaat erop staat en dat nog niet zo was toen de to-do ging wachten, controleert hij het op dezelfde manier voordat hij de to-do sluit. Hij leest de pagina alleen, zoals elke bezoeker, en verstuurt nooit iets.

Als het resultaat niet op de pagina staat en de deadline nog niet voorbij is, leest hij de pagina de volgende ochtend nog een keer. Anders komt de to-do terug zoals eerder, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waarop een week niets nieuws is gebeurd, verhuist van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je na een paar dagen terugkomt. Niets nieuws betekent dat er geen nieuw bericht is en dat jij er niets aan hebt gedaan, zoals een chatbericht, bewerking of snooze. Alleen openen telt niet.

Dringende to-do's, to-do's die binnenkort af moeten zijn en to-do's waarvan iets wordt verstuurd, blijven in Voor jou staan. Dat geldt ook voor belangrijke to-do's, to-do's die erger worden als je wacht, to-do's die je hebt beloofd en to-do's die een doel helpen, tenzij ze hun nut verliezen. Met **Alles afwijzen** markeer je in één keer alle to-do's in Ouder als niet nodig, na één bevestiging. **Niet nodig** doet dat één voor één, met **Ongedaan maken**. Iets nieuws bij een to-do zet hem terug in Voor jou.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem, met **Ongedaan maken**. **Houden** houdt hem open en de vraag wordt niet opnieuw gesteld. Als er nog een week geen antwoord komt, wordt de to-do ingeklapt in Komt later terug. Het aantal op het appicoon en in het ochtendoverzicht telt hem dan niet meer mee. Openen, een chatbericht, bewerking, snooze of nieuw bericht brengt hem terug.

Een project waar al een week niets gebeurt en geen open to-do's heeft, kan één keer per week een to-do met één specifieke volgende stap krijgen, maximaal drie per week. Bekijk [Projecten](projects.md).

Als je niets nodig hebt, doet je Machine een dutje en is je lijst leeg. Terwijl hij controleert, wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk geef je alle to-do's weer of alleen één soort. Op je telefoon en computer staat dezelfde keuze. Als Werk of Privé is geselecteerd, ga je met **Alles tonen** terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, is niet Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook meteen naar de andere weergave: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De bovenste regel van de lijst vermeldt de titel van je laatste ochtend- of avondoverzicht en wat erin is geteld, bijvoorbeeld **Avondoverzicht van gisteren** · 12 afgerond, 3 open. Tik erop om dat overzicht opnieuw te lezen. Met **Kopiëren** plak je het ergens anders. Zodra je het opent of op de **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Als er bovenaan meer dan drie extra items tegelijk staan, zoals het overzicht, installatiestappen, een mijlpaal, een aanbieding of Net gedaan, worden ze samengevouwen in één regel met hun namen, met wat je het meest nodig hebt eerst. Tik op een naam om dat item te openen, of op **Alle** met het aantal om ze allemaal te openen, ook items waarvan de naam niet past. Bij drie of minder blijven ze staan zoals ze zijn. Een gebruikslimiet, **Wacht op jou** en andere meldingen worden nooit samengevouwen.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat er vandaag is gedaan en wat nog openstaat, voor Werk en Privé, of alleen voor de weergave die je hebt geselecteerd.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Bekijk [de to-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen die hij mag lezen en waaruit hij mag versturen, verhuizen mee. Met **Ongedaan maken** op de melding verplaats je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waaruit hij is ontstaan daar staan, verhuist hij vanzelf naar dat gebied en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en gebeurt er niets tot je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, verhuist vanzelf zodra hij weet waar hij thuishoort. Tot die tijd staat hij niet onder Werk of Privé en blijft hij privé.

Een to-do kan de berichten lezen waaruit hij is ontstaan. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gemarkeerd, geldt als Privé. Mail voor een ander bedrijf van jou hoort bij de to-do's van dat bedrijf. Een to-do over je eigen leven, zoals familie die naar je werkadres schrijft, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of aangemaakt, blijft altijd staan waar je hem hebt gezet. Werk of Privé bepaalt waar een to-do verschijnt en met wie hij wordt gedeeld, niet waar hij antwoordt: een antwoord gaat altijd naar het gesprek zelf, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij verschijnt nooit in een Werk-Fleet of Team-Graph.

Als er twee of meer to-do's op je wachten, loopt **Doorlopen** in de kop van Voor jou ze één voor één langs, in de volgorde van de lijst, met elk volledig concept en de knoppen **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snooze**, **Niet nodig** en **Overslaan**. Op een telefoon staan Snooze en Niet nodig onder **⋯**.

Met Gedaan en Niet nodig sluit je de to-do af en ga je verder, met Ongedaan maken. Op een computer start `O` de reeks, verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als gedaan, snoozet `S` hem, markeert `N` hem als niet nodig, slaat `→` hem over, gaat `←` terug naar een overgeslagen to-do, maakt `Z` de laatste actie ongedaan en stopt Esc. Bij elke knop staat de bijbehorende toets. De knop vermeldt hoe lang de actie in jouw tempo duurt, zoals ‘2 min’. Er wordt niets verstuurd voordat je akkoord geeft.

Met **Wijzigingen vragen** verschijnt er een invoerveld in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. Daarna staat bij de to-do **Bezig met herschrijven…** en je tekst. Met Enter ga je verder terwijl de tekst wordt herschreven. Als het nieuwe concept klaar is, verschijnt het aan het einde van de reeks, met de aanduiding **Nieuw concept**.

Als er onder het invoerveld een bewerking wordt voorgesteld, tik erop om die wijziging meteen aan te vragen.

Een to-do waarin je iets wordt gevraagd, staat ook in de reeks: met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, komen erbij zodra ze klaar zijn. Aan het einde staat hoeveel er zijn verstuurd of gesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten in WhatsApp, Telegram en Signal komen binnen in ongeveer 15 seconden. Hij controleert wat er is binnengekomen zodra er 40 berichten wachten of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen gaan mee met de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 tegelijk gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat ‘'s Nachts gepauzeerd, haalt achterstand om 06:30 in’. Als je 's nachts in de app klikt, typt of scrolt, in de chat schrijft of op een to-do tikt, worden de controles zoals gewoonlijk hervat tot je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om hem te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, tik je bovenaan op **Gecontroleerd 10:03**. Je ziet dan wat er bij de laatste controle is gelezen en wat eruit is gekomen, met **Nu checken**. Op die plek staat ook wanneer een controle loopt, is mislukt of te laat is. Je kunt er ook naar vragen in de chat.

LinkedIn, X en Salesflare volgen hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's een regel met wat er is gevonden, uit elke bron die is gelezen, bijvoorbeeld ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. De regel gaat alleen over die controle: to-do's die al op je lijst stonden, blijven staan zoals ze zijn. Als een nieuwe to-do op een beter moment wacht, zoals je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do uitgesteld tot morgen 08:30’.

Tik op de regel om alle e-mailthreads, chats en meldingen te zien, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden en de nieuwe to-do of waarom er niets nodig was, zoals ‘Alleen in cc, een teamgenoot antwoordt’ of ‘Meeting staat al gepland voor donderdag’. Bij een thread staat geen reden als de controle alleen een vage reden opleverde. Tik op een bericht om het te lezen, met de berichten eromheen.

De eerste 10 worden weergegeven. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer weergegeven. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou telt mee. Je eigen antwoorden worden gelezen voor context en beloftes, maar gelden niet als nieuwe mail. E-mails van The Machine aan jou, zoals je ochtendoverzicht of een melding over een probleem, worden nooit gelezen of weergegeven. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snooze** ernaast. Bekijk [Doe het](do-it.md) en [Snooze](snooze.md).

Bij **Nakijken en versturen** laat de regel **Aan** zien waar een chatbericht naartoe gaat. Bij een groep staat dat er eerst bij, met de naam en het aantal leden, zoals ‘WhatsApp-groep · Team · 5 personen’. Bij een Slack-thread in een kanaal staat het kanaal onder **Waar**. Bij een privéchat staat de persoon.

Als een to-do is gekoppeld aan een e-mailgesprek in de [Inbox](inbox.md), wordt het gesprek als gedaan gemarkeerd wanneer je de laatste openstaande to-do afrondt. Als je de to-do heropent, wordt het gesprek ook weer geopend. Een chat blijft in de Inbox staan tot je de chat zelf als gedaan markeert. Een to-do snoozen snoozet het gesprek nooit.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe iets moet worden gedaan of, zodra een concept klaarstaat, wat erin moet veranderen. Als je je tekst niet afmaakt, staat hij er nog wanneer je terugkomt. Met **Annuleren** gooi je hem weg.

Na **Wijzigingen opslaan** blijft de to-do op dezelfde plek staan en zie je het huidige concept nog, vervaagd en open zoals je het hebt achtergelaten. Je verzoek staat op de plek waar je het hebt getypt, onder **Je wijziging wordt doorgevoerd…**. **Versturen** verschijnt opnieuw met het nieuwe concept, dat het oude vervangt. Als de wijziging mislukt, blijft het oude concept staan met een korte reden.

Onder een klaargezet concept kan **Andere aanpak** staan. Open het om het tweede concept te lezen of houd het bij het eerste. Bekijk [Doe het](do-it.md) om te zien hoe je het tweede concept gebruikt of een bewerking aanvraagt.

**Als gedaan markeren** betekent dat het is afgehandeld. Op een computer staat deze knop tussen de andere knoppen als ze op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept of bij een to-do waarin je iets wordt gevraagd. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis van het scherm om hem eerder te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld een antwoord in Gmail of Slack of een meeting bijgewoond? Tot een dag nadat je **Als gedaan markeren** hebt gekozen, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokken personen, of een meeting met hen die je hebt bijgewoond, op de accounts van de Werk- of Privé-kant. Dit wordt niet weergegeven bij de to-do. Het maakt deel uit van je [kennisexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Vertel in de **Chat** van een to-do als je wilt dat iets op een andere manier wordt gedaan. Het antwoord vermeldt alleen wat is gewijzigd, zoals een snooze en tot wanneer. Als iets niet kon worden gewijzigd, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: geef de to-do aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt ook iets vragen in de chat, zoals ‘Hernoem naar …’. Je titel blijft behouden.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van die persoon, maar niet bij je eigen antwoord. Daarna staat erbij wanneer de to-do is teruggekomen en wordt hij behandeld als nieuw. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens die op de rekening staan. Rekeningen die automatisch worden betaald, zoals een automatische incasso of een opgeslagen betaalkaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender dat je betaling is ontvangen, sluit de to-do vanzelf. Met **Ongedaan maken** zet je hem een dag lang terug.

Een to-do die maar tot een bepaald tijdstip relevant was, zoals een bevestiging vóór een meeting, sluit vanzelf na dat tijdstip. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet meer nodig’. Met **Ongedaan maken** zet je hem een dag lang terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokken personen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is afgehandeld, bijvoorbeeld omdat iemand erom was gevraagd en ja heeft gezegd, sluit de to-do vanzelf. Met **Ongedaan maken** zet je hem een dag lang terug.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat het concept is gemaakt, houdt **Versturen** het tegen: ‘Niet verstuurd: nieuw bericht in de thread’. Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan wijzigt, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een boeking is geannuleerd, past The Machine zijn to-do's zelf aan. Een to-do die nog relevant is, volgt het nieuwe plan. Een to-do waarvoor niets meer hoeft te gebeuren, wordt verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met de reden. Met **Ongedaan maken** zet je hem een dag lang terug.

Bij je eerste to-do's staat een korte tip met de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en de uitleg dat er niets wordt verstuurd tot je op **Versturen** drukt. De tip verdwijnt voorgoed zodra je de knop gebruikt of op × drukt.

Op je eerste dag heet de bovenkant van To-do's je welkom en staat erbij wie al het langst op je antwoord wacht. Die reactie wordt als eerste opgesteld, zodat hij klaarstaat wanneer je begint.

Elke to-do begint met de titel. Op de regel eronder staat op wie hij betrekking heeft, de organisatie als het daarover gaat (nooit alleen omdat iemand er werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in Graph te openen.

Bij een naam en organisatie staat de foto of het logo als Graph die heeft, en anders de initialen. Bij een logo dat op klein formaat niet goed leesbaar is, zoals witte tekst op een transparante achtergrond of een breed woordmerk, worden ook de initialen getoond.

Soms staat er een rustige melding met wat niet bekend is, zoals ‘Laatste contact was 12 dagen geleden via e-mail; sindsdien niets’. Die verschijnt als het laatste contact met iemand lang geleden was of onbeantwoord bleef. Ook niet-gekoppelde kanalen, zoals WhatsApp, worden vermeld. Je Machine zegt wat hij niet weet in plaats van iets te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, open je met **Koppelen** ernaast die koppeling.

De titel vertelt wat er moet gebeuren en verandert alleen als dat nodig is. Een afgeronde to-do houdt zijn titel, met daaronder hoe hij is afgerond, zoals ‘Gedaan: Sam heeft dinsdag ondertekend’.

Boven het concept staat een lichte regel met het bericht waar het uit voortkomt, met het logo van die dienst. Tik erop om het gesprek in hetzelfde venster als de Inbox te openen: een chat waarop je kunt antwoorden als chat zelf, met een invoerveld, of een e-mail als thread met **Antwoorden** eronder. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of het om een Slack-antwoord of een e-mail gaat.

Als het concept voortkomt uit wat iemand ergens anders heeft gezegd, zoals een suggestie van een teamgenoot in Slack, staat dat op een regel, bijvoorbeeld ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. De regel verdwijnt als een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, van oud naar nieuw: de berichten vóór het bericht waarop de to-do betrekking heeft en de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, net als in de app.

De berichten bij de to-do zijn gemarkeerd met ‘Deze to-do’ en staan open, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. De rest van een e-mailthread wordt erboven en eronder ingeklapt weergegeven. Met **Terug naar de to-do**, herkenbaar aan een terugpijl in het menu **⋮**, sluit je het bericht en ga je terug naar de to-do.

Gebruik in een e-mail- of WhatsApp-gesprek de paperclip, plak een schermafbeelding in je antwoord of sleep bestanden naar het gesprek. Bekijk [Inbox](inbox.md#open-and-reply).

Als het gesprek in je Inbox staat, opent **Openen in Inbox** in het menu **⋮** het gesprek bij hetzelfde bericht. Gebruik de terugknop van je browser om terug te gaan naar de to-do.

Bij een e-mail met platte tekst worden oudere geciteerde berichten ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te zien. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erin scrollen terwijl de afbeeldingen nog worden geladen.

Bekijk [Inbox](inbox.md#open-and-reply) voor lange gesprekstitels, namen van afzenders en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, Graph, antwoorden van Ask of de laatste controle, met de aanduiding ‘Dit bericht’ (of ‘Nieuwe berichten’).

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android wordt de Gmail-app geopend als je die hebt.

Bij **Details** van een e-mail staat alleen informatie die niet in de koptekst staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets aan toe te voegen is, blijft dit leeg.

Bij een antwoord in een Slack-thread staat ook wat er vóór de thread is gezegd. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied (tik erop om ze te wijzigen), je laatste notitie en het resultaat van een codeeragent. De titel opent de chat. Een afgeronde to-do blijft kort; het oorspronkelijke bericht staat onder **Details**.

Bij een to-do met ‘Wacht op’ staat een link naar je laatste bericht aan die persoon, waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Er wordt niets verstuurd als je er een maakt. Als je **Werk** of **Privé** niet kiest, komt de to-do terecht waar hij thuishoort, op basis van wie en wat het betreft. Je Machine vindt ook de e-mail waarop de to-do een vervolg is, zelfs als die ouder is.

Sluit het venster voordat je de to-do toevoegt en je tekst en keuzes blijven bewaard voor de volgende keer, maar bestanden niet. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14.00’ of ‘over 2 uur’. Je kunt dit ook in je eigen taal doen. Het kalendericoon bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Bekijk [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel maximaal 5 personen of bedrijven waarop de to-do betrekking heeft.
- Berichticoon: voeg het bericht toe waarop de to-do betrekking heeft, zoals een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een schermafbeelding of sleep bestanden naar het formulier. Op een telefoon maakt de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en The Machine leest ze wanneer hij eraan werkt. Alleen bestanden zijn genoeg: hij vult de to-do in op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te zien.
