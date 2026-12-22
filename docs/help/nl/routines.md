---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en op vaste momenten doet, zoals elke maandag een overzicht van je open deals. Hij leest alleen.
covers: tab:routines
code: routines.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, mail_cleanup.py, mail_cleanup_app.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 91889b84628bdffb
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur, geef een overzicht van mijn open deals" of "elke doordeweekse ochtend, geef een lijst met mails waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Als je geen tijd opgeeft, wordt de routine om 8:00 uitgevoerd. De tijd volgt de klok van je Machine. De eerste keer krijgt de routine een korte naam.

Met **Toevoegen** voer je eerst een test uit. Zo zie je wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** laat je de routine daarna volgens het schema lopen, met **Wijzigen** probeer je andere woorden of een nieuwe naam en met **Annuleren** verwijder je hem.

## Wanneer er iets gebeurt

Een routine kan ook worden uitgevoerd wanneer er een bericht binnenkomt. Begin met "telkens wanneer", beschrijf daarna wat er gebeurt, zet een komma en geef aan wat de routine moet doen: "telkens wanneer een klant een bug meldt, controleer GitHub op bestaande meldingen en bereid een follow-up voor". Voeg een voorwaarde toe met "alleen als": "telkens wanneer er een factuur binnenkomt, alleen als die hoger is dan 1.000, voeg hem toe aan mijn spreadsheet".

De test is een **Testen op basis van geschiedenis**: je ziet welke berichten van de afgelopen 14 dagen de routine hadden gestart. Er wordt niets uitgevoerd. In een drukke inbox controleert de routine de laatste paar honderd berichten en geeft hij aan hoe ver terug dat is. Als je berichten later beginnen, bijvoorbeeld bij een nieuw gekoppeld postvak, geeft hij aan waar ze beginnen. Met **Testen op basis van geschiedenis** op de kaart kun je de test opnieuw uitvoeren. Op de kaart staat **Wanneer** en wat er gebeurt, in plaats van een schema.

Met **Probeer het met het nieuwste bericht** voer je de routine echt uit voor het nieuwste bericht dat hij heeft gevonden. Je ziet het resultaat, wat hij heeft gelezen en wat hij heeft overgeslagen. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** gebruik je een ander bericht.

Als je op deze manier een skill wilt uitvoeren, kies je **Uitvoeren wanneer…** bij die skill onder Leren > Skills. Op de kaart staat de naam van de skill.

De routine bekijkt mail en chats, tenzij je een dienst noemt ("op Slack", "via e-mail") of meetings ("een meetinguitnodiging"). Noem een adres of domein ("iedereen bij acme.com") als je alleen die berichten wilt volgen. Noem een bedrijf, Werk of Persoonlijk om binnen dat gebied te blijven.

De routine bekijkt alleen berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, wat een nieuw gekoppeld account als eerste binnenhaalt, je eigen berichten of iets wat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft binnen het gebied van de berichten die de routine hebben gestart: hij leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten staan, net als bij elke routine, voor je klaar bij een to-do.

Eerst voert de routine eenvoudige controles uit: het soort bericht, wie het heeft verstuurd en het gebied. Alleen als de routine je woorden moet interpreteren, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een dagelijkse limiet, zodat het goedkoop blijft.

Berichten in één gesprek starten één uitvoering. Een gesprek dat al een uitvoering heeft gestart, kan gedurende 12 uur geen nieuwe starten. Een rechtstreeks bericht op Slack telt als één gesprek; bij een kanaal kijkt de routine naar de threads. Een nieuw antwoord van een klant in een Intercom-gesprek telt als een nieuw bericht en het kleine model leest dat antwoord. Als een uitvoering nog bezig is, neemt hij nieuwe berichten mee.

Op de kaart staat hoeveel uitvoeringen de routine per dag start: maximaal 50, tenzij je een ander aantal kiest. Onder Wanneer wijzigen staat Uitvoeringen per dag: 20, 50, 100 of Geen limiet. Als het dagmaximum is bereikt, staat er Vandaag gepauzeerd op de kaart en zie je hoeveel berichten zijn overgeslagen. Als je de limiet verhoogt, gaat de routine meteen weer aan.

Ook met Geen limiet gelden de dagelijkse limiet voor berichten die het kleine model controleert en je gebruiksbudget. Daarnaast geldt het dagelijkse gebruiksbudget van elke routine afzonderlijk: als dat op is, wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** wissel je tussen een schema en de instructie "telkens wanneer ...". Met **Pauzeren** stopt de routine met kijken. Na **Hervatten** gaat hij verder met wat er daarna binnenkomt.

## Sjablonen

Onderaan Routines kun je onder **Sjablonen** met **Toevoegen** een kant-en-klare routine inschakelen. Die wordt meteen één keer uitgevoerd en daarna elke ochtend om 7:30 (Spam opruimen elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen, Wat is er veranderd? en Ontdekkingen één keer per week, Abonnementen en proefperiodes één keer per maand). Op de kaart staan de instructies, net als bij elke routine. Met **Bewerken** kun je ze aanpassen of de naam wijzigen.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer in een week, van minstens 5 afzenders), staat er boven je to-do's hoeveel er zijn binnengekomen en wat de routine zou doen. Je ziet ook **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als er in een week minstens 5 mails handmatig naar spam zijn verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen** hier. Als je **Nee, bedankt** kiest, wordt de routine niet opnieuw aangeboden. Een sjabloon dat je eerder hebt gehad, wordt ook nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** maakt de routine één to-do per gebied (werk en persoonlijk) met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je kiezen voor **Houden** of **Afmelden**. Afmelden gebruikt de eenkliklink van de mailinglijst, of stuurt vanaf jouw adres een afmeldmail als versturen is ingeschakeld. Anders meldt The Machine je af op de pagina van de mailinglijst in zijn eigen browser. Je regelt zelf eventuele login, captcha of keuzes op die pagina. Bij de regel staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do's van een mailinglijst, maar wel de mail blijven ontvangen? Zeg dan "Voor deze lijst hoef ik geen to-do" in de chat bij een bericht van die lijst.

Bonnen, bestellingen en betaalmeldingen worden overgeslagen. Mail die via een groepsadres is binnengekomen, zoals een Google Group, wordt vermeld onder de naam van de schrijver. Je wordt nooit afgemeld voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er bij de regel **Zelf afmelden**.

Met **Spam opruimen** maakt de routine één to-do per gebied met mail van onbekende afzenders die op spam lijkt. Je kunt per mail kiezen voor **Spam** of **Geen spam**. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert de mail als spam. De routine controleert elk uur, dus spam staat er meestal al voordat je erbij kunt. Nieuwe spam komt bij dezelfde to-do zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de routine geen mail naar spam verplaatsen. In dat geval geeft **Spam** een link om de mail in Gmail te markeren en onthoudt The Machine de afzender als spam. Als er geen mailaccount is gekoppeld, staat er **Mail koppelen** in plaats van **Toevoegen**.

Onbekend betekent dat je die afzender nooit zelf hebt gemaild. Een "Re:" telt alleen als gesprek in een thread waarin je zelf hebt geschreven. Mail die via een groepsadres is binnengekomen, zoals een Google Group, wordt gekoppeld aan de schrijver, niet aan de groep.

Bij een afzender waarvoor je **Geen spam** hebt gekozen, wordt je in dat postvak niet opnieuw om een oordeel gevraagd. Als een afzender die je als spam hebt gemarkeerd, op de to-do of in je postvak, opnieuw in dat postvak terechtkomt, staat die op de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** alvast geselecteerd. Eén tik bevestigt je keuze.

Met **Spam** wordt alleen die e-mail verplaatst, nooit de rest van het gesprek. Mail via een groep of mailinglijst wordt elke keer opnieuw beoordeeld. Mail die je zelf naar spam hebt verplaatst, helpt de routine ook om vergelijkbare mail te herkennen.

Er verandert niets totdat je je keuze op de to-do bevestigt of ja zegt in [Chat](talk-live.md). Tik op een afzender om eerst de e-mail te lezen: hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen worden geladen. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat je de mail hebt geopend.

Over afzenders waarover je een keuze hebt gemaakt, wordt je niet opnieuw iets gevraagd. Een dag zonder nieuwsbrieven of spam levert geen to-do op. Deze to-do's sturen nooit een melding.

Als je over elke afzender een keuze hebt gemaakt, staat er op de to-do dat hij klaar is en zie je **Als gedaan markeren**.

Met **Dagelijks overzicht** selecteert de routine één keer per dag de nieuwsbrieven die je tijd waard zijn en zet ze bij elkaar in één to-do. Bij elk bericht staat in één regel waarom het voor jou relevant is. Tik erop om de e-mail te lezen of gebruik **Openen in je mail**. De routine bekijkt alleen nieuwsbrieven, nooit mail van mensen, ontvangstbewijzen of afzenders waarvan je je hebt afgemeld. Ook berichten die je al hebt gelezen worden overgeslagen. Als niets eruit springt, komt er geen to-do.

De routine leert wat je interessant vindt op basis van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk bericht. Op de routinekaart staan de onderwerpen waarop hij selecteert onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg er zelf een toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht. De routine stuurt nooit een melding.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI één korte vraag over de nieuwsbrieven, met een dagelijkse limiet, zodat het goedkoop blijft. Met **Wanneer wijzigen** stel je de tijd in. Zodra je de instructies aanpast, werkt de routine net als elke andere routine op basis van jouw instructies.

Met **Verjaardagen** maakt de routine een to-do voor elk belangrijk contact dat vandaag jarig is: mensen met wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elke to-do staat een korte felicitatie klaar, opgesteld op de plek waar je meestal met die persoon praat, bijvoorbeeld in hun WhatsApp-chat of je e-mailthread, en in hun taal. De felicitatie wordt alleen verstuurd als jij dat doet. Op een dag zonder verjaardagen komt er geen to-do.

Verjaardagen komen uit je agenda's (Google-verjaardagen en de Google-agenda Verjaardagen, die elke ochtend wordt gelezen, ook als die niet is gesynchroniseerd, en de Outlook-agenda Verjaardagen), je Google-contacten op een zelfgehoste Machine en een datumveld met de naam Birthday bij een persoon in de Graph. Als er nog nergens een verjaardag staat, geeft het resultaat **Nog geen verjaardagsgegevens** en informatie over hoe je die toevoegt.

Met **Verjaardagen importeren uit Facebook** kan een to-do, zodra Verjaardagen is ingeschakeld, de verjaardagenpagina van Facebook uitlezen. Tik op **Importeren** en The Machine opent de pagina in zijn browser, scrolt totdat elke maand is geladen en leest de naam en verjaardag van elke vriend uit. Je ziet hoeveel verjaardagen hij heeft gevonden en wie overeenkomt met mensen in je Graph op basis van voor- en achternaam. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen **Opslaan** bewaart de verjaardagen, op de pagina van elke persoon. Dat geldt ook voor de Facebook-profielfoto van iemand die nog geen foto heeft. Een verjaardag of foto die je daar zelf instelt, blijft staan. Een foto die iemand al heeft, wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de gegevens niet vanzelf opnieuw in. Dat gebeurt met **Opnieuw importeren** op de to-do. Je moet in de browser bij Facebook zijn ingelogd. Zo niet, tik dan op **Inloggen bij Facebook** op de to-do en log daar in. Als je bent ingelogd, leest de routine de pagina vanzelf uit. The Machine logt nooit voor je in.

Vrienden die nog niet in je Graph staan, worden geteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook na Opslaan. Elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Namen van mensen die al in je Graph staan, of van mensen die je definitief hebt verwijderd, worden overgeslagen. Verjaardagsherinneringen blijven alleen beschikbaar voor mensen met wie je schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die mensen weer, ook na **Opnieuw importeren**.

**Abonnementen en proefperiodes** leest één keer per maand ontvangstbewijzen, facturen en verlengingsberichten en zet je abonnementen in één to-do. Je ziet wat elk abonnement kost, wanneer de volgende betaling is en een melding als een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, komt er geen to-do.

Kies bij elk abonnement **Houden** of **Opzeggen**. Over een abonnement dat je houdt, wordt je niet opnieuw iets gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzegpagina of een conceptbericht waarin je om opzegging vraagt. Dat wordt pas verstuurd als jij het verstuurt. Tussen de maandelijkse controles controleert de routine elke dag of een proefperiode of verlenging binnen 7 dagen wordt afgeschreven. In dat geval maakt hij een to-do.

Wil je dat de routine iets voor je doet op de website van de aanbieder, zoals overstappen naar een gratis abonnement? Vraag dat dan in de chat van de to-do. Je verzoek geldt als toestemming: The Machine voert het uit in zijn browser. Voor alles wat buiten je verzoek valt, wacht hij op je bevestiging (zie [Doe het](do-it.md)).

**Contact houden** herinnert je af en toe eraan om contact op te nemen met iemand die belangrijk voor je is, maar alleen als daar een goede reden voor is. Kies op de kaart uit een korte lijst met mensen met wie je zelf over en weer schrijft, verspreid over meerdere maanden. Tik op **Iemand anders** om op naam of adres iemand anders in je Graph te zoeken. Enter voegt het bovenste resultaat toe, Esc sluit het venster. Werkcontacten en collega's worden niet getoond. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je iemand veel langer dan gewoonlijk niet hebt gesproken en er iets specifieks is om te bespreken: nieuws dat die persoon heeft gedeeld, ook uit de samenvatting op diens pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt net na die datum opnieuw bekeken, samen met de nieuwste berichten. Er komt één to-do met de reden en een kort bericht, opgesteld op de plek waar je meestal met die persoon praat en in diens taal. Het bericht wordt alleen verstuurd als jij dat doet. Als er niets te zeggen is, komt er geen to-do.

De routine stuurt maximaal twee herinneringen per week, maximaal één per persoon per maand en geen herinnering aan iemand met wie je onlangs hebt gesproken. Met **Niet nodig** bij een herinnering wacht de routine langer voordat hij die persoon opnieuw voorstelt. Elke volgende keer wacht hij nog langer.

De routine stuurt nooit meldingen en blijft Persoonlijk: hij wordt nooit gedeeld met een Werk-Fleet, gebruikt nooit werk als basis (wat in je Werk-accounts is binnengekomen of een belofte of feit over werk) en stelt berichten op in een gesprek buiten het werk als je dat hebt.

**Tweedehandsvondsten** volgt een zoekopdracht op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt in je eigen woorden filters toevoegen, zoals “onder 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een aparte routine, dus voeg de routine opnieuw toe voor een volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. Prijs, afstand en woorden die je wilt uitsluiten, worden eerst met gewone code gecontroleerd.

Elke nieuwe advertentie die door de eerste controle komt, wordt geopend. Je AI beoordeelt de staat op basis van de foto en beschrijving, en de verkoper op basis van reviews, waardering en hoe oud het account is. De goede vondsten komen in één to-do, met bij elke vondst de foto, titel, prijs en een oordeel van één regel. Tik erop om de advertentie in de browser van The Machine te openen.

Zolang de to-do openstaat, komen nieuwe vondsten bovenaan te staan, loopt het aantal op en krijg je opnieuw een melding, omdat goede deals snel weg kunnen zijn. Markeer de to-do als gedaan en de volgende vondst komt in een nieuwe to-do. Een uitvoering zonder goede vondsten verandert niets.

De routine houdt het rustig en goedkoop: per uitvoering wordt de zoekopdracht één keer gelezen, er worden maximaal 6 advertenties per uitvoering geopend met een korte pauze ertussen en er worden maximaal 40 advertenties per dag gecontroleerd over al je zoekopdrachten samen. Elke controle is één korte vraag aan je AI met één foto. De eerste uitvoering controleert de nieuwste advertenties en markeert de rest als gezien. Latere uitvoeringen tonen zo alleen nieuwe advertenties.

Als de site vraagt om in te loggen, een robotcontrole toont of het uitlezen tegenhoudt, staat dat op een to-do, met **Openen** om de pagina in de browser van The Machine te bekijken. Log zelf in of voer zelf de controle uit. Bij de volgende uitvoering leest de routine de pagina opnieuw uit. The Machine logt nooit voor je in, lost nooit een controle voor je op en neemt nooit contact op met een verkoper, doet geen bod en koopt niets.

Met **Zoekopdracht wijzigen** op de routinekaart kun je een nieuw adres of andere filters opgeven. Met **Wanneer wijzigen** kies je een ander schema, zoals "elke 6 uur".

**Nabestellingen** leest orderbevestigingen van webwinkels in je mail en houdt bij wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je iets waarschijnlijk weer nodig hebt, maakt de routine een to-do met het artikel, de winkel, de laatste prijs en de datum van je laatste aankoop.

Met **Afrekenen in de winkel** open je [de afrekenpagina van de winkel](shop.md) met hetzelfde artikel en dezelfde hoeveelheid, als The Machine een overeenkomst kan bevestigen. Zo niet, dan opent hij de pagina van het artikel. Controleer je bestelling en betaal op de pagina van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde artikel met een vast interval nodig. Een eenmalige aankoop of een ongebruikelijk lange tussenpoos levert dus geen to-do op. De routine leest voorlopig alleen bestellingen van winkels die Shopify gebruiken. Je AI leest alleen nieuwe bestelmail van die winkels, met één korte vraag per uitvoering. Deze to-do's sturen nooit een melding. Zodra je het artikel opnieuw bestelt, wordt de openstaande to-do gesloten.

**Verbanden leggen** bekijkt één keer per week recente threads naast elkaar en zoekt naar werk dat pas zichtbaar wordt als je verschillende threads combineert. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing, of een familiedatum botst met een boeking.

De routine maakt maximaal vier to-do's per week. In elke to-do staan de berichten waarop het verband is gebaseerd en staat een concept of plan klaar. Werk en Persoonlijk worden nooit gecombineerd. Een zwak verband, een datum die al voorbij is of iets dat al in een to-do staat, levert geen to-do op. Threads die de routine al eens heeft gecombineerd, worden niet nog eens gecombineerd. Als er een week lang niets duidelijk is, staat er **Niets nieuws**.

De routine leest elke thread één keer en leest hem alleen opnieuw als er een nieuw bericht binnenkomt. Een week kost je AI dus maar een paar korte vragen. Met **Nu uitvoeren** wordt de routine meteen uitgevoerd. Met **Probeer het** in **Bewerken** zie je wat de routine zou opleveren, zonder dat er to-do's worden gemaakt.

**Wat is er veranderd?** vergelijkt elke week nieuwe berichten met oudere berichten in je e-mail en chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom en meer), ook tussen verschillende diensten. Een WhatsApp-bericht kan bijvoorbeeld veranderen wat er maanden geleden in een e-mail stond. Werk en Persoonlijk worden nooit met elkaar vergeleken. De routine is nog niet voor iedereen beschikbaar: hij staat alleen onder Sjablonen op Machines waarop hij is ingeschakeld.

Een functie die je hebt uitgebracht, kan een bezwaar van een koper wegnemen. Een aanbeveling kan aansluiten bij een nieuwe behoefte. Of een beslissing die je hebt uitgelegd, kan gebaseerd zijn op een aanname die niet meer klopt.

In een to-do staat duidelijk wat er is veranderd en waarmee de routine het heeft vergeleken, zoals "Acme zegt nu dat de export beschikbaar is; in hun mail van maart stond dat die ontbrak" of "je WhatsApp-bericht van maart". Je ziet beide berichten en een concept of vergelijking.

Er wordt niets automatisch verstuurd. Check-ins, jubilea, nieuwsbrieven en nieuws zonder verandering leveren geen to-do op. Met **Niet nodig** sluit je die eerdere thread uit, ook als er een nieuwe update binnenkomt. De routine controleert een selectie en maakt maximaal vier to-do's per week, dus hij kan een verband missen. Met **Stoppen** beëindig je de controles.

**Ontdekkingen** zoekt één keer per week op het web naar dingen die kunnen veranderen wat je doet: een subsidie of deadline die bij je werk past, een regel die invloed heeft op een project of een beter hulpmiddel voor een probleem in je to-do's. De routine gebruikt je projecten, to-do's die al dagen openstaan, wat hij over je heeft geleerd en je interesses voor het overzicht. Vaak vindt hij niets. Dan komt er geen to-do.

Werk en Persoonlijk worden apart bekeken. Elke vondst wordt een rustige to-do in het betreffende gebied, met een korte uitleg en links naar bronnen. De routine zoekt nooit twee keer per week naar hetzelfde en toont een pagina nooit twee keer. Met **Niet nodig** en een reden stuur je de routine bij. Twee vondsten over hetzelfde onderwerp zorgen ervoor dat hij ermee stopt. Met **Doe het** bij een vondst wordt er alleen gelezen en een concept gemaakt. Inschrijven of versturen wacht op je toestemming.

Een zoekopdracht bevat alleen gewone Engelse woorden, woorden uit je overzichtsonderwerpen en dit jaar of volgend jaar, zoals “small software firm innovation grant”. Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, nummers en adressen. Als je de instructies wijzigt, sturen die de zoekopdracht bij. De routine werkt nog steeds met eigen code en de instructies veranderen nooit wat een zoekopdracht mag versturen.

Zoekopdrachten lopen via de webzoekfunctie die je Machine al gebruikt. Elke uitvoering heeft een limiet voor zoekopdrachten en AI-gebruik. Zodra de limiet is bereikt, stopt de routine.

Zolang de routine van een sjabloon de instructies van dat sjabloon gebruikt, werkt hij met eigen code, zonder je AI-abonnement (Spam opruimen zet nieuwe mail van onbekende afzenders eerst met code op een lijst en stelt je AI alleen één korte vraag als dat nodig is. Contact houden vraagt alleen iets over de ene of twee personen die de routine heeft geselecteerd). Een nieuwe naam verandert dat niet. Zodra je de instructies wijzigt, werkt de routine net als elke andere routine op basis van jouw instructies.

Nieuwsbrieven opruimen en Spam opruimen leveren nog steeds dezelfde to-do op met een keuze per e-mail. Een aangepaste Verjaardagen-routine geeft het resultaat en maximaal één concept, geen aparte to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** herstel je de oorspronkelijke instructies.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Elk resultaat is **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die eindigt zonder resultaat telt als mislukt, nooit als voltooid.

Routines lezen alleen: je berichten, webpagina's, GitHub en websites zoals X in de browser. Ze versturen, beantwoorden en plaatsen niets en veranderen niets. Ze openen pagina's die ze vinden in wat ze lezen of in een zoekopdracht, gewone pagina-adressen en bekende websites. Ze openen nooit een adres dat is samengesteld om informatie uit wat ze hebben gelezen mee te sturen. Alleen een sjabloon kan mail aanpassen, en alleen wat je op de bijbehorende to-do bevestigt.

Als de taak van een routine eindigt met een bericht of post, voert hij alles tot die stap uit en toont hij het concept, zoals **Zou op X plaatsen:**. Na een echte uitvoering krijg je het als to-do ter goedkeuring. Een testrun toont het alleen.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop beschrijft de stap, zoals **Bericht voorbereiden**: daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine dat niet voor je kan doen, opent de knop daar de pagina waarop je het zelf kunt doen.

De to-do begint in het gebied van het account waarmee de actie wordt uitgevoerd, bijvoorbeeld Werk voor het X-account van je bedrijf. Zo wordt nooit gevraagd om de to-do te verplaatsen.

Een uitvoering kan je ingeschakelde [skills](skills.md) gebruiken, afhankelijk van wat de routine doet. Alleen passende skills worden helemaal gelezen. Je ziet ze bij het resultaat onder **Gebruikt:**. Een skill zorgt er nooit voor dat een routine iets verstuurt of wijzigt.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte preview. Met **Meer tonen** of door erop te tikken, open je het resultaat.

Bij elke uitvoering wordt het vorige resultaat meegenomen. Zo kan de routine aangeven wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept maken voor terugkerende leesacties, zoals welke mails of wijzigingen in GitHub hij moet bekijken. Bij volgende uitvoeringen leest de routine die informatie eerst met gewone code. De AI selecteert alleen wat belangrijk is en schrijft het resultaat, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de routine zelfstandig verder en herstelt hij het. Je vindt het recept onder **Geavanceerd: scriptstappen** in het menu ⋯.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd. Als je AI-abonnement weinig gebruiksruimte heeft, wachten ze, net als al het andere werk op de achtergrond. Met **Nu uitvoeren** start de routine meteen, vóór geplande uitvoeringen. Zodra het resultaat klaar is, staat het op de kaart. Als een uitvoering vastloopt of die dag niet kan starten, staat er dat het niet is gelukt. Bij de volgende uitvoering probeert de routine het opnieuw.

## Wijzigen of stoppen

Je vindt deze opties in het menu ⋯ van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Wanneer hij wordt uitgevoerd en de eerdere resultaten blijven behouden. Met **Wanneer wijzigen** geef je in je eigen woorden een nieuw schema op, zoals "elke doordeweekse dag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** voer je de nieuwe instructies één keer uit en zie je het resultaat daar. De routine blijft ongewijzigd totdat je op **Opslaan** tikt.

Met **Pauzeren** stopt de routine totdat je op de kaart op **Hervatten** tikt. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Wat er tijdens het pauzeren is gemist, wordt niet later alsnog uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om een nieuwe toe te voegen.

Als je op de to-do van een routine **Wijzigingen vragen** gebruikt of iets in de chat schrijft en je opmerking voor elke uitvoering bedoeld is, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan, op de to-do en in de chat onder het antwoord. Je ziet welke instructies veranderen. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** blijft alles zoals het is. Als je alleen het concept wilt aanpassen, krijg je deze optie niet.

## Geavanceerd: scriptstappen

Je hebt geen script nodig: beschrijf in je eigen woorden wat een routine moet doen en je Machine regelt de rest.

Ervaren gebruikers kunnen een routine ook eigen opdrachten op hun Machine laten uitvoeren. Kies daarvoor **Geavanceerd: scriptstappen** in het menu ⋯. **Bewerken** toont scriptstappen alleen als de routine er al heeft. Met **Gegevens ophalen** wordt eerst een opdracht uitgevoerd, in de bijbehorende map (of je thuismap als die map leeg is) en maximaal het ingestelde aantal seconden. Wat de opdracht weergeeft, wordt aan de uitvoering doorgegeven. Als je geen instructies opgeeft, is dat de uitvoer.

Als twee uitvoeringen op dezelfde manier mislukken, controleert je Machine of een skill uitstaat, een opdracht of map ontbreekt of ontoegankelijk is, of een zoekpagina niet beschikbaar is. Als dat zo is, laat hij dat één keer weten en wacht hij. Open de routine om het probleem op te lossen. Automatische uitvoeringen gaan weer verder zodra de instellingen kloppen. Een routine die je hebt gepauzeerd, blijft gepauzeerd.

Tijdelijke storingen, gebruikslimieten, time-outs van de browser en **Niets nieuws** zetten een routine niet stil. **Probeer het** telt niet mee als een van de twee mislukte uitvoeringen.

Met **Controle** gebruik je het resultaat na de uitvoering als invoer. Als de controle eindigt met een fout, toont de uitvoering **Lukte niet** met de melding van de controle. Als een opdracht bij Gegevens ophalen mislukt, wordt dat op dezelfde manier getoond.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: geen pipes of variabelen. Jij beheert de scriptstappen. Je stelt ze alleen in op je dashboard. Een testrun en **Probeer het** voeren ook de opdracht bij Gegevens ophalen uit en vermelden dat. Ze versturen en bewaren nog steeds niets. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Vanuit je OpenClaw-taken

Als je eerder geplande taken hebt gemaakt in OpenClaw, leest je Machine die (hij wijzigt ze nooit) en biedt hij passende taken als routines aan onder **Voorgesteld**. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je Machine neemt je aanpassingen aan de taak over en laat weg wat de taak heeft verstuurd of geplaatst. Een taak die een script uitvoerde of informatie las die door een scripttaak was verzameld, neemt dat script mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er nooit meer naar die taak gevraagd. Een taak die je aan iets herinnerde, wordt op To-do's aangeboden als terugkerende to-do.

Voordat je een suggestie toevoegt, kun je die net als elke routine aanpassen met **Bewerken** en **Wanneer wijzigen** in het menu ⋯. Met **Opnieuw uitvoeren** voer je de taak meteen uit met de huidige instructies, zodat je nieuwere resultaten ziet, bijvoorbeeld na een rustig weekend. De taak leest alleen, wordt één keer per tik uitgevoerd en het nieuwe resultaat vervangt het oude.

Er kunnen maximaal drie suggesties tegelijk klaarstaan. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem weer aanzetten in OpenClaw. Met **Houden** blijven beide taken actief.

## Op basis van wat je doet

Je Machine merkt ook terugkerend werk op en biedt dat als routine aan onder **Voorgesteld**, ook zonder OpenClaw. Hij zoekt naar:

- dezelfde vraag die drie keer of vaker achter elkaar wordt gesteld, zoals "geef elke maandag een overzicht van de openstaande supporttickets";
- een mail die je regelmatig verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en updateberichten die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je een voor een naar dezelfde persoon doorstuurt, zoals school- en clubmails naar je partner. Een wekelijks overzicht voor die persoon scheelt het doorsturen;
- hetzelfde verzoek dat je regelmatig beantwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Elke suggestie vermeldt wat de routine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 mails aan Sam doorgestuurd in 3 weken". De routine is één keer uitgevoerd, dus je ziet een echt resultaat. Denk aan een samenvatting voor je team, een briefing voor een wekelijks gesprek, een overzicht van support of development, een update over je cijfers of een overzicht van de nieuwsbrieven die je ontvangt.

De routine doet alleen suggesties die specifiek voor jou zijn en duidelijk nuttig zijn: een nieuwsoverzicht bevat bijvoorbeeld alleen jouw eigen nieuwsbrieven, nooit een algemeen overzicht. Als niets past, komt er geen suggestie.

De routine kijkt maximaal één keer per dag en doet maximaal één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw aangeboden. Doorgestuurde berichten en antwoorden blijven bij het account waarmee ze zijn verstuurd. Werk en Persoonlijk worden dus niet gemengd. Alles blijft op je Machine. Een to-do die je regelmatig sluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelfstandig uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "betaal de huur op de eerste van de maand" en een routine voor "vertel me elke vrijdag welke deals stil zijn komen te liggen".
