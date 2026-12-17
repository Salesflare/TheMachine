---
title: To-do's
area: cards
summary: Eén to-do per zaak die je aandacht nodig heeft, klaar om door jou goedgekeurd te worden. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: af1e90e7d0662fb7
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per zaak, hoeveel berichten er ook bij horen.

Een chat waarop je al hebt gereageerd, een supportgesprek dat je team afhandelt of een voorstel waar niemand om heeft gevraagd, blijft meestal buiten je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een melding, die is afgerond terwijl je weg was. Hij blijft er maximaal één dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles wat op jou wacht, met eerst wat uiterlijk morgen moet gebeuren. Elke to-do heeft de status **Klaargezet** (een concept of resultaat is klaar en met **Doe het** of **Versturen** wordt het uitgevoerd), **Wacht op jou** (eerst is je beslissing of antwoord nodig; als het werk niet verder kan of gebruikt kan worden zonder iets dat alleen jij hebt, zoals een prijs, feit of keuze, staat er onder de titel wat nodig is), **Aan het voorbereiden…** (je Machine werkt eraan) of, bij een meetingbriefing of het Dagoverzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (zie hieronder).
- **Komt later terug**: to-do's die gesnoozed zijn, berichten die [later worden verstuurd](send-later.md) en to-do's waarop geen antwoord is gegeven op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Bekijk [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het moment waarop ze zijn afgerond, zoals ‘Gedaan 5 minuten geleden’. To-do's die al afgerond lijken, hebben de status **Lijkt gedaan**.

Soms heeft een klaargezette to-do een korte toelichting bij een keuze van je Machine, bijvoorbeeld waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen toelichting. Je Machine gebruikt bronnen uit de eigen omgeving van de to-do en laat bronnen die privé zijn buiten beschouwing.

Nadat je iets hebt verstuurd, staat er kort waar de to-do naartoe is verplaatst, zoals ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Een antwoord dat alleen belooft het werk te doen, zoals ‘Ik stuur het dinsdag’, laat de to-do openstaan: ‘Verstuurd. Opengehouden.’ Met **Openen** ga je naar de to-do. Zoeken vindt to-do's op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst to-do's die te laat zijn of uiterlijk morgen moeten gebeuren, daarna vragen van je Fleet, dan vervolgacties van een bord en vervolgens de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do behoudt zijn plek terwijl je Machine hem voorbereidt en wanneer hij is afgerond: alleen de status verandert. In de andere open groepen staan to-do's die te laat zijn of uiterlijk morgen moeten gebeuren vooraan, en staat de rest op volgorde van nieuw naar oud. De zijbalk gebruikt dezelfde volgorde.

Na wat snel moet gebeuren, komen de belangrijkste to-do's. To-do's die minder relevant worden, staan onderaan. Je Machine bepaalt dit op basis van wat hij al weet: hoe belangrijk iets is, een belofte die je hebt gedaan, een deadline deze week, hoe goed je de betrokkenen kent en of wachten het erger of minder relevant maakt. Je hoeft niets in te stellen en het kost geen extra AI.

Als [doelen](dashboard.md) aanstaan, komt een to-do die een van je doelen vooruithelpt vóór andere to-do's die niet snel hoeven. Er staat dan **Helpt:** met het doel eronder.

**Lijkt gedaan** betekent dat je Machine aanwijzingen heeft gevonden dat het werk is afgerond. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat het werk is afgerond, wordt de to-do na één dag automatisch gesloten, met **Ongedaan maken**. Anders wacht hij tot je **Als gedaan markeren** kiest.

Als een bericht laat zien dat het werk al was afgerond voordat de eerste melding gepland stond, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do waarvoor alleen een antwoord nodig is, wordt automatisch gesloten zodra je Machine het antwoord leest dat je hebt verstuurd, bijvoorbeeld in Gmail of Slack. Alleen een emoji of een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: ‘Dit is niet Sam Lee.’ De afzender wordt weergegeven met het eigen e-mailadres, nooit met de naam die die persoon heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, zoals een beoordeling of antwoord, staat **Wacht op:** met die stap. De to-do staat ingeklapt in **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem weer naar voren haalt.

Hetzelfde geldt nadat je een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline als die later vandaag is, of de volgende ochtend als de deadline is verstreken. Er staat op wie de to-do nog wacht en de knop is **Schrijf een herinnering**: een korte concepttekst die je kunt nakijken en versturen. De eerdere samenvatting staat onder **Details**.

Open het gesprek via de bronregel van de to-do om zelf een herinnering te schrijven. Zodra die is verstuurd, gaat de to-do terug naar **Wacht op anderen** tot de volgende controle. Als jij het antwoord verschuldigd was, kan de to-do naar **Gedaan** zodra het antwoord de zaak afhandelt. Een antwoord dat alleen belooft het werk te doen, laat de to-do openstaan.

Als de to-do gaat over een resultaat dat iemand anders oplevert, zoals een ondertekend contract, staat dat onder **Details** bij **Klaar als**. Jouw deel versturen sluit de to-do niet: hij blijft staan in **Wacht op anderen** totdat een bericht het resultaat laat zien. Daarna wordt hij automatisch gesloten met het resultaat en **Ongedaan maken**. Als er niets binnenkomt tegen de tijd dat je erachteraan moet, komt de to-do terug met **Schrijf een herinnering**. Vertel in de chat wat als afgerond moet tellen als je dat wilt veranderen.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in het gesprek is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vertelt wat hij heeft gecontroleerd. Als er iets afwijkt, ze jouw goedkeuring hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug en staat erbij waarom.

Als hun antwoord al bij een andere to-do staat, bijvoorbeeld een antwoord op een bericht aan hen, wordt de wachtende to-do gesloten en verwijst die naar de andere to-do, met **Ongedaan maken**. Zo leidt één antwoord tot één to-do.

Als het resultaat zichtbaar moet worden op een openbare webpagina die in de berichten wordt genoemd, zoals een artikel waarin je wordt vermeld, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Als het resultaat erop staat en dat nog niet zo was toen de to-do begon te wachten, wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest alleen de pagina, zoals elke bezoeker, en verstuurt nooit iets.

Als het resultaat niet op de pagina staat en de deadline nog niet is verstreken, leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan nadat je een paar dagen weg bent geweest. ‘Niets nieuws’ betekent dat er geen nieuw bericht over is binnengekomen en dat je er zelf niets mee hebt gedaan, zoals een chatbericht sturen, iets bewerken of snoozen. Alleen de to-do bekijken telt niet mee.

Dringende to-do's, to-do's die snel moeten gebeuren en to-do's met iets dat wordt verstuurd, blijven bij Voor jou staan. Dat geldt ook voor belangrijke to-do's, to-do's die erger worden als je wacht, to-do's die je hebt beloofd en to-do's die een doel vooruithelpen, tenzij ze minder relevant worden. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's in Ouder als niet nodig, net als met **Niet nodig** voor één to-do. Je kunt dit ongedaan maken met **Ongedaan maken**. Als er iets nieuws gebeurt met een to-do, komt hij terug bij Voor jou.

Een to-do waar niemand een week iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** sluit je hem, met **Ongedaan maken** als je dat wilt terugdraaien. Met **Houden** blijft hij staan en wordt het nooit opnieuw gevraagd. Als je nog een week niet antwoordt, wordt hij ingeklapt onder Komt later terug. Het getal op het appicoon en in het ochtendoverzicht telt hem dan niet meer mee. Als je hem opent, een chatbericht stuurt, iets bewerkt of snoozet, of als er een nieuw bericht binnenkomt, komt hij terug.

Een project waar een week niets is gebeurd en dat geen openstaande to-do's heeft, kan één keer per week een to-do krijgen met één concrete volgende stap. Dat gebeurt maximaal drie keer per week. Bekijk [Projecten](projects.md).

Als niets je aandacht nodig heeft, doet je Machine een dutje en is de lijst leeg. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk geef je alle to-do's weer of alleen één soort. Op je telefoon en computer wordt dezelfde keuze gebruikt. Als Werk of Privé is geselecteerd, ga je met **Alles tonen** terug. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook direct naar de andere weergave: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De regel bovenaan de lijst vermeldt de naam van je laatste ochtend- of avondoverzicht en wat erin is geteld, bijvoorbeeld **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om dat overzicht opnieuw te lezen. Met **Kopiëren** kun je het overal plakken. Zodra je het opent of op **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Als er meer dan drie extra items bij komen, zoals het overzicht, installatiestappen, een mijlpaal, een aanbieding of Net gedaan, worden ze samengevouwen tot één regel met hun namen. Wat je het meest nodig hebt, staat vooraan. Tik op een naam om dat item te openen of op **Alle** met het aantal om ze allemaal te openen, ook als niet alle namen passen. Bij drie of minder worden ze gewoon weergegeven. Een gebruikslimiet, **Wacht op jou** en andere meldingen worden nooit samengevouwen.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de weergave die je hebt gekozen.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Bekijk [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen waaruit hij mag lezen en waarnaar hij mag versturen, verhuizen mee. Met **Ongedaan maken** in de melding verplaats je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waar hij uit voortkomt daar staan, wordt hij automatisch verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan altijd de berichten lezen waar hij uit voortkomt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt aangeduid, telt als Privé. Mail voor een ander bedrijf van jou komt bij de to-do's van dat bedrijf terecht. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar je hem hebt neergezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie hij wordt gedeeld, nooit waar hij op antwoordt: een antwoord gaat altijd naar het gesprek zelf, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail binnenkwam. Hij wordt nooit weergegeven in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's wachten, doorloop je ze met **Doorlopen** in de kop van Voor jou, één voor één in de volgorde van de lijst. Je ziet elk concept volledig, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen**, **Niet nodig** en **Overslaan**. Op een telefoon staan Snoozen en Niet nodig onder **⋯**.

Gedaan en Niet nodig sluiten de to-do en gaan verder. Je kunt dit ongedaan maken. Op een computer start `O` de to-do, verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als gedaan, snoozet `S` hem, markeert `N` hem als niet nodig, slaat `→` hem over, gaat `←` terug naar een overgeslagen to-do, maakt `Z` de actie ongedaan en stopt Esc. Op elke knop staat de bijbehorende toets. De knop geeft aan hoe lang de to-do duurt, afgestemd op jouw tempo, zoals ‘2 min’. Er wordt niets verstuurd voordat je toestemming geeft.

Met **Wijzigingen vragen** verschijnt er een tekstvak in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. Daarna staat er **Bezig met herschrijven…** met jouw tekst op de to-do. Met Enter ga je verder terwijl de tekst wordt herschreven. Als het nieuwe concept klaar is, komt het aan het einde van de reeks terug met de status **Nieuw concept**.

Als er onder het tekstvak een wijziging wordt voorgesteld, tik erop om die wijziging meteen aan te vragen.

Een to-do met een vraag voor jou staat ook in de reeks: met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, doen mee zodra ze klaar zijn. Aan het einde zie je hoeveel items zijn verstuurd of gesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen binnen ongeveer 15 seconden. Hij controleert nieuwe berichten zodra er 40 klaarstaan of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden bij de volgende controle meegenomen, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 tegelijk gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat dan ‘Nachtpauze, verwerkt om 06:30’. Klikken, typen of scrollen in de app, iets schrijven in de chat of 's nachts op een to-do tikken zorgt ervoor dat controles gewoon doorgaan tot je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er geen open to-do's zijn, tik je op de regel van je Machine om die weer te geven, met **Details** om Controles onder Koppelingen te openen. Als er open to-do's zijn, tik je bovenaan op **Gecontroleerd 10:03**. Je ziet dan wat de laatste controle heeft gelezen en wat daarvan is gekomen, met **Nu checken**. Op die plek staat ook wanneer een controle loopt, is mislukt of te laat is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare volgen hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's een regel met wat er is gevonden in alle gecontroleerde bronnen, zoals ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. De regel gaat alleen over die controle: to-do's die al op je lijst staan, blijven staan zoals ze zijn. Als een nieuwe to-do op een beter moment wacht, bijvoorbeeld op je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do bewaard tot morgen 08:30’.

Tik op de regel om elk e-mailgesprek, elke chat en elke melding te zien met het pictogram van de bron: wie het heeft geschreven, het onderwerp of de eerste woorden, en de bijbehorende nieuwe to-do of de reden waarom er niets nodig was, zoals ‘Alleen in cc, een teamgenoot reageert’ of ‘Meeting staat al gepland voor donderdag’. Bij een gesprek wordt geen reden weergegeven als de controle alleen een vage reden opleverde. Tik erop om het bericht te lezen, met de bijbehorende context.

De eerste 10 worden weergegeven. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer weergegeven. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine zelf, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Bekijk [Doe het](do-it.md) en [Snooze](snooze.md).

Bij **Nakijken en versturen** laat de regel **Aan** zien waar een chatbericht naartoe gaat. Bij een groepsbericht staat dat er eerst bij, met de naam en het aantal leden, zoals ‘WhatsApp-groep · Team · 5 personen’. Bij een Slack-thread in een kanaal staat het kanaal onder **Waar**. Bij een privéchat staat de persoon.

Als een to-do is gekoppeld aan een e-mailgesprek in de [Inbox](inbox.md), wordt het gesprek als afgerond gemarkeerd wanneer je de laatste openstaande to-do als gedaan markeert. Als je de to-do heropent, komt het gesprek terug. Een chat blijft in de Inbox staan totdat je de chat zelf als gedaan markeert. Als je een to-do snoozet, wordt het gesprek nooit gesnoozed.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe je iets moet aanpakken of, zodra een concept klaarstaat, wat daarin moet veranderen. Als je de tekst deels ingevuld laat, staat hij er nog als je terugkomt. Met **Annuleren** verwijder je hem.

Na **Wijzigingen opslaan** blijft de to-do op zijn plek en blijft het huidige concept zichtbaar, vervaagd en open zoals je het hebt achtergelaten. Het tekstvak wordt gesloten en je verzoek staat onder **Je wijziging wordt doorgevoerd…**. **Versturen** verschijnt weer met het nieuwe concept, dat het oude vervangt. Als de wijziging mislukt, blijft het oude concept staan met een korte reden.

Bij een klaargezet concept kan **Andere aanpak** eronder staan. Open deze optie om het tweede concept te lezen of houd het eerste. Bekijk [Doe het](do-it.md) voor uitleg over het tweede concept of het aanvragen van een wijziging.

**Als gedaan markeren** betekent dat het is afgehandeld. Op een computer staat deze knop bij de andere knoppen als ze op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept of bij een to-do met een vraag voor jou. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis van het scherm om hem eerder te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld een antwoord in Gmail of Slack of een meeting? Tot een dag nadat je **Als gedaan markeren** hebt gekozen, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting met hen die je hebt bijgewoond, op de accounts van Werk of Privé. Dit wordt niet bij de to-do weergegeven. Het maakt deel uit van je [kennisexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Als je wilt dat de to-do op een andere manier wordt afgehandeld, zeg dat dan in de **Chat**. Het antwoord noemt alleen wat er is veranderd, zoals snoozen en tot wanneer. Als iets niet kon worden gewijzigd, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: wijs de to-do toe aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om de to-do te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de to-do een andere naam te geven. Je kunt het ook in de chat vragen, bijvoorbeeld ‘Hernoem dit naar …’. Je titel blijft staan.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van hen, maar niet na je eigen antwoord. Daarna staat erbij wanneer hij is teruggekomen en wordt hij weergegeven als nieuw. In de chat ga je verder waar je was gebleven, ook na een paar weken.

Een rekening die je zelf nog moet betalen, uit welk land ook, wordt een to-do met het bedrag, de deadline en de betalingsgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals een automatische incasso of een opgeslagen betaalkaart, worden dat niet. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender, wordt de to-do automatisch gesloten. Met **Ongedaan maken** kun je hem een dag lang terugzetten.

Een to-do die maar tot een bepaald tijdstip relevant was, zoals een bevestiging vóór een meeting, wordt automatisch gesloten zodra dat tijdstip voorbij is. Hij wordt verplaatst naar **Gedaan / afgewezen** met de status ‘Niet meer nodig’. Met **Ongedaan maken** kun je hem een dag lang terugzetten.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij tot Slack die heeft ingelezen. Als een later bericht laat zien dat het al is afgehandeld, bijvoorbeeld omdat iemand het heeft gevraagd en een bevestigend antwoord kreeg, wordt de to-do automatisch gesloten. Met **Ongedaan maken** kun je hem een dag lang terugzetten.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat het concept was gemaakt, houdt **Versturen** het tegen: ‘Niet verstuurd: nieuw bericht in het gesprek’. Bij de to-do staat dat bericht, met **Lezen** en **Opnieuw voor dit bericht**. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld omdat een feest naar een andere locatie verhuist of een boeking vervalt, werkt The Machine zijn to-do's automatisch bij. Een to-do die nog relevant is, volgt het nieuwe plan. Als er niets meer te doen is, wordt de to-do verplaatst naar **Gedaan / afgewezen** met de status ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met de reden. Met **Ongedaan maken** kun je hem een dag lang terugzetten.

Bij je eerste to-do's staat een korte tip met de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en de uitleg dat er niets wordt verstuurd totdat je op **Versturen** drukt. De tip verdwijnt definitief zodra je de knop gebruikt of op × drukt.

Op je eerste dag begroet de bovenkant van To-do's je en staat erbij wie het langst op je antwoord wacht. Dat antwoord wordt als eerste opgesteld, zodat het klaarstaat als je de app opent.

Elke to-do begint met de titel. Op de regel eronder staat op wie de to-do betrekking heeft, om welke organisatie het gaat als die relevant is (niet alleen omdat iemand er werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Bij een naam en organisatie staat de foto of het logo als de Graph die heeft, anders staan er initialen. Als een logo op dat formaat niet goed leesbaar is, bijvoorbeeld witte letters op een transparante achtergrond of een breed woordlogo, worden ook de initialen weergegeven.

Soms geeft een rustige regel aan wat niet bekend is, zoals ‘Laatste contact 12 dagen geleden via e-mail; sindsdien niets’. Die regel verschijnt als het laatste contact met iemand oud is of onbeantwoord bleef. Ook niet-gekoppelde kanalen, zoals WhatsApp, worden genoemd. Je Machine zegt wat hij niet weet in plaats van iets te raden.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

Een titel beschrijft wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do behoudt zijn titel, met daaronder hoe hij is afgerond, zoals ‘Gedaan: Sam heeft het dinsdag ondertekend’.

Boven het concept staat een lichte regel met het bericht waar het concept uit voortkomt, met het logo van de dienst. Tik erop om het gesprek in hetzelfde venster als de Inbox te openen: een chat die je kunt beantwoorden als chat zelf, met een tekstvak, of een e-mail als thread met **Antwoorden** eronder. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of het een Slack-antwoord of e-mail is.

Als het concept elders voortbouwt op input van iemand, zoals een suggestie van een teamgenoot in Slack, staat dat op een regel, zoals ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. De regel verdwijnt zodra een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt weergegeven als één gesprek, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, net als in de app.

De berichten van de to-do zijn gemarkeerd met ‘Deze to-do’ en openen in de weergave, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. Bij een e-mail staat de rest van de thread ingeklapt erboven en eronder. Met **Terug naar de to-do**, herkenbaar aan een pijl terug in het menu **⋮**, sluit je het gesprek en ga je terug naar de to-do.

Gebruik in een e-mail- of WhatsApp-gesprek de paperclip, plak een schermafbeelding in het antwoord of sleep bestanden naar het gesprek. Bekijk [Inbox](inbox.md#open-and-reply).

Als het gesprek in je Inbox staat, opent **Openen in Inbox** in het menu **⋮** het gesprek daar bij hetzelfde bericht. Gebruik de terugknop van je browser om naar de to-do terug te gaan.

In een e-mail met platte tekst worden oudere geciteerde berichten ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te zien. Links en adressen worden als links weergegeven, nooit als ruwe tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoorheen scrollen terwijl de afbeeldingen nog worden geladen.

Bekijk [Inbox](inbox.md#open-and-reply) voor lange gesprekstitels, afzendernamen en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle, met de aanduiding ‘Dit bericht’ (of ‘Nieuwe berichten’).

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waar hij is binnengekomen. Op Android wordt de Gmail-app geopend als je die hebt.

Bij **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread staat ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Bij **Details** staan de naam, het project en het gebied (tik erop om iets te wijzigen), je laatste notitie en het resultaat van een codeeragent. Met de titel open je de chat. Een afgeronde to-do blijft kort; het oorspronkelijke bericht staat onder **Details**.

Waarden in aparte codevakken hebben een knop **Kopiëren**. Als de to-do is ingeklapt, tik je eerst op **Meer tonen**. Met Kopiëren zet je alleen de waarde op je klembord, inclusief regeleinden.

Een to-do met ‘Wacht op’ bevat een link naar je laatste bericht aan de ander, het bericht waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat je maar wilt. Als je er een maakt, wordt er niets verstuurd. Als je niet **Werk** of **Privé** kiest, komt de to-do terecht waar hij thuishoort, op basis van wie of wat de to-do betreft. De to-do vindt ook de e-mail waar hij op voortbouwt, zelfs als die ouder is.

Sluit de invoer voordat je de to-do toevoegt en je tekst en keuzes staan er de volgende keer nog. Bestanden blijven niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14:00’ of ‘over 2 uur’. Dat kan ook in je eigen taal. Het kalendericoon bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Bekijk [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de mensen of bedrijven waar de to-do over gaat, maximaal 5.
- Berichticoon: voeg het bericht toe waar de to-do over gaat, zoals een e-mail, Slack-, Teams-, WhatsApp- of Telegram-bericht of een ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een schermafbeelding of sleep bestanden naar het formulier. Op een telefoon maakt de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (bekijk [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do staan en The Machine leest ze wanneer hij eraan werkt. Alleen bestanden zijn al genoeg: de to-do wordt ingevuld aan de hand van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te bekijken.
