---
title: Routines
area: cards
summary: Werk dat je Machine zelf en volgens een vast ritme uitvoert, zoals elke maandag een overzicht van je open deals. Hij leest alleen.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 71506a80bed96b89
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur, vat mijn open deals samen" of "elke ochtend op werkdagen, geef een lijst van de mails waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Zonder tijdstip wordt de routine om 8:00 uitgevoerd. De tijd is gebaseerd op de klok van je Machine. De eerste uitvoering krijgt een korte naam.

**Toevoegen** voert eerst een test uit, zodat je ziet wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** laat je de routine daarna volgens het ingestelde ritme uitvoeren. Met **Wijzigen** probeer je andere woorden of een nieuwe naam. Met **Annuleren** verwijder je de routine.

## Wanneer er iets gebeurt

Een routine kan ook worden uitgevoerd wanneer er een bericht binnenkomt. Begin met "wanneer", beschrijf wat er gebeurt, zet er een komma achter en beschrijf wat de routine moet doen: "wanneer een klant een bug meldt, controleer GitHub op bestaande meldingen en bereid een antwoord voor". Voeg een voorwaarde toe met "alleen als": "wanneer er een factuur binnenkomt, alleen als die hoger is dan 1.000, voeg hem toe aan mijn sheet".

De testrun is een **Testen op basis van geschiedenis**: je ziet welke berichten van de afgelopen 14 dagen de routine zouden hebben gestart. Er wordt niets uitgevoerd. In een drukke inbox controleert de routine de nieuwste paar honderd berichten en geeft hij aan hoe ver terug dat is. Als je berichten pas later beginnen, bijvoorbeeld omdat je een mailbox net hebt gekoppeld, zie je waar ze beginnen. Met **Testen op basis van geschiedenis** op de kaart kun je de test opnieuw uitvoeren. Op de kaart staan **Wanneer** en wat er gebeurt, in plaats van een ritme.

Met **Probeer het met het nieuwste bericht** wordt de routine echt uitgevoerd voor het nieuwste bericht dat hij heeft gevonden. Je ziet het resultaat, wat hij heeft gelezen en wat hij heeft overgeslagen. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** wordt een ander bericht gebruikt.

Als je een skill op deze manier wilt uitvoeren, kies je **Uitvoeren wanneer…** bij die skill onder Leren > Skills. Op de kaart staat de naam van de skill.

De routine kijkt naar mail en chats, tenzij je een dienst noemt ("op Slack", "via mail") of naar meetings verwijst ("een meetinguitnodiging"). Noem een adres of domein ("iedereen bij acme.com") om alleen die berichten te volgen. Noem een bedrijf, Werk of Persoonlijk om binnen dat gebied te blijven.

De routine kijkt alleen naar berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, voor wat een nieuw gekoppeld account als eerste binnenhaalt, voor je eigen berichten of voor iets dat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft binnen het gebied van de berichten die de routine hebben gestart: hij leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten verschijnen op een to-do, net als bij elke andere routine.

Eenvoudige controles komen eerst: het soort bericht, wie het heeft verstuurd en het gebied. Alleen als je woorden om een beoordeling vragen, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een daglimiet, zodat het goedkoop blijft.

Berichten in één gesprek starten één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start gedurende 12 uur geen nieuwe. Een direct bericht op Slack telt als één gesprek; voor een kanaal worden de threads gebruikt. Een nieuw antwoord van een klant in een Intercom-gesprek telt als een nieuw bericht en het kleine model leest dat antwoord. Berichten die binnenkomen terwijl een uitvoering nog bezig is, worden meegenomen.

Op de kaart staat hoeveel uitvoeringen per dag de routine start: maximaal 50, tenzij je een ander aantal kiest. Bij **Wanneer wijzigen** vind je Uitvoeringen per dag: 20, 50, 100 of Geen limiet. Als de dagelijkse uitvoeringen op zijn, staat op de kaart Vandaag gepauzeerd en zie je hoeveel berichten zijn overgeslagen. Als je de limiet verhoogt, gaat de routine meteen weer aan.

Ook met Geen limiet gelden de dagelijkse limiet voor berichten die het kleine model controleert en je gebruiksbudget. Daarnaast geldt het eigen dagelijkse gebruiksbudget van elke routine. Als dat op is, wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** wissel je tussen een ritme en woorden als "wanneer ...". Met **Pauzeren** stopt de routine met kijken. Na **Hervatten** gaat hij verder met wat er daarna binnenkomt.

## Sjablonen

Onder **Sjablonen** onderaan Routines kun je met **Toevoegen** een kant-en-klare routine aanzetten. Hij wordt meteen één keer uitgevoerd en daarna elke ochtend om 7:30 (Spam opruimen elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen en Ontdekkingen één keer per week, Abonnementen en proefperiodes één keer per maand). Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** wijzig je die woorden of de naam.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer per week, van minstens 5 afzenders), staat boven je to-do's een regel met het aantal en wat de routine zou doen, plus **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als er in een week 5 of meer mails handmatig naar spam zijn verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen** hier. Met **Nee, bedankt** wordt hij niet opnieuw aangeboden. Een sjabloon dat je eerder hebt gehad, wordt ook nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** wordt per gebied (werk en persoonlijk) één to-do gemaakt met de nieuwsbrieven van de afgelopen dag. Je kunt voor elke nieuwsbrief kiezen uit **Houden** of **Afmelden**. **Afmelden** gebruikt de eenkliklink van de mailinglijst of, als versturen aanstaat, stuurt hij vanaf jouw adres een afmeldmail. Anders meldt The Machine zich af via de pagina van de mailinglijst in zijn eigen browser. Een login, captcha of keuzes op die pagina zijn aan jou. Op de regel staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do's meer van een lijst, maar wel de mails ervan blijven ontvangen? Zeg dan in de chat van een van die mails: "Voor deze lijst hoef ik geen to-do's".

Bonnetjes, bestellingen en betalingsberichten worden overgeslagen. Mail die via een groepsadres binnenkomt, zoals een Google Group, wordt vermeld bij de afzender en meldt je nooit af voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er **Zelf afmelden** op de regel.

Met **Spam opruimen** wordt per gebied één to-do gemaakt met mail van onbekende afzenders die op spam lijkt. Je kunt voor elke mail kiezen uit **Spam** of **Geen spam**. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert hem als spam. De routine controleert elk uur, dus spam staat er meestal al voordat je erbij komt. Nieuwe spam wordt toegevoegd aan dezelfde to-do zolang die openstaat.

Gmail dat alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan geen mail naar spam verplaatsen. Daar geeft **Spam** een link om de mail in Gmail te markeren. The Machine onthoudt de afzender dan als spam. Als er geen mailaccount is gekoppeld, staat **Mail koppelen** in het sjabloon in plaats van **Toevoegen**.

Onbekend betekent dat je die persoon nooit hebt geschreven. Een "Re:" telt alleen als gesprek in een thread waarin je zelf hebt geschreven. Mail die via een groepsadres binnenkomt, zoals een Google Group, telt mee bij de afzender, niet bij de groep.

Een afzender waarvoor je **Geen spam** hebt gekozen, wordt in die mailbox niet opnieuw gevraagd. Als een afzender die je als spam hebt gemarkeerd, op de to-do of in je mailbox, weer in die mailbox terechtkomt, verschijnt hij op de volgende to-do met **Eerder als spam gemarkeerd** en is **Spam** al geselecteerd. Met één tik bevestig je dit.

**Spam** verplaatst alleen die ene mail, nooit de rest van het gesprek. Mail via een groep of mailinglijst wordt elke keer opnieuw beoordeeld. Mail die je zelf naar spam hebt verplaatst, helpt ook om vergelijkbare mail te herkennen.

Er verandert niets totdat je dit bevestigt op de to-do of ja zegt in [Praten](talk-live.md). Tik op een afzender om eerst de mail te lezen. Hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen worden geladen. Vanuit Spam opruimen worden afbeeldingen van internet niet geladen, zodat de afzender niet kan zien dat je de mail hebt geopend.

Er wordt niet opnieuw gevraagd naar afzenders waarover je al hebt beslist. Een dag zonder nieuwsbrieven of spam levert geen to-do op. Deze to-do's versturen nooit een melding.

Als je voor elke afzender een keuze hebt gemaakt, staat op de to-do dat hij klaar is en kun je **Als gedaan markeren** kiezen.

Met **Dagelijks overzicht** selecteert The Machine één keer per dag de paar nieuwsbriefartikelen die je tijd waard zijn, in één to-do. Bij elk artikel staat in één regel waarom het voor jou relevant is. Tik erop om de mail te lezen of kies **Openen in je mail**. Alleen nieuwsbrieven worden meegenomen, nooit mail van mensen, ontvangstbewijzen, afzenders waarvan je je hebt afgemeld of iets wat je al hebt gelezen. Als niets eruit springt, wordt er geen to-do gemaakt.

The Machine leert waar je belangstelling voor hebt aan de hand van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elke selectie. De onderwerpen waarop hij selecteert, staan op de kaart van de routine onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg je eigen onderwerpen toe. Onderwerpen met een stippellijn heeft The Machine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht. Er wordt nooit een melding verstuurd.

The Machine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Hij stelt je AI één korte vraag over de nieuwsbrief, met een daglimiet, zodat het goedkoop blijft. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden van de routine wijzigt, wordt hij uitgevoerd zoals elke andere routine, op basis van jouw woorden.

Met **Verjaardagen** wordt een to-do gemaakt voor elk belangrijk contact dat vandaag jarig is: mensen aan wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elke to-do staat een korte begroeting, opgesteld in de plek waar je meestal met die persoon praat, zoals hun WhatsApp-chat of je mailthread, en in hun taal. De begroeting wordt pas verstuurd als jij dat doet. Een dag zonder verjaardagen levert geen to-do op.

Verjaardagen komen uit je agenda's (de verjaardagsevenementen en verjaardagsagenda van Google, die elke ochtend worden gelezen, ook als ze niet zijn gesynchroniseerd, en de verjaardagsagenda van Outlook), je Google-contacten op een zelf gehoste Machine en een datumveld met de naam Birthday bij een persoon in de Graph. Als er nog geen verjaardag is gevonden, staat op het resultaat **Nog geen verjaardagsgegevens** en hoe je gegevens kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen aanstaat, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de naam en verjaardag van elke vriend. Je ziet hoeveel verjaardagen zijn gevonden en wie er op basis van voor- en achternaam overeenkomt met personen in je Graph. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden verjaardagen bewaard, op de pagina van elke persoon. Ook wordt de Facebook-profielfoto opgeslagen als iemand nog geen foto heeft. Een verjaardag of foto die je daar instelt, blijft staan. Een foto die iemand al heeft, wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

The Machine leest de pagina niet vanzelf opnieuw. Dat gebeurt met **Opnieuw importeren** op de to-do. Je moet in de browser zijn ingelogd bij Facebook. Als dat niet zo is, tik je op de to-do op **Inloggen op Facebook** en log je daar in. Zodra je bent ingelogd, leest The Machine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niemand in je Graph kent, worden geteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook na Opslaan. Elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Namen van mensen die al in je Graph staan, of die permanent verwijderd zijn, worden overgeslagen. Herinneringen voor verjaardagen krijg je alleen voor mensen aan wie je schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die mensen weer, ook na **Opnieuw importeren**.

Met **Abonnementen en proefperiodes** worden je ontvangstbewijzen, facturen en berichten over verlengingen één keer per maand gelezen. Je abonnementen komen in één to-do te staan, met de kosten, de volgende afschrijfdatum en een markering als een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waarover The Machine zekerheid heeft, worden vermeld. Als er niets wordt gevonden, komt er geen to-do.

Kies voor elk abonnement **Houden** of **Opzeggen**. Er wordt niet opnieuw naar een abonnement gevraagd dat je wilt houden, tenzij de prijs verandert. Met **Opzeggen** krijg je de pagina om het abonnement op te zeggen of een concept waarin je vraagt om het op te zeggen. Dat wordt pas verstuurd als jij dat doet. Tussen uitvoeringen door controleert The Machine elke dag en maakt hij een to-do als een proefperiode of verlenging binnen 7 dagen wordt afgeschreven.

Wil je dat The Machine dit op de website van de aanbieder regelt, bijvoorbeeld door over te stappen op een gratis abonnement? Vraag het dan in de chat van de to-do. Dat geldt als jouw toestemming: The Machine doet het in zijn browser. Alles wat verder gaat dan je hebt gevraagd, wacht op jouw bevestiging (zie [Doe het](do-it.md)).

Met **Contact houden** krijg je af en toe een herinnering om contact op te nemen met iemand die je na aan het hart ligt, maar alleen als daar een goede reden voor is. Kies op de kaart uit een korte lijst met mensen met wie je zelf over een periode van maanden heen en weer schrijft. Of tik op **Iemand anders** om op naam of adres iemand anders in je Graph te zoeken. Druk op Enter om de eerste overeenkomst toe te voegen. Met Esc sluit je het venster. Werkcontacten en collega's worden hier niet getoond. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je iemand veel langer dan gebruikelijk niet hebt gesproken en er iets specifieks is om over te praten: nieuws dat die persoon heeft gedeeld, ook uit het overzicht op diens pagina, een openstaande belofte of een bericht waarop je nooit hebt geantwoord.

Nieuws over iets wat nog moet gebeuren, zoals een verhuizing volgende maand, wordt net na die datum opnieuw bekeken, samen met de nieuwste berichten van die persoon. Er wordt één to-do gemaakt met de reden en een kort bericht in de plek waar je meestal met die persoon praat, in diens taal. Het wordt pas verstuurd als jij dat doet. Als er niets te zeggen is, komt er geen to-do.

Er worden maximaal twee herinneringen per week verstuurd, maximaal één per persoon per maand, en geen herinnering aan iemand met wie je onlangs hebt gesproken. Met **Niet nodig** bij een herinnering wacht The Machine langer voordat hij die persoon opnieuw een herinnering stuurt. Elke keer wordt die periode langer.

Er wordt nooit een melding verstuurd en de routine blijft Persoonlijk. Hij wordt nooit gedeeld met een Werk-Fleet, is nooit gebaseerd op werk (wat binnenkwam op je Werk-accounts of een belofte of feit over werk) en wordt opgesteld in een gesprek buiten het werk als dat er is.

Met **Tweedehandsvondsten** volgt The Machine een zoekopdracht op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek op de site met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt filters in je eigen woorden toevoegen, zoals "onder 300, binnen 30 km, geen ‘voor onderdelen’". Elke zoekopdracht is een aparte routine. Voeg de routine dus opnieuw toe voor een volgende zoekopdracht.

Elke 3 uur opent The Machine de zoekopdracht in zijn eigen browser en zoekt hij naar advertenties die hij nog niet heeft gezien. Prijs, afstand en woorden die je hebt uitgesloten, worden eerst gecontroleerd met eenvoudige code.

Elke nieuwe advertentie die aan de filters voldoet, wordt geopend. Je AI beoordeelt de staat op basis van de foto en beschrijving, en de verkoper op basis van beoordelingen, waardering en accountleeftijd. De goede advertenties komen in één to-do te staan, elk met een foto, titel, prijs en oordeel in één regel. Tik op een advertentie om hem in de browser van The Machine te openen.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding, omdat goede deals snel weg zijn. Als je de to-do als gedaan markeert, begint de volgende vondst een nieuwe to-do. Een uitvoering zonder goede vondsten verandert niets.

The Machine houdt het netjes en goedkoop: één keer per uitvoering de zoekopdracht lezen, maximaal 6 advertenties per uitvoering openen met een pauze ertussen en maximaal 40 advertenties per dag controleren voor al je zoekopdrachten samen. Voor elke controle stelt je AI één korte vraag met één foto. De eerste uitvoering controleert de nieuwste advertenties en markeert de rest als gezien, zodat latere uitvoeringen alleen nieuwe advertenties laten zien.

Als de site vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat op een to-do, met **Openen** om de pagina in de browser van The Machine te bekijken. Log daar zelf in of voer zelf de controle uit. De volgende uitvoering leest de pagina opnieuw. The Machine logt nooit voor je in, lost nooit een controle voor je op en neemt nooit contact op met een verkoper, biedt nooit en koopt nooit iets.

Met **Zoekopdracht wijzigen** op de kaart van de routine stel je een nieuw adres of andere filters in. Met **Wanneer wijzigen** kies je een ander ritme, zoals "elke 6 uur".

Met **Nabestellingen** worden orderbevestigingen van online winkels in je mail gelezen. The Machine merkt op wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Wanneer je het waarschijnlijk weer nodig hebt, maakt hij een to-do met het artikel, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** opent The Machine [de checkout van de winkel](shop.md) met hetzelfde artikel en dezelfde hoeveelheid, als hij een overeenkomst kan bevestigen. Lukt dat niet, dan opent hij de pagina van het artikel. Bekijk je bestelling en betaal op de pagina van de winkel. The Machine koopt nooit iets voor je.

Er zijn minstens drie bestellingen van hetzelfde artikel in een vast ritme nodig. Een eenmalige bestelling of een ongebruikelijke pauze levert dus geen to-do op. Op dit moment worden winkels op Shopify ondersteund. Je AI leest alleen nieuwe bestelberichten van die winkels, met één korte vraag per uitvoering. Deze to-do's versturen nooit een melding. Als je het artikel opnieuw bestelt, wordt de openstaande to-do gesloten.

Met **Verbanden leggen** leest The Machine één keer per week recente threads naast elkaar. Hij zoekt naar werk dat pas zichtbaar wordt wanneer aparte threads worden gecombineerd. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een boeking.

Er worden maximaal vier to-do's per week gemaakt. Bij elke to-do staan de berichten die met elkaar in verband worden gebracht, met een concept of plan dat klaarstaat. Werk en Persoonlijk worden nooit gecombineerd. Een zwak verband, een datum die al voorbij is of iets wat al op een to-do staat, levert geen to-do op. Threads die eenmaal zijn gecombineerd, worden niet opnieuw gecombineerd. Als er een week niets duidelijks wordt gevonden, staat er **Niets nieuws**.

Elke thread wordt één keer gelezen en daarna alleen opnieuw als er een nieuw bericht binnenkomt. Zo kost een week je AI maar een paar korte vragen. Met **Nu uitvoeren** wordt de routine meteen uitgevoerd. Met **Probeer het** onder **Bewerken** zie je wat er zou worden gemaakt, zonder dat er to-do's worden gemaakt.

Met **Ontdekkingen** zoekt The Machine één keer per week op internet naar iets dat je werk kan veranderen: een subsidie of deadline die bij je werk past, een regel die gevolgen heeft voor een project of een beter hulpmiddel voor een probleem op je to-do's. De routine gebruikt je projecten, to-do's die dagen openstaan, wat The Machine over je heeft geleerd en je interesses in je overzichten. Het is normaal dat er niets wordt gevonden. Dan komt er geen to-do.

Werk en Persoonlijk worden apart bekeken. Elke vondst wordt een rustige to-do in het betreffende gebied, met een korte uitleg en links naar de bronnen. The Machine zoekt niet twee keer per week naar hetzelfde en toont je niet twee keer dezelfde pagina. Met **Niet nodig** en een reden kun je de resultaten bijsturen. Twee resultaten over hetzelfde onderwerp stoppen de routine. Met **Doe het** bij een vondst wordt alleen informatie gelezen en een concept opgesteld. Inschrijven of iets versturen wacht op jouw toestemming.

Wat een zoekopdracht verstuurt, bestaat alleen uit eenvoudige Engelse woorden, woorden uit de onderwerpen van je overzichten en dit jaar of volgend jaar, zoals "subsidie innovatie kleine softwarebedrijven". Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, nummers en adressen. Als je de woorden wijzigt, beïnvloedt dat waar de routine naar zoekt. De routine blijft werken met eigen code, en de gewijzigde woorden veranderen nooit wat een zoekopdracht mag versturen.

Zoekopdrachten lopen via de zoekfunctie op internet die je Machine al gebruikt. Per uitvoering geldt een limiet voor zoekopdrachten en AI-gebruik. De routine stopt zodra die limiet is bereikt.

Zolang de routine van een sjabloon de woorden uit het sjabloon gebruikt, draait hij op eigen code, zonder je AI-abonnement. (Spam opruimen toont eerst met code nieuwe mail van onbekende afzenders en stelt je AI alleen een korte vraag als er zulke mail is. Contact houden stelt alleen vragen over de één of twee mensen die hij heeft geselecteerd.) Een nieuwe naam verandert dat niet. Zodra je de woorden wijzigt, wordt de routine uitgevoerd zoals elke andere routine, op basis van jouw woorden.

Nieuwsbrieven opruimen en Spam opruimen leveren nog steeds dezelfde to-do op, met een keuze bij elke mail. Een aangepaste Verjaardagen geeft het resultaat en maximaal één concept, niet één to-do per persoon. Met **Terug naar het sjabloon** onder **Bewerken** zet je de oorspronkelijke woorden terug.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Bij elk resultaat staat **Klaargezet**, **Niets nieuws** (met de reden) of **Lukte niet** (met de reden). Een uitvoering die stopt zonder resultaat geldt als mislukt, nooit als voltooid.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen, beantwoorden of plaatsen niets en veranderen niets. Ze openen pagina's die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende sites. Ze openen nooit een adres dat is gemaakt om de gelezen informatie mee te sturen. Alleen een sjabloon kan mail aanpassen, en alleen wat je bevestigt op de to-do.

Als een taak van een routine eindigt met een bericht of post, voert de routine alles tot die stap uit en toont hij het concept, bijvoorbeeld **Zou op X plaatsen:**. Na een echte uitvoering krijg je dit als to-do om goed te keuren. Bij een testrun wordt het alleen getoond.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop geeft aan wat de stap doet, bijvoorbeeld **Bericht voorbereiden**: daarmee wordt het bericht klaargezet, niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waar je dat zelf kunt doen.

De to-do begint in het gebied van het account van waaruit het bericht wordt verstuurd, bijvoorbeeld Werk voor het X-account van je bedrijf. Je hoeft dus nooit te vragen om de to-do te verplaatsen.

Een uitvoering kan je ingeschakelde [skills](skills.md) gebruiken, geselecteerd op basis van wat de routine doet. Alleen passende skills worden volledig gelezen. De gebruikte skills staan bij **Gebruikt:** in het resultaat. Een skill zorgt er nooit voor dat een routine iets verstuurt of wijzigt.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte preview. Met **Meer tonen** of door erop te tikken, open je het volledige resultaat.

Elke uitvoering kent het vorige resultaat, zodat hij kan aangeven wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept maken voor leeswerk dat elke keer hetzelfde is, zoals welke mails of wijzigingen in GitHub moeten worden bekeken. Bij de volgende uitvoeringen worden die eerst met eenvoudige code gelezen. De AI selecteert alleen wat relevant is en schrijft het resultaat, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de uitvoering zelfstandig en herstelt hij het recept. Het staat onder **Geavanceerd: scriptstappen** in het menu ⋯.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als je AI-abonnement bijna aan de gebruikslimiet zit, net als al het achtergrondwerk. Met **Nu uitvoeren** wordt de routine meteen uitgevoerd, nog vóór geplande uitvoeringen. Het resultaat verschijnt op de kaart zodra het klaar is. Als een uitvoering vastloopt of die dag niet kan starten, staat er dat het niet is gelukt. De volgende uitvoering probeert het opnieuw.

## Wijzigen of stoppen

Deze opties staan in het menu ⋯ van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Wanneer hij wordt uitgevoerd en de resultaten tot nu toe blijven hetzelfde. Met **Wanneer wijzigen** stel je een nieuw ritme in je eigen woorden in, zoals "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** onder **Bewerken** voer je de nieuwe woorden één keer uit en zie je het resultaat daar. De routine blijft zoals hij was totdat je **Opslaan** kiest.

Met **Pauzeren** stop je de uitvoeringen totdat je **Hervatten** op de kaart kiest. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Gemiste uitvoeringen tijdens een pauze worden niet achteraf uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om er nog een toe te voegen.

Als je bij de to-do van een routine **Wijzigingen vragen** kiest of in de chat schrijft, en je opmerking voor elke uitvoering bedoeld is, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Dat staat op de to-do en in de chat onder het antwoord. Je ziet wat er in de woorden van de routine verandert. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** blijft alles hetzelfde. Bij een aanpassing die alleen voor dat concept geldt, wordt deze optie niet aangeboden.

## Geavanceerd: scriptstappen

Je hebt geen script nodig: beschrijf in je eigen woorden wat een routine moet doen en je Machine regelt de rest.

Gevorderde gebruikers kunnen ook eigen opdrachten op hun Machine uitvoeren: kies in het menu ⋯ **Geavanceerd: scriptstappen**. **Bewerken** toont de scriptstappen zodra een routine er een heeft. Met **Gegevens ophalen** wordt eerst een opdracht uitgevoerd, in de bijbehorende map (of je thuismap als de map leeg is), en maximaal het ingestelde aantal seconden. De uitvoer wordt aan de routine doorgegeven. Als er geen woorden zijn, is de uitvoer het resultaat.

Als twee uitvoeringen op dezelfde manier mislukken, controleert je Machine of een skill uitstaat, een opdracht of map ontbreekt of niet toegankelijk is, of een zoekpagina ontbreekt. Als dat zo is, krijg je één melding en wacht de routine. Open de routine om het probleem op te lossen. Automatische uitvoeringen worden hervat zodra de configuratie weer werkt. Een routine die je hebt gepauzeerd, blijft gepauzeerd.

Tijdelijke storingen, gebruikslimieten, time-outs van de browser en **Niets nieuws** zetten een routine niet stil. **Probeer het** telt niet mee als een van de twee mislukte uitvoeringen.

Met **Controle** wordt het resultaat na de uitvoering als invoer gebruikt. Als de controle eindigt met een fout, toont de uitvoering **Lukte niet** met de melding van de controle. Een mislukte opdracht bij Gegevens ophalen wordt op dezelfde manier weergegeven.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: je kunt geen pipes of variabelen gebruiken. Scriptstappen zijn van jou en worden alleen ingesteld op je dashboard. Een testrun en **Probeer het** voeren ook Gegevens ophalen uit en melden dat. Er wordt nog steeds niets verstuurd of bewaard. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Vanuit je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine ze (hij wijzigt ze nooit) en biedt hij taken die geschikt zijn als routines aan onder **Voorgesteld**. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je Machine behoudt je aanpassingen aan de taak en laat weg wat de taak heeft verstuurd of geplaatst. Een taak die een script uitvoerde of gegevens las die door een scripttaak waren verzameld, neemt die mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er nooit meer naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, wordt als aanbod voor een terugkerende to-do weergegeven onder To-do's.

Voordat je een suggestie toevoegt, kun je hem aanpassen zoals elke andere routine. **Bewerken** en **Wanneer wijzigen** in het menu ⋯ wijzigen de suggestie. Met **Opnieuw uitvoeren** voer je hem nu uit met de huidige woorden, zodat je nieuwere resultaten ziet, bijvoorbeeld na een rustig weekend. De routine leest alleen en wordt één keer per tik uitgevoerd. Het nieuwe resultaat vervangt het oude.

Er staan maximaal drie suggesties tegelijk klaar. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?** De oude taak wordt pas uitgezet als je op **Uitzetten** tikt. Je kunt hem weer aanzetten in OpenClaw. Met **Houden** blijven beide taken actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je regelmatig doet en biedt dit als routine aan onder **Voorgesteld**, ook zonder OpenClaw. Hij zoekt naar:

- dezelfde opdracht die je drie keer of vaker achter elkaar geeft, zoals "vat de openstaande supporttickets samen" elke maandag;
- een mail die je regelmatig verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en updateberichten die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je één voor één doorstuurt naar dezelfde persoon, zoals school- en clubmails naar je partner. Een wekelijks overzicht voor die persoon scheelt het doorsturen;
- hetzelfde verzoek waarop je regelmatig antwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Bij elke suggestie staat wat je Machine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 mails in 3 weken naar Sam doorgestuurd". De suggestie is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk aan een samenvatting voor je team, een briefing voor een wekelijkse call, een overzicht van support of ontwikkeling, een update over je cijfers of een overzicht van de nieuwsbrieven die je ontvangt.

Je Machine stelt alleen iets voor als het specifiek voor jou is en duidelijk nuttig is. Een nieuwsoverzicht bevat bijvoorbeeld alleen je eigen nieuwsbrieven, nooit een algemeen overzicht. Als niets geschikt is, komt er geen suggestie.

Je Machine controleert dit maximaal één keer per dag en doet maximaal één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw getoond. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en Persoonlijk niet worden gemengd. Alles blijft op je Machine. Een to-do die je regelmatig sluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelf uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "betaal de huur op de eerste dag van de maand" en een routine voor "vertel me elke vrijdag welke deals stil zijn gevallen".
