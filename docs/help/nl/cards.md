---
title: To-do's
area: cards
summary: Eén to-do voor elke zaak die je aandacht nodig heeft, klaar voor jouw akkoord. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 76efb83261182c11
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als iets je aandacht nodig heeft. Eén to-do per zaak, ook als die meerdere berichten beslaat.

Een chat waarop je al hebt geantwoord, een supportgesprek dat je team afhandelt of een voorstel waar niemand om heeft gevraagd, blijft meestal buiten je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze in groepen:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een probleem. Die is afgerond terwijl je weg was. Hij blijft maximaal een dag staan, totdat je op **Begrepen** tikt. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles waar jij iets mee moet doen, met wat uiterlijk morgen moet gebeuren bovenaan. Bij elke to-do staat **Klaargezet** (er staat een concept of resultaat klaar, en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (er is eerst een beslissing of antwoord van je nodig; als het werk niet verder kan of niet gebruikt kan worden zonder iets wat alleen jij weet, zoals een prijs, feit of keuze, staat dat onder de titel), **Aan het voorbereiden…** (je Machine werkt eraan) of, bij een meetingbriefing of het dagelijkse overzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar al een week niets nieuws mee is gebeurd (zie hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarbij iemand anders aan zet is (zie hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop nog geen antwoord is gegeven op **Nog nodig?** (zie hieronder).
- **Beloftes**: wat jij hebt beloofd en wat anderen jou hebben beloofd. Zie [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, met de nieuwste bovenaan en het tijdstip waarop ze zijn afgerond, zoals '5 minuten geleden gedaan'. To-do's die al afgerond lijken, zijn gemarkeerd als **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte toelichting over een keuze die je Machine heeft gemaakt, bijvoorbeeld waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen toelichting. Hij gebruikt bronnen uit het eigen gebied van de to-do en laat bronnen die privé zijn buiten beschouwing.

Nadat je iets hebt verstuurd, staat er kort waar de to-do naartoe is gegaan, bijvoorbeeld 'Verstuurd. Verplaatst naar Gedaan.' of 'Verstuurd. Verplaatst naar Later tot ma.' Als je antwoord nog gecontroleerd moet worden, staat er bij de to-do 'Verstuurd. Controleren of dit is afgerond…' terwijl je Machine het leest.

Een antwoord waarin je alleen belooft het werk te doen, zoals 'Ik stuur het dinsdag', laat de to-do openstaan. In de melding na het versturen staat waarom. Met **Openen** ga je naar de to-do. Je kunt hem zoeken op titel of op de persoon naar wie hij is verstuurd, ook in Later en Gedaan.

Bij **Voor jou** staan achterstallige to-do's en to-do's met een deadline uiterlijk morgen bovenaan, gevolgd door vragen uit je Fleet, de opvolgingen van een bord en daarna de rest. Binnen elke groep staan de nieuwste bovenaan. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij is afgerond. Alleen de markering verandert. In de andere open groepen staan achterstallige to-do's en to-do's met een deadline uiterlijk morgen bovenaan, gevolgd door de rest, met de nieuwste eerst. De zijbalk houdt dezelfde volgorde aan.

Na wat binnenkort moet gebeuren, volgen de belangrijkste to-do's. To-do's die hun nut verliezen, komen onderaan. Je Machine baseert dit op wat hij al weet: hoe belangrijk iets is, een belofte die je hebt gedaan, een deadline deze week, hoe goed je de betrokkenen kent en of wachten het erger of minder relevant maakt. Je hoeft niets in te stellen en er zijn geen extra AI-kosten.

Als je [doelen](dashboard.md) hebt ingeschakeld, komen to-do's die een van je doelen vooruithelpen vóór andere to-do's zonder deadline op korte termijn. Er staat **Helpt:** met daaronder het doel.

**Lijkt gedaan** betekent dat je Machine een teken heeft gevonden dat het werk is afgerond. Zolang de to-do openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat weergegeven. Als een bericht laat zien dat het werk is afgerond, wordt de to-do na een dag automatisch gesloten. Je kunt dat met **Ongedaan maken** terugdraaien. Anders wacht hij tot je op **Als gedaan markeren** tikt.

Als een bericht laat zien dat het werk al is gedaan vóór de eerste geplande melding, wordt de to-do gesloten met **Ongedaan maken** en wordt de melding geannuleerd.

Een to-do waarvoor alleen een antwoord nodig is, wordt automatisch gesloten wanneer je Machine het antwoord leest dat je hebt verstuurd, bijvoorbeeld in Gmail of Slack. Alleen een emoji of een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: 'Dit is niet Sam Lee.' De afzender wordt weergegeven met zijn eigen adres, nooit met de naam die hij heeft gebruikt. Je Machine controleert zo'n bericht bij de persoon op het adres dat je al hebt, nooit bij de afzender.

Bij een to-do waarbij iemand anders nog iets moet doen, zoals een beoordeling of antwoord, staat **Wacht op:** met die stap. De to-do blijft bij **Wacht op anderen** staan totdat er een nieuw bericht binnenkomt of het tijd is voor de volgende controle. Wil je alleen op hun antwoord wachten, vraag dan in de chat van de to-do om geen herinnering.

Een to-do die op een bepaalde datum terug moet komen, staat onder **Komt later terug** en vermeldt wanneer hij terugkomt. Als je Machine heeft beloofd iets te controleren, doet hij dat op dat moment en laat hij zien wat hij heeft gevonden. Zie [Snooze](snooze.md).

Hetzelfde gebeurt nadat je een vraag hebt teruggesteld: de to-do komt terug op de ochtend vóór de deadline, op de deadline als die later vandaag valt, of de volgende ochtend als de deadline al voorbij is. Er staat op wie de to-do nog wacht en de knop is **Schrijf een herinnering**: een kort concept dat je kunt nakijken en versturen. De eerdere samenvatting staat onder **Details**.

Open het gesprek via de bronregel van de to-do om zelf een herinnering te schrijven. Zodra die is verstuurd, gaat de to-do terug naar **Wacht op anderen** tot de volgende controle. Als jij nog moest antwoorden, kan de to-do naar **Gedaan** gaan zodra het antwoord de zaak afrondt. Een antwoord waarin je alleen belooft het werk te doen, laat de to-do openstaan.

Als de to-do gaat over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, staat onder **Details** bij **Klaar als** wat dat resultaat is. Jouw deel versturen sluit de to-do niet. Hij blijft bij **Wacht op anderen** staan totdat een bericht het resultaat bevestigt. Daarna wordt hij automatisch gesloten, met het resultaat en **Ongedaan maken**. Als er niets binnenkomt voordat het tijd is om die persoon eraan te herinneren, komt de to-do terug met **Schrijf een herinnering**. Vertel het in de chat als je wilt veranderen wat als afgerond telt.

Voordat hij wordt gesloten, controleert je Machine het resultaat aan de hand van wat in het gesprek is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen als alles overeenkomt en vermeldt wat hij heeft gecontroleerd. Als er iets afwijkt, ze je akkoord hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Als het antwoord al bij een andere to-do staat, bijvoorbeeld een antwoord op een bericht aan die persoon, wordt de wachtende to-do gesloten en verwijst hij daarnaar. Je kunt dit met **Ongedaan maken** terugdraaien. Zo leidt één antwoord tot één to-do.

Als het resultaat verschijnt op een openbare webpagina die in de berichten wordt genoemd, bijvoorbeeld een artikel waarin jij wordt vermeld, leest je Machine die pagina wanneer het tijd is om de ander eraan te herinneren. Als het resultaat op de pagina staat en dat nog niet zo was toen de to-do op wachten werd gezet, controleert hij dit op dezelfde manier voordat hij de to-do sluit. Hij leest de pagina alleen, zoals iedere bezoeker dat zou doen, en verstuurt nooit iets.

Als het resultaat niet op de pagina staat en de deadline nog niet is verstreken, leest hij de pagina de ochtend na de deadline nog een keer. Anders komt de to-do zoals eerder terug, met 'Gecontroleerd' of 'Kon niet openen' en de pagina in de chat.

Een to-do waar een week niets nieuws mee is gebeurd, wordt verplaatst van Voor jou naar **Ouder**, zodat je na een paar dagen weg eerst de nieuwe to-do's ziet. Er is niets nieuws gebeurd als er geen nieuw bericht is en jij niets met de to-do hebt gedaan, zoals een chatbericht sturen, iets aanpassen of snoozen. Alleen bekijken telt niet.

Dringende to-do's, to-do's met een naderende deadline en to-do's waarvoor iets wordt verstuurd, blijven bij Voor jou staan. Dat geldt ook voor belangrijke to-do's, to-do's die erger worden als je wacht, to-do's waarvoor je iets hebt beloofd en to-do's die een doel vooruithelpen, tenzij ze hun nut verliezen. **Alles afwijzen** markeert na één bevestiging alle to-do's onder Ouder als niet nodig. Dat werkt net als **Niet nodig**, waarmee je ze één voor één afwijst, en je kunt het met **Ongedaan maken** terugdraaien. Als er iets nieuws gebeurt met een to-do, gaat hij terug naar Voor jou.

Bij een to-do waar een week niemand iets mee heeft gedaan, wordt één keer gevraagd: **Nog nodig?** Met **Niet nodig** sluit je hem, met **Ongedaan maken** kun je dat terugdraaien. Met **Houden** houd je hem. Daarna wordt de vraag niet meer gesteld. Als je een week later nog steeds niet hebt geantwoord, wordt de to-do ingeklapt onder Komt later terug en telt hij niet meer mee voor het aantal op het appicoon of in het ochtendoverzicht. Als je hem opent, een chatbericht stuurt, iets aanpast, snoozet of er een nieuw bericht binnenkomt, komt hij weer terug.

Eens per week kan er voor een project waar niets meer gebeurt en geen openstaande to-do's zijn, een to-do met één concrete volgende stap bijkomen. Dat gebeurt maximaal drie keer per week. Zie [Projecten](projects.md).

Als je niets hoeft te doen, wacht je Machine tot er iets op de lijst staat. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle mislukt of vertraging heeft, staat dat erbij, met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk geef je aan of je alle to-do's wilt zien of alleen één soort. Op je telefoon en computer wordt dezelfde keuze gebruikt. Als Werk of Privé is geselecteerd, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst kun je ook direct naar de andere weergave gaan. Tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De regel bovenaan de lijst vermeldt je laatste ochtend- of avondoverzicht en wat daarin is meegeteld, bijvoorbeeld **Avondoverzicht van gisteren** · 12 gedaan, 3 open. Tik erop om het overzicht opnieuw te lezen. Met **Kopiëren** kun je het ergens plakken. Zodra je het opent of op **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Als er meer dan drie extra items bovenaan staan, zoals het overzicht, de installatiestappen, een mijlpaal, een aanbieding of Net gedaan, worden ze samengevouwen in een regel met hun namen. Wat het belangrijkst voor je is, staat vooraan. Tik op een naam om dat item te openen of op **Alle** met het aantal om ze allemaal te zien, ook de items waarvan de naam niet past. Drie of minder items blijven gewoon staan. Een gebruikslimiet, **Wacht op jou** en andere meldingen worden nooit samengevouwen.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat er vandaag is afgerond en wat nog openstaat, voor Werk en Privé of alleen voor de weergave die je hebt gefilterd.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** kun je het project aanpassen of verwijderen. Zie [To-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen waaruit de to-do mag lezen en waarnaar hij mag versturen, verhuizen mee. Met **Ongedaan maken** op de melding zet je hem terug.

Als een to-do je andere gebied nodig heeft om verder te gaan en alle berichten waar hij vandaan komt daar staan, wordt hij automatisch verplaatst en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en verandert er niets totdat je erop tikt. Een to-do die je hebt toegevoegd zonder Werk of Privé te kiezen, wordt vanzelf verplaatst zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan altijd de berichten lezen waar hij vandaan komt. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt aangeduid, telt als Privé. Mail voor een ander bedrijf van jou gaat naar de to-do's van dat bedrijf. Een to-do over je privéleven, zoals een familielid dat naar je werkadres schrijft, is vanaf het begin Privé.

Werk dat je via een privéaccount bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar je hem hebt gezet. Werk of Privé bepaalt waar een to-do verschijnt en met wie hij wordt gedeeld, niet waar hij op antwoordt. Een antwoord gaat altijd naar het gesprek zelf, ook na een verplaatsing, tenzij je een andere manier kiest.

Ook een privé-to-do als deze antwoordt vanaf het werkadres waarop de e-mail binnenkwam. Hij verschijnt nooit in een Werk-Fleet of de Team-Graph.

Als er twee of meer to-do's klaarstaan, doorloopt **Doorlopen** in de kop van Voor jou ze één voor één, in de volgorde van de lijst. Elk concept wordt volledig weergegeven, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen**, **Niet nodig** en **Overslaan**. Op een telefoon staan Snoozen en Niet nodig onder **⋯**.

Met Gedaan en Niet nodig sluit je de to-do en ga je verder. Je kunt dat ongedaan maken. Op een computer start `O` de functie. Met Enter verstuur je wat op het scherm staat, met `C` vraag je om wijzigingen, met `D` markeer je de to-do als gedaan, met `S` snooze je hem, met `N` markeer je hem als niet nodig, met `→` sla je hem over, met `←` ga je terug naar een overgeslagen to-do, met `Z` maak je de laatste actie ongedaan en met Esc stop je. Bij elke knop staat de bijbehorende toets. De knop vermeldt hoelang de to-do's duren op jouw tempo, bijvoorbeeld '2 min'. Er wordt niets verstuurd voordat je het goedkeurt.

Met **Wijzigingen vragen** verschijnt er een invoervak in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. De to-do toont daarna **Bezig met herschrijven…** met jouw tekst. Met Enter ga je verder terwijl hij wordt herschreven. Zodra het nieuwe concept klaarstaat, komt de to-do aan het eind van de reeks terug met de markering **Nieuw concept**.

Als er onder het invoervak een voorgestelde wijziging staat, tik erop om die wijziging direct aan te vragen.

Een to-do die je iets vraagt, doet ook mee: met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, doen mee zodra ze klaar zijn. Aan het eind zie je hoeveel er zijn verstuurd of gesloten en hoeveel nog worden voorbereid.

## Nu checken

Je Machine leest elke paar minuten alle bronnen, dag en nacht. Nieuwe berichten in WhatsApp, Telegram en Signal komen binnen in ongeveer 15 seconden. Hij controleert wat er is binnengekomen zodra er 40 berichten wachten of het oudste bericht van een persoon 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, zijn controles gepauzeerd. Nieuwe berichten worden wel gelezen en bewaard en om 06:30 samen gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Controles onder Koppelingen staat: 'Nachtpauze, inhalen om 06:30'. Klik, typ of scroll je in de app, schrijf je in de chat of tik je 's nachts op een to-do, dan verlopen controles zoals gewoonlijk totdat je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** worden alle bronnen direct gelezen. Als er niets openstaat, tik je op de regel van je Machine om hem te zien, met **Details**, waarmee Controles onder Koppelingen wordt geopend. Als er to-do's openstaan, tik je bovenaan op **Gecontroleerd 10:03**. Je ziet dan wat er bij de laatste controle is gelezen en wat daarvan het resultaat was, met **Nu checken**. Op die plek staat ook wanneer een controle plaatsvindt, mislukt of vertraging heeft. Je kunt er ook naar vragen in de chat.

LinkedIn, X en Salesflare volgen hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's een regel met wat er is gevonden, uit alle gelezen bronnen. Bijvoorbeeld '13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's' of '· 2 nieuwe to-do's'. De regel gaat alleen over die controle. To-do's die al op je lijst stonden, blijven staan. Als een nieuwe to-do wordt bewaard voor een geschikter moment, zoals je ochtendoverzicht, staat erbij tot wanneer: '1 to-do bewaard tot morgen 08:30'.

Tik op de regel om elke e-mailthread, chat en melding te zien, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden en de bijbehorende to-do of de reden waarom er niets nodig was, zoals 'Alleen in cc, een teamgenoot antwoordt' of 'Meeting staat al gepland voor donderdag'. Als de controle alleen een vage reden opleverde, staat er geen reden bij een thread. Tik erop om het bericht te lezen, met de berichten eromheen.

De eerste 10 resultaten worden getoond. Tik eronder om de rest te zien. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar zijn geen nieuwe mail. E-mails van The Machine zelf, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of getoond. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Een to-do toont de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met daarnaast **Snoozen**. Zie [Doe het](do-it.md) en [Snooze](snooze.md).

Bij **Nakijken en versturen** zie je op de regel **Aan** waar een chatbericht naartoe gaat. Bij een groep staat dat er eerst bij, met de naam en het aantal personen, bijvoorbeeld 'WhatsApp-groep · Team · 5 personen'. Bij een Slack-thread in een kanaal staat het kanaal onder **Waar**. Bij een privéchat zie je de persoon.

Als een to-do is gekoppeld aan een e-mailgesprek in de [Inbox](inbox.md), wordt het gesprek als afgerond gemarkeerd zodra je de laatste openstaande to-do als gedaan markeert. Als je de to-do heropent, wordt het gesprek ook weer geopend. Een chat blijft in de Inbox staan totdat je de chat zelf als gedaan markeert. Als je een to-do snoozet, wordt het bijbehorende gesprek nooit gesnoozed.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe iets moet gebeuren of, als er al een concept klaarstaat, wat daarin moet veranderen. Als je je tekst niet afmaakt, staat die er nog wanneer je terugkomt. Met **Annuleren** gooi je hem weg.

Na **Wijzigingen opslaan** blijft de to-do op zijn plek en blijft het huidige concept zichtbaar, vervaagd en geopend zoals je het hebt achtergelaten. Het invoervak wordt gesloten en je verzoek staat onder **Je wijziging wordt doorgevoerd…**. **Versturen** verschijnt weer zodra het nieuwe concept klaar is. Dat vervangt het oude concept. Als de wijziging mislukt, blijft het oude concept staan, met een korte reden.

Onder een klaargezet concept kan **Andere aanpak** staan. Open deze optie om het tweede concept te lezen of houd het eerste. Zie [Doe het](do-it.md) voor meer informatie over het tweede concept gebruiken of een wijziging aanvragen.

Met **Als gedaan markeren** geef je aan dat het is afgehandeld. Op een computer staat deze knop bij de andere knoppen als ze allemaal op één regel passen. Op een telefoon staat hij duidelijk in beeld bij een to-do die klaarstaat zonder concept of bij een to-do met een vraag. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst en in de melding staat **Ongedaan maken**. Veeg de melding weg of sleep hem met de muis weg om hem sneller te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld een antwoord in Gmail of Slack verstuurd of een meeting bijgewoond? Tot een dag nadat je op **Als gedaan markeren** hebt getikt, koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail of chatbericht aan de betrokkenen, of een meeting die je met hen hebt bijgewoond, op accounts van Werk of Privé. Dit wordt niet bij de to-do getoond. Het maakt deel uit van je [kennisexport](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** verwijder je de koppeling.

Wil je dat het op een andere manier wordt afgehandeld, zeg dat dan in de **Chat** van de to-do. Het antwoord vermeldt alleen wat er is veranderd, zoals dat de to-do is gesnoozed en tot wanneer. Als iets niet kon worden aangepast, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: wijs de to-do toe aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast patroon terug](recurring.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt eventueel een reden kiezen: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt dit ook vragen in de chat, bijvoorbeeld: 'Noem dit …'. Je titel blijft behouden.

Met **Heropenen** zet je een gesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van de andere persoon, maar niet na je eigen antwoord. Je ziet wanneer hij is teruggekomen en hij wordt als nieuw gesorteerd. De chat gaat verder waar hij was gebleven, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens op de rekening. Rekeningen die automatisch worden betaald, zoals een automatische incasso of een opgeslagen betaalkaart, worden dat niet. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** kun je hem binnen een dag terugzetten.

Een to-do die maar tot een bepaald tijdstip relevant was, zoals een bevestiging vóór een meeting, wordt na dat tijdstip automatisch gesloten. Hij wordt verplaatst naar **Gedaan / afgewezen** met de melding 'Niet meer nodig'. Met **Ongedaan maken** kun je hem binnen een dag terugzetten.

Voordat een bericht of overdracht voor iemand als klaar wordt getoond, controleert je Machine je recente chats met de betrokkenen, ook groepschats, en wacht hij tot Slack ze heeft gelezen. Als een later bericht laat zien dat het al is geregeld, bijvoorbeeld omdat iemand iets heeft gevraagd en een ja heeft gekregen, wordt de to-do vanzelf gesloten. Met **Ongedaan maken** kun je hem binnen een dag terugzetten.

Als iemand anders na het maken van je concept iets in hetzelfde gesprek heeft geschreven, houdt **Versturen** het concept tegen: 'Niet verstuurd: nieuw bericht in de thread'. Bij de to-do staat dat bericht, met **Lezen** en **Opnieuw voor dit bericht**. Een antwoord dat je verstuurt vanuit **Lezen**, telt mee voor dezelfde to-do. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld omdat een feest naar een andere locatie verhuist of een boeking is geannuleerd, werkt The Machine de to-do's zelf bij. Een to-do die nog relevant is, volgt het nieuwe plan. Een to-do waarvoor niets meer hoeft te gebeuren, wordt verplaatst naar **Gedaan / afgewezen** met de melding 'Niet nodig'. In de chat staat 'Bijgewerkt:' met de reden. Met **Ongedaan maken** kun je hem binnen een dag terugzetten.

Bij je eerste to-do's staat een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en dat er niets wordt verstuurd voordat je op **Versturen** tikt. Een tip verdwijnt voorgoed zodra je de bijbehorende knop gebruikt of op × tikt.

Op je eerste dag begroet de bovenkant van To-do's je en staat er wie het langst op je antwoord wacht. Dat antwoord wordt als eerste voorbereid, zodat het klaarstaat wanneer je aankomt.

Elke to-do begint met de titel. De regel eronder vermeldt de status, de deadline, hoe vaak hij terugkomt, wie erbij betrokken is, de organisatie als het om een organisatie gaat (niet alleen omdat iemand daar werkt), het project, Privé wanneer je alle to-do's bekijkt en wanneer de to-do is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Onder **Details** staat of je de to-do zelf hebt toegevoegd, bij welk gebied hij hoort en hoe vaak hij terugkomt. Terwijl The Machine eraan werkt, bijvoorbeeld met 'Aan het voorbereiden…' of '3 opvolgingen schrijven…', pulseert er een stipje naast de tekst. Als je apparaat minder beweging weergeeft, blijft het stipje stilstaan.

Bij een langere samenvatting of een langer concept zie je de eerste regels, gevolgd door '…'. Met **Meer tonen** open je de rest.

Een naam en een organisatie tonen hun foto of logo als de Graph die heeft. Anders zie je de initialen. Een logo dat op dit formaat niet leesbaar is, zoals witte tekst op een transparante achtergrond of een breed woordmerk, wordt ook vervangen door de beginletter.

Soms staat er een korte regel met wat niet bekend is, zoals 'Laatste contact 12 dagen geleden via e-mail; sindsdien niets'. Die verschijnt als het laatste contact met iemand lang geleden is of nog geen antwoord heeft opgeleverd. Er staan ook kanalen bij die niet zijn gekoppeld, zoals WhatsApp. Je Machine geeft aan wat hij niet weet in plaats van te gokken.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

De titel vermeldt wat er moet gebeuren en verandert alleen als dat nodig is. Een afgeronde to-do houdt zijn titel. Er staat onder hoe hij is afgerond, bijvoorbeeld 'Gedaan: Sam heeft dinsdag ondertekend'.

Boven het concept staat een vage regel met het bericht waar het concept vandaan komt en het logo van die dienst. Tik erop om het gesprek in hetzelfde venster als de Inbox te openen. Een chat opent als chat die je rechtstreeks kunt beantwoorden, met het invoervak eronder. Een e-mail opent als thread, met **Antwoorden** eronder. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of het om een Slack-antwoord of een e-mail gaat.

Als het concept voortbouwt op wat iemand ergens anders heeft gezegd, bijvoorbeeld een suggestie van een teamgenoot in Slack, staat er een regel bij zoals 'Gebaseerd op Sam in #ops'. Tik erop om dat bericht te lezen. De regel verdwijnt als een update het concept vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt weergegeven als één gesprek, van oud naar nieuw: eerst de berichten vóór het bericht waar de to-do over gaat, dan de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, net als in de app.

De berichten die bij de to-do horen, zijn gemarkeerd met 'Deze to-do' en worden geopend in de weergave, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. De rest van een e-mailthread is boven en onder het bericht ingeklapt. Met **Terug naar de to-do**, te vinden met een terug-pijltje in het menu **⋮**, sluit je het gesprek en ga je terug naar de to-do.

Voeg bij een e-mail- of WhatsApp-gesprek een bestand toe met de paperclip, plak een schermafbeelding in je antwoord of sleep bestanden naar het gesprek. Zie [Inbox](inbox.md#open-and-reply).

Als het gesprek in je Inbox staat, opent **Openen in Inbox** in het menu **⋮** het gesprek daar bij hetzelfde bericht. Gebruik de terugknop van je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst zijn oudere berichten die worden geciteerd ingeklapt achter **•••**, net als in Gmail. Tik erop om ze te zien. Links en adressen worden als links weergegeven, nooit als gewone tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoorheen scrollen terwijl de afbeeldingen nog laden.

Zie [Inbox](inbox.md#open-and-reply) voor lange gesprekstitels, namen van afzenders en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle. Het is gemarkeerd met 'Dit bericht' (of 'Nieuwe berichten').

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop hij is binnengekomen. Op Android opent hij in de Gmail-app, als je die hebt.

Onder **Details** van een e-mail staat alleen wat niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets extra's te vermelden is, staat er niets.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied (tik erop om iets te wijzigen), hoe vaak de to-do terugkomt, wanneer hij is binnengekomen, wie hem heeft toegevoegd, je laatste notitie en het resultaat van een codeeragent. De titel opent de chat. Een afgeronde to-do blijft kort. Het bericht waar hij vandaan komt, staat onder **Details**.

Waarden in aparte codevakken hebben een knop **Kopiëren**. Als de to-do is ingeklapt, tik je eerst op **Meer tonen**. Met Kopiëren zet je alleen de waarde op je klembord, inclusief regeleinden.

Bij een to-do met 'Wacht op' staat een link naar je laatste bericht aan de persoon op wie je wacht, bijvoorbeeld 'E-mail aan Pat · di'.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) voeg je een to-do voor wat dan ook toe. Er wordt niets verstuurd als je een to-do maakt. Als je **Werk** of **Privé** niet hebt gekozen, komt de to-do terecht waar hij thuishoort, op basis van wie en waarover hij gaat. Ook zoekt hij de e-mail op waarop hij verdergaat, zelfs als die al ouder is.

Als je het venster sluit voordat je de to-do toevoegt, staan je tekst en keuzes de volgende keer weer klaar. Bestanden blijven niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals 'morgen', 'volgende vr', '3 nov', '14.00 uur' of 'over 2 uur'. Dat kan ook in je eigen taal. Het kalenderpictogram bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast patroon terug. Zie [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waar de to-do over gaat, maximaal 5.
- Berichtenpictogram: voeg het bericht toe waar de to-do over gaat, zoals een e-mail, bericht in Slack, Teams, WhatsApp, Telegram of een andere bron die je Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een schermafbeelding of sleep bestanden naar het formulier. Op een telefoon kun je met de camera ernaast een foto maken. Je kunt maximaal 5 bestanden toevoegen, net als in de chat (zie [Bestanden toevoegen](card-chat.md#add-files)). Tik op × om een bestand te verwijderen.

De bestanden blijven bij de to-do en The Machine leest ze wanneer hij eraan werkt. Alleen bestanden zijn genoeg: hij vult de to-do in op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding weergegeven. Tik erop om hem op volledig formaat te zien.
