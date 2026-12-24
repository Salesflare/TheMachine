---
title: To-do's
area: cards
summary: Eén to-do voor elke zaak waarvoor je iets moet doen, klaar om door jou goed te keuren. Dit betekenen de onderdelen van een to-do.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: b4247a9e63300256
---
Je Machine leest alles wat nieuw binnenkomt en maakt alleen een to-do als er iets van je nodig is. Eén to-do per zaak, ook als die over meerdere berichten gaat.

Een chat waarop je al hebt geantwoord, een supportgesprek dat je team afhandelt of een voorstel waar niemand om heeft gevraagd, blijft meestal buiten je lijst.

## Waar to-do's staan

Op de pagina **To-do's** staan ze bij elkaar:

- **Net gedaan**: bovenaan staat een laatste stap die je hebt bevestigd, zoals een formulier of een probleem dat is afgehandeld terwijl je weg was. Die blijft staan tot je op **Begrepen** tikt, maximaal één dag. Je telefoon krijgt er ook een melding van.
- **Voor jou**: alles wat op jou wacht, met wat uiterlijk morgen moet gebeuren bovenaan. Bij elke to-do staat **Klaargezet** (er staat een concept of resultaat klaar, en met **Doe het** of **Versturen** voer je het uit), **Wacht op jou** (je moet eerst een beslissing nemen of antwoorden; als het werk niet verder kan of niet gebruikt kan worden zonder iets dat alleen jij weet, zoals een prijs, feit of keuze, staat onder de titel wat dat is), **Aan het voorbereiden…** (je Machine is ermee bezig) of, bij een meetingbriefing of het dagoverzicht, een regel dat je het alleen hoeft te lezen en niets hoeft te doen (**Gedaan** haalt het weg).
- **Ouder**: ingeklapte to-do's waar een week lang niets nieuws mee is gebeurd (hieronder).
- **Wacht op anderen**: ingeklapte to-do's waarvoor iemand anders aan zet is (hieronder).
- **Komt later terug**: gesnoozede to-do's, berichten die [later worden verstuurd](send-later.md) en to-do's waarop geen antwoord is gegeven op **Nog nodig?** (hieronder).
- **Beloftes**: wat jij anderen hebt beloofd en wat anderen jou hebben beloofd. Bekijk [Beloftes](promises.md).
- **Gedaan / afgewezen**: alle afgeronde to-do's, nieuwste eerst, met het tijdstip waarop ze zijn afgerond, zoals ‘5 minuten geleden gedaan’. To-do's die al afgerond lijken, hebben de markering **Lijkt gedaan**.

Soms staat er bij een klaargezette to-do een korte toelichting bij een keuze van je Machine, zoals waarom hij een ander tijdstip heeft gekozen. Tik op de toelichting om het eerdere bericht te lezen of te zien wat je Machine heeft geleerd. Bij gewone stappen staat geen toelichting. Hij gebruikt bronnen uit het eigen gebied van de to-do en laat bronnen die privé zijn buiten beschouwing.

Na het versturen staat er kort waar de to-do naartoe is gegaan, zoals ‘Verstuurd. Verplaatst naar Gedaan.’ of ‘Verstuurd. Verplaatst naar Later tot ma.’ Als je antwoord nog gecontroleerd moet worden, staat er bij de to-do ‘Verstuurd. Controleren of dit klaar is…’ terwijl je Machine het leest.

Een antwoord waarin je alleen belooft het werk te doen, zoals ‘Ik stuur het dinsdag’, houdt de to-do open. In de melding na het versturen staat waarom. Met **Openen** ga je naar de to-do. Je vindt hem met Zoeken op titel of op de ontvanger, ook in Later en Gedaan.

**Voor jou** zet eerst achterstallige to-do's en to-do's met een deadline uiterlijk morgen bovenaan, daarna vragen uit je Fleet, dan opvolgingen van een bord en vervolgens de rest. Binnen elke groep staan de nieuwste eerst. Een to-do blijft op dezelfde plek staan terwijl je Machine hem voorbereidt en wanneer hij klaar is. Alleen de markering verandert. In de andere open groepen staan achterstallige to-do's en to-do's met een deadline uiterlijk morgen eerst, gevolgd door de rest, nieuwste eerst. De zijbalk houdt dezelfde volgorde aan.

Na wat snel moet gebeuren, komen de to-do's die het belangrijkst zijn. To-do's die hun nut verliezen, komen onderaan. Je Machine bepaalt dit op basis van wat hij al weet: hoe belangrijk iets is, een belofte die je hebt gedaan, een deadline deze week, hoe goed je de mensen kent en of wachten de situatie verergert of iets minder relevant maakt. Je hoeft niets in te stellen en er zijn geen extra AI-kosten.

Als [doelen](dashboard.md) aanstaan, komt een to-do die een van je doelen dichterbij brengt vóór andere to-do's zonder deadline op korte termijn. Er staat **Helpt:** met het doel eronder.

**Lijkt gedaan** betekent dat je Machine een aanwijzing heeft gevonden dat het werk is afgerond. Zolang de to-do nog openstaat, zet **Heropenen** hem terug op je lijst en leert je Machine ervan. Deze to-do's worden nooit als te laat getoond. Als een bericht laat zien dat het werk klaar is, wordt de to-do na een dag automatisch afgesloten. Je kunt dat ongedaan maken met **Ongedaan maken**. Bij een gesnoozede to-do begint die dag zodra de snooze afloopt. Anders wacht hij op **Als gedaan markeren**.

Als een bericht laat zien dat het werk al klaar was voordat de eerste melding over een to-do werd verstuurd, wordt die melding niet verstuurd. Je vindt de to-do onder **Gedaan / afgewezen** met de markering **Lijkt gedaan**. Hij wordt vanzelf afgesloten, één dag nadat de melding zou worden verstuurd.

Een to-do waarvoor je alleen hoeft te antwoorden, wordt automatisch afgesloten zodra je Machine je verzonden antwoord leest, bijvoorbeeld in Gmail of Slack. Alleen een emoji of een antwoord waarin staat dat er een bestand is bijgevoegd terwijl dat niet zo is, sluit de to-do niet af.

Als een bericht afkomstig is van een adres dat alleen lijkt op dat van iemand die je kent, zoals sam@acme-corp.example in plaats van sam@acmecorp.example, staat dat duidelijk bij de to-do: ‘Dit is niet Sam Lee.’ Je ziet de afzender onder diens eigen e-mailadres, nooit onder de naam die hij heeft opgegeven. Je Machine controleert zo'n bericht bij de persoon van wie je het adres al hebt, nooit bij de afzender.

Bij een to-do waarvoor iemand anders aan zet is, bijvoorbeeld voor een beoordeling of antwoord, staat **Wacht op:** met die stap. De to-do staat onder **Wacht op anderen** tot er een nieuw bericht binnenkomt of het volgende controlemoment aanbreekt. Wil je alleen op hun antwoord wachten, vraag dan in de chat van de to-do om geen herinnering.

Een to-do die op een bepaalde datum wacht, staat onder **Komt later terug** en laat zien wanneer hij terugkomt. Als je Machine heeft beloofd iets te controleren, doet hij dat dan en laat hij zien wat hij heeft gevonden. Bekijk [Snooze](snooze.md).

Hetzelfde geldt nadat je een vraag hebt teruggesteld: de to-do komt terug op de ochtend voor de deadline, op de deadline zelf als die later vandaag is, of de volgende ochtend als de deadline al voorbij is. Er staat op wie hij nog wacht en de knop is **Schrijf een herinnering**: een kort concept dat je kunt controleren en versturen. De eerdere samenvatting staat onder **Details**.

Open het gesprek via de bronregel van de to-do om zelf een herinnering te schrijven. Nadat die is verstuurd, gaat de to-do terug naar **Wacht op anderen** tot de volgende controle. Als jij degene was die nog moest antwoorden, kan de to-do naar **Gedaan** gaan zodra je antwoord de zaak afhandelt. Een antwoord waarin je alleen belooft het werk te doen, houdt de to-do open.

Als de to-do gaat over een resultaat dat iemand anders moet opleveren, zoals een ondertekend contract, staat onder **Details** bij **Klaar als** wat dat resultaat is. Je eigen deel versturen sluit de to-do niet af: hij blijft onder **Wacht op anderen** tot een bericht het resultaat bevestigt. Daarna wordt hij automatisch afgesloten met het resultaat en **Ongedaan maken**. Als er tegen de tijd dat je die persoon wilt aansporen nog niets binnen is, komt de to-do terug met **Schrijf een herinnering**. Vertel in de chat wat als afgerond telt als je dat wilt aanpassen.

Voordat de to-do wordt afgesloten, vergelijkt je Machine het resultaat met wat in de berichtenreeks is afgesproken, zoals de prijs, tekst of link die je hebt verstuurd. Hij sluit de to-do alleen af als die overeenkomen en vertelt wat hij heeft gecontroleerd. Als er iets niet klopt, ze je goedkeuring hebben overgeslagen of jouw deel van een ruil nog openstaat, komt de to-do terug met uitleg.

Als het antwoord al bij een andere to-do staat, bijvoorbeeld een antwoord aan hen, wordt de wachtende to-do afgesloten en verwijst hij daarnaar. Je kunt dit ongedaan maken met **Ongedaan maken**. Zo leidt één antwoord tot één to-do.

Als het resultaat zichtbaar wordt op een openbare webpagina die in de berichten wordt genoemd, zoals een artikel waarin je naam komt te staan, leest je Machine die pagina op het moment dat je hen wilt aansporen. Als het resultaat erop staat en er niet stond toen de to-do op wachten werd gezet, controleert hij het op dezelfde manier voordat hij de to-do afsluit. Hij leest de pagina alleen zoals elke bezoeker dat zou doen en verstuurt nooit iets.

Staat het resultaat niet op de pagina en is de deadline nog niet voorbij, dan leest je Machine de pagina de ochtend na de deadline nog een keer. Anders komt de to-do terug zoals eerder, met ‘Gecontroleerd’ of ‘Kon niet openen’ en de pagina in de chat.

Een to-do waar een week lang niets nieuws mee is gebeurd, verhuist van Voor jou naar **Ouder**. Zo staan nieuwe to-do's bovenaan als je na een paar dagen terugkomt. Niets nieuws betekent dat er geen nieuw bericht bij is gekomen en dat jij er niets mee hebt gedaan, zoals een chatbericht sturen, iets bewerken of snoozen. Alleen bekijken telt niet.

Dringende to-do's, to-do's met een naderende deadline en to-do's waarvan iets wordt verstuurd, blijven in Voor jou staan. Dat geldt ook voor belangrijke to-do's, to-do's die verslechteren als je wacht, to-do's die je hebt beloofd en to-do's die een doel helpen, tenzij ze hun nut verliezen. Met **Alles afwijzen** markeer je na één bevestiging alle to-do's onder Ouder als niet nodig. Je kunt ze ook één voor één als **Niet nodig** markeren. Je kunt dit ongedaan maken met **Ongedaan maken**. Als er iets nieuws gebeurt met een to-do, komt hij terug in Voor jou.

Een to-do waar een week lang niemand iets mee heeft gedaan, vraagt één keer **Nog nodig?** Met **Niet nodig** sluit je hem af. Je kunt dit ongedaan maken met **Ongedaan maken**. Met **Houden** bewaar je de to-do, die daarna nooit meer om een antwoord vraagt. Als er nog een week lang geen antwoord komt, wordt hij ingeklapt onder Komt later terug. Het aantal op het appicoon en in het ochtendoverzicht telt hem dan niet meer mee. Door de to-do te openen, een chatbericht te sturen, hem te bewerken of te snoozen, of door een nieuw bericht, komt hij terug.

Een project dat stil is gevallen en geen open to-do's heeft, kan één keer per week een to-do krijgen met één concrete volgende stap. Dat gebeurt maximaal drie keer per week. Bekijk [Projecten](projects.md).

Als er niets is waarvoor je iets moet doen, staat je Machine op een lege lijst in de slaapstand. Tijdens een controle wordt hij wakker en laat hij dat weten. Als een controle is mislukt of te laat is, staat dat erbij met **Nu checken** eronder.

Met **Alle**, **Werk** en **Privé** bovenaan de zijbalk toon je alle to-do's of alleen één soort. Op je telefoon en computer wordt dezelfde keuze gebruikt. Als Werk of Privé aanstaat, brengt **Alles tonen** je terug naar alle to-do's. Een melding over je Machine zelf, zoals een onderdeel dat steeds opnieuw opstart, hoort niet bij Werk of Privé en staat alleen onder Alle.

Met de regel bovenaan de lijst schakel je ook rechtstreeks over naar de andere weergave: tik onder **Alleen privé** op **Werk** of **Alles tonen**.

De regel bovenaan de lijst vermeldt je meest recente ochtend- of avondoverzicht en wat erin is meegeteld, zoals **Avondoverzicht van gisteren** · 12 afgerond, 3 open. Tik erop om het overzicht opnieuw te lezen. Met **Kopiëren** kun je het overal plakken. Zodra je het opent of op de **×** tikt, blijft het op al je apparaten staan tot het volgende overzicht.

Als er daar meer dan drie extra items bij elkaar staan, zoals het overzicht, de installatiestappen, een mijlpaal, een aanbieding of Net gedaan, worden ze ingeklapt in een regel met hun namen. Wat het meest van je vraagt, staat eerst. Tik op een naam om dat item te openen, of op **Alle** met het aantal om ze allemaal te zien, ook als een naam niet past. Drie items of minder blijven gewoon zichtbaar. Een gebruikslimiet, **Wacht op jou** en andere meldingen worden nooit ingeklapt.

Als er geen recent overzicht is, staat er **Vandaag tot nu toe**: wat je vandaag hebt afgerond en wat nog openstaat, voor Werk en Privé of alleen voor het gebied dat je hebt geselecteerd.

Bij een to-do voor een project staat de projectnaam onder de titel. Tik erop om het project te openen. Met **Project** onder **Details** wijzig je het project of haal je de to-do eruit. Bekijk [de to-do's van een project](projects.md#a-project-s-to-dos).

Met **Gebied** onder **Details** verplaats je een to-do naar je andere gebied. De bronnen waaruit hij kan lezen en waarnaar hij kan versturen, verhuizen mee. Met **Ongedaan maken** op de melding zet je hem terug.

Als een to-do het andere gebied nodig heeft om verder te gaan en alle berichten waar hij uit voortkomt daar staan, verhuist hij vanzelf naar dat gebied en gaat hij verder. Anders staat er **Naar Werk verplaatsen** en wordt er niets verplaatst tot je erop tikt. Een to-do die je zelf hebt toegevoegd zonder Werk of Privé te kiezen, verhuist vanzelf zodra duidelijk is waar hij thuishoort. Tot die tijd hoort hij niet bij Werk of Privé en blijft hij privé.

Een to-do kan de berichten waar hij uit voortkomt altijd lezen. Als hij andere berichten uit je andere gebied nodig heeft, vraagt hij dat met **Deze mail voor deze to-do gebruiken**. Een werkmailbox die je als Privé hebt aangeduid, telt als Privé. Mail voor een ander bedrijf van jou hoort bij de to-do's van dat bedrijf. Een to-do over je eigen leven, zoals familie die naar je werkadres mailt, is vanaf het begin Privé.

Werk dat je via een persoonlijk account bereikt, zoals een klant op WhatsApp, een bestelling in je persoonlijke mailbox of een [belofte](promises.md) over werk, is vanaf het begin Werk.

Een to-do die je zelf hebt verplaatst of geplaatst, blijft altijd staan waar je hem hebt gezet. Werk of Privé bepaalt waar een to-do verschijnt en met wie hij wordt gedeeld, nooit waar hij op antwoordt. Een antwoord gaat altijd naar het gesprek zelf, ook na een verplaatsing, tenzij je een andere manier kiest.

Zo'n Privé-to-do antwoordt nog steeds vanaf het werkadres waarop de e-mail is binnengekomen. Hij verschijnt nooit in een Werk-Fleet of Team-Graph.

Als er twee of meer to-do's wachten, kun je met **Doorlopen** in de kop van Voor jou één voor één door de lijst gaan, in de volgorde waarin die is gesorteerd. Je ziet elk concept helemaal, met **Versturen** of **Doe het**, **Wijzigingen vragen**, **Gedaan**, **Snoozen**, **Niet nodig** en **Overslaan**. Op een telefoon staan Snoozen en Niet nodig onder **⋯**.

Met Gedaan en Niet nodig sluit je de to-do af en ga je verder. Je kunt dat ongedaan maken met Ongedaan maken. Op een computer start `O` de functie. Met Enter verstuur je wat op het scherm staat, met `C` vraag je om wijzigingen, met `D` markeer je de to-do als gedaan, met `S` snooze je hem, met `N` markeer je hem als niet nodig, met `→` sla je hem over, met `←` ga je terug naar een overgeslagen to-do, met `Z` maak je de laatste actie ongedaan en met Esc stop je. Bij elke knop staat de bijbehorende toets. Op de knop staat hoelang de actie op jouw tempo duurt, zoals ‘2 min’. Er wordt niets verstuurd voordat jij het goedkeurt.

Met **Wijzigingen vragen** verschijnt er een tekstvak in plaats van de knoppen. Met Ctrl+Enter (⌘Enter op een Mac) verstuur je wat je hebt getypt. Met Esc ga je terug naar de to-do. Daarna staat bij de to-do **Bezig met herschrijven…** met jouw woorden erbij. Met Enter ga je verder terwijl de tekst wordt herschreven. Zodra het nieuwe concept klaar is, verschijnt het aan het einde van de reeks met de markering **Nieuw concept**.

Als er onder het tekstvak een wijziging wordt voorgesteld, tik je erop om die meteen aan te vragen.

Een to-do waarin je een vraag krijgt, zit ook in de reeks. Met **Antwoorden** geef je je antwoord. To-do's die nog worden voorbereid, komen erbij zodra ze klaar zijn. Aan het einde staat hoeveel er zijn verstuurd of afgesloten en hoeveel er nog worden voorbereid.

## Nu checken

Je Machine leest elke bron om de paar minuten, dag en nacht. Nieuwe berichten op WhatsApp, Telegram en Signal komen binnen ongeveer 15 seconden binnen. Hij controleert de binnengekomen berichten zodra er 40 klaarstaan of zodra het oudste bericht van iemand 15 minuten heeft gewacht. Nieuwsbrieven, meldingen en ontvangstbewijzen worden meegenomen bij de volgende controle, binnen een uur.

's Nachts, van 00:00 tot 06:30, worden controles gepauzeerd. Nieuwe berichten worden nog steeds gelezen en bewaard, en om 06:30 samen gecontroleerd, zodat je to-do's klaarstaan voordat je ochtendoverzicht verschijnt. Bij Checken onder Koppelingen staat ‘'s Nachts gepauzeerd, haalt om 06:30 in’. Als je 's nachts in de app klikt, typt of scrolt, in de chat schrijft of op een to-do tikt, worden controles weer uitgevoerd zoals gewoonlijk, tot je een uur weg bent geweest. Met **Nu checken** wordt altijd meteen gecontroleerd.

Met **Nu checken** leest je Machine meteen alle bronnen. Als er geen open to-do's zijn, tik je op de regel van je Machine om die te bekijken, met **Details**. Daarmee open je Checken onder Koppelingen. Als er open to-do's zijn, tik je bovenaan op **Gecontroleerd 10:03**. Je ziet dan wat er bij de laatste controle is gelezen en wat daarvan het resultaat was, met **Nu checken**.

Op die plek staat ook wanneer een controle plaatsvindt, is mislukt of te laat is. Tik er nogmaals op om de details te sluiten, ook als er een controle bezig is. Je kunt het ook in de chat vragen.

LinkedIn, X en Salesflare hebben hun eigen tempo.

## Laatste controle

Na een controle waarbij nieuwe berichten zijn gelezen, staat er boven je to-do's wat er is gevonden, uit alle gelezen bronnen. Bijvoorbeeld ‘13 berichten gecontroleerd om 16:11 · geen nieuwe to-do's’ of ‘· 2 nieuwe to-do's’. Dit gaat alleen over die controle. To-do's die al op je lijst staan, blijven zoals ze zijn. Als een nieuwe to-do op een beter moment wacht, bijvoorbeeld op je ochtendoverzicht, staat erbij tot wanneer: ‘1 to-do bewaard tot morgen 08:30’.

Tik op de regel om alle e-mailthreads, chats en meldingen te bekijken, met het pictogram van de bron. Je ziet wie het bericht heeft geschreven, het onderwerp of de eerste woorden, en de nieuwe to-do of de reden waarom er niets nodig was, zoals ‘Alleen in cc, een teamgenoot antwoordt’ of ‘Meeting staat al gepland voor donderdag’. Bij een thread wordt geen reden getoond als de controle alleen een algemene reden opleverde. Tik op een bericht om het te lezen, met de berichten ervoor en erna.

De eerste 10 worden getoond. Tik eronder om de rest te bekijken. Een getal achter een naam, zoals (3), geeft aan hoeveel nieuwe berichten die chat heeft. Een Android-melding over een bericht dat al in de lijst staat, wordt maar één keer getoond. De regel blijft 12 uur na de controle staan.

Alleen mail aan jou wordt meegeteld. Je eigen antwoorden worden gelezen voor context en beloftes, maar tellen niet als nieuwe mail. E-mails van The Machine zelf, zoals je ochtendoverzicht of een melding over een oplossing, worden nooit gelezen of getoond. Mail over facturering, je proefperiode of een uitnodiging wordt gewoon gelezen.

## De knoppen

Bij een to-do staat de volgende stap, zoals **Doe het**, **Reactie schrijven** of **Nakijken en versturen**, met **Snoozen** ernaast. Bekijk [Doe het](do-it.md) en [Snooze](snooze.md).

Bij **Nakijken en versturen** laat de regel **Aan** zien waar een chatbericht naartoe gaat. Bij een groep wordt dat eerst aangegeven, met de naam en het aantal leden, zoals ‘WhatsApp-groep · Team · 5 personen’. Bij een Slack-thread in een kanaal staat het kanaal onder **Waar**. Bij een privéchat staat de persoon er.

Als een to-do is gekoppeld aan een e-mailgesprek in de [Inbox](inbox.md), wordt het gesprek als afgerond gemarkeerd wanneer je de laatste open to-do als gedaan markeert. Als je de to-do heropent, wordt het gesprek ook weer geopend. Een chat blijft in de Inbox tot je de chat zelf als gedaan markeert. Als je een to-do snoozet, wordt het gesprek nooit gesnoozed.

Met **Wijzigingen vragen** geef je aan wat er moet veranderen: hoe je iets wilt aanpakken of, zodra er een concept klaarstaat, wat daarin moet veranderen. Als je je tekst half afmaakt, staat die er nog wanneer je terugkomt. Met **Annuleren** verwijder je hem.

Na **Wijzigingen opslaan** blijft de to-do op dezelfde plek staan en blijft het huidige concept zichtbaar, vervaagd en open zoals je het hebt achtergelaten. Het tekstvak sluit en je verzoek verschijnt onder **Je wijziging wordt doorgevoerd…** (**Ermee bezig…** bij een bericht uit de chat van de to-do, dat ook een vraag kan zijn). **Versturen** verschijnt weer met het nieuwe concept, dat het oude vervangt. Als de wijziging mislukt, blijft het oude concept staan met een korte uitleg.

Onder een klaargezet concept kan **Andere aanpak** staan. Open deze optie om het tweede concept te lezen of houd het bij het eerste. Bekijk [Doe het](do-it.md) voor meer informatie over het tweede concept of het aanvragen van een wijziging.

**Als gedaan markeren** betekent dat de zaak is afgehandeld. Op een computer staat deze knop bij de andere knoppen als ze op één regel passen. Op een telefoon is hij zichtbaar bij een klaargezette to-do zonder concept of een to-do waarin je iets wordt gevraagd. Anders staat hij bovenaan onder **…**. De to-do verdwijnt meteen van de lijst en je kunt dit ongedaan maken via de melding. Veeg de melding weg of sleep hem met de muis om de to-do eerder af te sluiten. De wijziging blijft staan.

Heb je het ergens anders gedaan, bijvoorbeeld door te antwoorden in Gmail of Slack of door naar een meeting te gaan? Tot één dag na **Als gedaan markeren** koppelt je Machine wat je ergens anders hebt gedaan aan de to-do: je eigen e-mail- of chatbericht aan de betrokken personen, of een meeting met hen die je hebt bijgewoond, op de accounts van de Werk- of Privékant van de to-do. Dit wordt niet bij de to-do getoond. Het maakt deel uit van je [export van je kennis](knowledge-export.md). Met **Ongedaan maken** of **Heropenen** wordt de koppeling verwijderd.

Wil je de to-do op een andere manier afhandelen, zeg dat dan in de **Chat**. Het antwoord vermeldt alleen wat er is veranderd, zoals een snooze en tot wanneer. Als iets niet kon worden aangepast, zoals een deadline, staat dat erbij.

Onder **…**:

- **Overdragen…**: draag de to-do over aan een teamgenoot, [Claude Code of Codex](hand-to-agent.md), of [vraag iemand om hem te beoordelen](ask-to-review.md).
- **Herhalen…**: de to-do [komt volgens een vast ritme terug](recurring.md).
- **Pak dit op**: draag het hele resultaat over, niet alleen deze stap. Dit opent boven de to-do. Vertel hoe succes eruitziet, hoelang het mag duren en wat je grenzen zijn. Je Machine maakt een plan, zet to-do's klaar en volgt op tot het doel is bereikt of je hem stopt. Je keurt nog steeds elk bericht goed voordat het wordt verstuurd. Bekijk [Doelen](dashboard.md).
- **Niet nodig**: de to-do verdwijnt. Je kunt aangeven waarom: **Niet relevant**, **Feiten kloppen niet** of **Al geregeld**. Je Machine leert ervan.

Tik op de titel of op **Naam** onder **Details** om de naam te wijzigen. Je kunt ook in de chat vragen om de naam te wijzigen, bijvoorbeeld ‘Hernoem dit naar …’. Je titel blijft staan.

Met **Heropenen** zet je een afgesloten to-do terug. Hij komt ook vanzelf terug als er iets nieuws gebeurt, zoals een nieuw bericht van hen, maar niet bij je eigen antwoord. Er staat dan wanneer hij is teruggekomen en hij wordt gesorteerd als nieuw. De chat gaat verder waar die gebleven was, ook na weken.

Een rekening die je zelf nog moet betalen, uit welk land dan ook, wordt een to-do met het bedrag, de deadline en de betaalgegevens die op de rekening staan. Rekeningen die automatisch worden betaald, bijvoorbeeld via een automatische incasso of een opgeslagen kaart, worden geen to-do. Als een latere e-mail laat zien dat de rekening is betaald, bijvoorbeeld een bevestiging van de afzender dat de betaling is ontvangen, wordt de to-do automatisch afgesloten. Je kunt hem één dag lang terugzetten met **Ongedaan maken**.

Een to-do die maar tot een bepaald tijdstip relevant is, zoals een bevestiging voor een meeting, wordt na dat tijdstip automatisch afgesloten. Hij komt onder **Gedaan / afgewezen** te staan als ‘Niet meer nodig’. Je kunt hem één dag lang terugzetten met **Ongedaan maken**.

Voordat een bericht of overdracht voor iemand als klaar wordt getoond, controleert je Machine je recente chats met de betrokken personen, ook groepschats, en laat hij Slack die berichten lezen. Als een later bericht laat zien dat een to-do al is afgehandeld, bijvoorbeeld omdat iemand iets vroeg en het antwoord ja was, wordt de to-do automatisch afgesloten. Je kunt hem één dag lang terugzetten met **Ongedaan maken**.

Na **Doe het** verschijnt het concept meteen, met ‘Slack nog controleren’ tot dat is gebeurd. Je kunt het alvast versturen. Als er in Slack iets verandert, wordt het concept bijgewerkt, tenzij je het hebt bewerkt, geopend om te versturen of al hebt verstuurd. Blijkt dat de to-do al is afgehandeld, dan wordt hij niet afgesloten. Hij krijgt de markering **Lijkt gedaan**, met uitleg, en jij beslist wat je ermee doet. Een concept dat van tevoren is klaargezet, wacht eerst op Slack.

Als iemand anders iets in hetzelfde gesprek heeft geschreven nadat je concept was gemaakt, wordt **Versturen** tegengehouden: ‘Niet verstuurd: nieuw bericht in de thread’. Bij de to-do staat dat bericht met **Lezen** en **Opnieuw voor dit bericht**. Een antwoord dat je vanuit **Lezen** verstuurt, telt mee voor dezelfde to-do. Druk nogmaals op **Versturen** om je concept ongewijzigd te versturen.

Als een nieuwer bericht het plan verandert, bijvoorbeeld omdat een feest naar een andere locatie is verplaatst of een reservering is geannuleerd, werkt The Machine zijn to-do's zelf bij. Een to-do die nog relevant is, volgt het nieuwe plan. Als er niets meer te doen is, komt hij onder **Gedaan / afgewezen** te staan als ‘Niet nodig’. In de chat staat ‘Bijgewerkt:’ met de reden. Je kunt de to-do één dag lang terugzetten met **Ongedaan maken**.

Bij je eerste to-do's staat een korte tip over de belangrijkste acties: **Wijzigingen vragen** en **Niet nodig**, en de melding dat er niets wordt verstuurd tot je op **Versturen** drukt. Een tip verdwijnt voorgoed zodra je de bijbehorende knop gebruikt of op × drukt.

Op je eerste dag heet de kop van To-do's je welkom en staat erbij wie het langst op je antwoord wacht. Dat antwoord wordt als eerste voorbereid, zodat het klaarstaat wanneer je begint.

Elke to-do begint met de titel. De regel eronder laat zien wat de status is, wanneer de deadline valt, hoe vaak hij wordt herhaald, over wie hij gaat, bij welke organisatie hij hoort als dat relevant is (niet alleen omdat iemand daar werkt), bij welk project hij hoort, of hij Privé is wanneer je alle to-do's bekijkt, en wanneer hij is binnengekomen. Tik op een naam om de pagina van die persoon in de Graph te openen.

Je ziet onder **Details** dat jij de to-do hebt toegevoegd, in welk gebied hij staat en wat het volledige herhaalritme is. Terwijl The Machine eraan werkt, bijvoorbeeld met ‘Aan het voorbereiden…’ of ‘3 herinneringen schrijven…’, pulseert er rustig een stip naast de tekst. Die blijft stilstaan als je apparaat minder beweging gebruikt.

Een langere samenvatting of concept toont de eerste regels en eindigt met ‘…’. Met **Meer tonen** open je de rest.

Bij een naam en organisatie wordt een foto of logo getoond als de Graph die heeft. Anders staan er initialen. Een logo dat op klein formaat moeilijk leesbaar is, zoals witte tekst op een transparante achtergrond of een breed woordmerk, wordt ook vervangen door de beginletter.

De persoon bij een to-do is degene over wie de to-do gaat: de afzender van het bericht waaruit de to-do is voortgekomen, de gast van de meeting waar de to-do over gaat of iemand die in de titel of tekst wordt genoemd. Bij een telefoongesprek waarin alleen een tijdstip wordt genoemd, wordt de gast er niet aan gekoppeld. Als je Machine de persoon niet kent, toont hij de naam van de chat of niemand.

Soms staat er een subtiele regel met iets dat niet bekend is, zoals ‘Laatste contact 12 dagen geleden via e-mail; sindsdien niets’. Die verschijnt als het laatste contact lang geleden was of nog onbeantwoord is, en vermeldt kanalen die niet zijn gekoppeld, zoals WhatsApp. Je Machine zegt wat hij niet weet in plaats van te gissen.

Als er een niet-gekoppeld kanaal wordt genoemd, opent **Koppelen** ernaast die koppeling.

De titel zegt wat er moet gebeuren en verandert alleen als dat verandert. Een afgeronde to-do houdt zijn titel, met daaronder hoe hij is afgerond, zoals ‘Gedaan: Sam heeft het dinsdag ondertekend’.

Boven het concept staat één lichte regel met het bericht waaruit het is voortgekomen en het logo van de dienst. Tik erop om dat gesprek in hetzelfde venster als de Inbox te openen. Een chat opent als chat, zodat je kunt antwoorden en tekst kunt typen. Een e-mail opent als thread met **Antwoorden** eronder. Bij het concept staat het logo van de bestemming, zodat je meteen ziet of het om een antwoord in Slack of een e-mail gaat.

Als het concept is gebaseerd op informatie die iemand ergens anders heeft gegeven, zoals een suggestie van een teamgenoot in Slack, staat dat erbij, bijvoorbeeld ‘Gebaseerd op Sam in #ops’. Tik erop om het bericht te lezen. De regel verdwijnt wanneer een bijgewerkt concept het huidige vervangt.

Een chat (Slack, WhatsApp, Telegram, Intercom…) wordt als één gesprek weergegeven, van oud naar nieuw: de berichten vóór het bericht waar de to-do over gaat en de antwoorden erna. In WhatsApp, Telegram of Signal staan je berichten rechts, net als in de app.

De berichten waar de to-do over gaat, zijn gemarkeerd met ‘Deze to-do’ en worden in beeld geopend, in een chat en in een e-mailthread. Met **Eerdere berichten tonen** of door omhoog te scrollen, voeg je oudere berichten toe. De rest van een e-mailthread wordt erboven en eronder ingeklapt getoond. Met **Terug naar de to-do**, herkenbaar aan een pijl terug in het menu **⋮**, sluit je het gesprek en ga je terug naar de to-do.

Gebruik in een e-mail- of WhatsApp-gesprek de paperclip, plak een schermafbeelding in je antwoord of sleep bestanden naar het gesprek. Bekijk [Inbox](inbox.md#open-and-reply).

Staat het gesprek in je Inbox, dan opent **Openen in Inbox** in het menu **⋮** het gesprek bij hetzelfde bericht. Gebruik de knop Vorige in je browser om terug te gaan naar de to-do.

In een e-mail met platte tekst worden oudere berichten waarnaar wordt verwezen ingeklapt achter **•••**, net als in Gmail. Druk erop om ze te bekijken. Links en adressen worden als links weergegeven, nooit als onbewerkte tekst zoals `<mailto:…>`.

Je kunt een e-mail lezen en erdoorheen scrollen terwijl de afbeeldingen nog laden.

Bekijk [Inbox](inbox.md#open-and-reply) voor lange gesprekstitels, afzendernamen en brede tabellen.

Een bericht wordt op dezelfde manier geopend vanuit Zoeken, de Graph, antwoorden van Ask of de laatste controle, met de markering ‘Dit bericht’ (of ‘Nieuwe berichten’).

Met **Openen in Gmail** in het menu **⋮** rechtsboven open je de e-mail in het Gmail-account waarop die is binnengekomen. Op Android wordt de Gmail-app geopend als je die hebt.

Onder **Details** van een e-mail staat alleen informatie die niet in de kop staat, zoals volledige Cc-adressen, Bcc of een ander antwoordadres. Als er niets aan toe te voegen is, staat er niets.

Bij een antwoord in een Slack-thread zie je ook wat er is gezegd voordat de thread begon. **Openen in Slack** of de eigen app van het bericht staat in het menu **⋮**.

Onder **Details** staan de naam, het project en het gebied (tik op een onderdeel om het te wijzigen), hoe vaak de to-do wordt herhaald, wanneer hij is binnengekomen, wie hem heeft toegevoegd, je laatste notitie en het resultaat van een coding agent. De titel opent de chat. Een afgeronde to-do blijft kort. Het bericht waaruit hij is voortgekomen, staat onder **Details**.

Waarden in aparte codevakken hebben een knop **Kopiëren**. Als de to-do is ingeklapt, tik je eerst op **Meer tonen**. Met Kopiëren zet je alleen de waarde op je klembord, inclusief regelafbrekingen.

Bij een to-do met ‘Wacht op’ staat een link naar je laatste bericht aan de persoon op wie je wacht, bijvoorbeeld ‘E-mail aan Pat · di’.

## Zelf een to-do maken

Met **Nieuwe to-do** (onder **Zoeken** op een computer, **+** op een telefoon of `N`) maak je een to-do voor wat dan ook. Er wordt niets verstuurd wanneer je er een maakt. Als je niet **Werk** of **Privé** kiest, komt de to-do terecht waar hij hoort, op basis van de persoon en de zaak waarover hij gaat. Je Machine vindt ook de e-mail waar de to-do op volgt, zelfs als die al ouder is.

Als je het venster sluit voordat je de to-do toevoegt, staan je tekst en keuzes de volgende keer klaar. Bestanden blijven niet bewaard. Met **Weggooien** in het bericht verwijder je ze.

- **Deadline**: typ een dag of tijd, zoals ‘morgen’, ‘volgende vr’, ‘3 nov’, ‘14:00’ of ‘over 2 uur’. Je kunt dat ook in je eigen taal doen. Het kalenderpictogram bevat snelle keuzes en **Kies een datum**.
- **Herhaalt**: de to-do komt volgens een vast ritme terug. Bekijk [Terugkerende to-do's](recurring.md).
- **Persoon**: koppel de personen of bedrijven waarop de to-do betrekking heeft, maximaal 5.
- Berichtenpictogram: voeg het bericht toe waar de to-do over gaat: een e-mail, bericht uit Slack, Teams, WhatsApp, Telegram of een ander bericht dat The Machine heeft. Zoek op tekst of afzender. Bij elk resultaat staat waar het vandaan komt, wie het heeft verstuurd en wanneer.
- **Bestanden**: tik op de paperclip, plak een schermafbeelding of sleep bestanden naar het formulier. Op een telefoon kun je met de camera ernaast een foto maken. Maximaal 5 bestanden, net als in de chat (bekijk [Bestanden toevoegen](card-chat.md#add-files)). Met × verwijder je een bestand.

De bestanden blijven bij de to-do en The Machine leest ze wanneer hij eraan werkt. Je kunt alleen bestanden toevoegen: hij maakt dan een to-do op basis van een pdf- of tekstbestand. Een foto wordt als kleine afbeelding getoond. Tik erop om hem op ware grootte te bekijken.
