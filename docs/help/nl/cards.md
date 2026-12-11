---
title: To-do's
area: cards
summary: Eén to-do voor elk punt dat aandacht van je vraagt, klaar om door jou goed te keuren. Dit betekenen de verschillende onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: a2eab6dd955c0f8f
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per onderwerp, hoeveel berichten er ook bij horen.

## Waar to-do's staan

Op de pagina **To-do's** staan ze bij elkaar:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een probleem, en die is uitgevoerd terwijl je weg was. Hij blijft staan tot je op **Begrepen** tikt, maximaal een dag. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles wat op jou wacht, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar; met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is je beslissing of antwoord nodig; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat dat onder de titel), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapt staan hier to-do's waar een week lang niets nieuws mee is gebeurd (hieronder).
- **Wacht op anderen**: ingeklapt staan hier to-do's waarbij de volgende stap bij iemand anders ligt (hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop je geen antwoord gaf op **Nog nodig?** (hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Bekijk [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het tijdstip waarop ze zijn afgerond, bijvoorbeeld '5 minuten geleden gedaan'. To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Na het versturen staat er kort waar de to-do naartoe is verplaatst, bijvoorbeeld 'Verstuurd. Verplaatst naar Gedaan.' of 'Verstuurd. Verplaatst naar Later tot ma.'. Als een antwoord alleen belooft dat het werk wordt gedaan, zoals 'Ik stuur het dinsdag', blijft de to-do open: 'Verstuurd. Open gehouden.' Met **Openen** ga je naar de to-do. Je kunt op titel zoeken, of op de persoon naar wie hij is verstuurd, ook in Later en Gedaan.

Bij **Voor jou** staan eerst to-do's die te laat zijn of uiterlijk morgen moeten gebeuren, dan vragen van je Fleet, daarna vervolgacties van een bord en dan de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij klaar is. Alleen de markering verandert. In de andere open groepen staan eerst de to-do's die te laat zijn of uiterlijk morgen moeten gebeuren, gevolgd door de rest, met de nieuwste bovenaan. De zijbalk houdt dezelfde volgorde aan.

**Lijkt gedaan** betekent dat je Machine ziet dat iets klaar is, bijvoorbeeld 'PR #3451 samengevoegd', maar dat het nog niet is afgesloten. Met **Heropenen** zet je de to-do terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat iets klaar is, wordt de to-do na een dag automatisch afgesloten. Je kunt dat ongedaan maken met **Ongedaan maken**. Anders blijft hij wachten tot je hem **Als gedaan markeren** kiest.

Een to-do die je zelf al hebt afgehandeld, bijvoorbeeld met een antwoord in Gmail of Slack, wordt ook automatisch afgesloten. Een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet af.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, bijvoorbeeld sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: 'Dit is niet Sam Lee.' Je ziet die persoon onder het eigen e-mailadres, nooit onder de naam die de afzender heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een review of antwoord, staat **Wacht op:** met de volgende stap. De to-do staat ingeklapt onder **Wacht op anderen**, boven Komt later terug, tot een nieuw bericht hem weer naar voren haalt. Hetzelfde geldt nadat jij een vraag hebt teruggestuurd: de to-do komt terug op de ochtend vóór de deadline, op de deadline als die later die dag valt, of de volgende ochtend als de deadline al voorbij is. Er staat dan op wie hij nog wacht.

Als een to-do gaat over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, zie je onder **Details** het resultaat bij **Klaar als**. Als je jouw deel verstuurt, wordt de to-do niet afgesloten. Hij blijft onder **Wacht op anderen** staan tot een bericht het resultaat laat zien. Daarna wordt hij automatisch afgesloten met het resultaat en **Ongedaan maken**. Als er niets binnenkomt tegen de tijd dat je die persoon eraan moet herinneren, komt de to-do terug met **Schrijf een korte herinnering** in de chat. Wil je aanpassen wat als afgerond telt, vertel dat dan in de chat.

Voordat de to-do wordt afgesloten, controleert je Machine het resultaat aan de hand van wat er in de thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. De to-do wordt alleen afgesloten als die overeenkomen, en je ziet wat er is gecontroleerd. Als er iets afwijkt, ze je goedkeuring hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Als hun antwoord al bij een andere to-do staat, bijvoorbeeld als antwoord op een bericht van jou, wordt de wachtende to-do afgesloten en verwijst hij naar die andere to-do. Je kunt dit ongedaan maken met **Ongedaan maken**. Zo leidt één antwoord tot één to-do.

Als het resultaat zichtbaar wordt op een openbare webpagina die in de berichten wordt genoemd, bijvoorbeeld een artikel waarin je wordt vermeld, leest je Machine die pagina wanneer het tijd is om de ander eraan te herinneren. Als de pagina het resultaat toont en dat nog niet deed toen de to-do begon te wachten, wordt het resultaat op dezelfde manier gecontroleerd voordat de to-do wordt afgesloten. Je Machine leest alleen de pagina, zoals elke bezoeker dat zou doen, en verstuurt nooit iets.

Staat het resultaat niet op de pagina en is de deadline nog niet verstreken, dan leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met 'Gecontroleerd' of 'Kon niet openen' en de pagina in de chat.

Een to-do waar een week lang niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**. Zo staan nieuwe to-do's bovenaan als je een paar dagen weg bent geweest. Niets nieuws betekent: geen nieuw bericht en niets wat jij ermee hebt gedaan, zoals een chatbericht, wijziging of snooze. Alleen bekijken telt niet.

Dringende to-do's, to-do's die binnenkort moeten gebeuren en to-do's waarvan iets wordt verstuurd, blijven onder Voor jou staan. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's onder Ouder als niet nodig. **Niet nodig** doet dat één voor één. Je kunt dit ongedaan maken met **Ongedaan maken**. Als er iets nieuws met een to-do gebeurt, komt hij terug onder Voor jou.

Een to-do waar een week lang niemand iets mee heeft gedaan, vraagt één keer **Nog nodig?** Met **Niet nodig** sluit je hem af. Je kunt dat ongedaan maken met **Ongedaan maken**. Met **Houden** blijft de to-do staan en wordt dit nooit opnieuw gevraagd. Als je een week lang niet antwoordt, wordt de to-do ingeklapt onder Komt later terug. Het aantal op het appicoon en in het ochtendoverzicht telt hem dan niet meer mee. Als je hem opent, een chatbericht stuurt, iets wijzigt, snoozet of er een nieuw bericht binnenkomt, komt hij terug.

Een project waar een week lang niets gebeurt en geen openstaande punten heeft, kan één keer per week een to-do met één concrete volgende stap krijgen, maximaal drie per week. Bekijk [Projecten](projects.md).

Als niets je aandacht nodig heeft, doet je Machine een dutje en blijft de lijst leeg. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk kies je of je alle to-do's of alleen één soort ziet. Op je telefoon en computer geldt dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, bijvoorbeeld een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook rechtstreeks over naar de andere weergave. Tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De bovenste rij van de lijst toont de naam van je laatste ochtend- of avondoverzicht en wat erin is meegeteld, bijvoorbeeld **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om het overzicht opnieuw te lezen. Met **Kopiëren** kun je het overal plakken. Zodra je het opent of op de **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Is er geen recent overzicht, dan zie je **Vandaag tot nu toe**: wat er vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de weergave die je hebt gekozen.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Onder **Details** kun je met **Project** het project wijzigen of verwijderen. Bekijk [To-do's voor een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. Wat je Machine daar mag lezen en versturen, verandert mee. Met **Ongedaan maken** bij de melding verplaats je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waar hij vandaan komt daar staan, wordt hij automatisch verplaatst en gaat hij verder. Anders zie je **Naar Werk verplaatsen**. Er wordt niets verplaatst tot je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan altijd de berichten lezen waar hij vandaan komt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gemarkeerd, telt als Privé. Mail voor een ander bedrijf van jou komt bij de to-do's van dat bedrijf terecht. Een to-do over je privéleven, bijvoorbeeld familie die naar je werkadres schrijft, is vanaf het begin Privé.

Werk dat je op een persoonlijk account ontvangt, zoals een bericht van een klant via WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of neergezet, blijft altijd staan waar je hem hebt gezet. Werk of Privé bepaalt waar een to-do verschijnt en met wie hij wordt gedeeld, nooit waar hij op antwoordt. Een antwoord gaat altijd naar de plek van het gesprek, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's wachten, loopt **Doorlopen** in de kop van Voor jou ze één voor één af, in de volgorde van de lijst. Je ziet elk concept helemaal, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je een to-do als afgerond en ga je verder. Je kunt dit ongedaan maken. Op een computer verstuurt Enter wat er op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als afgerond, snoozet `S` hem, slaat `→` hem over en stopt Esc. In de kop staat hoelang het op jouw tempo duurt, bijvoorbeeld 'ongeveer 2 min'.

Met **Wijzigingen vragen** verschijnt er een invoerveld in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. De to-do toont daarna **Bezig met herschrijven…** met jouw woorden. Met Enter ga je verder terwijl de tekst wordt herschreven. Als het nieuwe concept klaar is, verschijnt het aan het einde van de reeks met de markering **Nieuw concept**.

Een to-do die je iets vraagt, staat ook in de reeks. Met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, worden toegevoegd zodra ze klaar zijn. Aan het einde zie je hoeveel er zijn verstuurd of afgesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten, dag en nacht, alle bronnen. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen in ongeveer 15 seconden. Er wordt gecontroleerd zodra er 40 berichten klaarstaan of het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, staan controles stil. Nieuwe berichten worden nog steeds gelezen en bewaard, en om 06:30 samen gecontroleerd. Zo zijn je to-do's klaar voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat: 'Pauzeert 's nachts, haalt de achterstand om 06:30 in'. Klik, typ of scroll je in de app, schrijf je in de chat of tik je 's nachts op een to-do, dan worden controles zoals gewoonlijk uitgevoerd tot je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** leest je Machine direct alle bronnen. Is er niets open, tik dan op de regel van je Machine om die te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, staat de regel bovenaan op een computer. Je ziet er alleen kort iets als er een controle bezig is of als die is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare volgen hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's een regel met wat er is gevonden in alle gelezen bronnen, bijvoorbeeld '13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's' of '· 2 nieuwe to-do's'. De regel gaat alleen over die controle. To-do's die al op je lijst staan, blijven staan zoals ze zijn. Als een nieuwe to-do wordt uitgesteld tot een beter moment, zoals je ochtendoverzicht, staat erbij tot wanneer: '1 to-do uitgesteld tot morgen 08:30'.

Tik op de regel om alle e-mailthreads, chats en meldingen te bekijken, met het pictogram van de bron. Je ziet wie het heeft geschreven, het onderwerp of de eerste woorden, en de nieuwe to-do of de reden waarom er niets nodig was, bijvoorbeeld 'Alleen in cc, een teamgenoot antwoordt' of 'Meeting staat al gepland voor donderdag'. Bij een thread staat geen reden als de controle alleen een algemene reden gaf. Tik erop om het bericht te lezen, samen met de berichten eromheen.

De eerste 10 worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat bevat. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle staan.

Alleen e-mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar gelden niet als nieuwe mail. E-mails van The Machine aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met daarnaast **Snoozen**. Bekijk [Doe het](do-it.md) en [Snooze](snooze.md).

Bij **Wijzigingen vragen** staat wat je kunt aanpassen: hoe je iets doet of, zodra een concept klaarstaat, wat je erin wilt wijzigen. Als je tekst onafgemaakt laat, staat die er nog als je terugkomt. Met **Annuleren** gooi je hem weg.

**Als gedaan markeren** betekent dat het is afgehandeld. Op een computer staat deze knop bij de andere knoppen als ze op één regel passen. Op een telefoon staat hij in beeld bij een klaargezette to-do zonder concept of bij een to-do die je iets vraagt. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen uit de lijst en je ziet de melding met **Ongedaan maken**. Veeg de melding weg of sleep hem met de muis uit beeld om hem eerder te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld met een antwoord in Gmail of Slack of tijdens een meeting? Gedurende een dag na **Als gedaan markeren** koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokken personen, of een meeting die je met hen hebt bijgewoond, op de accounts voor Werk of Privé. Dit wordt niet op de to-do getoond. Het maakt deel uit van je [export van je kennis](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je die koppeling.

Wil je dat het op een andere manier wordt afgehandeld, zeg dat dan in de **Chat** van de to-do. Het antwoord noemt alleen wat er is gewijzigd, bijvoorbeeld een snooze en tot wanneer. Als er iets niet kon worden aangepast, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om een review](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt dat ook in de chat vragen, bijvoorbeeld 'Hernoem dit naar …'. Je titel blijft staan.

Met **Heropenen** haal je een afgesloten to-do terug. Hij komt ook automatisch terug als er iets nieuws gebeurt, bijvoorbeeld als die persoon een nieuw bericht stuurt, maar niet bij je eigen antwoord. Je ziet dan wanneer hij is teruggekomen en hij wordt gesorteerd als nieuw. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, bijvoorbeeld via automatische incasso of een opgeslagen betaalkaart, niet. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender, wordt de to-do automatisch afgesloten. Je kunt hem een dag lang terughalen met **Ongedaan maken**.

Een to-do die alleen tot een bepaald tijdstip relevant was, bijvoorbeeld een bevestiging vóór een meeting, wordt na dat tijdstip automatisch afgesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** als 'Niet langer nodig'. Je kunt hem een dag lang terughalen met **Ongedaan maken**.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokken personen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld omdat iemand het heeft gevraagd en de ander ja heeft gezegd, wordt de to-do automatisch afgesloten. Je kunt hem een dag lang terughalen met **Ongedaan maken**.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat het concept is gemaakt, houdt **Versturen** het tegen: 'Niet verstuurd: nieuw bericht in de thread'. De to-do toont dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht de plannen wijzigt, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een boeking is geannuleerd, werkt The Machine de to-do's automatisch bij. Een to-do die nog relevant is, volgt het nieuwe plan. Als er niets meer hoeft te gebeuren, wordt hij verplaatst naar **Gedaan / afgewezen** als 'Niet nodig'. In de chat staat 'Bijgewerkt:' met de reden. Je kunt hem een dag lang terughalen met **Ongedaan maken**.

Bij je eerste to-do's verschijnt een korte tip met de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en de uitleg dat er niets wordt verstuurd voordat je op **Versturen** drukt. De tip verdwijnt voorgoed zodra je de bijbehorende knop gebruikt of op × drukt.

Op je eerste dag begroet de bovenkant van To-do's je en staat er wie het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat wanneer je aankomt.

Elke to-do begint met de titel. De regel eronder vermeldt om wie het gaat, de organisatie als het onderwerp daarmee te maken heeft (niet alleen omdat iemand daar werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam en organisatie wordt de foto of het logo getoond als de Graph die heeft. Anders zie je de initialen. Een logo dat op dat formaat niet leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een brede woordmarkering, wordt ook als initiaal weergegeven.

Soms staat er een korte regel met wat niet bekend is, bijvoorbeeld 'Laatste contact 12 dagen geleden via e-mail; sindsdien niets'. Die verschijnt als het laatste contact lang geleden was of onbeantwoord bleef. Ook worden niet-gekoppelde kanalen genoemd, zoals WhatsApp. Je Machine vertelt wat hij niet weet in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

De titel zegt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do houdt zijn titel. Eronder staat hoe hij is afgerond, bijvoorbeeld 'Gedaan: Sam heeft het dinsdag ondertekend'.

Boven het concept staat een lichte regel met het bericht waar het vandaan komt, met het logo van de dienst. Tik erop om het gesprek in hetzelfde venster als de Inbox te openen: een chat die je rechtstreeks in de chat kunt beantwoorden, met het invoerveld eronder, of een e-mail als thread met **Antwoorden** eronder. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of het een antwoord in Slack of een e-mail is.

Als het concept voortbouwt op iemands bijdrage ergens anders, bijvoorbeeld een suggestie van een teamgenoot in Slack, staat dat op een regel, zoals 'Gebaseerd op Sam in #ops'. Tik erop om dat bericht te lezen. De regel verdwijnt zodra een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, met de oudste berichten bovenaan: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, net als in de app.

Berichten die bij de to-do horen, zijn gemarkeerd als 'Deze to-do' en staan open in de weergave, chat en e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. De rest van een e-mailthread wordt erboven en eronder ingeklapt weergegeven. Met **Terug naar de to-do**, gemarkeerd met een terugpijl in het menu **⋮**, sluit je het bericht en ga je terug naar de to-do.

Gebruik in een e-mail of WhatsApp-gesprek de paperclip, plak een screenshot in het antwoord of sleep bestanden naar het gesprek. Bekijk [Inbox](inbox.md#open-and-reply).

Staat het gesprek in je Inbox, dan opent **Openen in Inbox** in het menu **⋮** het gesprek daar bij hetzelfde bericht. Gebruik de terugknop van je browser om terug te gaan naar de to-do.

Bij een e-mail in platte tekst worden oudere berichten waarnaar wordt geciteerd ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoorheen scrollen terwijl de afbeeldingen nog laden.

Een bericht wordt op dezelfde manier geopend vanuit zoeken, de Graph, antwoorden van Ask of de laatste controle. Het is gemarkeerd als 'Dit bericht' of 'Nieuwe berichten'.

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android wordt hij geopend in de Gmail-app als die op je apparaat staat.

Onder **Details** van een e-mail staat alleen wat niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets aan toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project, het gebied (tik erop om het te wijzigen), je laatste notitie en het resultaat van een codeeragent. Met de titel open je de chat. Een afgeronde to-do blijft kort. Het bericht waar hij vandaan komt, staat onder **Details**.

Bij een to-do met 'Wacht op' staat een link naar je laatste bericht aan die persoon, het bericht waarop je wacht: 'E-mail aan Pat · di'.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) maak je een to-do voor wat dan ook. Er wordt niets verstuurd als je een to-do maakt. Als je geen **Werk** of **Privé** kiest, komt de to-do terecht waar hij thuishoort, op basis van de persoon en het onderwerp. Je Machine vindt ook de e-mail waar de to-do op volgt, zelfs als die ouder is.

Sluit het venster voordat je de to-do toevoegt en je tekst en keuzes staan er de volgende keer nog. Bestanden worden niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, bijvoorbeeld 'morgen', 'volgende vr', '3 nov', '14:00' of 'over 2 uur'. Dat kan ook in je eigen taal. Het kalenderpictogram bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Bekijk [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven op wie de to-do betrekking heeft, maximaal 5.
- Berichtpictogram: voeg het bericht toe waar de to-do over gaat. Dat kan een e-mail, Slack-, Teams-, WhatsApp- of Telegram-bericht zijn, of elk ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon kun je met de camera ernaast een foto maken. Maximaal 5 bestanden, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en je Machine leest ze wanneer hij ermee aan de slag gaat. Alleen bestanden zijn genoeg: hij vult de to-do in op basis van een PDF of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te bekijken.
