---
title: To-do's
area: cards
summary: Eén to-do voor alles wat aandacht van je vraagt, klaar voor jouw akkoord. Lees wat de onderdelen van een to-do betekenen.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 2a58ce1b061025be
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per kwestie, hoeveel berichten er ook bij horen.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan zie je de laatste stap die je hebt bevestigd, zoals een formulier of een melding, die is afgehandeld terwijl je weg was. Hij blijft er maximaal een dag staan, tot je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles wat op jou wacht, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar; met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (je moet eerst een beslissing nemen of antwoord geven; als het werk niet verder kan of niet kan worden gebruikt zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat er onder de titel wat dat is), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, dat je de to-do alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt hem weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws bij is gekomen (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij iemand anders aan zet is (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waar geen antwoord op **Nog nodig?** op is gekomen (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Lees meer bij [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het tijdstip waarop ze zijn afgerond, zoals ‘5 minuten geleden gedaan’. To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Na het versturen staat er kort waar de to-do naartoe is gegaan, zoals ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Als je antwoord alleen belooft dat het werk wordt gedaan, zoals ‘Ik stuur het dinsdag’, blijft de to-do open: ‘Verstuurd. Open gelaten.’ Met **Openen** ga je naar de to-do. Zoek naar een to-do op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst verlopen to-do's en to-do's met een deadline uiterlijk morgen, daarna vragen uit je Fleet, dan vervolgacties van een bord en daarna de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij klaar is. Alleen de markering verandert. In de andere open groepen staan verlopen to-do's en to-do's met een deadline uiterlijk morgen eerst, gevolgd door de rest, met de nieuwste bovenaan. De zijbalk houdt dezelfde volgorde aan.

Als [doelen](dashboard.md) zijn ingeschakeld, staan to-do's die een van je doelen vooruithelpen vóór andere to-do's zonder nabije deadline. Er staat dan **Helpt bij:** met het doel eronder.

**Lijkt gedaan** betekent dat je Machine een aanwijzing heeft gevonden dat het werk is afgerond. Zolang de to-do nog openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat iets is afgerond, wordt de to-do na een dag automatisch gesloten. Je kunt dat ongedaan maken met **Ongedaan maken**. Anders wacht de to-do op **Als gedaan markeren**.

Als een bericht laat zien dat het werk al is afgerond voordat de eerste geplande melding wordt verstuurd, sluit de to-do met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook automatisch gesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: ‘Dit is Sam Lee niet.’ De afzender wordt weergegeven met het eigen adres, nooit met de naam die diegene gebruikte. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, zoals een beoordeling of antwoord, staat **Wacht op:** met die stap. De to-do staat ingeklapt onder **Wacht op anderen**, boven Komt later terug, tot een nieuw bericht hem weer opent. Hetzelfde geldt nadat je zelf een vraag hebt teruggestuurd: de to-do komt terug op de ochtend vóór de deadline, op de deadline als die later vandaag valt of de volgende ochtend als de deadline is verstreken. Je ziet dan nog steeds op wie de to-do wacht.

Als de to-do gaat over een resultaat dat iemand anders moet leveren, zoals een ondertekend contract, staat dat bij **Details** onder **Klaar als**. Als je jouw deel verstuurt, sluit de to-do niet. Hij blijft onder **Wacht op anderen** staan tot een bericht het resultaat laat zien. Daarna sluit hij automatisch, met het resultaat en **Ongedaan maken**. Als er niets binnenkomt vóór het moment waarop je erachteraan moet gaan, komt de to-do terug met **Schrijf een korte herinnering** in de chat. Vertel de chat wat als afgerond moet gelden als je dat wilt aanpassen.

Voordat de to-do sluit, controleert je Machine het resultaat aan de hand van wat in de conversatie is afgesproken, zoals de prijs, tekst of link die je hebt gestuurd. De to-do sluit alleen als die overeenkomen, en je ziet wat er is gecontroleerd. Als er iets afwijkt, ze je akkoord hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met een toelichting.

Als het antwoord al bij een andere to-do staat, bijvoorbeeld bij een antwoord op een bericht aan hen, wordt de wachtende to-do gesloten en verwijst die naar het antwoord, met **Ongedaan maken**. Zo leidt één antwoord tot één to-do.

Als het resultaat zichtbaar wordt op een openbare webpagina die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Als het resultaat op de pagina staat en er nog niet stond toen de to-do erop begon te wachten, wordt het op dezelfde manier gecontroleerd voordat de to-do sluit. Je Machine leest de pagina alleen, net als elke andere bezoeker, en verstuurt nooit iets.

Als het resultaat niet op de pagina staat en de deadline nog niet is verstreken, leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waar een week niets nieuws bij is gekomen, wordt verplaatst van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je een paar dagen weg bent geweest. Niets nieuws betekent dat er geen nieuw bericht bij is gekomen en dat jij er niets mee hebt gedaan, zoals een chatbericht sturen, iets bewerken of snoozen. Alleen de to-do bekijken telt niet.

Dringende to-do's, to-do's met een nabije deadline en to-do's die onderweg zijn om verstuurd te worden, blijven onder Voor jou staan. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's onder Ouder als niet nodig. Dat kan ook één voor één met **Niet nodig**. Je kunt dit ongedaan maken met **Ongedaan maken**. Als er iets nieuws gebeurt bij een to-do, komt die terug onder Voor jou.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je de to-do. Je kunt dat ongedaan maken met **Ongedaan maken**. Met **Houden** blijft de to-do staan en wordt het nooit meer gevraagd. Als er nog een week geen antwoord komt, wordt de to-do ingeklapt onder Komt later terug. Hij telt dan niet meer mee voor het aantal op het appicoon en het ochtendoverzicht. Als je de to-do opent, een chatbericht stuurt, hem bewerkt of snoozet, of als er een nieuw bericht bijkomt, komt hij terug.

Eén keer per week kan een project waar het stil is geworden en geen open to-do's meer heeft, een to-do met één duidelijke volgende stap krijgen. Dat gebeurt maximaal drie keer per week. Lees meer bij [Projecten](projects.md).

Als er niets is wat je aandacht nodig heeft, gaat je Machine slapen en blijft je lijst leeg. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen één soort. Op je telefoon en computer staat dezelfde keuze. Als Werk of Privé is geselecteerd, ga je met **Alles tonen** terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, valt niet onder Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook meteen naar de andere weergave: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De rij bovenaan de lijst vermeldt je laatste ochtend- of avondoverzicht en wat daarin is meegeteld, zoals **Avondoverzicht van gisteren** · 12 afgerond, 3 open. Tik erop om dat overzicht opnieuw te lezen. Met **Kopiëren** plak je het ergens anders. Zodra je het overzicht opent of op **×** tikt, staat het op al je apparaten tot het volgende overzicht.

Als er geen recent overzicht is, zie je **Vandaag tot nu toe**: wat er vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de weergave die je hebt gekozen.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Lees meer bij [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen waaruit hij kan lezen en waarnaar hij kan versturen, veranderen mee. Met **Ongedaan maken** in de melding verplaats je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waar de to-do vandaan komt daar staan, wordt hij automatisch daarheen verplaatst en gaat hij verder. Anders zie je **Naar Werk verplaatsen** en wordt er niets verplaatst tot je erop tikt. Een to-do die je toevoegt zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra je Machine weet waar hij thuishoort. Tot die tijd hoort de to-do niet bij Werk of Privé en blijft hij privé.

Een to-do kan altijd de berichten lezen waar hij vandaan komt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gemarkeerd, geldt als Privé. Mail voor een ander bedrijf van jou hoort bij de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, valt vanaf het begin onder Privé.

Werk dat je via een privéaccount bereikt, zoals een klant op WhatsApp, een bestelling in je privémailbox of een [belofte](promises.md) over werk, valt vanaf het begin onder Werk.

Een to-do die je zelf hebt verplaatst of ingedeeld, blijft altijd staan waar je hem hebt neergezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie hij wordt gedeeld, nooit waar hij op antwoorden reageert. Een antwoord gaat altijd naar de plek van de conversatie, ook na een verplaatsing, tenzij je een andere manier kiest.

Op een privé-to-do antwoord je nog steeds vanaf het werkadres waarop de mail is binnengekomen. De to-do wordt nooit weergegeven in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's op je wachten, kun je met **Doorlopen** bovenaan Voor jou één voor één door de lijst gaan, in de volgorde waarin ze staan. Je ziet elk concept helemaal, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je de to-do als afgerond en ga je verder. Je kunt dit ongedaan maken met Ongedaan maken. Op een computer verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als afgerond, snoozet `S` hem, slaat `→` hem over en stopt Esc. Bovenaan staat hoelang de lijst duurt in jouw tempo, zoals ‘ongeveer 2 min’.

Met **Wijzigingen vragen** verschijnt er een invoerveld in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. De to-do toont daarna **Bezig met herschrijven…** met je tekst. Met Enter ga je verder terwijl de tekst wordt herschreven. Als het nieuwe concept klaar is, verschijnt het aan het einde van de reeks met de markering **Nieuw concept**.

Een to-do met een vraag aan jou staat ook in de reeks: met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, komen erbij zodra ze klaar zijn. Aan het einde zie je hoeveel er zijn verstuurd of gesloten en hoeveel nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen binnen ongeveer 15 seconden. Je Machine controleert de binnengekomen berichten zodra er 40 klaarstaan of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden bij de volgende controle meegenomen, binnen een uur.

's Nachts staan controles stil, van 00:00 tot 06:30. Nieuwe berichten worden nog steeds gelezen en bewaard, en om 06:30 samen gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat ‘Onderbroken voor de nacht, haalt de achterstand om 06:30 in’. Klik, typ of scroll je in de app, schrijf je in de chat of tik je 's nachts op een to-do, dan lopen de controles weer zoals gewoonlijk tot je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** leest je Machine meteen alle bronnen. Als er niets openstaat, tik je op de regel van je Machine om hem te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, staat de regel bovenaan op een computer. De korte melding staat er alleen als een controle wordt uitgevoerd, is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare hebben hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's wat je Machine heeft gevonden in alle gelezen bronnen, zoals ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. De melding gaat alleen over die controle. To-do's die al op je lijst staan, blijven staan. Als een nieuwe to-do wordt uitgesteld tot een beter moment, zoals je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do uitgesteld tot morgen 08:30’.

Tik op de melding om alle e-mailthreads, chats en meldingen te bekijken, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden, en de to-do die erbij hoort of waarom het niets nodig had, zoals ‘Alleen in cc, een teamgenoot antwoordt’ of ‘Meeting staat al gepland voor donderdag’. Bij een thread staat geen reden als de controle alleen een vage reden opleverde. Tik op een bericht om het te lezen, met de omringende conversatie erbij.

De eerste 10 resultaten worden weergegeven. Tik eronder om de rest te bekijken. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat bevat. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer weergegeven. De melding blijft 12 uur na de controle staan.

Alleen mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar gelden niet als nieuwe mail. E-mails van The Machine aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Lees meer bij [Doe het](do-it.md) en [Snoozen](snooze.md).

Als een to-do is gekoppeld aan een gesprek in [Inbox](inbox.md), wordt het gesprek ook gesnoozed als je de to-do snoozet. Als je de laatste openstaande to-do afrondt, wordt het gesprek ook als afgerond gemarkeerd. Als je de to-do heropent of het snoozen ongedaan maakt, komt het gesprek terug.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe je het wilt laten doen of, zodra er een concept klaarstaat, wat je daarin wilt aanpassen. Als je het veld niet helemaal invult, staat je tekst er nog als je terugkomt. Met **Annuleren** verwijder je de tekst.

Met **Als gedaan markeren** geef je aan dat iets is afgehandeld. Op een computer staat de knop tussen de andere knoppen als ze op één regel passen. Op een telefoon is hij direct zichtbaar bij een klaargezette to-do zonder concept of bij een to-do met een vraag. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst en je ziet **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis van het scherm om hem sneller te sluiten. De wijziging blijft behouden.

Heb je het ergens anders gedaan, bijvoorbeeld met een antwoord in Gmail of Slack of tijdens een meeting? Tot een dag nadat je **Als gedaan markeren** hebt gekozen, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokken personen, of een meeting met hen waar je bij was, via de accounts voor Werk of Privé. Dit wordt niet bij de to-do weergegeven. Het hoort bij je [kennisexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Vertel het in de **Chat** als je wilt dat het op een andere manier wordt afgehandeld. Je Machine vermeldt alleen wat er is veranderd, zoals een snooze en hoelang die duurt. Als iets niet kon worden aangepast, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt regelmatig terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel aangeven waarom: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt dit ook in de chat vragen, bijvoorbeeld met ‘Noem het …’. De door jou gekozen titel blijft staan.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, bijvoorbeeld als iemand je een nieuw bericht stuurt, maar niet als jij zelf antwoordt. Je ziet dan wanneer de to-do is teruggekomen en hij wordt weergegeven alsof hij nieuw is. De chat gaat verder waar je gebleven was, ook na een paar weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals via een automatische incasso of een opgeslagen kaart, niet. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender dat je betaling is ontvangen, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Een to-do die maar tot een bepaald moment relevant was, zoals een bevestiging vóór een meeting, wordt na dat moment automatisch gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet meer nodig’. Met **Ongedaan maken** zet je hem een dag lang terug.

Voordat een bericht of overdracht aan iemand als klaargezet wordt weergegeven, controleert je Machine je recente chats met de betrokken personen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is afgehandeld, bijvoorbeeld omdat iemand ernaar is gevraagd en ja heeft gezegd, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Als iemand anders in dezelfde conversatie heeft geschreven nadat je concept is gemaakt, houdt **Versturen** het tegen: ‘Niet verstuurd: nieuw bericht in de thread’. Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuw bericht het plan verandert, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een boeking is vervallen, werkt The Machine de to-do's zelf bij. Een to-do die nog relevant is, volgt het nieuwe plan. Een to-do waarvoor niets meer hoeft te gebeuren, wordt verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met een toelichting. Met **Ongedaan maken** zet je hem een dag lang terug.

Bij je eerste to-do's zie je een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**. De tip vermeldt ook dat er niets wordt verstuurd totdat je op **Versturen** drukt. De tip verdwijnt definitief zodra je de knop gebruikt of op × drukt.

Op je eerste dag begroet de bovenkant van To-do's je en zie je wie het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat als je aankomt.

Elke to-do begint met de titel. De regel eronder vermeldt op wie de to-do betrekking heeft, de organisatie als die relevant is (niet alleen omdat iemand er werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam en organisatie wordt een foto of logo weergegeven als de Graph die heeft. Anders zie je de initialen. Als een logo op dat formaat niet goed leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, wordt ook de beginletter weergegeven.

Soms staat er een korte melding met onbekende informatie, zoals ‘Laatste contact 12 dagen geleden via e-mail; sindsdien niets’. Die verschijnt als het laatste contact met iemand lang geleden was of nog onbeantwoord is, en vermeldt kanalen die niet zijn gekoppeld, zoals WhatsApp. Je Machine geeft aan wat hij niet weet in plaats van te gokken.

Staat er een niet-gekoppeld kanaal bij, dan opent **Koppelen** ernaast die koppeling.

De titel beschrijft wat er moet gebeuren en verandert alleen als dat nodig is. Een afgeronde to-do houdt zijn titel, met daaronder hoe hij is afgerond, zoals ‘Gedaan: Sam heeft het dinsdag ondertekend’.

Boven het concept staat een vage regel met het bericht waar het concept vandaan komt, met het logo van de dienst. Tik erop om de conversatie in hetzelfde venster als Inbox te openen. Bij een chat kun je antwoorden in de chat zelf, met het tekstvak eronder. Bij een e-mail zie je de thread met **Antwoorden** eronder. Het logo bij het concept laat zien waar het naartoe gaat, zodat je meteen ziet of het een Slack-antwoord of een e-mail is.

Als het concept is gebaseerd op iemands bijdrage ergens anders, zoals een suggestie van een teamgenoot in Slack, staat dat op een regel, bijvoorbeeld ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. De regel verdwijnt wanneer een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één conversatie weergegeven, met de oudste berichten eerst: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je eigen berichten rechts, zoals in de app.

Berichten die bij de to-do horen, zijn gemarkeerd met ‘Deze to-do’ en worden geopend in de weergave, een chat of een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, laad je oudere berichten. Bij een e-mail wordt de rest van de thread erboven en eronder ingeklapt weergegeven. Met **Terug naar de to-do**, onder het pijltje terug in het menu **⋮**, sluit je het bericht en ga je terug naar de to-do.

Gebruik in een e-mail- of WhatsApp-conversatie de paperclip, plak een screenshot in je antwoord of sleep bestanden naar de conversatie. Lees meer bij [Inbox](inbox.md#open-and-reply).

Staat de conversatie in je Inbox, dan open je hem met **Openen in Inbox** in het menu **⋮** bij hetzelfde bericht. Met de knop Vorige in je browser ga je terug naar de to-do.

In een e-mail met platte tekst worden eerdere berichten die in de e-mail zijn geciteerd ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoor scrollen terwijl de afbeeldingen nog worden geladen.

Lees meer bij [Inbox](inbox.md#open-and-reply) over lange gesprekstitels, namen van afzenders en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit zoeken, de Graph, antwoorden van Ask of de laatste controle, gemarkeerd met ‘Dit bericht’ of ‘Nieuwe berichten’.

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android opent de e-mail in de Gmail-app als je die hebt.

Bij **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige cc-adressen, bcc of een ander antwoordadres. Als er niets toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Bij **Details** staan de naam, het project en het gebied (tik erop om ze te wijzigen), je laatste notitie en het resultaat van een codeeragent. Met de titel open je de chat. Een afgeronde to-do blijft beknopt. Het bericht waar hij vandaan komt, staat onder **Details**.

Bij een to-do met ‘Wacht op’ is je laatste bericht aan de ander gekoppeld, het bericht waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Als je een to-do maakt, wordt er niets verstuurd. Als je geen **Werk** of **Privé** kiest, komt de to-do terecht op de plek die past bij de persoon en het onderwerp. Je Machine zoekt ook de e-mail waar de to-do op volgt, zelfs als die ouder is.

Sluit de to-do voordat je hem toevoegt en je tekst en keuzes staan er de volgende keer nog. Bestanden blijven niet bewaard. Met **Weggooien** in de melding verwijder je de tekst en keuzes.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14:00’ of ‘over 2 uur’. Dat kan ook in je eigen taal. Het kalenderpictogram bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt regelmatig terug. Lees meer bij [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waar de to-do over gaat, maximaal 5.
- Berichtpictogram: voeg het bericht toe waar de to-do over gaat. Dat kan een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht zijn dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon maak je met de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (lees meer bij [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en The Machine leest ze als hij eraan werkt. Je kunt ook alleen bestanden toevoegen. Je Machine vult de to-do dan in aan de hand van een pdf of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op volledige grootte te bekijken.
