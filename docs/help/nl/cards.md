---
title: To-do's
area: cards
summary: Eén to-do voor elke zaak die aandacht van je vraagt, klaar voor jouw akkoord. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: ff58b83e24d08ef0
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als er iets van je nodig is. Eén to-do per zaak, hoeveel berichten er ook bij horen.

Een chat waarop je al hebt gereageerd, een supportgesprek dat je team afhandelt of een aanbod waar niemand om heeft gevraagd, blijft meestal van je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een melding, en die is uitgevoerd terwijl je weg was. Die blijft er maximaal één dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles wat op jou wacht, met eerst wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar, en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (je moet eerst een beslissing nemen of reageren; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat er onder de titel wat nodig is), **Aan het voorbereiden…** (je Machine werkt eraan) of, bij een meetingbriefing of het Dagoverzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop geen antwoord is gegeven op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste eerst en het moment waarop ze zijn afgerond, zoals ‘5 minuten geleden afgerond’. To-do's die al afgerond lijken, krijgen het label **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte toelichting op een keuze van je Machine, bijvoorbeeld waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen toelichting. Hij gebruikt bronnen uit het eigen gebied van de to-do en laat bronnen die privé zijn buiten beschouwing.

Nadat je iets hebt verstuurd, staat er kort waar de to-do naartoe is gegaan, bijvoorbeeld ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Als je reactie nog gecontroleerd moet worden, staat er ‘Verstuurd. Controleren of dit is afgerond…’ terwijl je Machine het leest.

Een reactie waarin alleen wordt beloofd dat het werk wordt gedaan, zoals ‘Ik stuur het uiterlijk dinsdag’, laat de to-do openstaan. In de verzendmelding staat waarom. Met **Openen** ga je naar de to-do. Je kunt hem zoeken op titel of op de ontvanger, ook in Later en Gedaan.

Onder **Voor jou** staan eerst to-do's die te laat zijn of uiterlijk morgen moeten gebeuren, dan vragen van je Fleet, vervolgens vervolgacties van een bord en daarna de rest. Binnen elke groep staan de nieuwste eerst. Een to-do blijft op dezelfde plek staan terwijl je Machine hem klaarmaakt en wanneer hij klaar is: alleen het label verandert. In de andere open groepen staan eerst de to-do's die te laat zijn of uiterlijk morgen moeten gebeuren, daarna de rest, met de nieuwste eerst. De zijbalk houdt dezelfde volgorde aan.

Na de to-do's die binnenkort moeten gebeuren, staan de to-do's die het belangrijkst zijn. To-do's die hun nut verliezen, staan onderaan. Je Machine bepaalt dit aan de hand van wat hij al weet: hoe belangrijk iets is, een belofte die je hebt gedaan, een deadline deze week, hoe goed je de mensen kent en of wachten het erger of minder relevant maakt. Je hoeft niets in te stellen en er zijn geen extra AI-kosten.

Als [doelen](dashboard.md) zijn ingeschakeld, komt een to-do die je dichter bij een doel brengt vóór andere to-do's die niet binnenkort hoeven. Er staat **Helpt:** met daaronder het doel.

**Lijkt gedaan** betekent dat je Machine een aanwijzing heeft gevonden dat het werk is afgerond. Zolang de to-do nog openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat het werk klaar is, wordt de to-do na een dag vanzelf gesloten. Je kunt dat met **Ongedaan maken** terugdraaien. Anders wacht de to-do op **Als gedaan markeren**.

Als een bericht laat zien dat het werk al klaar was voordat de eerste melding gepland stond, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do waarvoor alleen een reactie nodig is, wordt vanzelf gesloten wanneer je Machine het antwoord leest dat je hebt verstuurd, bijvoorbeeld in Gmail of Slack. Alleen een emoji of een reactie waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example voor sam@acmecorp.example, vermeldt de to-do dit duidelijk: ‘Dit is Sam Lee niet.’ De afzender wordt weergegeven met het eigen adres, nooit met de naam die is gebruikt. Je Machine controleert zo'n bericht bij de persoon van wie je het adres al hebt, nooit bij de afzender.

Een to-do waarop nog iemand anders moet reageren, bijvoorbeeld met een beoordeling of antwoord, vermeldt die stap onder **Wacht op:**. De to-do staat ingeklapt onder **Wacht op anderen**, boven Komt later terug, totdat een nieuw bericht hem weer naar voren haalt.

Hetzelfde geldt nadat je een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline als die later vandaag is, of de volgende ochtend als de deadline al voorbij is. Er staat op wie hij nog wacht en de knop is **Schrijf een herinnering**: een korte concepttekst die je kunt nakijken en versturen. De eerdere samenvatting staat onder **Details**.

Open het gesprek via de bronregel van de to-do om zelf een herinnering te schrijven. Zodra die is verstuurd, gaat de to-do terug naar **Wacht op anderen** tot de volgende controle. Als jij degene was die moest reageren, kan de to-do naar **Gedaan** gaan zodra de reactie de zaak afhandelt. Een reactie waarin alleen wordt beloofd dat het werk wordt gedaan, laat de to-do openstaan.

Als een to-do gaat over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, staat dat resultaat onder **Details** bij **Klaar als**. Je eigen deel versturen sluit de to-do niet: hij blijft onder **Wacht op anderen** staan totdat een bericht het resultaat bevestigt. Daarna wordt hij vanzelf gesloten met het resultaat en **Ongedaan maken**. Als er niets binnenkomt tegen de tijd dat je erachteraan moet, komt de to-do terug met **Schrijf een herinnering**. Vertel in de chat wat als afgerond telt als je dat wilt veranderen.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de conversatie is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vermeldt wat hij heeft gecontroleerd. Als er iets afwijkt, je akkoord is overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Als het antwoord al bij een andere to-do staat, bijvoorbeeld een reactie op een bericht aan iemand, wordt de to-do waarop je wacht in plaats daarvan gesloten en verwijst hij naar die andere to-do. Je kunt dit met **Ongedaan maken** terugdraaien. Zo hoort één antwoord bij één to-do.

Als het resultaat op een openbare webpagina komt te staan die in de berichten wordt genoemd, zoals een artikel waarin jij wordt genoemd, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Als het resultaat erop staat en dat nog niet zo was toen de to-do begon te wachten, wordt het op dezelfde manier gecontroleerd voordat de to-do wordt gesloten. Je Machine leest de pagina alleen zoals elke bezoeker dat kan en verstuurt niets.

Staat het resultaat niet op de pagina en is de deadline nog niet voorbij, dan leest je Machine de pagina de ochtend na de deadline nog een keer. In alle andere gevallen komt de to-do terug zoals hierboven, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, gaat van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je een paar dagen weg bent geweest. Niets nieuws betekent dat er geen nieuw bericht bij is gekomen en dat jij er niets mee hebt gedaan, zoals een chatbericht sturen, iets bewerken of snoozen. Alleen openen telt niet.

Dringende to-do's, to-do's die binnenkort moeten gebeuren en to-do's waarvan iets onderweg is, blijven onder Voor jou staan. Dat geldt ook voor belangrijke to-do's, to-do's die erger worden als je wacht, to-do's die je hebt beloofd en to-do's die aan een doel bijdragen, tenzij ze hun nut verliezen. Met **Alles afwijzen** markeer je na één bevestiging elke to-do onder Ouder als niet nodig, net als met **Niet nodig** één voor één. Je kunt dit terugdraaien met **Ongedaan maken**. Zodra er iets nieuws met een to-do gebeurt, komt hij terug onder Voor jou.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer **Nog nodig?**. Met **Niet nodig** sluit je hem; je kunt dat terugdraaien met **Ongedaan maken**. Met **Houden** blijft de to-do staan en vraagt hij het nooit opnieuw. Als je een week later nog steeds niet hebt gereageerd, wordt de to-do ingeklapt onder Komt later terug. Hij telt dan niet meer mee voor het aantal op het appicoon en het ochtendoverzicht. Openen, een chatbericht, een bewerking, snoozen of een nieuw bericht haalt hem terug.

Een project waar een week niets is gebeurd en geen open to-do's bij staan, kan één to-do krijgen met een concrete volgende stap. Dat gebeurt maximaal drie keer per week. Zie [Projecten](projects.md).

Als er niets is dat je aandacht nodig heeft, rust je Machine en is je lijst leeg. Tijdens een controle wordt hij actief en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen een bepaald soort. Op je telefoon en computer staat dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, is niet Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook direct over naar de andere keuze: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De regel bovenaan de lijst vermeldt je laatste ochtend- of avondoverzicht en wat erin is meegeteld, bijvoorbeeld **Avondoverzicht van gisteren** · 12 afgerond, 3 open. Tik erop om dat overzicht opnieuw te lezen, met **Kopiëren** om het ergens te plakken. Zodra je het opent of op de **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Als er meer dan drie extra items tegelijk bovenaan staan, zoals het overzicht, installatiestappen, een mijlpaal, een aanbod of Net gedaan, worden ze samengevouwen in één regel met hun namen. Wat het meest van je vraagt, staat vooraan. Tik op een naam om dat item te openen, of op **Alle** met het aantal om ze allemaal te openen, ook de items waarvan de naam niet past. Drie of minder items blijven staan zoals ze zijn. Een gebruikslimiet, **Wacht op jou** en andere meldingen worden nooit samengevouwen.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat vandaag is afgerond en wat nog openstaat voor Werk en Privé, of alleen voor de categorie die je hebt geselecteerd.

Bij een to-do in een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen waaruit hij mag lezen en waarnaar hij mag versturen, verhuizen mee. Met **Ongedaan maken** in de melding zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waar hij vandaan komt daar staan, wordt hij vanzelf naar dat gebied verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt vanzelf verplaatst zodra duidelijk is waar hij hoort. Tot die tijd staat er geen Werk of Privé bij en blijft hij privé.

Een to-do kan de berichten waar hij vandaan komt altijd lezen. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt gelabeld, telt als Privé. Mail voor een ander bedrijf van jou komt bij de to-do's van dat bedrijf terecht. Een to-do over je eigen leven, zoals familie die naar je werkadres schrijft, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar je hem hebt neergezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie hij wordt gedeeld, nooit waar hij op reageert: een reactie gaat altijd naar de plek van het gesprek, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do reageert nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij wordt nooit weergegeven in een Werk-Fleet of Team-Graph.

Als er twee of meer to-do's wachten, loopt **Doorlopen** in de kop van Voor jou ze één voor één langs, in de volgorde van de lijst. Je ziet elk concept volledig, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen**, **Niet nodig** en **Overslaan**. Op een telefoon staan Snoozen en Niet nodig onder **⋯**.

Met Gedaan en Niet nodig sluit je de to-do en ga je door. Je kunt dit ongedaan maken met Ongedaan maken. Op een computer start `O` het doorlopen. Met Enter verstuur je wat op het scherm staat, met `C` vraag je wijzigingen, met `D` markeer je de to-do als gedaan, met `S` snooze je hem, met `N` markeer je hem als niet nodig, met `→` sla je hem over, met `←` ga je terug naar een overgeslagen to-do, met `Z` maak je de vorige actie ongedaan en met Esc stop je. Bij elke knop staat de bijbehorende toets. De knop laat zien hoelang de actie duurt als je in jouw tempo werkt, bijvoorbeeld ‘2 min’. Er wordt niets verstuurd voordat je het goedkeurt.

Met **Wijzigingen vragen** verschijnt er een invoerveld in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. Daarna toont de to-do **Bezig met herschrijven…** met jouw tekst. Met Enter ga je verder terwijl de tekst wordt herschreven. Als het nieuwe concept klaar is, verschijnt het aan het einde van de reeks met het label **Nieuw concept**.

Als er onder het invoerveld een wijziging wordt voorgesteld, tik je erop om die meteen aan te vragen.

Een to-do waarin je iets wordt gevraagd, wordt ook meegenomen: met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, worden toegevoegd zodra ze klaar zijn. Aan het einde zie je hoeveel er is verstuurd of gesloten en hoeveel nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten in WhatsApp, Telegram en Signal komen binnen na ongeveer 15 seconden. Hij controleert de binnengekomen berichten zodra er 40 berichten klaarstaan of het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 tegelijk gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht binnenkomt. Bij Controles onder Koppelingen staat ‘'s Nachts gepauzeerd, haalt de achterstand om 06:30 in’. Klik, typ of scroll in de app, schrijf iets in de chat of tik 's nachts op een to-do en de controles gaan weer zoals gewoonlijk door, totdat je een uur weg bent geweest. Met **Nu checken** start je altijd meteen een controle.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om hem te zien, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, tik je bovenaan op **Gecontroleerd 10:03**: je ziet wat er bij de laatste controle is gelezen en wat ermee is gebeurd, met **Nu checken**. Op die plek staat ook wanneer een controle plaatsvindt, is mislukt of te laat is. Je kunt er ook naar vragen in de chat.

LinkedIn, X en Salesflare hebben hun eigen ritme.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er een regel boven je to-do's met wat er is gevonden, uit elke gelezen bron. Bijvoorbeeld ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. De regel gaat alleen over die controle: to-do's die al op je lijst stonden, blijven staan zoals ze zijn. Als een nieuwe to-do op een beter moment wacht, zoals je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do uitgesteld tot morgen 08:30’.

Tik op de regel om elke e-mailthread, chat en melding te zien, met het pictogram van de bron: de afzender, het onderwerp of de eerste woorden, en de nieuwe to-do of de reden waarom er niets nodig was, zoals ‘Alleen in cc, een teamgenoot antwoordt’ of ‘Meeting staat al gepland voor donderdag’. Bij een thread wordt geen reden weergegeven als de controle alleen een vage reden opleverde. Tik erop om het bericht en de berichten eromheen te lezen.

De eerste 10 worden weergegeven. Tik eronder om de rest te zien. Een getal na een naam, zoals (3), geeft aan hoeveel nieuwe berichten er in die chat staan. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer weergegeven. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou wordt meegeteld. Je eigen reacties worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of in de lijst gezet. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met daarnaast **Snoozen**. Zie [Doe het](do-it.md) en [Snooze](snooze.md).

Bij **Nakijken en versturen** laat de regel **Aan** zien waar een chatbericht naartoe gaat. Bij een groep staat dat er eerst bij, met de naam en grootte, zoals ‘WhatsApp-groep · Team · 5 personen’. Bij een Slack-thread in een kanaal staat het kanaal onder **Waar**. Bij een privéchat staat de naam van de persoon.

Als een to-do is gekoppeld aan een e-mailgesprek in de [Inbox](inbox.md), wordt het gesprek als afgerond gemarkeerd zodra de laatste open to-do is afgerond. Als je de to-do heropent, wordt het gesprek ook weer geopend. Een chat blijft in de Inbox staan totdat je de chat zelf als afgerond markeert. Een to-do snoozen snoozet het gesprek nooit.

Bij **Wijzigingen vragen** staat wat je kunt aanpassen: hoe je iets aanpakt of, zodra een concept klaarstaat, wat je daarin wilt wijzigen. Als je de tekst gedeeltelijk hebt getypt, blijft die staan als je terugkomt. Met **Annuleren** verwijder je hem.

Na **Wijzigingen opslaan** blijft de to-do staan waar hij stond en blijft het huidige concept zichtbaar, vervaagd en open zoals je het hebt achtergelaten. Het invoerveld sluit en je verzoek staat onder **Je wijziging wordt doorgevoerd…**. **Versturen** verschijnt weer zodra het nieuwe concept klaar is. Dat vervangt het oude concept. Als de wijziging mislukt, blijft het oude concept staan met een korte uitleg.

Onder een klaargezet concept kan **Andere aanpak** staan. Open het om het tweede concept te lezen of houd het eerste. Zie [Doe het](do-it.md) voor uitleg over het tweede concept gebruiken of een wijziging aanvragen.

**Als gedaan markeren** betekent dat de zaak is afgehandeld. Op een computer staat de knop bij de andere knoppen als ze op één regel passen. Op een telefoon is hij direct zichtbaar bij een klaargezette to-do zonder concept of bij een to-do waarin je iets wordt gevraagd. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen uit de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis weg om hem sneller te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld door te reageren in Gmail of Slack of door een meeting bij te wonen? Een dag lang nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokken personen, of een meeting met hen die je hebt bijgewoond, in de accounts aan de Werk- of Privé-kant. Dit wordt niet weergegeven bij de to-do. Het staat in je [export van je kennis](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Zeg in de **Chat** van de to-do als je wilt dat hij op een andere manier wordt afgehandeld. Het antwoord vermeldt alleen wat is gewijzigd, zoals een snooze en tot wanneer. Als iets niet kon worden gewijzigd, bijvoorbeeld een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt op vaste momenten terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt er ook om vragen in de chat, bijvoorbeeld ‘Hernoem dit naar …’. Je titel blijft staan.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van de ander, maar niet na jouw eigen reactie. De to-do vermeldt dan wanneer hij terugkwam en wordt gesorteerd als nieuw. De chat gaat verder waar hij was gebleven, ook na een paar weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, bijvoorbeeld via automatische incasso of een opgeslagen betaalkaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld omdat de afzender bevestigt dat de betaling is ontvangen, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Een to-do die maar tot een bepaald tijdstip van belang was, bijvoorbeeld een bevestiging vóór een meeting, wordt vanzelf gesloten zodra dat tijdstip is verstreken. Hij wordt als ‘Niet langer nodig’ verplaatst naar **Gedaan / afgewezen**. Met **Ongedaan maken** zet je hem een dag lang terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokken personen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het werk al klaar is, bijvoorbeeld omdat iemand is gevraagd en ja heeft gezegd, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat het concept is gemaakt, houdt **Versturen** het tegen: ‘Niet verstuurd: nieuw bericht in de thread’. Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Een reactie die je verstuurt via **Lezen**, telt mee voor dezelfde to-do. Druk nogmaals op **Versturen** om het concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld doordat een feest naar een andere locatie is verplaatst of een boeking is geannuleerd, werkt The Machine zijn to-do's zelf bij. Een to-do die nog nodig is, volgt het nieuwe plan. Als er niets meer te doen is, wordt hij als ‘Niet nodig’ verplaatst naar **Gedaan / afgewezen**. In de chat staat ‘Bijgewerkt:’ met de reden. Met **Ongedaan maken** zet je de to-do een dag lang terug.

Bij je eerste to-do's staat een korte tip met de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en de uitleg dat er niets wordt verstuurd voordat je op **Versturen** drukt. Een tip verdwijnt voorgoed zodra je de bijbehorende knop gebruikt of op × drukt.

Op je eerste dag begroet de bovenkant van To-do's je en staat er wie het langst op je reactie wacht. Die reactie wordt als eerste opgesteld, zodat hij klaarstaat als je begint.

Elke to-do begint met de titel. De regel eronder vermeldt over wie de to-do gaat, de organisatie als het om een organisatie gaat (nooit alleen omdat iemand daar werkt), het project, Werk of Privé en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in Graph te openen.

Bij een naam en organisatie staat de foto of het logo als Graph die heeft, anders de initialen. Bij een logo dat op die grootte niet goed leesbaar is, zoals witte tekst op een transparante achtergrond of een breed woordmerk, worden ook de initialen getoond.

Soms staat er een rustige melding met informatie die ontbreekt, zoals ‘Laatste contact 12 dagen geleden per e-mail; sindsdien niets’. Die wordt weergegeven als het laatste contact oud is of onbeantwoord bleef. Ook kan erin staan welke kanalen niet zijn gekoppeld, zoals WhatsApp. Je Machine vermeldt wat hij niet weet in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast de koppeling.

De titel vermeldt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do houdt zijn titel, met daaronder hoe hij is afgerond, zoals ‘Gedaan: Sam heeft dinsdag getekend’.

Boven het concept staat een vage regel met het bericht waar het vandaan komt en het logo van de bijbehorende dienst. Tik erop om het gesprek in hetzelfde venster als de Inbox te openen: een chat die je rechtstreeks in de chat kunt beantwoorden, met het invoerveld erbij, of een e-mail als thread met **Antwoorden** eronder. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of het om een Slack-reactie of e-mail gaat.

Als het concept is gebaseerd op input van iemand anders, bijvoorbeeld een suggestie van een teamgenoot in Slack, staat dat erbij, zoals ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. Het verdwijnt zodra een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt weergegeven als één gesprek, van oud naar nieuw: de berichten van vóór het bericht waar de to-do over gaat en de reacties erna. In WhatsApp, Telegram of Signal staan je eigen berichten rechts, net als in de app.

Berichten die bij de to-do horen, krijgen het label ‘Deze to-do’ en worden geopend in de weergave, een chat of een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. De rest van een e-mailthread wordt erboven en eronder ingeklapt weergegeven. **Terug naar de to-do**, met een pijl naar links in het menu **⋮**, sluit het gesprek en toont de to-do.

Gebruik in een e-mail- of WhatsApp-gesprek de paperclip, plak een screenshot in je reactie of sleep bestanden naar het gesprek. Zie [Inbox](inbox.md#open-and-reply).

Staat het gesprek in je Inbox, dan opent **Openen in Inbox** in het menu **⋮** het gesprek daar bij hetzelfde bericht. Gebruik de knop Terug van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst worden oudere geciteerde berichten ingeklapt achter **•••**, net als in Gmail. Klik erop om ze te zien. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst `<mailto:…>`.

Lees en scroll door een e-mail terwijl de afbeeldingen nog worden geladen.

Zie [Inbox](inbox.md#open-and-reply) voor uitleg over lange gesprekstitels, afzendernamen en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit zoeken, Graph, antwoorden van Ask of de laatste controle. Het krijgt het label ‘Dit bericht’ of ‘Nieuwe berichten’.

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android wordt hij geopend in de Gmail-app als die op je apparaat staat.

Onder **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige cc-adressen, bcc of een ander antwoordadres. Als er niets aan toe te voegen is, worden er geen details weergegeven.

Bij een reactie in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project, het gebied (tik erop om het te wijzigen), je laatste notitie en het resultaat van een codeagent. Met de titel open je de chat. Een afgeronde to-do blijft kort; het bericht waar hij vandaan komt, staat onder **Details**.

Waarden in aparte codevakken hebben een knop **Kopiëren**. Is de to-do ingeklapt, tik dan eerst op **Meer tonen**. Met Kopiëren zet je alleen de waarde op je klembord, inclusief regeleinden.

Een to-do met ‘Wacht op’ bevat een link naar je laatste bericht aan de ander, waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Als je er een maakt, wordt er niets verstuurd. Als je geen **Werk** of **Privé** kiest, komt de to-do terecht waar hij hoort, op basis van wie en wat het onderwerp is. Hij vindt ook de e-mail op te volgen waarop hij betrekking heeft, zelfs als die ouder is.

Sluit het venster voordat je een to-do toevoegt en je tekst en keuzes staan er de volgende keer weer. Bestanden worden niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14:00’ of ‘over 2 uur’. Dat kan ook in je eigen taal. Het kalenderpictogram bevat snelle opties en **Kies een datum**.
- **Herhaalt**: de to-do komt op vaste momenten terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waar het om gaat, maximaal 5.
- Berichtenpictogram: voeg het bericht toe waar de to-do over gaat. Dat kan een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht zijn dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon maak je met de camera ernaast een foto. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en The Machine leest ze wanneer hij eraan werkt. Alleen bestanden zijn al genoeg: hij vult de to-do in op basis van een PDF- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op volledige grootte te bekijken.
