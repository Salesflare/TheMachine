---
title: To-do's
area: cards
summary: Eén to-do per ding dat aandacht van je vraagt, klaar voor jouw akkoord. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 1de90b8d9b8d0023
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als iets je aandacht vraagt. Eén to-do per onderwerp, hoeveel berichten er ook bij horen.

Een chat waarop je al hebt geantwoord, een supportgesprek dat je team afhandelt of een voorstel waar niemand om heeft gevraagd, blijft meestal van je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat de laatste stap die je hebt bevestigd. Bijvoorbeeld een formulier of probleem dat is afgehandeld terwijl je weg was. Dit blijft er maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles waarop jij aan zet bent, met eerst wat morgen of eerder moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar, en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (eerst is jouw keuze of antwoord nodig; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij weet, zoals een prijs, feit of keuze, staat dat onder de titel), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijks overzicht, dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws bij is gekomen (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop geen antwoord kwam op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het moment waarop ze zijn afgerond, zoals ‘Gedaan 5 minuten geleden’. To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte toelichting op een keuze van je Machine, bijvoorbeeld waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine ervan heeft geleerd. Bij gewone stappen staat geen toelichting. Hij gebruikt bronnen uit het eigen gebied van de to-do en laat bronnen die privé zijn buiten beschouwing.

Na het versturen staat er kort waar de to-do naartoe is verplaatst, zoals ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Moet je antwoord nog worden gecontroleerd, dan staat er ‘Verstuurd. Controleren of dit is afgerond…’ terwijl je Machine het leest.

Een antwoord dat alleen belooft dat het werk wordt gedaan, zoals ‘Ik stuur het dinsdag’, laat de to-do openstaan. In de melding na het versturen staat waarom. Met **Openen** ga je naar de to-do. Je kunt hem zoeken op titel of op de ontvanger, ook in Later en Gedaan.

Onder **Voor jou** staan eerst to-do's die te laat zijn of morgen of eerder moeten gebeuren, daarna vragen van je Fleet, vervolgacties van een bord en dan de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij is afgerond. Alleen de markering verandert. In de andere open groepen staan to-do's die te laat zijn of morgen of eerder moeten gebeuren eerst, gevolgd door de rest, met de nieuwste bovenaan. De zijbalk houdt dezelfde volgorde aan.

Na wat binnenkort moet gebeuren, komen eerst de to-do's die het belangrijkst zijn. To-do's die hun nut verliezen, komen onderaan. Je Machine bepaalt dat op basis van wat hij al weet: hoe belangrijk iets is, een belofte die je hebt gedaan, een deadline deze week, hoe goed je de mensen kent en of wachten iets erger of minder relevant maakt. Je hoeft niets in te stellen en er zijn geen extra AI-kosten.

Als [doelen](dashboard.md) aanstaan, komt een to-do die een van je doelen dichterbij brengt vóór andere to-do's die niet snel hoeven. Er staat dan **Helpt:** met het doel eronder.

**Lijkt gedaan** betekent dat je Machine een aanwijzing heeft gevonden dat het werk klaar is. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Zodra een bericht laat zien dat het werk klaar is, wordt de to-do na een dag automatisch gesloten, met **Ongedaan maken**. Anders wacht hij tot je **Als gedaan markeren** kiest.

Als een bericht laat zien dat het werk al was gedaan voordat de eerste melding gepland stond, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do waarvoor alleen een antwoord nodig is, wordt automatisch gesloten zodra je Machine het antwoord leest dat je hebt verstuurd, bijvoorbeeld in Gmail of Slack. Alleen een emoji of een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example voor sam@acmecorp.example, staat dat duidelijk bij de to-do: ‘Dit is niet Sam Lee.’ De afzender wordt weergegeven met het eigen e-mailadres, nooit met de naam die hij of zij heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Een to-do die nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, vermeldt die stap met **Wacht op:**. Hij staat bij **Wacht op anderen** totdat er een nieuw bericht komt of het tijd is voor de volgende controle. Wil je alleen op een antwoord wachten, vraag dan in de chat van de to-do om geen herinnering te sturen.

Een to-do die op een bepaalde datum wacht, staat bij **Komt later terug** en laat zien wanneer hij terugkomt. Als je Machine een controle heeft beloofd, voert hij die dan uit en laat hij zien wat hij heeft gevonden. Zie [Snooze](snooze.md).

Hetzelfde geldt nadat jij een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline als die later vandaag is, of de volgende ochtend als de deadline al voorbij is. Er staat op wie hij nog wacht en de knop is **Schrijf een herinnering**: een kort concept dat je kunt nakijken en versturen. De eerdere samenvatting staat onder **Details**.

Open het gesprek via de bronregel van de to-do om zelf een herinnering te schrijven. Zodra die is verstuurd, gaat de to-do terug naar **Wacht op anderen** tot de volgende controle. Als jij nog een antwoord moest sturen, kan de to-do naar **Gedaan** gaan zodra het antwoord de kwestie oplost. Een antwoord dat alleen belooft het werk te doen, laat de to-do openstaan.

Als een to-do gaat over een resultaat dat iemand anders moet leveren, zoals een ondertekend contract, staat dat onder **Details** bij **Klaar als**. Jouw deel versturen sluit de to-do niet. Hij blijft bij **Wacht op anderen** totdat een bericht laat zien dat het resultaat er is. Daarna wordt hij automatisch gesloten, met het resultaat en **Ongedaan maken**. Is er niets binnen als het tijd is om erachteraan te gaan, dan komt hij terug met **Schrijf een herinnering**. Vertel in de chat wat als afgerond telt als je dat wilt wijzigen.

Voordat hij sluit, vergelijkt je Machine het resultaat met wat in de gespreksreeks is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vertelt wat hij heeft gecontroleerd. Als er iets afwijkt, je akkoord is overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Als het antwoord al bij een andere to-do staat, bijvoorbeeld een antwoord aan hen, wordt de wachtende to-do gesloten en verwijst hij naar die andere to-do, met **Ongedaan maken**. Zo hoort één antwoord bij één to-do.

Als het resultaat verschijnt op een openbare webpagina die in de berichten wordt genoemd, zoals een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Als het resultaat erop staat en dat nog niet zo was toen de to-do erop begon te wachten, wordt het op dezelfde manier gecontroleerd voordat de to-do sluit. Je Machine leest de pagina alleen, zoals elke bezoeker, en verstuurt nooit iets.

Staat het resultaat niet op de pagina en is de deadline nog niet verstreken, dan leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waar een week niets nieuws bij is gekomen, gaat van Voor jou naar **Ouder**. Zo staan nieuwe to-do's bovenaan als je een paar dagen weg bent geweest. Niets nieuws betekent: geen nieuw bericht en niets wat jij ermee hebt gedaan, zoals een chatbericht, bewerking of snooze. Alleen bekijken telt niet.

Dringende to-do's, to-do's die binnenkort moeten gebeuren en to-do's waarvan iets wordt verstuurd, blijven bij Voor jou. Dat geldt ook voor belangrijke to-do's, to-do's die slechter worden als je wacht, to-do's die je hebt beloofd en to-do's die een doel dichterbij brengen, tenzij ze hun nut verliezen. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's in Ouder als niet nodig, net als met **Niet nodig** één voor één, met **Ongedaan maken**. Als er iets nieuws gebeurt bij een to-do, komt die terug bij Voor jou.

Bij een to-do waar een week niemand iets mee heeft gedaan, verschijnt één keer de vraag **Nog nodig?** Met **Niet nodig** sluit je hem, met **Ongedaan maken**. Met **Houden** behoud je hem en wordt het nooit meer gevraagd. Komt er nog een week geen antwoord, dan wordt hij ingeklapt onder Komt later terug. Het aantal op het appicoon en in het ochtendoverzicht telt hem dan niet meer mee. Als je hem opent, een chatbericht stuurt, hem bewerkt, snoozet of een nieuw bericht ontvangt, komt hij terug.

Een project dat een week stil ligt en geen open to-do's heeft, kan eens per week een to-do krijgen met één concrete volgende stap, maximaal drie per week. Zie [Projecten](projects.md).

Als niets je aandacht vraagt, dut je Machine bij een lege lijst. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk geef je alle to-do's of slechts één soort weer. Op je telefoon en computer geldt dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, bijvoorbeeld een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook direct naar de andere weergave: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De regel bovenaan de lijst vermeldt de naam van je laatste ochtend- of avondoverzicht en wat erin is geteld, zoals **Avondoverzicht van gisteren** · 12 afgerond, 3 open. Tik erop om het overzicht opnieuw te lezen. Met **Kopiëren** plak je het ergens anders. Zodra je het opent of op **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Als er meer dan drie extra onderdelen tegelijk bovenaan staan, zoals het overzicht, installatiestappen, een mijlpaal, een aanbieding of Net gedaan, worden ze samengevouwen tot één regel met hun namen, met wat je aandacht het meest nodig heeft voorop. Tik op een naam om dat onderdeel te openen of op **Alle** met het aantal om ze allemaal te openen, ook onderdelen waarvan de naam niet past. Bij drie of minder worden ze gewoon weergegeven. Een gebruikslimiet, **Wacht op jou** en andere meldingen worden nooit samengevouwen.

Zonder recent overzicht staat er **Vandaag tot nu toe**: wat vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de weergave die je hebt geselecteerd.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen die hij mag lezen en waaruit hij mag versturen, verhuizen mee. Met **Ongedaan maken** bij de melding zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle bijbehorende berichten daar staan, verhuist hij daar automatisch naartoe en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en gebeurt er niets totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt vanzelf verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan de berichten lezen waaruit hij is ontstaan. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gemarkeerd, telt als Privé. Mail voor een ander bedrijf van je gaat naar de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres schrijft, is vanaf het begin Privé.

Werk dat je op een persoonlijk account bereikt, zoals een klant via WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of ingedeeld, blijft altijd staan waar jij hem hebt gezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie hij wordt gedeeld, nooit waarvandaan hij antwoordt. Een antwoord gaat altijd naar de plek van het gesprek, ook na een verplaatsing, tenzij je iets anders kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's wachten, loop je met **Doorlopen** in de kop van Voor jou één voor één door ze heen, in de volgorde van de lijst. Elk concept wordt volledig getoond, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snooze**, **Niet nodig** en **Overslaan**. Op een telefoon staan Snooze en Niet nodig onder **⋯**.

Met Gedaan en Niet nodig sluit je de to-do en ga je verder, met Ongedaan maken. Op een computer start `O` de functie. Met Enter verstuur je wat op het scherm staat, met `C` vraag je om wijzigingen, met `D` markeer je de to-do als gedaan, met `S` snoozet je hem, met `N` markeer je hem als niet nodig, met `→` sla je hem over, met `←` ga je terug naar een overgeslagen to-do, met `Z` maak je een actie ongedaan en met Esc stop je. Bij elke knop staat de bijbehorende toets. De knop laat zien hoelang de acties op jouw tempo duren, bijvoorbeeld ‘2 min’. Er wordt niets verstuurd voordat jij akkoord geeft.

Met **Wijzigingen vragen** verschijnt er een tekstvak in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. Daarna staat er **Bezig met herschrijven…** met je tekst. Met Enter ga je verder terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, verschijnt het aan het eind van de reeks, met **Nieuw concept** erbij.

Staat er onder het tekstvak een voorgestelde bewerking, tik er dan op om die wijziging meteen aan te vragen.

Ook een to-do met een vraag aan jou komt in de reeks: met **Antwoorden** geef je antwoord. To-do's die nog worden voorbereid, komen erbij zodra ze klaar zijn. Aan het eind staat hoeveel er is verstuurd of gesloten en hoeveel nog wordt voorbereid.

## Nu checken

Je Machine leest elke paar minuten elke bron, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen in ongeveer 15 seconden. Hij controleert nieuwe berichten zodra er 40 klaarstaan of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog steeds gelezen en bewaard, en om 06:30 samen gecontroleerd, zodat je to-do's klaarstaan vóór je ochtendoverzicht. Bij Controles onder Koppelingen staat ‘'s Nachts gepauzeerd, wordt om 06:30 bijgewerkt’. Klik, typ of scroll in de app, schrijf in de chat of tik 's nachts op een to-do en de controles lopen zoals gewoonlijk door totdat je een uur weg bent. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** leest je Machine meteen elke bron. Als er niets openstaat, tik je op de regel van je Machine om hem te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, tik je bovenaan op **Gecontroleerd 10:03**. Je ziet dan wat bij de laatste controle is gelezen en wat ermee is gebeurd, met **Nu checken** erbij. Daar staat ook wanneer een controle wordt uitgevoerd, is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare hebben hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's wat er is gevonden, uit elke gelezen bron. Bijvoorbeeld ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. Dit gaat alleen over die controle: to-do's die al op je lijst stonden, blijven staan. Als een nieuwe to-do op een beter moment wacht, bijvoorbeeld op je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do uitgesteld tot morgen 08:30’.

Tik op de regel om elke e-mailthread, chat en melding te zien, met het pictogram van de bron. Je ziet wie er heeft geschreven, het onderwerp of de eerste woorden en de nieuwe to-do of de reden dat er niets nodig was, zoals ‘Alleen in cc, een teamgenoot antwoordt’ of ‘Meeting staat al gepland voor donderdag’. Bij een thread staat geen reden als de controle alleen een vage reden gaf. Tik erop om het bericht en de context te lezen.

De eerste 10 worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer weergegeven. De regel blijft 12 uur na de controle staan.

Alleen e-mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snooze** ernaast. Zie [Doe het](do-it.md) en [Snooze](snooze.md).

Bij **Nakijken en versturen** laat de regel **Aan** zien waar een chatbericht naartoe gaat. Bij een groep staat dat eerst, met de naam en grootte, zoals ‘WhatsApp-groep · Team · 5 personen’. Bij een Slack-thread in een kanaal staat het kanaal onder **Waar**. Bij een privéchat staat de persoon.

Als een to-do is gekoppeld aan een e-mailgesprek in de [Inbox](inbox.md), wordt het gesprek als afgerond gemarkeerd zodra de laatste open to-do is afgerond. Als je de to-do heropent, komt het gesprek terug. Een chat blijft in de Inbox totdat je de chat zelf als afgerond markeert. Als je een to-do snoozet, wordt het gesprek nooit gesnoozed.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe iets moet worden gedaan of, zodra er een concept klaarstaat, wat daarin moet veranderen. Laat je de tekst half af, dan staat die er nog als je terugkomt. Met **Annuleren** gooi je hem weg.

Na **Wijzigingen opslaan** blijft de to-do staan waar hij staat en blijft het huidige concept zichtbaar, vervaagd en open zoals je het hebt achtergelaten. Het tekstvak sluit en je verzoek staat onder **Je wijziging wordt doorgevoerd…**. **Versturen** verschijnt weer met het nieuwe concept, dat het oude vervangt. Als de wijziging mislukt, blijft het oude concept staan met een korte reden.

Onder een klaargezet concept kan **Andere aanpak** staan. Open dit om het tweede concept te lezen of houd het eerste. Zie [Doe het](do-it.md) voor uitleg over het tweede concept of het aanvragen van een bewerking.

**Als gedaan markeren** betekent dat het is afgehandeld. Op een computer staat deze knop tussen de andere knoppen als ze op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept of bij een to-do met een vraag aan jou. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis weg om hem eerder te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, zoals antwoorden in Gmail of Slack of naar een meeting gaan? Tot een dag nadat je **Als gedaan markeren** hebt gekozen, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de mensen in kwestie, of een meeting met hen die je hebt bijgewoond, op de accounts voor Werk of Privé. Dit wordt niet weergegeven op de to-do. Het is onderdeel van je [kennisexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je de to-do op een andere manier afronden, zeg dat dan in de **Chat**. Het antwoord noemt alleen wat er is veranderd, bijvoorbeeld de snooze en tot wanneer. Als iets niet kon worden gewijzigd, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: geef de to-do aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast schema terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel kiezen waarom: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt het ook in de chat vragen, bijvoorbeeld: ‘Hernoem dit naar …’. De titel die je kiest, blijft staan.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van die persoon, maar niet bij je eigen antwoord. Er staat dan wanneer hij is teruggekomen en hij wordt behandeld als een nieuwe to-do. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, bijvoorbeeld via automatische incasso of een opgeslagen kaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Een to-do die alleen tot een bepaald tijdstip relevant is, zoals een bevestiging vóór een meeting, wordt na dat tijdstip vanzelf gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** als ‘Niet meer nodig’. Met **Ongedaan maken** zet je hem een dag lang terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokken personen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld omdat iemand het heeft gevraagd en een bevestiging heeft gekregen, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Als iemand anders iets heeft geschreven in hetzelfde gesprek nadat het concept is gemaakt, houdt **Versturen** het tegen: ‘Niet verstuurd: nieuw bericht in de thread’. Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Een antwoord dat je verstuurt vanuit **Lezen**, telt mee voor dezelfde to-do. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld doordat een feest naar een andere locatie is verplaatst of een boeking is vervallen, werkt The Machine de to-do's zelf bij. Een to-do die nog relevant is, volgt het nieuwe plan. Als er niets meer te doen is, wordt hij verplaatst naar **Gedaan / afgewezen** als ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met de reden. Met **Ongedaan maken** zet je hem een dag lang terug.

Bij je eerste to-do's staat een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en dat er niets wordt verstuurd totdat je op **Versturen** drukt. De tip verdwijnt voorgoed zodra je de knop gebruikt of op × drukt.

Op je eerste dag heet de bovenkant van To-do's je welkom en staat er wie het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat wanneer je begint.

Elke to-do begint met de titel. De regel eronder vermeldt over wie de to-do gaat, de organisatie als die relevant is (nooit alleen omdat iemand daar werkt), het project, Werk of Privé en wanneer het bericht is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij namen en organisaties staat een foto of logo als de Graph die heeft, en anders de initialen. Als een logo op dat formaat niet leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, wordt ook de beginletter getoond.

Soms staat er een korte, gedempte regel met iets wat niet bekend is, zoals ‘Laatste contact 12 dagen geleden via e-mail; sindsdien niets’. Dit verschijnt als het laatste contact oud of onbeantwoord is en vermeldt kanalen die niet zijn gekoppeld, zoals WhatsApp. Je Machine zegt wat hij niet weet in plaats van iets te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

De titel zegt wat er moet gebeuren en verandert alleen als dat ook verandert. Een afgeronde to-do houdt zijn titel, met daaronder hoe hij is afgerond, zoals ‘Gedaan: Sam heeft dinsdag ondertekend’.

Boven het concept staat in een lichte regel uit welk bericht het komt, met het logo van de dienst. Tik erop om dat gesprek in hetzelfde venster als de Inbox te openen: een chat waarop je kunt antwoorden alsof het een gewone chat is, met een tekstvak, of een e-mail als thread met **Antwoorden** eronder. Het concept toont het logo van de ontvanger, zodat je meteen ziet of het een Slack-antwoord of een e-mail is.

Als het concept voortbouwt op input van iemand anders, bijvoorbeeld een suggestie van een teamgenoot in Slack, staat dat erbij, zoals ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. Het verdwijnt zodra een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt weergegeven als één gesprek, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram en Signal staan jouw berichten rechts, net als in de app.

De berichten van de to-do zijn gemarkeerd als ‘Deze to-do’ en staan open in de weergave, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen voeg je oudere berichten toe. Bij een e-mail is de rest van de thread erboven en eronder ingeklapt. Met **Terug naar de to-do**, aangegeven met een terugpijl in het menu **⋮**, sluit je het gesprek en ga je terug naar de to-do.

Gebruik in een e-mail- of WhatsApp-gesprek de paperclip, plak een schermafbeelding in je antwoord of sleep bestanden naar het gesprek. Zie [Inbox](inbox.md#open-and-reply).

Staat het gesprek in je Inbox, dan opent **Openen in Inbox** in het menu **⋮** het op hetzelfde bericht. Gebruik de terugknop van je browser om terug te gaan naar de to-do.

Bij een e-mail met platte tekst zijn oudere geciteerde berichten ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoorheen scrollen terwijl de afbeeldingen nog laden.

Zie [Inbox](inbox.md#open-and-reply) voor lange gesprekstitels, afzendernamen en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle, met de markering ‘Dit bericht’ (of ‘Nieuwe berichten’).

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android opent hij in de Gmail-app als je die hebt.

Onder **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Is er niets toe te voegen, dan staat er niets.

Bij een antwoord in een Slack-thread staat ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied (tik erop om iets te wijzigen), je laatste notitie en het resultaat van een programmeeragent. De titel opent de chat. Een afgeronde to-do blijft kort; het oorspronkelijke bericht staat onder **Details**.

Waarden in aparte codevakken hebben een knop **Kopiëren**. Is de to-do ingeklapt, tik dan eerst op **Meer tonen**. Met Kopiëren zet je alleen de waarde op je klembord, inclusief regeleinden.

Bij een to-do met ‘Wacht op’ wordt je laatste bericht aan die persoon gekoppeld, het bericht waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Er wordt niets verstuurd als je er een maakt. Als je **Werk** of **Privé** niet kiest, komt hij terecht waar hij hoort op basis van wie en wat erin voorkomt. Je Machine zoekt ook de e-mail waarop de to-do volgt, zelfs als die ouder is.

Sluit het venster voordat je de to-do toevoegt en je tekst en keuzes staan er de volgende keer nog. Bestanden niet. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14:00’ of ‘over 2 uur’, ook in je eigen taal. Met het kalenderpictogram krijg je snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast schema terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waar het om gaat, maximaal 5.
- Berichtenpictogram: voeg het bericht toe waar de to-do over gaat: een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat je Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een schermafbeelding of sleep bestanden naar het formulier. Op een telefoon maak je met de camera ernaast een foto. Maximaal 5 bestanden, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en je Machine leest ze wanneer hij ermee aan de slag gaat. Alleen bestanden zijn genoeg: hij vult de to-do in op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op volledige grootte te bekijken.
