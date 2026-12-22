---
title: To-do's
area: cards
summary: Eén to-do per zaak die aandacht van je vraagt, klaar voor jouw akkoord. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: f3b5cfc4d924279c
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als iets je aandacht vraagt. Eén to-do per zaak, ook als die over meerdere berichten gaat.

Een chat waarop je al hebt gereageerd, een supportgesprek dat je team afhandelt of een pitch waar niemand om heeft gevraagd, blijft meestal buiten je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze bij elkaar:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of issue, en die is uitgevoerd terwijl je weg was. Deze blijft er maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles waar jij nog iets mee moet, met eerst wat morgen of eerder moet gebeuren. Bij elke to-do staat **Klaargezet** (een concept of resultaat is klaar en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (je moet eerst een keuze maken of reageren; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij weet, zoals een prijs, feit of keuze, staat dat onder de titel), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagelijkse overzicht, een regel dat je alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt de to-do weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij de volgende stap bij iemand anders ligt (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's zonder antwoord op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Bekijk [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, nieuwste eerst, met het tijdstip waarop ze zijn afgerond, zoals ‘Gedaan 5 minuten geleden’. To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte toelichting bij een keuze van je Machine, bijvoorbeeld waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen toelichting. Je Machine gebruikt bronnen uit het eigen gebied van de to-do en laat privé gehouden bronnen buiten beschouwing.

Nadat je iets verstuurt, staat er kort waar de to-do naartoe is gegaan, zoals ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Als je reactie nog gecontroleerd moet worden, staat er ‘Verstuurd. Controleren of dit klaar is…’ terwijl je Machine het leest.

Een reactie waarin alleen wordt beloofd dat het werk wordt gedaan, zoals ‘Ik stuur het dinsdag’, laat de to-do openstaan. In de verzendmelding staat waarom. **Openen** brengt je naar de to-do. Je kunt zoeken op titel of op de persoon naar wie het is verstuurd, ook in Later en Gedaan.

Bij **Voor jou** staan eerst to-do's die te laat zijn of morgen of eerder moeten gebeuren, dan vragen uit je Fleet, daarna vervolgacties van een bord en daarna de rest. Binnen elk onderdeel staan de nieuwste eerst. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij klaar is. Alleen de markering verandert. In de andere open groepen staan to-do's die te laat zijn of morgen of eerder moeten gebeuren eerst, gevolgd door de rest, nieuwste eerst. In de zijbalk staat alles in dezelfde volgorde.

Na wat binnenkort moet gebeuren, volgen de belangrijkste to-do's. To-do's die hun nut verliezen, komen onderaan. Je Machine bepaalt dit op basis van wat hij al weet: hoe belangrijk iets is, een belofte die je hebt gedaan, een deadline deze week, hoe goed je de mensen kent en of wachten het erger of minder relevant maakt. Je hoeft niets in te stellen en het kost geen extra AI-gebruik.

Als [doelen](dashboard.md) zijn ingeschakeld, komen to-do's die een van je doelen vooruithelpen vóór andere to-do's die niet binnenkort moeten gebeuren. Er staat **Helpt:** met daaronder het doel.

**Lijkt gedaan** betekent dat je Machine een teken heeft gevonden dat het werk klaar is. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat het werk klaar is, wordt de to-do na een dag automatisch gesloten, met **Ongedaan maken**. Anders blijft hij wachten tot je **Als gedaan markeren** kiest.

Als een bericht laat zien dat het werk klaar was voordat de eerste melding gepland stond, wordt de to-do gesloten met **Ongedaan maken** en vervalt de melding.

Een to-do waarvoor alleen een reactie nodig is, wordt automatisch gesloten zodra je Machine het antwoord leest dat je hebt verstuurd, bijvoorbeeld in Gmail of Slack. Alleen een emoji of een reactie waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example voor sam@acmecorp.example, staat dat duidelijk bij de to-do: ‘Dit is niet Sam Lee.’ De afzender wordt weergegeven met zijn eigen adres, nooit met de naam die hij heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do die nog op iemand anders wacht, bijvoorbeeld op een review of reactie, staat **Wacht op:** met die stap. De to-do blijft bij **Wacht op anderen** staan totdat een nieuw bericht of het volgende controlemoment hem terugbrengt. Wil je alleen op hun reactie wachten, vraag dan in de chat van de to-do om geen herinnering.

Een to-do die op een datum wacht, komt onder **Komt later terug** te staan en laat zien wanneer hij terugkomt. Als je Machine een controle heeft beloofd, voert hij die dan uit en laat hij zien wat hij heeft gevonden. Bekijk [Snooze](snooze.md).

Hetzelfde gebeurt nadat je een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline als die later vandaag valt, of de volgende ochtend als die al voorbij is. Er staat op wie hij nog wacht en de knop is **Schrijf een herinnering**: een korte conceptreactie die je kunt nakijken en versturen. De eerdere samenvatting staat onder **Details**.

Open het gesprek via de bronregel van de to-do om zelf een herinnering te schrijven. Zodra die is verstuurd, gaat de to-do terug naar **Wacht op anderen** tot de volgende controle. Als jij degene was die moest reageren, kan de to-do naar **Gedaan** gaan zodra de reactie de zaak afhandelt. Een reactie waarin alleen wordt beloofd dat het werk wordt gedaan, laat de to-do openstaan.

Als een to-do gaat over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, staat dat bij **Details** onder **Klaar als**. Als jij jouw deel verstuurt, wordt de to-do niet gesloten. Hij blijft bij **Wacht op anderen** staan totdat een bericht het resultaat bevestigt. Daarna wordt hij automatisch gesloten met het resultaat en **Ongedaan maken**. Als er niets binnenkomt voordat het tijd is om erachteraan te gaan, komt de to-do terug met **Schrijf een herinnering**. Vertel in de chat wat als klaar moet tellen als je dat wilt aanpassen.

Voordat de to-do wordt gesloten, controleert je Machine het resultaat aan de hand van wat in de thread is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als die overeenkomen en vertelt wat hij heeft gecontroleerd. Als er iets afwijkt, ze je akkoord hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Als hun antwoord al bij een andere to-do staat, bijvoorbeeld een reactie op hen, wordt de wachtende to-do gesloten en verwijst die naar de andere to-do, met **Ongedaan maken**. Zo hoort één antwoord bij één to-do.

Als het resultaat zichtbaar wordt op een openbare webpagina die in de berichten wordt genoemd, bijvoorbeeld een artikel waarin je wordt vermeld, leest je Machine die pagina wanneer het tijd is om erachteraan te gaan. Als het resultaat erop staat en dat nog niet zo was toen de to-do begon te wachten, controleert hij dat op dezelfde manier voordat hij de to-do sluit. Je Machine leest alleen de pagina, zoals elke bezoeker, en verstuurt niets.

Staat het resultaat niet op de pagina en is de deadline nog niet voorbij, dan leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waarmee een week niets nieuws is gebeurd, gaat van Voor jou naar **Ouder**, zodat nieuwe to-do's bovenaan staan als je een paar dagen weg bent geweest. Niets nieuws betekent dat er geen nieuw bericht bij is gekomen en dat jij er niets mee hebt gedaan, zoals een chatbericht, bewerking of snooze. Alleen kijken telt niet mee.

Dringende to-do's, to-do's die binnenkort moeten gebeuren en to-do's waarvan iets verstuurd gaat worden, blijven bij Voor jou staan. Dat geldt ook voor belangrijke to-do's, to-do's die erger worden als je wacht, to-do's die je hebt beloofd en to-do's die een doel helpen, tenzij ze hun nut verliezen. **Alles afwijzen** markeert alle to-do's onder Ouder na één bevestiging als niet nodig, net als **Niet nodig** dat één voor één doet, met **Ongedaan maken**. Als er iets nieuws met een to-do gebeurt, komt die terug bij Voor jou.

Een to-do waar een week niemand iets mee heeft gedaan, vraagt één keer: **Nog nodig?** **Niet nodig** sluit de to-do met **Ongedaan maken**. **Houden** laat de to-do staan en de vraag komt niet meer terug. Als je nog een week niet reageert, wordt de to-do ingeklapt onder Komt later terug. Het aantal op het appicoon en in het ochtendoverzicht telt die dan niet meer mee. Als je de to-do opent, een chatbericht stuurt, iets bewerkt, snoozet of een nieuw bericht ontvangt, komt hij terug.

Eén keer per week kan een project waar niets meer gebeurt en geen openstaande to-do's heeft, een to-do krijgen met één concrete volgende stap. Dat gebeurt maximaal drie keer per week. Bekijk [Projecten](projects.md).

Als niets je aandacht vraagt, rust je Machine uit met een lege lijst. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat op de regel, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen één soort. Op je telefoon en computer geldt dezelfde keuze. Als Werk of Privé is ingeschakeld, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, bijvoorbeeld een onderdeel dat steeds opnieuw opstart, is geen Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook direct naar de andere weergave: tik bij **Alleen privé** op **Werk** of **Alles tonen**.

De regel bovenaan de lijst vermeldt je laatste ochtend- of avondoverzicht en wat daarin is meegeteld, zoals **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om het overzicht opnieuw te lezen, met **Kopiëren** om het ergens te plakken. Zodra je het opent of op **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Als er meer dan drie extra items tegelijk bovenaan staan, zoals het overzicht, installatiestappen, een mijlpaal, een aanbod of Net gedaan, worden ze samengevouwen tot één regel met hun namen. Wat je aandacht het meest nodig heeft, staat eerst. Tik op een naam om dat item te openen of tik op **Alle** met het aantal om ze allemaal te openen, ook de items waarvan de naam niet past. Bij drie of minder items worden ze afzonderlijk weergegeven. Een gebruikslimiet, **Wacht op jou** en andere meldingen worden nooit samengevouwen.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat er vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen het gebied dat je hebt gefilterd.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** kun je het project wijzigen of de to-do ervan loskoppelen. Bekijk [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen waaruit de to-do mag lezen en waarnaar hij mag versturen, verplaatsen mee. Met **Ongedaan maken** bij de melding zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waar de to-do vandaan komt daar staan, wordt hij automatisch naar dat gebied verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en wordt er pas iets verplaatst als je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt automatisch verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij bij geen van beide gebieden en blijft hij privé.

Een to-do kan altijd de berichten lezen waar hij vandaan komt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt aangeduid, telt als Privé. Mail voor een ander bedrijf van jou hoort bij de to-do's van dat bedrijf. Een to-do over je privéleven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of neergezet, blijft altijd staan waar je hem hebt gezet. Werk of Privé bepaalt waar een to-do wordt weergegeven en met wie hij wordt gedeeld, nooit waarvandaan hij antwoordt. Een reactie gaat altijd naar het gesprek zelf, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do reageert nog steeds vanaf het werkadres waarop de e-mail is binnengekomen en verschijnt nooit in een Werk-Fleet of Team-Graph.

Als er twee of meer to-do's wachten, loopt **Doorlopen** in de kop van Voor jou ze één voor één langs, in de volgorde van de lijst. Je ziet elk concept volledig, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen**, **Niet nodig** en **Overslaan**. Op een telefoon staan Snoozen en Niet nodig onder **⋯**.

Gedaan en Niet nodig sluiten de to-do en gaan verder, met Ongedaan maken. Op een computer start `O` het doorlopen. Met Enter verstuur je wat op het scherm staat, met `C` vraag je wijzigingen, met `D` markeer je de to-do als gedaan, met `S` snooze je hem, met `N` markeer je hem als niet nodig, met `→` sla je hem over, met `←` ga je terug naar een overgeslagen to-do, met `Z` maak je een actie ongedaan en met Esc stop je. Bij elke knop staat de bijbehorende toets. De knop laat zien hoelang het duurt als je jouw tempo aanhoudt, bijvoorbeeld ‘2 min’. Er wordt niets verstuurd voordat je akkoord geeft.

Met **Wijzigingen vragen** verschijnt een invoerveld in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. Daarna staat bij de to-do **Bezig met herschrijven…** met je tekst erbij. Met Enter ga je verder terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, verschijnt het aan het einde van de reeks met de markering **Nieuw concept**.

Als er onder het invoerveld een wijzigingssuggestie staat, tik je erop om die wijziging meteen aan te vragen.

Een to-do met een vraag voor jou staat ook in de reeks: met **Antwoorden** geef je antwoord. To-do's die nog worden voorbereid, komen erbij zodra ze klaar zijn. Aan het einde zie je hoeveel er zijn verstuurd of gesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen na ongeveer 15 seconden. Je Machine controleert de binnengekomen berichten zodra er 40 berichten wachten of het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog steeds gelezen en bewaard, en om 06:30 tegelijk gecontroleerd, zodat je to-do's klaarstaan vóór je ochtendoverzicht. Bij Controles onder Koppelingen staat ‘'s Nachts gepauzeerd, haalt de achterstand om 06:30 in’. Klik, typ of scroll je in de app, schrijf je in de chat of tik je 's nachts op een to-do, dan gaan de controles gewoon door totdat je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen meteen gelezen. Als er niets openstaat, tik je op de regel van je Machine om de controle te bekijken, met **Details**. Daarmee open je Controles onder Koppelingen. Als er to-do's openstaan, tik je bovenaan op **Gecontroleerd 10:03**. Je ziet dan wat er bij de laatste controle is gelezen en wat daaruit is voortgekomen, met **Nu checken**.

Op die plek staat ook wanneer een controle wordt uitgevoerd, is mislukt of te laat is. Tik er nogmaals op om de details te sluiten, ook als er een controle bezig is. Je kunt er ook naar vragen in de chat.

LinkedIn, X en Salesflare hebben hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's wat je Machine heeft gevonden in alle gelezen bronnen, bijvoorbeeld ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. Dit gaat alleen over die controle. To-do's die al op je lijst staan, blijven zoals ze zijn. Als een nieuwe to-do op een beter moment wacht, bijvoorbeeld tot je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do vastgehouden tot morgen 08:30’.

Tik op de regel om elke e-mailthread, chat en melding te zien, met het pictogram van de bron. Je ziet wie het heeft geschreven, het onderwerp of de eerste woorden, en de nieuwe to-do of de reden dat er niets nodig was, zoals ‘Alleen in cc, een teamgenoot reageert’ of ‘Meeting staat al gepland voor donderdag’. Als de controle alleen een vage reden opleverde, staat er geen reden bij de thread. Tik erop om het bericht te lezen, met de berichten eromheen.

De eerste 10 worden weergegeven. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer weergegeven. De regel blijft 12 uur na de controle staan.

Alleen e-mail aan jou wordt meegeteld. Je eigen reacties worden gelezen voor context en beloftes, maar tellen niet als nieuwe e-mail. E-mails die The Machine zelf naar jou stuurt, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of weergegeven. E-mail over facturering, je proefperiode of een uitnodiging wordt zoals gewoonlijk gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met daarnaast **Snoozen**. Bekijk [Doe het](do-it.md) en [Snooze](snooze.md).

Bij **Nakijken en versturen** laat de regel **Aan** zien waar een chatbericht naartoe gaat. Bij een groep staat dat er eerst bij, met de naam en grootte, zoals ‘WhatsApp-groep · Team · 5 personen’. Bij een Slack-thread in een kanaal staat het kanaal onder **Waar**. Bij een privéchat staat de persoon.

Als een to-do is gekoppeld aan een e-mailgesprek in de [Inbox](inbox.md), wordt het gesprek als gedaan gemarkeerd wanneer de laatste openstaande to-do is afgerond. Als je de to-do heropent, wordt het gesprek ook weer geopend. Een chat blijft in de Inbox staan totdat je de chat zelf als gedaan markeert. Als je een to-do snoozet, wordt het gesprek nooit gesnoozed.

Bij **Wijzigingen vragen** staat wat je wilt veranderen: hoe iets moet gebeuren of, zodra een concept klaarstaat, wat je eraan wilt aanpassen. Laat je tekst onafgemaakt staan, dan staat die er nog als je terugkomt. Met **Annuleren** gooi je hem weg.

Na **Wijzigingen opslaan** blijft de to-do op dezelfde plek staan, met het huidige concept vervaagd maar nog zichtbaar zoals je het hebt achtergelaten. Het invoerveld sluit en je verzoek verschijnt onder **Je wijziging wordt doorgevoerd…** (**Ermee bezig…** voor een bericht uit de chat van de to-do; dat kan ook een vraag zijn). **Versturen** verschijnt weer met het nieuwe concept, dat het oude vervangt. Als de wijziging mislukt, blijft het oude concept staan met een korte reden.

Onder een klaargezet concept kan **Andere aanpak** staan. Open die optie om het tweede concept te lezen of houd het eerste. Bekijk [Doe het](do-it.md) voor meer informatie over het tweede concept gebruiken of een wijziging aanvragen.

**Als gedaan markeren** betekent dat het is afgehandeld. Op een computer staat de knop tussen de andere knoppen als die op één regel passen. Op een telefoon is de knop zichtbaar bij een klaargezette to-do zonder concept of bij een to-do met een vraag voor jou. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst, met **Ongedaan maken** in de melding. Veeg de melding weg of sleep hem met de muis van het scherm om hem sneller te sluiten. De wijziging blijft behouden.

Heb je het ergens anders gedaan, bijvoorbeeld gereageerd in Gmail of Slack of een meeting bijgewoond? Tot een dag nadat je **Als gedaan markeren** hebt gekozen, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokken personen, of een meeting met hen die je hebt bijgewoond, op de accounts van Werk of Privé. Dit wordt niet bij de to-do getoond. Het hoort bij je [export van kennis](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat het op een andere manier wordt afgehandeld, zeg dat dan in de **Chat** van de to-do. In het antwoord staat alleen wat er is gewijzigd, bijvoorbeeld een snooze en tot wanneer. Als iets niet kon worden gewijzigd, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: geef de to-do aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om de to-do te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Pak dit op**: draag het hele resultaat over, niet alleen deze stap. Dit opent boven de to-do. Beschrijf hoe succes eruitziet, hoelang het mag duren en wat je grenzen zijn. Je Machine maakt een plan, bereidt to-do's voor en volgt ze op totdat het doel is bereikt of je stopt. Je keurt elke verzending nog steeds goed. Bekijk [Doelen](dashboard.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert hiervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt er ook om vragen in de chat, bijvoorbeeld ‘Hernoem dit naar …’. Je titel blijft behouden.

Met **Heropenen** komt een gesloten to-do terug. Hij komt ook automatisch terug als er iets nieuws gebeurt, zoals een nieuw bericht van die persoon, maar niet bij je eigen reactie. Daarna staat erbij wanneer de to-do is teruggekomen en wordt hij als nieuw gesorteerd. De chat gaat verder waar die gebleven was, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals via automatische incasso of een opgeslagen kaart, worden dat niet. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld doordat de afzender bevestigt dat je betaling is ontvangen, wordt de to-do automatisch gesloten. Met **Ongedaan maken** kun je hem een dag lang terugzetten.

Een to-do die alleen tot een bepaald tijdstip relevant was, zoals een bevestiging vóór een meeting, wordt na dat tijdstip automatisch gesloten. Hij komt bij **Gedaan / afgewezen** te staan als ‘Niet langer nodig’. Met **Ongedaan maken** kun je hem een dag lang terugzetten.

Voordat een bericht of overdracht voor iemand als klaar wordt weergegeven, controleert je Machine je recente chats met de betrokken personen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat iets al is geregeld, bijvoorbeeld omdat iemand erom is gevraagd en ja heeft gezegd, wordt de to-do automatisch gesloten. Met **Ongedaan maken** kun je hem een dag lang terugzetten.

Als iemand anders een bericht heeft gestuurd in hetzelfde gesprek nadat het concept is gemaakt, houdt **Versturen** de verzending tegen: ‘Niet verstuurd: nieuw bericht in de thread’. Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Een reactie die je via **Lezen** verstuurt, telt mee voor dezelfde to-do. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld als een feest naar een andere locatie verhuist of een boeking vervalt, werkt The Machine zijn to-do's automatisch bij. Een to-do die nog relevant is, volgt het nieuwe plan. Een to-do waarvoor niets meer hoeft te gebeuren, komt bij **Gedaan / afgewezen** te staan als ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met de reden. Met **Ongedaan maken** kun je hem een dag lang terugzetten.

Bij je eerste to-do's staat een korte tip met de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en de uitleg dat er niets wordt verstuurd voordat je op **Versturen** drukt. Een tip verdwijnt definitief zodra je de bijbehorende knop gebruikt of op × drukt.

Op je eerste dag heet de bovenkant van To-do's je welkom en staat er wie het langst op je reactie wacht. Die reactie wordt als eerste opgesteld, zodat hij klaarstaat wanneer je er bent.

Elke to-do begint met de titel. De regel eronder vermeldt waar de to-do staat, wanneer de deadline is, hoe vaak hij terugkomt, om wie het gaat, de organisatie als die relevant is (nooit alleen omdat iemand daar werkt), het project, Privé als je alle to-do's bekijkt en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Dat je de to-do zelf hebt toegevoegd, het gebied waar hij bij hoort en het volledige herhaalritme staan onder **Details**. Terwijl The Machine eraan werkt, bijvoorbeeld met ‘Aan het voorbereiden…’ of ‘3 vervolgacties schrijven…’, pulseert er een klein puntje naast de tekst. Als je apparaat minder beweging vraagt, blijft het puntje stilstaan.

Bij een langere samenvatting of concept worden de eerste regels getoond, met ‘…’ aan het einde. Met **Meer tonen** open je de rest.

Bij een naam en organisatie wordt een foto of logo getoond als die in de Graph staat. Anders worden de initialen weergegeven. Een logo dat op dat formaat niet goed leesbaar is, zoals witte tekst op een transparante achtergrond of een breed woordmerk, wordt ook door initialen vervangen.

Soms staat er een rustige melding met wat niet bekend is, zoals ‘Laatste contact 12 dagen geleden per e-mail; sindsdien niets.’ Die wordt getoond als het laatste contact met die persoon lang geleden is of nog onbeantwoord staat. Ook kan de melding kanalen noemen die niet zijn gekoppeld, zoals WhatsApp. Je Machine zegt wat hij niet weet in plaats van iets te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

Een titel zegt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do behoudt zijn titel, met daaronder hoe het is afgelopen, zoals ‘Gedaan: Sam heeft dinsdag getekend’.

Boven het concept staat één lichte regel met het bericht waar het vandaan komt, met het logo van de dienst. Tik erop om het gesprek in hetzelfde venster als de Inbox te openen: bij een chat kun je reageren in de chat zelf, met het invoerveld erbij. Bij een e-mail staat de thread met **Antwoorden** eronder. Het concept toont het logo van de bestemming, zodat je meteen ziet of het om een Slack-reactie of e-mail gaat.

Als het concept is gebaseerd op iemands bijdrage ergens anders, zoals een suggestie van een teamgenoot in Slack, staat dat op een regel, bijvoorbeeld ‘Gebaseerd op Sam in #ops’. Tik erop om dat bericht te lezen. De regel verdwijnt wanneer een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de reacties erna. In WhatsApp, Telegram en Signal staan je berichten rechts, net als in de app.

Berichten die bij de to-do horen, zijn gemarkeerd als ‘Deze to-do’ en worden geopend in de weergave, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. Bij een e-mail wordt de rest van de thread erboven en eronder ingeklapt weergegeven. Met **Terug naar de to-do**, in het menu **⋮** met een pijl naar links, sluit je het gesprek en keer je terug naar de to-do.

Gebruik in een e-mail- of WhatsApp-gesprek de paperclip, plak een screenshot in je reactie of sleep bestanden naar het gesprek. Bekijk [Inbox](inbox.md#open-and-reply).

Staat het gesprek in je Inbox, dan opent **Openen in Inbox** in het menu **⋮** het gesprek daar bij hetzelfde bericht. Gebruik de knop Terug van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst worden oudere berichten die erin zijn geciteerd ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoorheen scrollen terwijl de afbeeldingen nog laden.

Bekijk [Inbox](inbox.md#open-and-reply) voor lange gesprekstitels, afzendernamen en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle, met de markering ‘Dit bericht’ (of ‘Nieuwe berichten’).

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop die is binnengekomen. Op Android opent de e-mail in de Gmail-app als je die hebt.

Bij **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets toe te voegen is, wordt er niets weergegeven.

Bij een reactie in een Slack-thread staat ook wat er vóór de thread is gezegd. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Bij **Details** staan de naam, het project en het gebied (tik erop om iets te wijzigen), het herhaalritme, wanneer de to-do is binnengekomen en wie hem heeft toegevoegd, je laatste notitie en het resultaat van een programmeeragent. De titel opent de chat. Een afgeronde to-do blijft kort; het bericht waar die vandaan komt, staat onder **Details**.

Waarden in aparte codevakken hebben een knop **Kopiëren**. Als de to-do is ingeklapt, tik je eerst op **Meer tonen**. Met Kopiëren zet je alleen de waarde op je klembord, inclusief regeleinden.

Een to-do met ‘Wacht op’ linkt naar je laatste bericht aan die persoon, waarop je wacht: ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do toe voor wat dan ook. Als je er een maakt, wordt er niets verstuurd. Als je niet **Werk** of **Privé** kiest, komt de to-do terecht waar hij thuishoort, op basis van wie en waarover hij gaat. Ook wordt de e-mail gevonden waarop de to-do een vervolg is, zelfs als die ouder is.

Als je het venster sluit voordat je de to-do toevoegt, staan je tekst en keuzes er de volgende keer nog. Bestanden worden niet bewaard. Met **Weggooien** verwijder je ze uit het bericht.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14:00’ of ‘over 2 uur’. Dat kan ook in je eigen taal. Het kalendericoon bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Bekijk [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waar de to-do over gaat, maximaal 5.
- Berichticoon: voeg het bericht toe waar de to-do over gaat: een e-mail, Slack-, Teams-, WhatsApp-, Telegram- of ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een screenshot of sleep bestanden naar het formulier. Op een telefoon kun je met de camera ernaast een foto maken. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en The Machine leest ze wanneer hij eraan werkt. Alleen bestanden zijn genoeg: hij vult de to-do in op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op ware grootte te bekijken.
