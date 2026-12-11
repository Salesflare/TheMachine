---
title: To-do's
area: cards
summary: Eén to-do voor elk ding dat je aandacht vraagt, klaar om door jou goedgekeurd te worden. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 22988daf81ab94ec
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als iets je aandacht vraagt. Eén to-do per kwestie, ongeacht hoeveel berichten erbij horen.

## Waar to-do's staan

Op de pagina **To-do's** staan ze bij elkaar:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een issue dat is verwerkt terwijl je weg was. De melding blijft maximaal een dag staan, tot je op **Begrepen** tikt. Je telefoon krijgt die melding ook.
- **Voor jou**: alles wat op jou wacht, met bovenaan wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (er staat een concept of resultaat klaar en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is je beslissing of antwoord nodig; als het werk niet verder kan of niet kan worden gebruikt zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat dat onder de titel), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, een regel dat je die alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt hem weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop geen antwoord is gekomen op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, nieuwste eerst, met het tijdstip waarop ze zijn afgerond, zoals ‘5 minuten geleden gedaan’. To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Na het versturen staat er kort waar de to-do naartoe is verplaatst, zoals ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot maandag.’ Een antwoord dat alleen belooft het werk te doen, zoals ‘Ik stuur het dinsdag’, laat de to-do openstaan: ‘Verstuurd. Open gehouden.’ Met **Openen** ga je naar de to-do. Met Zoeken vind je een to-do op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst de to-do's waarvan de deadline is verstreken of die uiterlijk morgen moeten gebeuren, daarna vragen van je Fleet, vervolgens opvolgingen van een bord en dan de rest. Binnen elke groep staan de nieuwste eerst. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en nadat hij is afgerond. Alleen de markering verandert. In de andere open groepen staan to-do's waarvan de deadline is verstreken of die uiterlijk morgen moeten gebeuren bovenaan, met de rest op volgorde van nieuw naar oud. De zijbalk gebruikt dezelfde volgorde.

**Lijkt gedaan** betekent dat je Machine ziet dat iets klaar is, zoals ‘PR #3451 samengevoegd’, maar dat het nog niet is afgesloten. Met **Heropenen** zet je het terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat iets klaar is, wordt de to-do na een dag vanzelf afgesloten, met **Ongedaan maken**. In andere gevallen blijft hij staan tot je op **Als gedaan markeren** tikt.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook vanzelf afgesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet af.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: ‘Dit is niet Sam Lee.’ De afzender wordt weergegeven met het eigen adres, nooit met de naam die diegene heeft opgegeven. Je Machine controleert zo'n bericht bij de persoon van wie je het adres al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, staat **Wacht op:** gevolgd door die stap. De to-do staat ingeklapt bij **Wacht op anderen**, boven Komt later terug, tot een nieuw bericht hem weer naar voren haalt. Dat gebeurt ook nadat je zelf een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline als die later vandaag is, of de volgende ochtend als de deadline al voorbij is. Er staat dan bij op wie hij nog wacht.

Als een to-do gaat over een resultaat dat iemand anders moet leveren, zoals een ondertekend contract, zie je dat bij **Details** onder **Klaar als**. Je eigen deel versturen sluit de to-do niet af. Hij blijft bij **Wacht op anderen** staan tot een bericht het resultaat laat zien. Daarna wordt hij vanzelf afgesloten met het resultaat en **Ongedaan maken**. Als er niets binnenkomt vóór het moment waarop je erachteraan moet gaan, komt de to-do terug met **Schrijf een korte herinnering** in de chat. Vertel in de chat wat er moet veranderen om iets als afgerond te beschouwen.

Voordat de to-do wordt afgesloten, vergelijkt je Machine het resultaat met wat in de bijbehorende thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. De to-do wordt alleen afgesloten als alles overeenkomt. Je Machine vertelt wat hij heeft gecontroleerd. Als iets afwijkt, ze je goedkeuring hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Als het antwoord al bij een andere to-do staat, bijvoorbeeld een antwoord aan die persoon, wordt de wachtende to-do afgesloten en verwijst hij naar die andere to-do. Je ziet **Ongedaan maken**, zodat één antwoord maar één to-do oplevert.

Als het resultaat te zien is op een openbare webpagina die in de berichten wordt genoemd, bijvoorbeeld een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Als het resultaat op de pagina staat en er nog niet stond toen de to-do begon te wachten, controleert je Machine het op dezelfde manier voordat hij de to-do afsluit. Hij leest alleen de pagina, zoals elke bezoeker, en verstuurt nooit iets.

Staat het resultaat nog niet op de pagina en is de deadline nog niet verstreken, dan leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals gebruikelijk, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**. Zo staan nieuwe to-do's bovenaan als je een paar dagen weg bent geweest. Niets nieuws betekent dat er geen nieuw bericht is en dat jij er niets mee hebt gedaan, zoals een chatbericht sturen, iets aanpassen of snoozen. Alleen de to-do bekijken telt niet mee.

Dringende to-do's, to-do's met een deadline op korte termijn en to-do's waarvan iets onderweg is, blijven bij Voor jou staan. Met **Alles afwijzen** markeer je alle to-do's bij Ouder na één bevestiging als niet nodig. Dat werkt net als **Niet nodig**, waarmee je ze één voor één afwijst, en je kunt het ongedaan maken met **Ongedaan maken**. Als er iets nieuws gebeurt met een to-do, komt hij weer bij Voor jou te staan.

Een to-do die een week lang niemand heeft aangeraakt, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem af. Je kunt dat ongedaan maken met **Ongedaan maken**. Met **Houden** houd je de to-do en vraagt hij het nooit meer. Als er nog een week geen antwoord komt, wordt de to-do ingeklapt bij Komt later terug en telt hij niet meer mee voor het aantal op het appicoon of het ochtendoverzicht. De to-do komt weer tevoorschijn als je hem opent, een chatbericht stuurt, iets aanpast, hem snoozet of als er een nieuw bericht binnenkomt.

Eén keer per week kan een project dat stil is gevallen en geen open to-do's heeft een to-do krijgen met één concrete volgende stap. Dat gebeurt maximaal drie keer per week. Zie [Projecten](projects.md).

Als niets je aandacht vraagt, wacht je Machine met een lege lijst. Tijdens een controle wordt hij weer actief en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk geef je aan of alle to-do's of maar één soort worden getoond. Op je telefoon en computer zie je dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en verschijnt alleen bij Alle.

Met de regel bovenaan de lijst schakel je ook direct naar de andere weergave. Tik bij **Alleen privé** op **Werk** of **Alles tonen**.

In de rij bovenaan de lijst staat de naam van je laatste ochtend- of avondoverzicht en wat erin is meegeteld, zoals **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om dat overzicht opnieuw te lezen. Met **Kopiëren** kun je het overal plakken. Zodra je het opent of op de **×** tikt, verschijnt het op al je apparaten tot het volgende overzicht.

Als er geen recent overzicht is, zie je **Vandaag tot nu toe**: wat er vandaag is gedaan en wat nog openstaat, voor Werk en Privé of alleen de weergave die je hebt geselecteerd.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of verwijder je het. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De toegang tot berichten om te lezen en te versturen verhuist mee. Met **Ongedaan maken** in de melding zet je de to-do terug.

Als een to-do je andere gebied nodig heeft om verder te kunnen en alle berichten waar hij vandaan komt daar staan, wordt hij vanzelf daarheen verplaatst en gaat hij verder. Anders zie je **Naar Werk verplaatsen** en wordt er niets verplaatst tot je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt vanzelf verplaatst zodra duidelijk is waar hij hoort. Tot die tijd hoort hij bij geen van beide en blijft hij privé.

Een to-do kan de berichten waar hij vandaan komt altijd lezen. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt aangemerkt, telt als Privé. Mail voor een ander bedrijf van jou komt bij de to-do's van dat bedrijf terecht. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat je via een privéaccount bereikt, zoals een klant via WhatsApp, een bestelling in je privémailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar je hem hebt neergezet. Werk of Privé bepaalt waar een to-do verschijnt en met wie hij wordt gedeeld, nooit waarvandaan hij antwoordt. Een antwoord gaat altijd naar de plek van het gesprek, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de mail is binnengekomen. Hij verschijnt nooit in een Werk-Fleet of Team-Graph.

Als er twee of meer to-do's op je wachten, kun je met **Doorlopen** in de kop van Voor jou de to-do's één voor één afwerken, in de volgorde van de lijst. Je ziet elk concept helemaal, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je de to-do als afgerond en ga je verder. Je kunt dit ongedaan maken. Op een computer verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als gedaan, snoozet `S` de to-do, slaat `→` hem over en stopt Esc. In de kop staat hoelang de to-do's duren op jouw tempo, bijvoorbeeld ‘ongeveer 2 min’.

Met **Wijzigingen vragen** komt er een tekstvak in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. Daarna staat er **Bezig met herschrijven…** bij de to-do, samen met je tekst. Met Enter ga je verder terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, komt de to-do aan het einde van de reeks terug, met de markering **Nieuw concept**.

Een to-do met een vraag aan jou staat ook in de reeks. Met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, worden toegevoegd zodra ze klaar zijn. Aan het einde zie je hoeveel to-do's zijn verstuurd of afgesloten en hoeveel nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen binnen ongeveer 15 seconden. Je Machine controleert nieuwe berichten zodra er 40 wachten of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts worden controles gepauzeerd, van 00:00 tot 06:30. Nieuwe berichten worden wel gelezen en bewaard, en om 06:30 samen gecontroleerd. Zo staan je to-do's klaar voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat ‘Nachtpauze, haalt om 06:30 berichten in’. Klik of typ in de app, scrol, schrijf in de chat of tik 's nachts op een to-do om de controles weer zoals gebruikelijk uit te voeren, tot je een uur weg bent geweest. Met **Nu checken** controleer je altijd meteen.

Met **Nu checken** leest je Machine alle bronnen meteen. Als er geen to-do's openstaan, tik je op de regel van je Machine om de controles te bekijken, met **Details** om Controles onder Koppelingen te openen. Als er wel to-do's openstaan, zie je de regel bovenaan op een computer. Die korte regel verschijnt alleen tijdens een controle of als een controle is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare houden hun eigen tempo aan.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat boven je to-do's wat er is gevonden, uit alle gelezen bronnen. Bijvoorbeeld ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. De melding gaat alleen over die controle. To-do's die al op je lijst stonden, blijven gewoon staan. Als een nieuwe to-do wacht op een beter moment, zoals je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do bewaard tot morgen 08:30’.

Tik op de regel om elke e-mailthread, chat en melding te bekijken, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden, en de bijbehorende to-do of waarom het niet nodig was, zoals ‘Alleen in cc, een teamgenoot antwoordt’ of ‘Meeting staat al gepland voor donderdag’. Een thread heeft geen reden als de controle alleen een vage reden gaf. Tik erop om het bericht te lezen, samen met de berichten eromheen.

De eerste 10 worden getoond. Tik eronder om de rest te bekijken. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, verschijnt maar één keer. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine zelf aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of vermeld. Berichten over facturering, je proefperiode of een uitnodiging worden wel gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Zie [Doe het](do-it.md) en [Snooze](snooze.md).

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: de manier waarop iets moet worden gedaan, of, zodra er een concept klaarstaat, wat daarin moet veranderen. Als je je tekst nog niet af hebt, blijft hij staan als je terugkomt. Met **Annuleren** verwijder je hem.

**Als gedaan markeren** betekent dat het is afgehandeld. Op een computer staat de knop bij de andere knoppen als die op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept of bij een to-do die iets aan je vraagt. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst. Je ziet **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis van het scherm om hem eerder te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld met een antwoord in Gmail of Slack of tijdens een meeting? Tot een dag nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de mensen van de to-do, of een meeting met hen die je hebt bijgewoond, op de accounts van de Werk- of Privékant. Je ziet de koppeling niet bij de to-do. Hij maakt deel uit van je [export van je kennis](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je hem.

Wil je dat de to-do op een andere manier wordt afgehandeld? Vertel dat in de **Chat**. In het antwoord staat alleen wat er is veranderd, zoals een snooze en tot wanneer. Als iets niet kon worden aangepast, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te controleren](ask-to-review.md).
- **Herhalen…**: de to-do [komt op vaste momenten terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel kiezen waarom: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de to-do een andere naam te geven. Je kunt het ook in de chat vragen, bijvoorbeeld ‘Noem het …’. De titel die je kiest, blijft staan.

Met **Heropenen** zet je een afgesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van die persoon, maar niet na je eigen antwoord. Je ziet dan wanneer de to-do is teruggekomen en hij wordt als nieuw gesorteerd. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betalingsgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals via automatische incasso of een opgeslagen kaart, worden geen to-do. Zodra een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender, wordt de to-do vanzelf afgesloten. Je kunt dat een dag lang ongedaan maken met **Ongedaan maken**.

Een to-do die maar tot een bepaalde tijd relevant was, zoals een bevestiging die vóór een meeting nodig is, wordt na dat tijdstip vanzelf afgesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet meer nodig’. Je kunt dat een dag lang ongedaan maken met **Ongedaan maken**.

Voordat een bericht of overdracht aan iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is afgehandeld, bijvoorbeeld omdat iemand is gevraagd en ja heeft gezegd, wordt de to-do vanzelf afgesloten. Je kunt dat een dag lang ongedaan maken met **Ongedaan maken**.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat je concept is gemaakt, houdt **Versturen** het tegen: ‘Niet verstuurd: nieuw bericht in de thread’. Bij de to-do staat dat bericht, met **Lezen** en **Opnieuw voor dit bericht**. Druk nog een keer op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een boeking is geannuleerd, werkt The Machine de to-do's zelf bij. Een to-do die nog nodig is, volgt het nieuwe plan. Een to-do waarvoor niets meer hoeft te gebeuren, wordt verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met uitleg. Je kunt dit een dag lang ongedaan maken met **Ongedaan maken**.

Bij je eerste to-do's zie je een korte uitleg over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en dat er niets wordt verstuurd voordat je op **Versturen** drukt. De uitleg verdwijnt definitief zodra je de bijbehorende knop gebruikt of op × drukt.

Op je eerste dag heet de bovenkant van To-do's je welkom en staat erbij wie het langst op je antwoord wacht. Die reactie wordt als eerste opgesteld, zodat hij klaarstaat als je begint.

Elke to-do begint met een titel. De regel eronder vermeldt om wie het gaat, de organisatie als die relevant is (niet alleen omdat iemand daar werkt), het project, Werk of Privé en wanneer het bericht is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam of organisatie zie je de foto of het logo als die in de Graph beschikbaar is, anders de initialen. Een logo dat op dat formaat moeilijk leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, wordt ook als initiaal weergegeven.

Soms staat er een korte, grijze regel met wat er niet bekend is, zoals ‘Laatste contact 12 dagen geleden via e-mail; sindsdien niets’. Die verschijnt als het laatste contact met iemand lang geleden was of nog onbeantwoord is. Ook kan erin staan welke kanalen niet zijn gekoppeld, zoals WhatsApp. Je Machine vertelt wat hij niet weet in plaats van iets te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

Een titel beschrijft wat er moet gebeuren en verandert alleen als dat ook verandert. Een afgeronde to-do houdt zijn titel, met daaronder hoe hij is afgerond, zoals ‘Gedaan: Sam heeft het dinsdag ondertekend’.

Boven het concept staat een lichtgrijze regel met het bericht waar het concept vandaan komt en het logo van die dienst. Tik erop om het gesprek in hetzelfde venster als Inbox te openen. Een chat opent als chat, zodat je daarin kunt antwoorden. De berichtenbox staat er direct bij. Een e-mail opent als thread met **Antwoorden** eronder. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of je antwoord naar Slack of per e-mail gaat.

Als het concept is gebaseerd op iemands bijdrage ergens anders, bijvoorbeeld een suggestie van een teamgenoot in Slack, staat dat erbij, zoals ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. Het verdwijnt zodra een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt weergegeven als één gesprek, van oud naar nieuw: eerst de berichten van vóór het bericht waar de to-do over gaat, daarna de antwoorden. In WhatsApp, Telegram of Signal staan je eigen berichten rechts, net als in de app.

De berichten die bij de to-do horen, zijn gemarkeerd met ‘Deze to-do’ en staan open in de weergave, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. De rest van een e-mailthread wordt erboven en eronder ingeklapt weergegeven. Met **Terug naar de to-do**, herkenbaar aan een terugpijl in het menu **⋮**, sluit je het bericht en ga je terug naar de to-do.

Staat het gesprek in Inbox, dan opent **Openen in Inbox** in het menu **⋮** het gesprek daar bij hetzelfde bericht. Gebruik de terugknop van je browser om terug te gaan naar de to-do.

In een e-mail zonder opmaak worden oudere geciteerde berichten ingeklapt achter **•••**, zoals in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle. Het is gemarkeerd met ‘Dit bericht’ of ‘Nieuwe berichten’.

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android opent de Gmail-app als je die hebt.

Bij **Details** van een e-mail staat alleen wat niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets toe te voegen is, zie je geen Details.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Bij **Details** staan de naam, het project en het gebied (tik erop om iets te wijzigen), je laatste notitie en het resultaat van een codeeragent. De titel opent de chat. Een afgeronde to-do blijft compact. Het bericht waar hij vandaan komt, staat onder **Details**.

Bij een to-do met ‘Wacht op’ staat een link naar je laatste bericht aan die persoon, het bericht waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Als je er een maakt, wordt er niets verstuurd. Als je geen **Werk** of **Privé** kiest, komt de to-do terecht waar hij hoort, afhankelijk van om wie of wat het gaat. Je Machine zoekt ook de e-mail waarop de to-do een vervolg is, zelfs als die ouder is.

Als je de to-do sluit voordat je hem toevoegt, staan je tekst en keuzes er de volgende keer nog. Bestanden blijven niet staan. Met **Weggooien** in de melding verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14:00’ of ‘over 2 uur’. Dat kan ook in je eigen taal. Het kalendericoon bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt op vaste momenten terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de mensen of bedrijven waar de to-do over gaat, maximaal 5.
- Berichtenicoon: voeg het bericht toe waar de to-do over gaat. Dat kan een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht zijn dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon maakt de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en je Machine leest ze wanneer hij ermee aan de slag gaat. Alleen bestanden zijn genoeg: je Machine vult de to-do in op basis van een PDF of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te zien.
