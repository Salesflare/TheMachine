---
title: To-do's
area: cards
summary: Eén to-do per zaak waarvoor je nodig bent, klaar om door jou goedgekeurd te worden. Wat de onderdelen van een to-do betekenen.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 3e651ce2a1df592a
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als je ergens voor nodig bent. Eén to-do per zaak, ongeacht hoeveel berichten erbij horen.

Een chat waarop je al hebt geantwoord, een supportgesprek dat je team afhandelt of een pitch waar niemand om heeft gevraagd, blijft meestal buiten je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze bij elkaar:

- **Net gedaan**: bovenaan zie je de laatste stap die je hebt bevestigd, bijvoorbeeld een formulier of issue dat is verwerkt terwijl je weg was. Die blijft er maximaal een dag staan, tot je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles wat op jou wacht, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar; met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is je beslissing of antwoord nodig; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat eronder wat dat is), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws bij is gekomen (hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (hieronder).
- **Komt later terug**: to-do's die zijn gesnoozed, berichten die [later worden verstuurd](send-later.md) en to-do's waarop nog geen antwoord is gegeven op **Nog nodig?** (hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Bekijk [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het moment waarop ze zijn afgerond, bijvoorbeeld '5 minuten geleden gedaan'. To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte toelichting op een keuze van je Machine, bijvoorbeeld waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen toelichting. Je Machine gebruikt bronnen uit het eigen gebied van de to-do en laat bronnen die privé zijn buiten beschouwing.

Na het versturen staat er kort waar de to-do terechtkwam, bijvoorbeeld 'Verstuurd. Verplaatst naar Gedaan.' of 'Verstuurd. Verplaatst naar Later tot ma.' Een antwoord dat alleen belooft dat het werk wordt gedaan, zoals 'Ik stuur het dinsdag', laat de to-do open: 'Verstuurd. Open gelaten.' Met **Openen** ga je naar de to-do. Zoeken vindt een to-do op titel of op de ontvanger, ook in Later en Gedaan.

**Voor jou** toont eerst wat te laat is of uiterlijk morgen moet gebeuren, daarna vragen uit je Fleet, vervolgens vervolgacties van een bord en tot slot de rest. Binnen elke groep staat de nieuwste bovenaan. Een to-do blijft op dezelfde plek terwijl je Machine hem klaarmaakt en wanneer hij klaar is: alleen het label verandert. In de andere open groepen staat wat te laat is of uiterlijk morgen moet gebeuren bovenaan, gevolgd door de rest, met de nieuwste eerst. De zijbalk houdt dezelfde volgorde aan.

Na wat binnenkort moet gebeuren, komen eerst de belangrijkste to-do's. To-do's die hun nut verliezen, komen onderaan. Je Machine bepaalt dit op basis van wat hij al weet: hoe belangrijk iets is, of je iets hebt beloofd, of er deze week een deadline is, hoe goed je de betrokkenen kent en of wachten de zaak erger of minder relevant maakt. Je hoeft niets in te stellen en het kost geen extra AI-gebruik.

Als [doelen](dashboard.md) zijn ingeschakeld, komt een to-do die een van je doelen dichterbij brengt vóór andere to-do's die niet binnenkort hoeven. Daaronder staat **Helpt bij:** met het doel.

**Lijkt gedaan** betekent dat je Machine een teken heeft gevonden dat het werk is afgerond. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat het werk klaar is, wordt de to-do na een dag automatisch gesloten. Je kunt dat ongedaan maken met **Ongedaan maken**. Anders blijft hij wachten tot je op **Als gedaan markeren** tikt.

Als een bericht laat zien dat het werk al is gedaan voordat de eerste melding zou worden verstuurd, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do waarvoor alleen een antwoord nodig is, wordt automatisch gesloten zodra je Machine het antwoord leest dat je hebt verstuurd, bijvoorbeeld via Gmail of Slack. Alleen een emoji of een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, zegt de to-do dat duidelijk: 'Dit is niet Sam Lee.' De afzender wordt weergegeven met het eigen e-mailadres, nooit met de naam die hij heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Een to-do die nog op iemand anders wacht, bijvoorbeeld op een review of antwoord, vermeldt met **Wacht op:** welke stap dat is. De to-do staat ingeklapt in **Wacht op anderen**, boven Komt later terug, tot een nieuw bericht hem weer naar boven haalt.

Hetzelfde geldt nadat jij een vraag hebt teruggesteld: de to-do komt terug op de ochtend voor de deadline, op de deadline zelf als die later vandaag valt, of de volgende ochtend als de deadline voorbij is. Er staat nog op wie de to-do wacht en de knop is **Schrijf een herinnering**: een korte concepttekst die je kunt nakijken en versturen. De eerdere samenvatting staat onder **Details**.

Als de to-do gaat over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, zie je onder **Details** **Klaar als**. Het versturen van jouw deel sluit de to-do niet. Hij blijft staan bij **Wacht op anderen** tot een bericht het resultaat laat zien. Daarna wordt hij automatisch gesloten met het resultaat en **Ongedaan maken**. Als er niets binnenkomt tegen de tijd dat je erachteraan moet, komt de to-do terug met **Schrijf een herinnering**. Vertel in de chat wat als afgerond moet gelden als je dat wilt aanpassen.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de bijbehorende conversatie is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vermeldt wat hij heeft gecontroleerd. Als er iets afwijkt, de ander je goedkeuring heeft overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug en staat erbij waarom.

Als het antwoord al bij een andere to-do staat, bijvoorbeeld een reactie op een bericht aan die persoon, wordt de wachtende to-do gesloten en verwijst hij naar de andere to-do. Je kunt dit ongedaan maken met **Ongedaan maken**. Zo leidt één antwoord tot één to-do.

Als het resultaat zichtbaar wordt op een openbare webpagina die in de berichten wordt genoemd, bijvoorbeeld een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Als het resultaat erop staat en dat nog niet zo was toen de to-do begon te wachten, controleert hij dat op dezelfde manier voordat de to-do wordt gesloten. Hij leest alleen de pagina, zoals elke bezoeker, en verstuurt nooit iets.

Staat het resultaat nog niet op de pagina en valt de deadline later, dan leest je Machine de pagina de volgende ochtend nog een keer. Anders komt de to-do terug zoals voorheen, met 'Gecontroleerd' of 'Kon niet openen' en de pagina in de chat.

Een to-do waar een week niets nieuws bij is gekomen, verplaatst van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je na een paar dagen terugkomt. 'Niets nieuws' betekent dat er geen nieuw bericht bij is gekomen en dat jij er niets aan hebt gedaan, zoals een chatbericht sturen, iets bewerken of snoozen. Alleen openen telt niet.

Dringende to-do's, to-do's die binnenkort moeten gebeuren en to-do's waarvoor iets wordt verstuurd, blijven bij Voor jou staan. Dat geldt ook voor belangrijke to-do's, to-do's die slechter worden door te wachten, to-do's die je hebt beloofd en to-do's die een doel helpen, tenzij ze hun nut verliezen. Met **Alles afwijzen** markeer je in één keer alle to-do's bij Ouder als niet nodig, na één bevestiging. Met **Niet nodig** doe je dat één voor één. Je kunt dit ongedaan maken met **Ongedaan maken**. Zodra er iets nieuws gebeurt bij een to-do, komt hij terug bij Voor jou.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem; dat kun je ongedaan maken met **Ongedaan maken**. Met **Houden** blijft hij staan en wordt de vraag nooit opnieuw gesteld. Als er nog een week geen antwoord komt, wordt de to-do ingeklapt bij Komt later terug. Hij telt dan niet meer mee op het appicoon of in het ochtendoverzicht. De to-do komt terug als je hem opent, er een chatbericht bij komt, je hem bewerkt of snoozet, of er een nieuw bericht binnenkomt.

Een project dat een week stil heeft gelegen en geen open to-do's heeft, kan één keer per week een to-do met een concrete volgende stap krijgen, maximaal drie per week. Bekijk [Projecten](projects.md).

Als er niets is waarvoor je nodig bent, rust je Machine uit op een lege lijst. Tijdens een controle wordt hij even wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat in de regel, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk geef je alle to-do's weer of alleen één soort. Op je telefoon en computer wordt dezelfde keuze gebruikt. Als Werk of Privé is ingeschakeld, ga je met **Alles tonen** terug naar alle to-do's. Een melding over je Machine zelf, bijvoorbeeld over een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en is alleen zichtbaar bij Alle.

Met de regel bovenaan de lijst schakel je ook meteen naar de andere weergave: tik bij **Alleen privé** op **Werk** of **Alles tonen**.

De regel bovenaan de lijst vermeldt je laatste ochtend- of avondoverzicht en wat erin is geteld, bijvoorbeeld **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om het overzicht opnieuw te lezen. Met **Kopiëren** kun je het ergens plakken. Zodra je het opent of op **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Als er meer dan drie extra items bij elkaar staan, zoals het overzicht, installatiestappen, een mijlpaal, een aanbieding of Net gedaan, worden ze samengevouwen in één regel met hun namen. Wat het meest nodig heeft, staat vooraan. Tik op een naam om dat item te openen, of op **Alle** met het aantal om ze allemaal te openen, ook als een naam niet past. Bij drie of minder worden ze afzonderlijk weergegeven. Een gebruikslimiet, **Wacht op jou** en andere meldingen worden nooit samengevouwen.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat vandaag is gedaan en wat nog openstaat, voor Werk en Privé of alleen voor het gebied waarop je filtert.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Bekijk [to-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen waaruit hij mag lezen en waarnaar hij mag versturen, verhuizen mee. Met **Ongedaan maken** in de melding verplaats je hem terug.

Als een to-do je andere gebied nodig heeft om verder te kunnen en alle berichten waaruit hij is ontstaan daar staan, verplaatst hij zichzelf en gaat hij verder. Anders verschijnt **Naar Werk verplaatsen** en wordt er niets verplaatst tot je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, verplaatst zichzelf zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan de berichten waaruit hij is ontstaan altijd lezen. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gelabeld, telt als Privé. Mail voor een ander bedrijf van jou komt bij de to-do's van dat bedrijf terecht. Een to-do over je privéleven, zoals familie die naar je werkadres schrijft, is vanaf het begin Privé.

Werk dat je op een persoonlijk account ontvangt, zoals een klant via WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of ingedeeld, blijft altijd waar jij hem hebt neergezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie hij wordt gedeeld, nooit waar hij op antwoordt. Een antwoord gaat altijd naar de plek van de conversatie, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's op je wachten, doorloopt **Doorlopen** in de kop van Voor jou ze een voor een, in de volgorde van de lijst. Je ziet elk concept helemaal, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen** en **Overslaan**.

Met Gedaan markeer je de to-do als afgerond en ga je verder. Je kunt dit ongedaan maken. Op een computer verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als afgerond, snoozet `S` hem, slaat `→` hem over en stopt Esc. De knop vermeldt hoe lang het op jouw tempo duurt, bijvoorbeeld '2 min'. Er wordt niets verstuurd voordat je het goedkeurt.

Met **Wijzigingen vragen** verschijnt een invoerveld in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. De to-do toont daarna **Bezig met herschrijven…** met je tekst. Met Enter ga je verder terwijl je Machine de tekst herschrijft. Zodra het nieuwe concept klaar is, verschijnt het aan het einde van de reeks met het label **Nieuw concept**.

Als er onder het invoerveld een bewerking wordt voorgesteld, tik je erop om die wijziging meteen aan te vragen.

Een to-do met een vraag aan jou komt ook in de reeks: met **Antwoorden** geef je je antwoord. To-do's die nog worden klaargemaakt, doen mee zodra ze klaar zijn. Aan het einde zie je hoeveel er zijn verstuurd of gesloten en hoeveel er nog worden klaargemaakt.

## Nu checken

Je Machine leest elke paar minuten, dag en nacht, elke bron uit. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen in ongeveer 15 seconden. Je Machine controleert de binnengekomen berichten zodra er 40 klaarstaan of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden bij de volgende controle meegenomen, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog wel gelezen en bewaard, maar pas om 06:30 samen gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat 'Nachtpauze, wordt om 06:30 bijgewerkt'. Als je 's nachts in de app klikt, typt of scrolt, in de chat schrijft of op een to-do tikt, worden de controles weer uitgevoerd zoals gewoonlijk, tot je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om hem te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, tik je bovenaan op **Gecheckt om 10:03**. Je ziet dan wat er bij de laatste controle is gelezen en wat daarvan is gekomen, met **Nu checken**. Op die plek staat ook wanneer een controle wordt uitgevoerd, is mislukt of te laat is. Je kunt er ook naar vragen in de chat.

LinkedIn, X en Salesflare hebben hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's een regel met wat er is gevonden, van elke gelezen bron. Bijvoorbeeld: '13 berichten gecheckt om 16:11 · geen nieuwe to-do's' of '· 2 nieuwe to-do's'. De regel gaat alleen over die controle: to-do's die al op je lijst stonden, blijven staan zoals ze waren. Als een nieuwe to-do wacht op een beter moment, bijvoorbeeld op je ochtendoverzicht, staat erbij tot wanneer: '1 to-do uitgesteld tot morgen 08:30'.

Tik op de regel om elke e-mailthread, chat en melding te bekijken, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden, en de nieuwe to-do of waarom er geen to-do nodig was, bijvoorbeeld 'Alleen in cc, een teamgenoot antwoordt' of 'Meeting staat al gepland voor donderdag'. Bij een thread staat geen reden als de controle alleen een algemene reden heeft opgeleverd. Tik op een item om het te lezen, inclusief de berichten eromheen.

De eerste 10 worden weergegeven. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), is het aantal nieuwe berichten in die chat. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer weergegeven. De regel blijft 12 uur na de controle staan.

Alleen e-mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. Mail over facturering, je proefperiode of een uitnodiging wordt zoals gewoonlijk gelezen.

## De knoppen

Een to-do toont de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Bekijk [Doe het](do-it.md) en [Snoozen](snooze.md).

Bij **Nakijken en versturen** laat de regel **Aan** zien waar een chatbericht naartoe gaat. Bij een groep staat dat eerst vermeld, met de naam en de grootte, bijvoorbeeld 'WhatsApp-groep · Team · 5 personen'. Bij een Slack-thread in een kanaal staat het kanaal onder **Waar**. Bij een privéchat staat de persoon vermeld.

Als een to-do is gekoppeld aan een conversatie in [Inbox](inbox.md), wordt die conversatie ook gesnoozed als je de to-do snoozet. Als je de laatste openstaande to-do als gedaan markeert, wordt de conversatie als gedaan gemarkeerd. Als je de to-do heropent of het snoozen ongedaan maakt, komt de conversatie terug.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe je het wilt laten doen of, zodra een concept klaarstaat, wat je daarin wilt wijzigen. Laat je de tekst onafgemaakt staan, dan staat hij er nog als je terugkomt. Met **Annuleren** gooi je hem weg.

Na **Wijzigingen opslaan** blijft de to-do op dezelfde plek staan en zie je het huidige concept nog, vervaagd en open zoals je het hebt achtergelaten. Wat je hebt gevraagd, staat onder **Je wijziging wordt doorgevoerd…**, op de plek waar je het hebt getypt. **Versturen** verschijnt weer zodra het nieuwe concept klaar is. Dat vervangt het oude concept. Als de wijziging mislukt, blijft het oude concept staan met een korte toelichting.

Onder een klaargezet concept kan **Andere aanpak** staan. Open die om het tweede concept te lezen of houd het eerste. Bekijk [Doe het](do-it.md) voor meer informatie over het tweede concept of het aanvragen van een bewerking.

Met **Als gedaan markeren** geef je aan dat het is afgehandeld. Op een computer staat de knop tussen de andere knoppen als ze op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept en bij een to-do die je iets vraagt. Anders staat hij bovenaan in **…**. De to-do verdwijnt meteen van de lijst. Je kunt dit ongedaan maken met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis om hem eerder te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld door te antwoorden in Gmail of Slack of door naar een meeting te gaan? Een dag lang na **Als gedaan markeren** koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting met hen die je hebt bijgewoond, op de accounts van het Werk- of Privé-gebied. Dit wordt niet op de to-do weergegeven. Het staat wel in je [kennisexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat het op een andere manier wordt afgehandeld? Zeg dat in de **Chat** van de to-do. Het antwoord vermeldt alleen wat er is gewijzigd, bijvoorbeeld dat de to-do is gesnoozed en tot wanneer. Als iets niet kon worden gewijzigd, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: geef de to-do aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te controleren](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt dit ook in de chat vragen, bijvoorbeeld 'Hernoem naar …'. Je titel blijft staan.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, bijvoorbeeld als iemand je een nieuw bericht stuurt, maar niet als jij zelf antwoordt. De to-do laat dan zien wanneer hij is teruggekomen en wordt gesorteerd als nieuw. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de vervaldatum en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals via een automatische incasso of een opgeslagen kaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld doordat de afzender bevestigt dat de betaling is ontvangen, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Een to-do die maar tot een bepaald tijdstip relevant is, bijvoorbeeld een bevestiging vóór een meeting, wordt na dat tijdstip automatisch gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding 'Niet meer nodig'. Je kunt hem een dag lang terugzetten met **Ongedaan maken**.

Voordat een bericht of overdracht voor iemand als klaargezet wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is afgehandeld, bijvoorbeeld omdat iemand is gevraagd en ja heeft gezegd, wordt de to-do automatisch gesloten. Je kunt hem een dag lang terugzetten met **Ongedaan maken**.

Als iemand anders in dezelfde conversatie heeft geschreven nadat je concept was gemaakt, houdt **Versturen** het tegen: 'Niet verstuurd: nieuw bericht in de thread'. Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Druk opnieuw op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht de plannen wijzigt, bijvoorbeeld doordat een feest naar een andere locatie is verplaatst of een boeking is geannuleerd, werkt The Machine de to-do's zelf bij. Een to-do die nog relevant is, volgt de nieuwe plannen. Een to-do waarvoor niets meer hoeft te gebeuren, wordt verplaatst naar **Gedaan / afgewezen** met de melding 'Niet nodig'. In de chat staat 'Bijgewerkt:' met de reden. Je kunt de to-do een dag lang terugzetten met **Ongedaan maken**.

Bij je eerste to-do's verschijnt een korte tip met de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en de uitleg dat er niets wordt verstuurd voordat je op **Versturen** drukt. Een tip verdwijnt voorgoed zodra je de bijbehorende knop gebruikt of op × drukt.

Op je eerste dag begroet de bovenkant van To-do's je en wordt genoemd wie het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat als je begint.

Elke to-do begint met de titel. De regel eronder vermeldt over wie de to-do gaat, de organisatie als die relevant is (niet alleen omdat iemand daar werkt), het project, Werk of Privé en wanneer het bericht is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij namen en organisaties wordt een foto of logo weergegeven als de Graph die heeft. Anders worden initialen getoond. Als een logo op dat formaat niet leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, worden ook initialen getoond.

Soms staat er een subtiele regel met wat niet bekend is, zoals 'Laatste contact 12 dagen geleden via e-mail; sindsdien niets'. Die verschijnt als het laatste contact met iemand oud is of onbeantwoord bleef. Ook kan erin staan welke kanalen niet zijn gekoppeld, zoals WhatsApp. Je Machine zegt wat hij niet weet in plaats van iets te raden.

Staat er een niet-gekoppeld kanaal bij, dan open je met **Koppelen** ernaast die koppeling.

De titel beschrijft wat er moet gebeuren en verandert alleen als dat ook verandert. Een afgeronde to-do behoudt zijn titel, met daaronder hoe hij is afgerond, bijvoorbeeld 'Gedaan: Sam heeft het dinsdag ondertekend'.

Boven het concept staat een subtiele regel met het bericht waaruit de to-do is ontstaan, met het logo van de bijbehorende dienst. Tik erop om die conversatie in hetzelfde venster als Inbox te openen. Een chat opent als chat, met een invoerveld om te antwoorden. Een e-mail opent als thread met **Antwoorden** eronder. Het concept toont het logo van de bestemming, zodat je meteen ziet of het om een Slack-antwoord of een e-mail gaat.

Als het concept is gebaseerd op input van iemand anders, bijvoorbeeld een suggestie van een teamgenoot in Slack, staat dat erbij, zoals 'Gebaseerd op Sam in #ops'. Tik erop om dat bericht te lezen. De regel verdwijnt zodra een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt weergegeven als één conversatie, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, net als in de app.

Berichten die bij de to-do horen, zijn gemarkeerd met 'Deze to-do' en geopend in de weergave, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. Bij een e-mail staat de rest van de thread ingeklapt boven en onder het bericht. Met **Terug naar de to-do**, te herkennen aan een pijl naar links in het menu **⋮**, sluit je het bericht en ga je terug naar de to-do.

Gebruik in een e-mail- of WhatsApp-conversatie de paperclip, plak een screenshot in je antwoord of sleep bestanden naar de conversatie. Bekijk [Inbox](inbox.md#open-and-reply).

Staat de conversatie in Inbox, dan opent **Openen in Inbox** in het menu **⋮** hem daar bij hetzelfde bericht. Gebruik de knop Vorige van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst worden oudere berichten die erin zijn geciteerd, ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoorheen scrollen terwijl de afbeeldingen nog laden.

Bekijk [Inbox](inbox.md#open-and-reply) voor lange gesprekstitels, afzendernamen en brede tabellen.

Een bericht opent op dezelfde manier vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle, met het label 'Dit bericht' of 'Nieuwe berichten'.

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android opent hij in de Gmail-app als je die hebt.

Onder **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. **Openen in Slack** en de eigen app van het bericht staan in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied (tik erop om iets te wijzigen), je laatste notitie en het resultaat van een codeerassistent. Met de titel open je de chat. Een afgeronde to-do blijft kort; het bericht waaruit hij is ontstaan, staat onder **Details**.

Bij een to-do met 'Wacht op' wordt een link getoond naar je laatste bericht aan de ander, het bericht waarop je wacht: 'E-mail aan Pat · di'.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat je maar wilt. Er wordt niets verstuurd als je een to-do maakt. Als je niet **Werk** of **Privé** kiest, wordt de to-do ingedeeld op basis van wie en wat erbij hoort. Je Machine zoekt ook de e-mail waarop de to-do een vervolg is, zelfs als die al ouder is.

Sluit de to-do voordat je iets toevoegt, dan staan je tekst en keuzes er de volgende keer nog. Bestanden worden niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals 'morgen', 'volgende vr', '3 nov', '14:00' of 'over 2 uur', ook in je eigen taal. Het kalendericoon bevat snelle opties en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Bekijk [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waar de to-do over gaat, maximaal 5.
- Berichtenicoon: voeg het bericht toe waar de to-do over gaat: een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat je Machine heeft. Zoek op tekst of afzender. Bij elk resultaat zie je waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon maakt de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do staan en je Machine leest ze wanneer hij ermee aan de slag gaat. Alleen bestanden zijn genoeg: je Machine vult de to-do in op basis van een PDF of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op volledige grootte te bekijken.
