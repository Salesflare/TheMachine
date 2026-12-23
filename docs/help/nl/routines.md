---
title: Routines
area: cards
summary: Werk dat je Machine vanzelf en volgens een vast ritme doet, zoals elke maandag een overzicht van je openstaande deals. Hij leest alleen.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: af2b203f2cc05f8c
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur een overzicht maken van mijn openstaande deals" of "elke ochtend op werkdagen de mails opsommen waarop ik nog moet antwoorden". Tik daarna op **Toevoegen**.

Zonder tijdstip wordt de routine om 8:00 uitgevoerd. De tijd komt van de klok van je Machine. De eerste keer krijgt de routine een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd. Zo zie je wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Daarna zorgt **Toevoegen** ervoor dat de routine volgens het ingestelde ritme blijft draaien. Met **Wijzigen** probeer je andere woorden of een nieuwe naam, en met **Annuleren** verwijder je de routine.

## Vraag ernaar in een chat

Vraag het gewoon in de chat van een to-do, in je chat met The Machine of in [Praten](talk-live.md): "kunnen we dit elke week herhalen?", "houd dit in de gaten" of "doe dit elke eerste maandag tot en met 15 juni". De routine wordt meteen aangezet, zonder test. In de chat zie je de naam, het ritme en het volgende tijdstip, met **Openen** en **Wijzigen**.

Een routine die je voor een to-do aanvraagt, bouwt daarop voort: elke keer leest hij het resultaat van die to-do en wie je al hebt geschreven, zodat niemand twee keer hetzelfde bericht krijgt. Op de to-do staat "Wordt elke woensdag herhaald", ook als de to-do is afgerond. Tik erop om de routine te openen.

Als er berichten moeten worden geschreven, verschijnen er maximaal drie samen in één to-do, klaargezet zodat je ze kunt lezen en **Versturen**. Er wordt nooit vanzelf iets verstuurd. Een resultaat zonder bericht krijg je als melding. Als een uitvoering niets nieuws vindt, blijft het stil.

Vraag er op dezelfde manier naar: "wat doe je elke week voor me?", "zet dat op 9 uur", "pauzeer hem", "voer hem nu uit" of "stop met herhalen". Als een antwoord zegt dat iets is ingepland, klopt dat: voordat je het antwoord ziet, controleert The Machine het aan de hand van je routines.

## Als er iets gebeurt

Een routine kan ook worden uitgevoerd wanneer er een bericht binnenkomt. Begin met "telkens wanneer", beschrijf daarna wat er gebeurt, zet er een komma en beschrijf wat de routine moet doen: "telkens wanneer een klant een bug meldt, GitHub controleren op bestaande meldingen en een vervolgbericht voorbereiden". Voeg een voorwaarde toe met "alleen als": "telkens wanneer er een factuur binnenkomt, alleen als die hoger is dan 1.000, toevoegen aan mijn spreadsheet".

De test is een **Testen op basis van geschiedenis**: je ziet welke berichten van de afgelopen 14 dagen de routine zouden hebben gestart. Er wordt niets uitgevoerd. Bij een drukke inbox controleert de routine de nieuwste paar honderd berichten en vertelt hij hoe ver terug dat komt. Als je berichten later beginnen, bijvoorbeeld omdat je net een mailbox hebt gekoppeld, laat hij zien vanaf wanneer. Met **Testen op basis van geschiedenis** op de kaart kun je de test opnieuw uitvoeren. Op de kaart staat **Wanneer** en wat er gebeurt, in plaats van een ritme.

Met **Probeer het met het nieuwste bericht** wordt de routine echt uitgevoerd voor het nieuwste bericht dat hij heeft gevonden. Je ziet het resultaat, wat de routine heeft gelezen en wat hij heeft overgeslagen. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** wordt een ander bericht gebruikt.

Wil je een skill op deze manier uitvoeren? Kies dan **Uitvoeren wanneer…** bij de skill onder Leren > Skills. Op de kaart staat de naam van de skill.

De routine bekijkt mail en chats, tenzij je een dienst noemt ("op Slack", "via e-mail") of meetings ("een uitnodiging voor een meeting"). Noem een adres of domein ("iedereen bij acme.com") om alleen die berichten te volgen. Noem een bedrijf, Werk of Persoonlijk om binnen dat gebied te blijven.

De routine bekijkt alleen berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, voor wat een nieuw gekoppeld account als eerste binnenhaalt, voor je eigen berichten of voor iets dat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft binnen het gebied van de berichten waardoor hij is gestart: de routine leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten staan, net als bij andere routines, voor je klaar in een to-do.

Eerst worden eenvoudige voorwaarden gecontroleerd: het soort bericht, de afzender en het gebied. Alleen als je beschrijving om een beoordeling vraagt, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een dagelijkse limiet, zodat het goedkoop blijft.

Berichten in één gesprek starten samen één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start 12 uur lang geen nieuwe. Een rechtstreeks Slack-bericht geldt als één gesprek. In een kanaal telt elke thread als één gesprek. Een nieuw antwoord van een klant in een Intercom-gesprek geldt als een nieuw bericht, en het kleine model leest dat antwoord. Als een uitvoering nog bezig is, neemt hij nieuwe berichten mee.

Op de kaart staat hoeveel uitvoeringen per dag de routine start: maximaal 50, tenzij je een ander aantal kiest. Bij **Wanneer wijzigen** staat Runs per dag: 20, 50, 100 of Geen limiet. Als het dagelijkse aantal is bereikt, staat op de kaart Gepauzeerd voor vandaag en zie je hoeveel berichten zijn overgeslagen. Als je de limiet verhoogt, wordt de routine meteen hervat.

Ook met Geen limiet gelden de dagelijkse limiet voor berichten die het kleine model controleert en je gebruiksbudget. Daarnaast geldt het eigen dagelijkse gebruiksbudget van elke routine. Als dat op is, wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** schakel je tussen een ritme en woorden als "telkens wanneer ...". Met **Pauzeren** stopt de routine met controleren. Na **Hervatten** gaat hij verder met wat er daarna binnenkomt.

## Sjablonen

Onderaan Routines kun je met **Toevoegen** onder **Sjablonen** een kant-en-klare routine aanzetten. Die wordt meteen één keer uitgevoerd en daarna elke ochtend om 7:30. Spam opruimen wordt elk uur uitgevoerd, Tweedehandsvondsten elke 3 uur, Verbanden leggen, Wat is er veranderd? en Ontdekkingen één keer per week, en Abonnementen en proefperiodes één keer per maand. Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** kun je de woorden of de naam wijzigen.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer per week, van minstens 5 afzenders), verschijnt boven je to-do's een regel met het aantal en wat de routine zou doen, met **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als er in één week minstens 5 mails handmatig naar spam zijn verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen** hier. Als je **Nee, bedankt** kiest, wordt de routine niet opnieuw aangeboden. Een sjabloon dat je eerder hebt gehad, wordt nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** wordt voor elk gebied (werk en persoonlijk) één to-do gemaakt met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je **Houden** of **Afmelden** kiezen. Afmelden gebruikt de eenkliklink van de mailinglijst of, als versturen is ingeschakeld, een afmeldmail vanaf jouw adres. Anders meldt The Machine je af via de pagina van de mailinglijst in zijn eigen browser. Inloggen, een captcha of keuzes op die pagina zijn aan jou. Bij die regel staat waarom, met **Afmeldpagina openen**.

Wil je alleen geen to-do's van een mailinglijst, maar wel de mail blijven ontvangen? Zeg dan in de chat van een van die mails: "Van deze lijst hoeft niets in een to-do".

Ontvangstbewijzen, bestellingen en betaalberichten worden overgeslagen. Mail via een groepsadres, zoals een Google Group, wordt vermeld onder de naam van de afzender. Je wordt nooit afgemeld bij de groep. Als de afzender geen eigen afmeldoptie heeft, staat bij de regel **Zelf afmelden**.

Met **Spam opruimen** wordt voor elk gebied één to-do gemaakt met mail van onbekende afzenders die op spam lijkt. Bij elke mail kun je **Spam** of **Geen spam** kiezen. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert de mail als spam. De routine controleert elk uur, dus spam staat er meestal al voordat je erbij komt. Nieuwe spam wordt aan dezelfde to-do toegevoegd zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de routine mail niet naar spam verplaatsen. Daar geeft **Spam** een link waarmee je de mail in Gmail kunt markeren, en onthoudt The Machine de afzender als spam. Als er geen mailaccount is gekoppeld, staat bij het sjabloon **Mail koppelen** in plaats van **Toevoegen**.

Een afzender is onbekend als je diegene nooit hebt geschreven. Een "Re:" telt alleen als gesprek in een thread waarin jij hebt geschreven. Mail via een groepsadres, zoals een Google Group, wordt toegerekend aan de afzender, nooit aan de groep.

Bij een afzender waarvoor je **Geen spam** hebt gekozen, wordt dit niet opnieuw gevraagd in die mailbox. Als mail van een afzender die je als spam hebt gemarkeerd, op de to-do of in je mailbox, opnieuw in die mailbox terechtkomt, staat hij op de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** al geselecteerd. Met één tik bevestig je dit.

Met **Spam** wordt alleen die mail verplaatst, nooit de rest van het gesprek. Mail via een groep of mailinglijst wordt elke keer opnieuw beoordeeld. Mail die je zelf naar spam hebt verplaatst, helpt de routine ook vergelijkbare mail te herkennen.

Er verandert niets totdat je dit bevestigt op de to-do of ja zegt in [Praten](talk-live.md). Tik op een afzender om de mail eerst te lezen: hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen laden. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat je de mail hebt geopend.

Over afzenders waarover je een keuze hebt gemaakt, wordt niets opnieuw gevraagd. Een dag zonder nieuwsbrieven of spam levert geen to-do op. Deze to-do's sturen nooit een melding.

Zodra je voor elke afzender een keuze hebt gemaakt, staat op de to-do dat hij is afgerond en verschijnt **Als gedaan markeren**.

Met **Dagelijks overzicht** worden één keer per dag de paar onderdelen van nieuwsbrieven geselecteerd die je tijd waard zijn, in één to-do. Bij elk onderdeel staat in één regel waarom het voor jou relevant is. Tik erop om de mail te lezen of kies **Openen in je mail**. Alleen nieuwsbrieven worden meegenomen, nooit mail van mensen, ontvangstbewijzen, afzenders waarvan je je hebt afgemeld of berichten die je al hebt gelezen. Als niets eruit springt, komt er geen to-do.

De routine leert waar je in geïnteresseerd bent aan de hand van wat je opent, een ster geeft of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk onderdeel. De onderwerpen waarop de routine selecteert, staan op de routinekaart onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg je eigen onderwerpen toe. Gestreepte onderwerpen heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht en er wordt nooit een melding verstuurd.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Hij stelt je AI er één korte vraag over, met een dagelijkse limiet, zodat het goedkoop blijft. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden wijzigt, wordt de routine uitgevoerd op basis van jouw beschrijving, net als elke andere routine.

Met **Verjaardagen** wordt een to-do gemaakt voor elk dierbaar contact dat vandaag jarig is: mensen aan wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elk contact staat een korte felicitatie, opgesteld op de plek waar je gewoonlijk met diegene praat, zoals in hun WhatsApp-chat of je e-mailthread, en in hun taal. De felicitatie wordt alleen verstuurd als jij dat doet. Een dag zonder verjaardagen levert geen to-do op.

Verjaardagen komen uit je agenda's (Google-verjaardagsevenementen en de verjaardagsagenda, die elke ochtend wordt gelezen, ook als die niet is gesynchroniseerd, en de verjaardagsagenda van Outlook), je Google-contacten op een zelfgehoste Machine en een datumveld met de naam Birthday bij een persoon in Graph. Als nergens een verjaardag staat, wordt in het resultaat **Nog geen verjaardagsgegevens** getoond, met uitleg over hoe je die kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen is ingeschakeld, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt totdat alle maanden zijn geladen en leest de naam en verjaardag van elke vriend. Je ziet hoeveel verjaardagen zijn gevonden en wie overeenkomt met mensen in Graph op basis van voor- en achternaam. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard, op de pagina van elke persoon: de verjaardag en de profielfoto van Facebook als die persoon nog geen foto heeft. Een verjaardag of foto die je daar instelt, blijft staan. Een foto die iemand al heeft, wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De pagina wordt nooit vanzelf opnieuw gelezen. Dat gebeurt alleen als je op de to-do **Opnieuw importeren** kiest. Je moet in Facebook zijn ingelogd in de browser. Zo niet, tik dan op de to-do op **Inloggen bij Facebook** en log daar in. Zodra je bent ingelogd, leest The Machine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niet in Graph staan, worden meegeteld en een paar namen worden getoond. Met **Als persoonlijke contacten toevoegen** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Ze worden toegevoegd met hun naam en verjaardag en nooit gedeeld met een Werk-Fleet. Mensen met een naam die al in Graph voorkomt, of mensen die je eerder permanent hebt verwijderd, worden overgeslagen. Je krijgt alleen verjaardagsherinneringen voor mensen aan wie je schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die mensen weer, ook nadat je **Opnieuw importeren** hebt gekozen.

Met **Abonnementen en proefperiodes** worden één keer per maand je ontvangstbewijzen, facturen en verlengingsberichten gelezen. Je abonnementen komen in één to-do te staan, met de kosten, de volgende betaaldatum en een melding als een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, komt er geen to-do.

Kies voor elk abonnement **Houden** of **Opzeggen**. Naar een abonnement dat je houdt, wordt niet opnieuw gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzegpagina of een concept met een verzoek om het abonnement op te zeggen. Dat wordt pas verstuurd als jij dat doet. Tussen de maandelijkse uitvoeringen controleert de routine elke dag of een proefperiode of verlenging binnen 7 dagen wordt afgeschreven. In dat geval wordt een to-do gemaakt.

Wil je het abonnement laten opzeggen via hun site, bijvoorbeeld door over te stappen op een gratis abonnement? Vraag dit dan in de chat van de to-do. Daarmee geef je toestemming: The Machine voert het uit in zijn browser. Alles wat verder gaat dan je verzoek, wacht op jouw bevestiging (zie [Doe het](do-it.md)).

Met **Contact houden** krijg je af en toe een herinnering om contact op te nemen met iemand die je dierbaar is, maar alleen als daar een goede reden voor is. Kies op de kaart uit een korte lijst met mensen met wie je zelf al maandenlang heen en weer schrijft, of tik op **Iemand anders** om op naam of adres iemand anders in Graph te zoeken. Enter voegt de eerste overeenkomst toe; met Esc sluit je het venster. Werkcontacten en collega's staan er niet bij. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je iemand veel langer dan normaal niet hebt gesproken en er iets specifieks is om over te praten: nieuws dat diegene heeft gedeeld, ook uit het overzicht op hun pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt vlak na die dag opnieuw bekeken, samen met de nieuwste berichten. Er komt één to-do met de reden en een kort bericht, opgesteld op de plek waar je gewoonlijk met diegene praat en in diens taal. Het wordt alleen verstuurd als jij dat doet. Als er niets te zeggen is, komt er geen to-do.

Er worden maximaal twee herinneringen per week verstuurd, maximaal één per persoon per maand en geen herinnering aan iemand met wie je onlangs hebt gepraat. Met **Niet nodig** bij een herinnering wacht de routine langer voordat hij die persoon opnieuw voorstelt. Elke keer wordt die periode langer.

De routine verstuurt nooit een melding en blijft Persoonlijk: hij wordt nooit gedeeld met een Werk-Fleet, gebruikt nooit werk als basis (wat je werkaccounts hebben ontvangen of een belofte of feit over werk) en stelt berichten op in een gesprek buiten het werk als je dat hebt.

Met **Tweedehandsvondsten** houd je een zoekopdracht op een tweedehandssite in de gaten, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Voer daar een zoekopdracht uit met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt desgewenst filters in je eigen woorden toevoegen, bijvoorbeeld "onder de 300, binnen 30 km, geen 'voor onderdelen'". Elke zoekopdracht is een eigen routine, dus voeg de routine opnieuw toe voor een volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. Prijs, afstand en woorden die je hebt uitgesloten, worden eerst met gewone code gecontroleerd.

Elke nieuwe advertentie die door de eerste controle komt, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving, en de verkoper aan de hand van diens recensies, beoordeling en accountleeftijd. De goede advertenties komen in één to-do, elk met een foto, titel, prijs en oordeel van één regel. Tik op een advertentie om die in de browser van The Machine te openen.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding, omdat goede deals snel weg zijn. Markeer de to-do als gedaan en de volgende vondst komt in een nieuwe to-do. Een uitvoering zonder goede vondsten verandert niets.

De routine blijft terughoudend en goedkoop: per uitvoering wordt de zoekopdracht één keer gelezen en worden maximaal 6 advertenties geopend, met een pauze ertussen. Per dag worden maximaal 40 advertenties gecontroleerd, verspreid over al je zoekopdrachten. Elke controle bestaat uit één korte vraag aan je AI met één foto. De eerste uitvoering controleert de nieuwste advertenties en markeert de rest als gezien, zodat latere uitvoeringen alleen nieuwe advertenties tonen.

Als de site vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat op een to-do, met **Openen** om de pagina in de browser van The Machine te bekijken. Log daar zelf in of voltooi de controle. De volgende uitvoering leest de pagina opnieuw. The Machine logt nooit voor je in en lost nooit een controle voor je op. Hij neemt nooit contact op met een verkoper, biedt nergens op en koopt niets.

Met **Zoekopdracht wijzigen** op de routinekaart kun je een nieuw adres of nieuwe filters instellen. Met **Wanneer wijzigen** kun je een ander ritme instellen, zoals "elke 6 uur".

Met **Nabestellingen** worden orderbevestigingen van webwinkels in je mail gelezen. De routine merkt terugkerende aankopen op, zoals koffie, dierenvoer of vitamines. Als het waarschijnlijk tijd is om opnieuw te bestellen, maakt hij een to-do met het artikel, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** wordt, als The Machine een overeenkomst kan bevestigen, [het afrekenproces van de winkel](shop.md) geopend met hetzelfde artikel en hetzelfde aantal. Zo niet, dan wordt de pagina van het artikel geopend. Controleer de bestelling en betaal op de pagina van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde artikel met een regelmatig interval nodig. Een eenmalige aankoop of een ongebruikelijk lange tussenpoos levert dus geen to-do op. Voorlopig leest de routine alleen webwinkels die Shopify gebruiken. Je AI leest alleen nieuwe bestelberichten van die winkels, met één korte vraag per uitvoering. Deze to-do's versturen nooit een melding. Als je het artikel opnieuw bestelt, wordt de openstaande to-do gesloten.

Met **Verbanden leggen** worden recente threads één keer per week naast elkaar gelezen, op zoek naar werk dat pas zichtbaar wordt als je verschillende threads samen bekijkt. Bijvoorbeeld: drie klanten melden dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een boeking.

Er worden maximaal vier to-do's per week gemaakt. In elke to-do staan de berichten waar de verbanden tussen zijn gelegd, met een concept of plan dat klaarstaat. Werk en Persoonlijk worden nooit gecombineerd. Een zwak verband, een datum die al voorbij is of iets wat al in een to-do staat, levert geen nieuwe to-do op. Threads die eerder al zijn gecombineerd, worden niet opnieuw gecombineerd. Als er een week niets duidelijks wordt gevonden, staat er **Niets nieuws**.

Elke thread wordt één keer gelezen en alleen opnieuw wanneer er een nieuw bericht binnenkomt. Zo kost een week maar een paar korte vragen aan je AI. Met **Nu uitvoeren** wordt de routine meteen uitgevoerd. Met **Probeer het** onder **Bewerken** zie je wat de routine zou maken, zonder dat er to-do's worden aangemaakt.

Met **Wat is er veranderd?** worden nieuwe berichten elke week vergeleken met oudere berichten, in je e-mail en chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom en meer), ook onderling. Een WhatsApp-bericht kan bijvoorbeeld iets veranderen aan wat er maanden geleden in een e-mail stond. Werk en Persoonlijk worden nooit vergeleken. De routine is nog niet voor iedereen beschikbaar: hij staat alleen onder Sjablonen op Machines waarvoor hij is aangezet.

Een functie die je hebt uitgebracht kan het bezwaar van een koper wegnemen, een aanbeveling kan passen bij een nieuwe behoefte of een beslissing die je hebt uitgelegd kan berusten op een aanname die niet meer klopt.

In een to-do staat duidelijk wat er is veranderd en waarmee het wordt vergeleken, bijvoorbeeld "Acme zegt nu dat export beschikbaar is; in hun mail van maart stond dat die ontbrak" of "je WhatsApp-bericht van maart". Beide berichten staan erbij, met een concept of vergelijking.

Er wordt nooit automatisch iets verstuurd. Herinneringen, jubilea, nieuwsbrieven en nieuws zonder veranderingen leveren geen to-do op. Met **Niet nodig** sluit je die eerdere thread uit, ook als er een nieuwe update binnenkomt. De routine controleert een steekproef en maakt maximaal vier to-do's per week, dus hij kan iets missen. Met **Stoppen** beëindig je de controles.

Met **Ontdekkingen** wordt één keer per week op het web gezocht naar dingen die je werk kunnen veranderen: een subsidie of deadline die bij je werk past, een regel die invloed heeft op een project of een beter hulpmiddel voor een probleem in je to-do's. De routine gebruikt je projecten, to-do's die al dagen openstaan, wat hij over je heeft geleerd en je overzichtsinteresses. Er wordt vaak niets gevonden. In dat geval komt er geen to-do.

Werk en Persoonlijk worden apart bekeken. Elke vondst wordt een rustige to-do in het bijbehorende gebied, met een korte uitleg en links naar de bronnen. De routine zoekt niet twee keer per week naar hetzelfde en toont je een pagina nooit twee keer. Met **Niet nodig** en een reden stuur je de routine bij. Twee ontdekkingen over hetzelfde onderwerp zorgen ervoor dat hij ermee stopt. Met **Doe het** bij een vondst worden alleen informatie gelezen en concepten opgesteld. Inschrijven of iets versturen wacht op jouw toestemming.

Een zoekopdracht bevat alleen gewone Engelse woorden, woorden uit de onderwerpen van je overzicht en dit jaar of volgend jaar, zoals "subsidie voor innovatie van klein softwarebedrijf". Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, getallen en adressen. Als je de woorden wijzigt, stuur je de routine bij in wat hij zoekt. De routine blijft wel op zijn eigen code werken. De woorden veranderen nooit wat een zoekopdracht mag versturen.

Zoekopdrachten gebruiken de webzoekfunctie die je Machine al heeft. Per uitvoering geldt een limiet voor zoekopdrachten en AI-gebruik. Zodra de limiet is bereikt, stopt de routine.

Zolang de routine van een sjabloon de woorden van dat sjabloon gebruikt, werkt hij met zijn eigen code, zonder je AI-abonnement. Spam opruimen toont bijvoorbeeld eerst in code nieuwe mail van onbekende afzenders en stelt je AI alleen één korte vraag als dat nodig is. Contact houden vraagt alleen naar de één of twee mensen die de routine heeft geselecteerd. Een nieuwe naam verandert dit niet. Zodra je de woorden wijzigt, wordt de routine uitgevoerd op basis van jouw beschrijving, net als elke andere routine.

Nieuwsbrieven opruimen en Spam opruimen leveren nog steeds dezelfde to-do op, met een keuze voor elke mail. Een aangepaste Verjaardagen-routine geeft het resultaat en maximaal één concept, geen aparte to-do per persoon. Met **Terug naar het sjabloon** onder **Bewerken** herstel je de oorspronkelijke woorden.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat nodig is, zoals je berichten, meetings en Graph. Het resultaat verschijnt op de pagina Routines. Elk resultaat krijgt de status **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die eindigt zonder resultaat geldt als mislukt, nooit als afgerond.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen niets, antwoorden niet, plaatsen niets en veranderen niets. Ze openen pagina's die zijn gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende sites. Ze openen nooit een adres dat is samengesteld om informatie te versturen die ze hebben gelezen. Alleen een sjabloon kan mail wijzigen, en alleen wat jij bevestigt op de bijbehorende to-do.

Als een routine eindigt met het plaatsen van een bericht of het versturen van een mail, voert hij alles tot die stap uit en toont hij het concept, bijvoorbeeld **Zou op X plaatsen:**. Na een echte uitvoering krijg je het als to-do ter goedkeuring. Bij een test wordt het alleen getoond.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. Op de knop staat de naam van de stap, zoals **Bericht voorbereiden**: daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waarop je dat zelf kunt doen.

De to-do staat in het gebied van het account waarmee het bericht wordt verstuurd, bijvoorbeeld Werk voor het X-account van je bedrijf. Zo hoef je nooit te vragen om de to-do te verplaatsen.

Een uitvoering kan gebruikmaken van je ingeschakelde [skills](skills.md). Welke skills worden gebruikt, hangt af van wat de routine doet. Alleen passende skills worden volledig gelezen. Het resultaat vermeldt ze onder **Gebruikt:**. Een skill kan een routine nooit iets laten versturen of wijzigen.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte voorbeeldweergave. Met **Meer tonen** of door erop te tikken, open je het hele resultaat.

Elke uitvoering kent het vorige resultaat en kan daardoor vertellen wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept schrijven voor leeswerk dat elke keer hetzelfde is, zoals welke mails of wijzigingen in GitHub moeten worden bekeken. Bij volgende uitvoeringen wordt dat eerst met gewone code gelezen. De AI selecteert alleen wat relevant is en schrijft het resultaat, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de routine de gegevens zelf en herstelt hij het recept. Het recept staat onder **Geavanceerd: scriptstappen** in het ⋯-menu.

## Gemiste dagen

Als je Machine uitstaat of bezig is, wordt een gemiste uitvoering niet opgestapeld. Alleen de nieuwste gemiste uitvoering wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als het gebruik van je AI-abonnement laag is, net als al het achtergrondwerk. Met **Nu uitvoeren** start je de routine meteen, vóór geplande uitvoeringen. Het resultaat verschijnt op de kaart zodra het klaar is. Als een uitvoering vastloopt of die dag niet kan starten, staat er dat het niet is gelukt. De volgende uitvoering probeert het opnieuw.

## Wijzigen of stoppen

Je vindt deze opties in het ⋯-menu van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Het uitvoerschema en de resultaten tot nu toe blijven behouden. Met **Wanneer wijzigen** stel je in je eigen woorden een nieuw ritme in, zoals "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook annuleren met Esc of door buiten het venster te klikken.

Met **Probeer het** in **Bewerken** voer je de nieuwe woorden één keer uit en zie je het resultaat daar. De routine blijft hetzelfde totdat je op **Opslaan** tikt.

Met **Pauzeren** stop je de uitvoeringen totdat je op de kaart **Hervatten** kiest. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Uitvoeringen die tijdens de pauze zijn gemist, worden daarna niet alsnog uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om een nieuwe toe te voegen.

Als je bij de to-do van een routine **Wijzigingen vragen** kiest of iets in de chat ervan schrijft, en je opmerking bedoeld is voor elke uitvoering, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan, op de to-do en in de chat onder het antwoord. Je ziet wat er in de woorden van de routine verandert. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** blijft alles hetzelfde. Een aanpassing die alleen voor dat concept bedoeld is, geeft geen optie.

## Geavanceerd: scriptstappen

Je hebt geen script nodig: beschrijf in je eigen woorden wat een routine moet doen en je Machine regelt de rest.

Ervaren gebruikers kunnen ook eigen opdrachten uitvoeren op hun Machine. Kies daarvoor **Geavanceerd: scriptstappen** in het ⋯-menu. **Bewerken** toont de stappen alleen als een routine er al heeft. Met **Gegevens ophalen** voer je eerst een opdracht uit, in de bijbehorende map (de thuismap als je geen map opgeeft), voor maximaal het opgegeven aantal seconden. Wat de opdracht afdrukt, wordt doorgegeven aan de uitvoering. Zonder beschrijving vormt die uitvoer het resultaat.

Als twee uitvoeringen op dezelfde manier mislukken, controleert je Machine of een skill uitstaat, een opdracht of map ontbreekt of niet toegankelijk is, of een zoekpagina ontbreekt. Als dat zo is, krijg je één melding en wacht de routine. Open de routine om het probleem op te lossen. Automatische uitvoeringen worden hervat zodra de instellingen weer werken. Een routine die je hebt gepauzeerd, blijft gepauzeerd.

Tijdelijke storingen, gebruikslimieten, time-outs van de browser en **Niets nieuws** zetten een routine niet stil. **Probeer het** telt niet mee als een van de twee mislukte uitvoeringen.

Met **Controle** krijgt de stap na de uitvoering het resultaat als invoer. Als de opdracht met een fout eindigt, toont de uitvoering **Lukte niet** en de foutmelding van de controle. Een opdracht bij Gegevens ophalen die mislukt, wordt op dezelfde manier weergegeven.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: pipes en variabelen zijn niet toegestaan. Scriptstappen zijn van jou en worden alleen op je dashboard ingesteld. Bij een testuitvoering en **Probeer het** wordt Gegevens ophalen ook uitgevoerd; je krijgt daarvan een melding. Er wordt nog steeds niets verstuurd of opgeslagen. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Van je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine die (hij verandert ze nooit) en biedt hij taken die als routine passen aan onder **Voorgesteld**. Elke taak is één keer uitgevoerd, zodat je een echt resultaat kunt zien.

Je aanpassingen aan de taak blijven behouden; wat de taak heeft verstuurd of geplaatst, wordt weggelaten. Als een taak een script heeft uitgevoerd of informatie heeft gelezen die een scripttaak heeft verzameld, wordt dat als Gegevens ophalen meegenomen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er nooit meer naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, verschijnt op To-do's in plaats daarvan als een aanbod voor een terugkerende to-do.

Voordat je een suggestie toevoegt, kun je die aanpassen zoals elke andere routine. Met **Bewerken** en **Wanneer wijzigen** in het ⋯-menu wijzig je de taak. Met **Opnieuw uitvoeren** voer je de taak nu uit met de huidige woorden, zodat je nieuwere resultaten kunt zien, bijvoorbeeld na een rustig weekend. De taak leest alleen, wordt één keer per tik uitgevoerd en het nieuwe resultaat vervangt het oude.

Als de chat van een to-do eerder zo'n taak voor je heeft gemaakt, verschijnt die ook onder **Voorgesteld**, met een link naar de to-do. Met **Toevoegen** wordt de oude taak meteen uitgezet, zodat niet beide taken worden uitgevoerd.

Er staan maximaal drie andere suggesties tegelijk klaar. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem in OpenClaw weer aanzetten. Met **Houden** blijven beide taken lopen.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je volgens een vast ritme doet en stelt daar een routine voor voor onder **Voorgesteld**, ook zonder OpenClaw. Hij zoekt naar:

- dezelfde opdracht, minstens drie keer achter elkaar, zoals "de openstaande supporttickets samenvatten" elke maandag;
- een mail die je volgens een vast ritme verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en updates die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je één voor één doorstuurt naar dezelfde persoon, zoals school- en clubmails naar je partner. Een wekelijks overzicht voor diegene bespaart je het doorsturen;
- hetzelfde verzoek waarop je volgens een vast ritme antwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Bij elke suggestie staat wat de routine heeft opgemerkt, zoals "4 keer achter elkaar gevraagd" of "6 mails aan Sam doorgestuurd in 3 weken". De routine is één keer uitgevoerd, zodat je een echt resultaat kunt zien. Denk aan een teamoverzicht, een briefing voor een wekelijks gesprek, een support- of ontwikkeloverzicht, inzicht in je cijfers of een overzicht van de nieuwsbrieven die je ontvangt.

Er worden alleen suggesties gedaan die specifiek voor jou en duidelijk nuttig zijn: een nieuwsoverzicht bevat alleen je eigen nieuwsbrieven, nooit algemene nieuwsberichten. Als niets past, krijg je geen suggestie.

De routine kijkt maximaal één keer per dag en voegt maximaal één nieuwe suggestie per week toe, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw getoond. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en Persoonlijk niet worden gecombineerd. Alles blijft op je Machine. Een to-do die je volgens een vast ritme afsluit, wordt in plaats daarvan als terugkerende to-do aangeboden.

## Routines en terugkerende to-do's

Het hangt ervan af wie het werk elke keer doet. Doe jij het zelf? Dan komt het terug als een [terugkerende to-do](recurring.md). Doet je Machine het? Dan is het een routine, ook als je het concept nog moet goedkeuren. Als je er in een chat om vraagt, kiest je Machine de juiste optie. Gebruik een terugkerende to-do voor "huur betalen op de eerste van de maand" en een routine voor "elke vrijdag vertellen welke deals stil zijn gevallen".
