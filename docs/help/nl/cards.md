---
title: To-do's
area: cards
summary: Eén to-do voor alles waarvoor jij iets moet doen, klaar voor jouw akkoord. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 64217a1b6e2ad938
---
Je Machine leest alles wat nieuw is en maakt alleen een to-do als jij iets moet doen. Eén to-do per kwestie, hoeveel berichten er ook bij horen.

Een chat waarop je al hebt geantwoord, een supportgesprek dat je team afhandelt of een voorstel waar niemand om heeft gevraagd, komt meestal niet op je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of issue dat is verwerkt terwijl je weg was. Die blijft staan totdat je op **Begrepen** tikt, maximaal een dag. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles waar jij nog iets mee moet, met bovenaan wat uiterlijk morgen moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar; met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (je moet eerst iets beslissen of beantwoorden; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij hebt, zoals een prijs, feit of keuze, staat er onder de titel wat dat is), **Aan het voorbereiden…** (je Machine werkt eraan) of, bij een meetingbriefing of het dagelijkse overzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop je nog geen antwoord hebt gegeven bij **Nog nodig?** (hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, nieuwste eerst, met het tijdstip waarop ze zijn afgerond, zoals ‘Gedaan 5 minuten geleden’. To-do's die al afgerond lijken, zijn gemarkeerd met **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte toelichting op een keuze die je Machine heeft gemaakt, bijvoorbeeld waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen toelichting. Je Machine gebruikt bronnen uit het eigen gebied van de to-do en laat privé gehouden bronnen buiten beschouwing.

Nadat je iets hebt verstuurd, staat er kort waar de to-do naartoe is gegaan, bijvoorbeeld ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Als je antwoord nog gecontroleerd moet worden, staat er ‘Verstuurd. Controleren of dit klaar is…’ terwijl je Machine het leest.

Een antwoord waarin alleen wordt beloofd dat het werk wordt gedaan, zoals ‘Ik stuur het dinsdag’, houdt de to-do open. In de verzendmelding staat waarom. Met **Openen** ga je naar de to-do. Zoeken vindt de to-do op titel of op de ontvanger, ook in Later en Gedaan.

Bij **Voor jou** staan eerst to-do's die te laat zijn of uiterlijk morgen moeten gebeuren, daarna vragen van je Fleet, dan vervolgacties van een bord en vervolgens de rest. Binnen elke groep staan de nieuwste eerst. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij klaar is. Alleen de markering verandert. In de andere open groepen staan eerst de to-do's die te laat zijn of uiterlijk morgen moeten gebeuren, daarna de rest, nieuwste eerst. De zijbalk houdt dezelfde volgorde aan.

Na wat binnenkort moet gebeuren, komen de to-do's die er het meest toe doen. To-do's die hun nut verliezen, staan onderaan. Je Machine bepaalt dit op basis van wat hij al weet: hoe belangrijk iets is, of je iets hebt beloofd, een deadline deze week, hoe goed je de betrokkenen kent en of wachten de situatie erger of minder relevant maakt. Je hoeft niets in te stellen en er zijn geen extra AI-kosten.

Als [doelen](dashboard.md) zijn ingeschakeld, komt een to-do die een van je doelen dichterbij brengt vóór andere to-do's die niet binnenkort moeten gebeuren. Er staat dan **Helpt:** met het doel eronder.

**Lijkt gedaan** betekent dat je Machine een aanwijzing heeft gevonden dat het werk klaar is. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat de to-do klaar is, wordt hij na een dag automatisch gesloten, met **Ongedaan maken**. Anders wacht hij tot je op **Als gedaan markeren** tikt.

Als een bericht laat zien dat het werk al was gedaan voordat de eerste melding was gepland, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do waarop je alleen hoeft te antwoorden, wordt automatisch gesloten zodra je Machine het antwoord leest dat je hebt verstuurd, bijvoorbeeld in Gmail of Slack. Alleen een emoji of een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: ‘Dit is niet Sam Lee.’ De afzender wordt weergegeven met het eigen adres, nooit met de naam die hij heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een beoordeling of antwoord, staat **Wacht op:** met die stap. De to-do blijft bij **Wacht op anderen** staan totdat een nieuw bericht of het volgende controlemoment hem terugbrengt. Wil je alleen op hun antwoord wachten, vraag dan in de chat van de to-do om geen herinnering.

Een to-do die op een datum wacht, staat onder **Komt later terug** en laat zien wanneer hij terugkomt. Als je Machine heeft beloofd iets te controleren, doet hij dat dan en laat hij zien wat hij heeft gevonden. Zie [Snooze](snooze.md).

Hetzelfde geldt nadat je een vraag hebt teruggesteld: de to-do komt terug op de ochtend voor de deadline, op de deadline als die later op die dag valt, of de volgende ochtend als de deadline al voorbij is. De to-do laat zien op wie hij nog wacht en heeft de knop **Schrijf een herinnering**: een kort concept dat je kunt nakijken en versturen. Het eerdere overzicht staat onder **Details**.

Open het gesprek via de bronregel van de to-do om zelf een herinnering te schrijven. Zodra die is verstuurd, gaat de to-do terug naar **Wacht op anderen** tot de volgende controle. Als jij het antwoord nog moest sturen, kan de to-do naar **Gedaan** gaan zodra het antwoord de kwestie afhandelt. Een antwoord waarin alleen wordt beloofd dat het werk wordt gedaan, houdt de to-do open.

Als een to-do gaat over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, laat **Details** zien wat er moet gebeuren bij **Klaar als**. Je eigen deel versturen sluit de to-do niet. Hij blijft bij **Wacht op anderen** staan tot een bericht het resultaat bevestigt. Daarna wordt hij automatisch gesloten met het resultaat en **Ongedaan maken**. Als er niets binnenkomt voordat het tijd is om erachteraan te gaan, komt de to-do terug met **Schrijf een herinnering**. Vertel in de chat wat als afgerond telt als je dat wilt veranderen.

Voordat hij wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als alles overeenkomt en laat zien wat hij heeft gecontroleerd. Als iets afwijkt, ze je goedkeuring hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug en staat erbij waarom.

Als het resultaat al bij een andere to-do hoort, bijvoorbeeld bij een antwoord aan hen, wordt de wachtende to-do gesloten en verwijst hij naar die andere to-do, met **Ongedaan maken**. Zo leidt één antwoord tot één to-do.

Als het resultaat verschijnt op een openbare webpagina die in de berichten wordt genoemd, bijvoorbeeld een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Als het resultaat op de pagina staat en daar nog niet stond toen de to-do op wachten werd gezet, controleert hij het op dezelfde manier voordat hij de to-do sluit. Hij leest alleen de pagina, zoals iedere bezoeker, en verstuurt nooit iets.

Als het resultaat niet op de pagina staat en de deadline nog niet is verstreken, leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, gaat van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je een paar dagen weg bent geweest. Niets nieuws betekent: geen nieuw bericht en niets wat jij eraan hebt gedaan, zoals een chatbericht, bewerking of snooze. Alleen bekijken telt niet.

Dringende to-do's, to-do's die binnenkort moeten gebeuren en to-do's waarvan iets onderweg is, blijven bij Voor jou. Dat geldt ook voor belangrijke to-do's, to-do's die erger worden als je wacht, to-do's die je hebt beloofd en to-do's die een doel helpen, tenzij ze hun nut verliezen. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's onder Ouder als niet nodig, net zoals **Niet nodig** dat één voor één doet, met **Ongedaan maken**. Als er iets nieuws gebeurt, komt de to-do terug bij Voor jou.

Een to-do waar een week lang niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** Met **Niet nodig** wordt hij gesloten, met **Ongedaan maken**. **Houden** houdt hem open en de vraag wordt niet opnieuw gesteld. Als er nog een week geen antwoord komt, wordt de to-do ingeklapt onder Komt later terug. Het aantal op het appicoon en in het ochtendoverzicht telt hem dan niet meer mee. De to-do komt terug als je hem opent, er een chatbericht of nieuw bericht komt, je hem bewerkt of snoozet.

Een project dat een week stil ligt en geen openstaande to-do's heeft, kan eenmaal per week een to-do krijgen met één concrete volgende stap, maximaal drie per week. Zie [Projecten](projects.md).

Als jij niets hoeft te doen, slaapt je Machine en is je lijst leeg. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen één soort. Op je telefoon en computer geldt dezelfde keuze. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, is niet Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook meteen over naar de andere weergave: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De regel bovenaan de lijst noemt je laatste ochtend- of avondoverzicht en wat erin is meegeteld, bijvoorbeeld **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om dat overzicht opnieuw te lezen, met **Kopiëren** om het ergens te plakken. Zodra je het opent of op **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Als er meer dan drie extra items tegelijk bovenaan staan, zoals het overzicht, installatiestappen, een mijlpaal, een aanbieding of Net gedaan, worden ze samengevouwen tot één regel met hun namen, waarbij wat jij het eerst nodig hebt bovenaan staat. Tik op een naam om dat item te openen, of op **Alle** met het aantal om ze allemaal te zien, ook als een naam niet past. Bij drie of minder worden ze afzonderlijk weergegeven. Een gebruikslimiet, **Wacht op jou** en andere meldingen worden nooit samengevouwen.

Zonder recent overzicht staat er **Vandaag tot nu toe**: wat vandaag is gedaan en wat nog openstaat, voor Werk en Privé of alleen voor de weergave die je hebt gekozen.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je het weg. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen waaruit hij mag lezen en waarnaar hij mag versturen, verhuizen mee. Met **Ongedaan maken** in de melding zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waar hij vandaan komt daar staan, wordt hij automatisch daarnaartoe verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en wordt er niets verplaatst totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra je Machine heeft vastgesteld waar hij hoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan altijd de berichten lezen waar hij vandaan komt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt aangeduid, telt als Privé. Mail voor een ander bedrijf van je gaat naar de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres schrijft, is vanaf het begin Privé.

Werk dat je via een privéaccount bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar je hem hebt gezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie hij wordt gedeeld, nooit waarvandaan hij antwoordt. Een antwoord gaat altijd naar de plek van het gesprek, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen en verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's wachten, loopt **Doorlopen** in de kop van Voor jou ze één voor één langs, in de volgorde van de lijst. Elk concept wordt volledig weergegeven, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen**, **Niet nodig** en **Overslaan**. Op een telefoon staan Snoozen en Niet nodig onder **⋯**.

Gedaan en Niet nodig sluiten de to-do en gaan verder, met Ongedaan maken. Op een computer start `O` de functie, verstuurt Enter wat op het scherm staat, vraagt `C` om wijzigingen, markeert `D` de to-do als gedaan, snoozet `S` hem, markeert `N` hem als niet nodig, slaat `→` hem over, gaat `←` terug naar een overgeslagen to-do, maakt `Z` de laatste actie ongedaan en stopt Esc. Bij elke knop staat de bijbehorende toets. De knop laat zien hoelang de acties duren als je ze op jouw tempo uitvoert, bijvoorbeeld ‘2 min’. Er wordt niets verstuurd voordat je het goedkeurt.

Met **Wijzigingen vragen** verschijnt er een invoervak in plaats van de knoppen. Ctrl+Enter (⌘Enter op een Mac) verstuurt wat je hebt getypt en met Esc ga je terug naar de to-do. De to-do toont daarna **Bezig met herschrijven…** met jouw tekst. Enter gaat verder terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, verschijnt het aan het einde van de reeks, gemarkeerd met **Nieuw concept**.

Als er onder het invoervak een bewerking wordt voorgesteld, tik je erop om die wijziging meteen aan te vragen.

Een to-do waarin je iets wordt gevraagd, komt ook in de reeks: met **Antwoorden** geef je antwoord. To-do's die nog worden voorbereid, doen mee zodra ze klaar zijn. Aan het einde zie je hoeveel er zijn verstuurd of gesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest alle bronnen om de paar minuten, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen na ongeveer 15 seconden. Hij controleert wat er is binnengekomen zodra er 40 berichten wachten of het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden bij de volgende controle meegenomen, binnen een uur.

's Nachts, van 00:00 tot 06:30, staan controles stil. Nieuwe berichten worden nog wel gelezen en bewaard, en om 06:30 samen gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat dan ‘Nachtpauze, inhalen om 06:30’. Klikken, typen of scrollen in de app, iets schrijven in de chat of 's nachts op een to-do tikken, zorgt ervoor dat controles weer gewoon doorgaan totdat je een uur weg bent geweest. **Nu checken** voert altijd meteen een controle uit.

Met **Nu checken** worden alle bronnen direct gelezen. Als er niets openstaat, tik je op de regel van je Machine om **Details** te bekijken. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, tik je bovenaan op **Gecontroleerd om 10:03**. Je ziet dan wat er bij de laatste controle is gelezen en wat dat heeft opgeleverd, met **Nu checken**.

Op die plek staat ook wanneer een controle wordt uitgevoerd, is mislukt of te laat is. Tik er nog een keer op om de details te sluiten, ook als er een controle loopt. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare houden hun eigen tempo aan.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's een regel met wat er is gevonden, uit elke bron die is gelezen. Bijvoorbeeld: ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. De regel gaat alleen over die controle. To-do's die al op je lijst staan, blijven staan zoals ze zijn. Als een nieuwe to-do op een beter moment wacht, zoals op je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do uitgesteld tot morgen 08:30’.

Tik op de regel om elke e-mailthread, chat en melding te bekijken, met het pictogram van de bron: wie het bericht heeft geschreven, het onderwerp of de eerste woorden, en de nieuwe to-do of de reden waarom er niets nodig was, zoals ‘Alleen in cc, een teamgenoot antwoordt’ of ‘Meeting staat al gepland voor donderdag’. Als de controle alleen een vage reden opleverde, wordt er geen reden bij de thread weergegeven. Tik op een item om het te lezen, inclusief de berichten eromheen.

De eerste 10 worden weergegeven. Tik eronder om de rest te bekijken. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat bevat. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer weergegeven. De regel blijft 12 uur na de controle staan.

Alleen e-mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine aan jou, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. E-mail over facturering, je proefperiode of een uitnodiging wordt wel gewoon gelezen.

## De knoppen

Een to-do toont de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met daarnaast **Snoozen**. Zie [Doe het](do-it.md) en [Snooze](snooze.md).

Bij **Nakijken en versturen** laat de regel **Aan** zien waar een chatbericht naartoe gaat. Bij een groep staat dat er eerst bij, met de naam en omvang, bijvoorbeeld ‘WhatsApp-groep · Team · 5 personen’. Bij een Slack-thread in een kanaal staat het kanaal onder **Waar**. Bij een privéchat staat de persoon vermeld.

Als een to-do gekoppeld is aan een e-mailgesprek in de [Inbox](inbox.md), wordt het gesprek als gedaan gemarkeerd wanneer de laatste openstaande to-do is afgerond. Als je de to-do heropent, komt het gesprek terug. Een chat blijft in de Inbox totdat je de chat zelf als gedaan markeert. Als je een to-do snoozet, wordt het gesprek nooit gesnoozed.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe iets moet worden gedaan, of, zodra een concept klaarstaat, wat daarin moet veranderen. Laat je de tekst onafgemaakt staan, dan staat hij er nog als je terugkomt. Met **Annuleren** verwijder je hem.

Na **Wijzigingen opslaan** blijft de to-do op dezelfde plek staan en blijft het huidige concept zichtbaar, vervaagd en open zoals je het hebt achtergelaten. Het invoervak sluit en je verzoek staat onder **Je wijziging wordt doorgevoerd…** (**Ermee bezig…** voor een bericht uit de chat van de to-do, dat ook een vraag kan zijn). **Versturen** verschijnt weer met het nieuwe concept, dat het oude vervangt. Als de wijziging mislukt, blijft het oude concept staan met een korte uitleg.

Onder een klaargezet concept kan **Andere aanpak** staan. Open het om het tweede concept te lezen of houd het eerste. Zie [Doe het](do-it.md) voor meer informatie over het tweede concept gebruiken of om een bewerking vragen.

**Als gedaan markeren** betekent dat het is afgehandeld. Op een computer staat deze knop tussen de andere knoppen als ze op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept of bij een to-do waarin je iets wordt gevraagd. Anders staat hij bovenaan **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis van het scherm om hem eerder te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld door te antwoorden in Gmail of Slack, of door naar een meeting te gaan? Tot een dag nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting met hen waar je bij was, op de accounts van Werk of Privé. Je ziet het niet bij de to-do. Het maakt deel uit van je [export van je kennis](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat de to-do op een andere manier wordt afgehandeld, zeg dat dan in de **Chat**. In het antwoord staat alleen wat er is veranderd, bijvoorbeeld de snooze en tot wanneer. Als iets niet kon worden gewijzigd, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om de to-do te controleren](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Pak dit op**: draag het hele resultaat over, niet alleen deze stap. Beschrijf hoe succes eruitziet en wat je grenzen zijn. Je Machine maakt een plan, bereidt to-do's voor en volgt de voortgang tot het doel is bereikt of je hem stopt. Je keurt nog steeds elke verzending goed. Zie [Doelen](dashboard.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel aangeven waarom: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de to-do een andere naam te geven. Je kunt dat ook in de chat vragen, bijvoorbeeld: ‘Geef het de naam …’. De titel blijft behouden.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van de ander, maar niet als jij zelf antwoordt. De to-do laat dan zien wanneer hij is teruggekomen en wordt weergegeven alsof hij nieuw is. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betalingsgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals via automatische incasso of een opgeslagen kaart, niet. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld doordat de afzender bevestigt dat je betaling is ontvangen, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Een to-do die alleen tot een bepaald tijdstip van belang was, zoals een bevestiging vóór een meeting, wordt na dat tijdstip automatisch gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet meer nodig’. Met **Ongedaan maken** zet je hem een dag lang terug.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld omdat iemand is gevraagd en ja heeft gezegd, wordt de to-do automatisch gesloten. Met **Ongedaan maken** zet je hem een dag lang terug.

Als iemand anders in hetzelfde gesprek heeft geschreven nadat je concept is gemaakt, houdt **Versturen** het tegen: ‘Niet verstuurd: nieuw bericht in de thread’. De to-do toont dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Een antwoord dat je via **Lezen** verstuurt, telt mee voor dezelfde to-do. Druk nog een keer op **Versturen** om je concept alsnog te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een boeking is vervallen, werkt The Machine zijn to-do's zelf bij. Een to-do die nog nodig is, volgt het nieuwe plan. Als er niets meer hoeft te gebeuren, wordt hij verplaatst naar **Gedaan / afgewezen** met de melding ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met de reden. Met **Ongedaan maken** zet je hem een dag lang terug.

Bij je eerste to-do's verschijnt een korte uitleg over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en over het feit dat er niets wordt verstuurd voordat je op **Versturen** tikt. Een uitleg verdwijnt definitief zodra je de bijbehorende knop gebruikt of op × tikt.

Op je eerste dag begroet de bovenkant van To-do's je en staat erbij wie het langst op je antwoord wacht. Dat antwoord wordt als eerste voorbereid, zodat het klaarstaat als je aankomt.

Elke to-do begint met de titel. De regel eronder laat zien waar de to-do staat, wanneer hij moet gebeuren, hoe hij wordt herhaald, over wie hij gaat, de organisatie als die relevant is (niet alleen omdat iemand daar werkt), het project, Privé als je alle to-do's bekijkt en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Onder **Details** staat dat je de to-do zelf hebt toegevoegd, in welk gebied hij staat en wat het volledige herhaalritme is. Terwijl The Machine er nog aan werkt, bijvoorbeeld ‘Aan het voorbereiden…’ of ‘3 vervolgacties schrijven…’, pulseert er zachtjes een stip naast de tekst. Als je apparaat beweging probeert te beperken, blijft de stip stilstaan.

Bij een langer overzicht of concept worden de eerste regels getoond, gevolgd door ‘…’. Met **Meer tonen** open je de rest.

Bij een naam en organisatie wordt een foto of logo getoond als de Graph die heeft, anders de initialen. Als een logo op dat formaat niet goed leesbaar is, bijvoorbeeld witte tekst op een transparante achtergrond of een breed woordmerk, worden ook de initialen getoond.

Soms staat er een rustige melding met wat niet bekend is, zoals ‘Laatste contact 12 dagen geleden via e-mail; sindsdien niets.’ Die verschijnt als het laatste contact met iemand lang geleden of onbeantwoord is en noemt kanalen die niet zijn gekoppeld, zoals WhatsApp. Je Machine vertelt wat hij niet weet in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, open je de betreffende koppeling met **Koppelen** ernaast.

Een titel beschrijft wat er moet gebeuren en verandert alleen als dat ook verandert. Een afgeronde to-do houdt zijn titel, met daaronder hoe hij is afgerond, zoals ‘Gedaan: Sam heeft het dinsdag ondertekend’.

Boven het concept staat een subtiele regel met het bericht waar het concept vandaan komt en het logo van de dienst. Tik erop om het gesprek in hetzelfde venster als de Inbox te openen: een chat kun je beantwoorden als chat, met een invoervak, en een e-mail verschijnt als thread met **Antwoorden** eronder. Het concept toont het logo van de bestemming, zodat je meteen ziet of het om een Slack-antwoord of e-mail gaat.

Als het concept is gebaseerd op iets wat iemand anders elders heeft gezegd, zoals een suggestie van een teamgenoot in Slack, staat dat erbij, bijvoorbeeld ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. De regel verdwijnt wanneer een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, oudste eerst: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je eigen berichten rechts, net als in de app.

De berichten die bij de to-do horen, zijn gemarkeerd met ‘Deze to-do’ en worden volledig weergegeven in een chat of e-mailthread. Met **Eerdere berichten tonen**, of door omhoog te scrollen, laad je oudere berichten. De rest van een e-mailthread staat erboven en eronder ingeklapt. Met **Terug naar de to-do**, gemarkeerd met een pijl-terug in het menu **⋮**, sluit je het gesprek en ga je terug naar de to-do.

Gebruik in een e-mail- of WhatsApp-gesprek de paperclip, plak een screenshot in je antwoord of sleep bestanden naar het gesprek. Zie [Inbox](inbox.md#open-and-reply).

Staat het gesprek in je Inbox, dan opent **Openen in Inbox** in het menu **⋮** het gesprek op dezelfde plek. Gebruik de terugknop van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst worden eerdere geciteerde berichten ingeklapt achter **•••**, net als in Gmail. Klik erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als ruwe tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoor scrollen terwijl de afbeeldingen nog worden geladen.

Zie [Inbox](inbox.md#open-and-reply) voor lange gesprekstitels, afzendernamen en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle. Het is gemarkeerd met ‘Dit bericht’ (of ‘Nieuwe berichten’).

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android opent hij in de Gmail-app als je die hebt.

Bij **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige cc-adressen, bcc of een ander antwoordadres. Als er niets toe te voegen is, zijn er geen details.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied (tik erop om ze te wijzigen), hoe vaak de to-do wordt herhaald, wanneer hij is binnengekomen en wie hem heeft toegevoegd, je laatste notitie en het resultaat van een codeeragent. De titel opent de chat. Een afgeronde to-do blijft beknopt; het bericht waar hij vandaan komt, staat onder **Details**.

Waarden in hun eigen codevak hebben een knop **Kopiëren**. Als de to-do is ingeklapt, tik je eerst op **Meer tonen**. Met Kopiëren zet je alleen de waarde op je klembord, inclusief regeleinden.

Een to-do met ‘Wacht op’ linkt naar je laatste bericht aan de persoon op wie je wacht, bijvoorbeeld ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do voor iets toe. Als je er een maakt, wordt er niets verstuurd. Als je geen **Werk** of **Privé** hebt gekozen, komt de to-do terecht waar hij hoort, op basis van wie en wat erbij hoort. Je Machine zoekt ook de e-mail waarop de to-do een vervolg is, zelfs als die al ouder is.

Sluit de to-do voordat je hem toevoegt en je tekst en keuzes zijn er de volgende keer nog. Bestanden blijven niet staan. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14:00’ of ‘over 2 uur’, ook in je eigen taal. Het kalendericoon bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Zie [Terugkerende to-do’s](recurring.md).
- **Persoon**: koppel maximaal 5 personen of bedrijven aan de to-do.
- Berichtenicoon: voeg het bericht toe waar de to-do over gaat, zoals een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon kun je met de camera ernaast een foto maken. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en The Machine leest ze wanneer hij eraan werkt. Je kunt ook alleen bestanden toevoegen. Je Machine maakt dan de to-do op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op volledig formaat te bekijken.
