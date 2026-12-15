---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig op vaste momenten doet, zoals elke maandag een overzicht van je openstaande deals. Hij leest alleen.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: c8e833890b9be29a
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur mijn openstaande deals samenvatten" of "elke doordeweekse ochtend de e-mails vermelden waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Zonder tijdstip wordt de routine om 8:00 uitgevoerd. De tijd is die van je Machine. De eerste keer dat de routine wordt uitgevoerd, krijgt hij een korte naam.

Met **Toevoegen** wordt eerst een testrun uitgevoerd. Zo zie je wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** laat je de routine daarna volgens het schema draaien, met **Wijzigen** probeer je andere woorden of een nieuwe naam en met **Annuleren** verwijder je de routine.

## Wanneer er iets gebeurt

Een routine kan ook worden uitgevoerd wanneer er een bericht binnenkomt. Begin met "telkens wanneer", beschrijf wat er gebeurt, zet er een komma achter en beschrijf wat de routine moet doen: "telkens wanneer een klant een bug meldt, GitHub controleren op bestaande meldingen en een vervolgbericht voorbereiden". Voeg een voorwaarde toe met "alleen als": "telkens wanneer er een factuur binnenkomt, alleen als die hoger is dan 1.000, aan mijn spreadsheet toevoegen".

De testrun is **Testen op basis van geschiedenis**: je ziet welke berichten uit de afgelopen 14 dagen de routine zouden hebben gestart. Er wordt niets uitgevoerd. In een drukke inbox controleert de routine de meest recente paar honderd berichten en geeft aan hoever terug dat is. Als je berichten later beginnen, bijvoorbeeld omdat je net een mailbox hebt gekoppeld, zie je waar ze beginnen. Met **Testen op basis van geschiedenis** op de kaart van de routine voer je de test opnieuw uit. Op de kaart staat **Wanneer** en wat er gebeurt, in plaats van een schema.

Met **Probeer het met het nieuwste bericht** wordt de routine echt uitgevoerd voor het nieuwste bericht dat hij heeft gevonden. Je ziet het resultaat, wat de routine heeft gelezen en wat hij buiten beschouwing heeft gelaten. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** wordt een ander bericht gebruikt.

Als je op deze manier een skill wilt uitvoeren, kies je **Uitvoeren wanneer…** bij de skill in Instellingen > Skills. Op de kaart van de routine staat de naam van de skill.

De routine kijkt naar e-mails en chats, tenzij je een dienst noemt ("op Slack", "via e-mail") of meetings ("een meetinguitnodiging"). Noem een adres of domein ("iedereen bij acme.com") om alleen die berichten te volgen. Noem een bedrijf, Werk of Persoonlijk om binnen dat gebied te blijven.

De routine kijkt alleen naar berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, wat een nieuw gekoppeld account eerst binnenhaalt, je eigen berichten of iets dat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft binnen het gebied van de berichten die de routine hebben gestart: hij leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten verschijnen, net als bij elke andere routine, op een to-do.

Eerst worden gewone controles uitgevoerd: het soort bericht, wie het heeft verstuurd en het gebied. Alleen wanneer je woorden om een beoordeling vragen, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een dagelijkse limiet, zodat het betaalbaar blijft.

Berichten in één gesprek starten één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start 12 uur lang geen nieuwe. Een direct bericht in Slack telt als één gesprek; voor een kanaal wordt gekeken naar de threads. Een nieuw antwoord van een klant in een Intercom-gesprek telt als een nieuw bericht en het kleine model leest dat antwoord. Een uitvoering die nog wacht, neemt nieuwe berichten mee.

Op de kaart staat hoeveel uitvoeringen de routine per dag start: maximaal 50, tenzij je een ander aantal kiest. Bij Wanneer wijzigen staat Uitvoeringen per dag: 20, 50, 100 of Geen limiet. Als de dagelijkse uitvoeringen op zijn, staat op de kaart Vandaag gepauzeerd en zie je hoeveel berichten buiten beschouwing zijn gelaten. Als je de limiet verhoogt, wordt de routine meteen weer gestart.

Ook bij Geen limiet blijven de dagelijkse limiet voor berichten die het kleine model controleert en je gebruiksbudget gelden. Daarnaast geldt het dagelijkse gebruiksbudget van elke routine afzonderlijk. Als dat op is, wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** wissel je tussen een schema en woorden als "telkens wanneer ...". Met **Pauzeren** stopt de routine met kijken. Na **Hervatten** begint hij bij de eerstvolgende berichten die binnenkomen.

## Sjablonen

Bij **Sjablonen** onderaan Routines zet **Toevoegen** een kant-en-klare routine aan. Die wordt meteen één keer uitgevoerd en daarna elke ochtend om 7:30. Spam opruimen wordt elk uur uitgevoerd, Tweedehandsvondsten elke 3 uur, Verbanden leggen en Ontdekkingen één keer per week en Abonnementen en proefperiodes één keer per maand. Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** kun je die woorden of de naam wijzigen.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer per week, van minstens 5 afzenders), verschijnt er boven je to-do's een regel met hoeveel nieuwsbrieven er zijn binnengekomen en wat de routine ermee zou doen. Je ziet ook **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als je in een week 5 of meer e-mails handmatig naar spam hebt verplaatst. Met **Aanzetten** wordt de routine toegevoegd, net als met **Toevoegen** hier. Als je **Nee, bedankt** kiest, wordt de routine niet opnieuw aangeboden. Een sjabloon dat je al eerder had, wordt nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** wordt er per gebied (werk en persoonlijk) één to-do gemaakt met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je **Houden** of **Afmelden** kiezen. Afmelden gebruikt de link voor afmelden met één klik, of verstuurt een e-mail om je af te melden vanaf je adres als versturen is ingeschakeld. Anders meldt The Machine je af op de pagina van de mailinglijst, in zijn eigen browser. Als je moet inloggen, een captcha moet invullen of keuzes moet maken, doe je dat zelf. Op de regel staat waarom, met **Afmeldpagina openen**.

Wil je alleen geen to-do's van een mailinglijst, maar wel de e-mails houden? Zeg dan in de chat van een van de berichten: "Van deze lijst hoeft niets op een to-do te komen".

Ontvangstbewijzen, bestellingen en betalingsmeldingen worden buiten beschouwing gelaten. E-mails die via een groepsadres binnenkwamen, zoals een Google Group, staan onder de naam van de schrijver. Je wordt nooit afgemeld voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat op de regel **Zelf afmelden**.

Met **Spam opruimen** wordt er per gebied één to-do gemaakt met e-mails van onbekende afzenders die op spam lijken. Bij elke e-mail kun je **Spam** of **Geen spam** kiezen. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert de e-mail als spam. De routine controleert elk uur, zodat spam er meestal al staat voordat je erbij bent. Nieuwe spam komt op dezelfde to-do zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kunnen e-mails niet naar spam worden verplaatst. Daar geeft **Spam** een link waarmee je de e-mail in Gmail als spam kunt markeren. The Machine onthoudt de afzender dan als spam. Als er geen e-mailaccount is gekoppeld, staat **Mail koppelen** in het sjabloon in plaats van **Toevoegen**.

Onbekend betekent dat je die persoon nooit zelf hebt gemaild. Een "Re:" telt alleen als gesprek in een thread waarin je zelf hebt geschreven. E-mails die via een groepsadres binnenkwamen, zoals een Google Group, tellen mee onder de schrijver, nooit onder de groep.

Er wordt niet opnieuw gevraagd wat je moet doen met een afzender waarvoor je **Geen spam** hebt gekozen in die mailbox. Als een afzender die je op de to-do of in je mailbox als spam hebt gemarkeerd opnieuw in die mailbox terechtkomt, staat de e-mail op de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** al geselecteerd. Eén tik bevestigt dat.

Met **Spam** wordt alleen die e-mail verplaatst, nooit de rest van het gesprek. E-mails via een groep of mailinglijst worden elke keer opnieuw beoordeeld. E-mails die je zelf naar spam hebt verplaatst, helpen de routine ook vergelijkbare e-mails te herkennen.

Er verandert niets totdat je je keuze op de to-do bevestigt of ja zegt in [Chatten](talk-live.md). Tik op een afzender om eerst de e-mail te lezen. Hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen worden geladen. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat je de e-mail hebt geopend.

Er wordt niet opnieuw gevraagd naar afzenders waarover je al hebt beslist. Op een dag zonder nieuwsbrieven of spam wordt er geen to-do gemaakt. Deze to-do's sturen nooit een melding.

Als je over elke afzender hebt beslist, staat er op de to-do dat hij is afgerond en zie je **Als gedaan markeren**.

Met **Dagelijks overzicht** worden de paar nieuwsbriefartikelen geselecteerd die je tijd waard zijn. Dat gebeurt één keer per dag, in één to-do. Bij elk artikel staat in één regel waarom het voor jou relevant is. Tik erop om de e-mail te lezen of gebruik **Openen in je mail**. Alleen nieuwsbrieven: nooit e-mails van mensen, ontvangstbewijzen of afzenders waarvan je je hebt afgemeld. Ook nooit iets wat je al hebt gelezen. Als niets eruit springt, wordt er geen to-do gemaakt.

De routine leert wat je belangrijk vindt op basis van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk artikel. De onderwerpen waarop de routine selecteert, staan op de kaart onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg je eigen onderwerp toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht en er wordt nooit een melding verstuurd.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI één korte vraag over de nieuwsbrief, met een dagelijkse limiet om het betaalbaar te houden. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden van de routine wijzigt, wordt hij uitgevoerd zoals elke andere routine, op basis van jouw woorden.

Met **Verjaardagen** wordt er een to-do gemaakt voor elke naaste contactpersoon die vandaag jarig is: mensen aan wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elke persoon staat een korte felicitatie, opgesteld op de plek waar je meestal met die persoon praat, zoals de WhatsApp-chat of je e-mailthread, in de taal van die persoon. De felicitatie wordt alleen verstuurd als jij die verstuurt. Op een dag zonder verjaardagen wordt er geen to-do gemaakt.

Verjaardagen komen uit je agenda's (de verjaardagsafspraken van Google en de Verjaardagen-agenda, die elke ochtend wordt gelezen, ook als die agenda's niet zijn gesynchroniseerd, en de Verjaardagen-agenda van Outlook), je Google-contacten op een zelfgehoste Machine en een datumveld met de naam Birthday van een persoon in de Graph. Als er nog nergens een verjaardag staat, vermeldt het resultaat **Nog geen verjaardagsgegevens** en hoe je die kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen aanstaat, biedt een to-do aan de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de naam en verjaardag van elke vriend. Je ziet hoeveel verjaardagen er zijn gevonden en wie daarvan overeenkomt met mensen in je Graph op basis van voor- en achternaam. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de verjaardagen bewaard op de pagina van elke persoon, samen met hun Facebook-profielfoto als die persoon nog geen foto heeft. Een verjaardag of foto die je daar instelt, blijft staan. Een foto die iemand al heeft, wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de pagina niet vanzelf opnieuw. Dat gebeurt met **Opnieuw importeren** op de to-do. Je moet in de browser bij Facebook zijn ingelogd. Als dat niet zo is, tik je op de to-do op **Inloggen bij Facebook** en log je daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niemand in je Graph kent, worden geteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Personen met een naam die al in je Graph voorkomt, of die je eerder permanent hebt verwijderd, worden overgeslagen. Herinneringen voor verjaardagen worden alleen verstuurd voor mensen aan wie je schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die personen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

Met **Abonnementen en proefperiodes** worden je ontvangstbewijzen, facturen en berichten over verlengingen één keer per maand gelezen. Je abonnementen komen in één to-do te staan, met de prijs, de datum van de volgende afschrijving en een melding als een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies voor elk abonnement **Houden** of **Opzeggen**. Er wordt niet opnieuw gevraagd wat je moet doen met een abonnement dat je wilt houden, tenzij de prijs verandert. Met **Opzeggen** krijg je de pagina waarop je kunt opzeggen, of een concept waarin je vraagt het abonnement op te zeggen. Dat wordt pas verstuurd als jij het verstuurt. Tussen de maandelijkse uitvoeringen controleert de routine elke dag of een proefperiode of verlenging binnen 7 dagen wordt afgeschreven. Dan wordt er een to-do gemaakt.

Wil je het op de website laten regelen, bijvoorbeeld door over te stappen op een gratis abonnement? Vraag dat in de chat van de to-do. Daarmee geef je toestemming: The Machine doet het in zijn browser. Alles wat verder gaat dan wat je hebt gevraagd, wacht op je bevestiging. Zie [Doe het](do-it.md).

Met **Contact houden** krijg je af en toe een herinnering om contact op te nemen met iemand die je na aan het hart ligt, maar alleen als daar een goede reden voor is. Kies op de kaart uit een korte lijst met mensen met wie je zelf al maandenlang heen en weer schrijft, of tik op **Iemand anders** om iemand in je Graph te zoeken op naam of adres. Druk op Enter om de bovenste match toe te voegen en op Esc om te sluiten. Werkcontacten en collega's staan hier niet. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je iemand veel langer dan gewoonlijk niet hebt gesproken en er iets concreets is om over te praten: nieuws dat die persoon heeft gedeeld, ook uit het overzicht op diens pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt net na die datum opnieuw bekeken, samen met de nieuwste berichten van die persoon. Er wordt één to-do gemaakt met de reden en een kort bericht, opgesteld op de plek waar je meestal met die persoon praat, in diens taal. Het bericht wordt alleen verstuurd als jij het verstuurt. Als er niets te zeggen is, wordt er geen to-do gemaakt.

De routine stuurt maximaal twee herinneringen per week, maximaal één per persoon per maand en geen herinneringen aan iemand met wie je onlangs hebt gesproken. Met **Niet nodig** bij een herinnering wacht de routine langer voordat hij die persoon weer voorstelt, en die wachttijd wordt elke keer langer.

De routine stuurt nooit een melding en blijft Persoonlijk: hij wordt nooit gedeeld met een Werk-Fleet, gebruikt nooit werk als basis (wat in je werkaccounts is binnengekomen of een belofte of feit over werk) en stelt berichten op in een gesprek buiten het werk als je dat hebt.

Met **Tweedehandsvondsten** volgt de routine een zoekopdracht op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de filters die je wilt, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt desgewenst filters in je eigen woorden toevoegen, zoals “onder 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een aparte routine. Voeg voor de volgende zoekopdracht dus nog een routine toe.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. Eerst worden de prijs, afstand en uitgesloten woorden gecontroleerd met gewone code.

Elke nieuwe advertentie die door de eerste controle komt, wordt geopend. Je AI beoordeelt de staat op basis van de foto en beschrijving en de verkoper op basis van recensies, beoordeling en accountleeftijd. De goede advertenties komen in één to-do, elk met een foto, titel, prijs en oordeel in één regel. Tik op een advertentie om die te openen in de browser van The Machine.

Zolang de to-do openstaat, komen nieuwe vondsten bovenaan te staan, loopt de teller op en krijg je opnieuw een melding, omdat goede deals snel weg zijn. Markeer de to-do als gedaan en de volgende vondst komt in een nieuwe to-do. Een uitvoering zonder goede vondsten verandert niets.

De routine blijft netjes en betaalbaar: per uitvoering wordt de zoekopdracht één keer gelezen, er worden maximaal 6 advertenties per uitvoering geopend met een pauze ertussen en er worden maximaal 40 advertenties per dag gecontroleerd over al je zoekopdrachten. Elke controle bestaat uit één korte vraag aan je AI met één foto. Bij de eerste uitvoering worden de nieuwste paar advertenties gecontroleerd en worden de rest als gezien beschouwd. Latere uitvoeringen nemen dus alleen nieuwe advertenties mee.

Als de site vraagt om in te loggen, een robotcontrole toont of het lezen tegenhoudt, meldt een to-do dat met **Openen**, zodat je de pagina in de browser van The Machine kunt bekijken. Log daar zelf in of voer de controle zelf uit. Bij de volgende uitvoering wordt de pagina opnieuw gelezen. The Machine logt nooit voor je in, lost nooit een controle voor je op en neemt nooit contact op met een verkoper, biedt nooit ergens op en koopt nooit iets.

Met **Zoekopdracht wijzigen** op de kaart van de routine stel je een nieuw adres of nieuwe filters in. Met **Wanneer wijzigen** kies je een ander schema, zoals “elke 6 uur”.

Met **Nabestellingen** worden bestelbevestigingen van webwinkels in je e-mail gelezen. De routine herkent wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitaminen. Als je iets waarschijnlijk weer nodig hebt, maakt hij een to-do met het artikel, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** wordt [de checkout van de winkel](shop.md) geopend met hetzelfde artikel en dezelfde hoeveelheid, als The Machine kan controleren of het om het juiste artikel gaat. Lukt dat niet, dan wordt de pagina van het artikel geopend. Controleer je bestelling en betaal op de pagina van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde artikel met een regelmatig interval nodig. Een eenmalige bestelling of een ongewone pauze leidt dus niet tot een to-do. Op dit moment leest de routine alleen winkels die Shopify gebruiken. Je AI leest alleen nieuwe bestelbevestigingen van die winkels, met één korte vraag per uitvoering. Deze to-do's sturen nooit een melding. Als je het artikel opnieuw bestelt, wordt de openstaande to-do gesloten.

Met **Verbanden leggen** worden recente threads één keer per week naast elkaar gelegd. De routine zoekt naar werk dat alleen zichtbaar wordt als je afzonderlijke threads combineert. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een boeking.

Er worden maximaal vier to-do's per week gemaakt. In elke to-do staan de berichten die de routine met elkaar verbindt, met een concept of plan dat klaarstaat. Werk en Persoonlijk worden nooit gecombineerd. Als het verband zwak is, de datum al voorbij is of een to-do er al over gaat, wordt er geen to-do gemaakt. Threads die al eens met elkaar zijn verbonden, worden niet opnieuw gecombineerd. Als er een week niets duidelijks wordt gevonden, staat er **Niets nieuws**.

Elke thread wordt één keer gelezen en daarna alleen opnieuw als er een nieuw bericht binnenkomt. Een week kost je AI dus maar een paar korte vragen. Met **Nu uitvoeren** wordt de routine meteen uitgevoerd. Met **Probeer het** in **Bewerken** zie je wat de routine zou maken, zonder dat er to-do's worden aangemaakt.

Met **Ontdekkingen** zoekt de routine één keer per week op het web naar dingen die invloed kunnen hebben op wat je doet: een subsidie of deadline die bij je werk past, een regel die gevolgen heeft voor een project of een beter hulpmiddel voor een probleem op je to-do's. De routine kijkt naar je projecten, to-do's die al dagen openstaan, wat hij over je heeft geleerd en je interesses voor het overzicht. Er wordt vaak niets gevonden en dan wordt er geen to-do gemaakt.

Werk en Persoonlijk worden apart bekeken. Elke vondst wordt daar een rustige to-do met een korte uitleg en links naar de bronnen. De routine zoekt niet twee keer per week naar hetzelfde en toont je een pagina nooit twee keer. Met **Niet nodig** en een reden stuur je de routine bij. Twee vondsten over hetzelfde onderwerp zijn genoeg om te stoppen. Met **Doe het** bij een vondst wordt er alleen gelezen en een concept opgesteld. Inschrijven of iets versturen gebeurt pas nadat jij toestemming hebt gegeven.

Wat een zoekopdracht meestuurt, bestaat alleen uit gewone Engelse woorden, woorden uit je onderwerpen in het overzicht en dit of volgend jaar, zoals “small software firm innovation grant”. Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, nummers en adressen. Als je de woorden wijzigt, stuur je de routine een andere richting op. De routine blijft werken met eigen code en die woorden veranderen nooit wat een zoekopdracht mag meesturen.

Zoekopdrachten lopen via de webzoekfunctie die je Machine al heeft. Per uitvoering geldt een limiet voor zoekopdrachten en AI-gebruik. Zodra die is bereikt, stopt de routine.

Zolang de routine van een sjabloon de woorden van dat sjabloon behoudt, werkt hij met eigen code, zonder je AI-abonnement. Spam opruimen vermeldt bijvoorbeeld eerst nieuwe e-mails van onbekende afzenders met code en stelt je AI alleen één korte vraag als er zulke e-mails zijn. Contact houden vraagt alleen naar de één of twee mensen die de routine heeft geselecteerd. Als je de naam wijzigt, blijft dat zo. Zodra je de woorden van de routine wijzigt, wordt hij uitgevoerd zoals elke andere routine, op basis van jouw woorden.

Bij Nieuwsbrieven opruimen en Spam opruimen blijft er één to-do met een keuze per e-mail. Een aangepaste Verjaardagen-routine geeft het resultaat en maximaal één concept, niet één to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** zet je de oorspronkelijke woorden terug.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Bij elk resultaat staat **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die eindigt zonder resultaat telt als mislukt, nooit als afgerond.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen niets, antwoorden niet, plaatsen niets en veranderen niets. Ze openen pagina's die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende sites. Nooit een adres dat speciaal is gemaakt om door te geven wat ze hebben gelezen. Alleen een sjabloon verandert e-mail, en alleen wat jij bevestigt op de bijbehorende to-do.

Als een routine als laatste stap een bericht of post moet maken, voert hij alles tot die stap uit en toont hij het concept, bijvoorbeeld **Zou plaatsen op X:**. Na een echte uitvoering krijg je het als to-do ter goedkeuring. Bij een testrun zie je het alleen.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop noemt de stap, zoals **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waarop je dat zelf kunt doen.

De to-do begint in het gebied van het account waarmee het bericht wordt verstuurd, zoals Werk voor het X-account van je bedrijf. Je hoeft hem dus nooit naar een ander gebied te verplaatsen.

Een routine kan je ingeschakelde [skills](skills.md) volgen. De routine kiest ze op basis van wat hij doet en leest alleen de skills die erbij passen volledig. Het resultaat vermeldt ze onder **Gebruikt:**. Een skill laat een routine nooit iets versturen of veranderen.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte preview. Met **Meer tonen** of een tik op de preview open je het volledige resultaat.

Elke uitvoering kent het vorige resultaat en kan dus aangeven wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept schrijven voor leeswerk dat elke keer hetzelfde is, zoals welke e-mails of GitHub-wijzigingen hij moet bekijken. Bij volgende uitvoeringen worden die eerst met gewone code gelezen. De AI kiest dan alleen wat relevant is en schrijft het resultaat, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de routine zelfstandig en repareert hij het. Je vindt het in het menu ⋯ onder **Geavanceerd: scriptstappen**.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als je AI-abonnement nog maar weinig gebruiksruimte heeft, net als ander achtergrondwerk. Met **Nu uitvoeren** wordt een routine meteen uitgevoerd, vóór geplande uitvoeringen. Het resultaat verschijnt op de kaart zodra het klaar is. Als een uitvoering vastloopt of die dag niet kan starten, wordt dat getoond als mislukt en probeert de volgende uitvoering het opnieuw.

## Wijzigen of stoppen

Deze opties staan in het menu ⋯ van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Het uitvoermoment en de eerdere resultaten blijven behouden. Met **Wanneer wijzigen** stel je een nieuw schema in je eigen woorden in, zoals "elke doordeweekse dag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** voer je de nieuwe woorden één keer uit en zie je daar het resultaat. De routine blijft ongewijzigd totdat je op **Opslaan** tikt.

Met **Pauzeren** worden de uitvoeringen stopgezet totdat je op de kaart op **Hervatten** tikt. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Wat er tijdens de pauze is gemist, wordt daarna niet uitgevoerd. Met **Stoppen** beëindig je een routine voorgoed.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop er een om een nieuwe toe te voegen.

Als je op de to-do van een routine **Wijzigingen vragen** gebruikt of iets in de chat schrijft dat voor elke uitvoering bedoeld is, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Dat kan op de to-do en in de chat, onder het antwoord. Je ziet wat er in de woorden van de routine verandert. De routine verandert pas als je op **Aanpassen** tikt. Met **Zo laten** blijft alles zoals het is. Als een aanpassing alleen voor dat concept bedoeld is, wordt deze optie niet aangeboden.

## Geavanceerd: scriptstappen

Je hebt geen script nodig: beschrijf in je eigen woorden wat een routine moet doen en je Machine bedenkt de rest.

Voor gevorderde gebruikers kan een routine ook eigen opdrachten op je Machine uitvoeren. Kies daarvoor **Geavanceerd: scriptstappen** in het menu ⋯. **Bewerken** toont ze alleen als de routine er al heeft. Met **Gegevens ophalen** wordt eerst een opdracht uitgevoerd, in de bijbehorende map (je thuismap als er geen map is opgegeven) en maximaal gedurende het ingestelde aantal seconden. Wat de opdracht weergeeft, wordt aan de uitvoering doorgegeven. Als er geen tekst is opgegeven, wordt wat de opdracht weergeeft het resultaat.

Met **Controle** wordt het resultaat na de uitvoering als invoer gebruikt. Als de opdracht met een fout eindigt, toont de uitvoering **Lukte niet** met de melding van de controle. Een opdracht voor Gegevens ophalen die mislukt, wordt op dezelfde manier weergegeven.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: geen pipes of variabelen. Scriptstappen zijn van jou en worden alleen ingesteld op je dashboard. Bij een testrun en met **Probeer het** wordt Gegevens ophalen ook uitgevoerd. Dat wordt erbij vermeld, maar er wordt nog steeds niets verstuurd of bewaard. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Vanuit je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine die (hij verandert ze nooit) en biedt hij geschikte taken als routines aan onder **Voorgesteld**. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

De routine behoudt je aanpassingen aan de taak en laat weg wat de taak heeft verstuurd of geplaatst. Als een taak een script uitvoerde of las wat een scripttaak had verzameld, neemt de routine dat mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er nooit meer naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, wordt in plaats daarvan als terugkerende to-do aangeboden op To-do's.

Voordat je een suggestie toevoegt, kun je hem met **Bewerken** en **Wanneer wijzigen** in het menu ⋯ aanpassen, net als elke andere routine. Met **Opnieuw uitvoeren** voer je de taak meteen uit met de huidige woorden, zodat je nieuwere resultaten kunt bekijken, bijvoorbeeld na een rustig weekend. De taak leest alleen, wordt één keer per tik uitgevoerd en het nieuwe resultaat vervangt het oude.

Er staan maximaal drie suggesties tegelijk klaar. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem weer aanzetten in OpenClaw. Met **Houden** blijven beide taken actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je volgens een vast patroon doet en biedt het aan als routine onder **Voorgesteld**, ook zonder OpenClaw. De routine kijkt naar:

- dezelfde vraag drie keer of vaker achter elkaar, zoals "de openstaande supporttickets samenvatten" elke maandag;
- een e-mail die je regelmatig verstuurt, zoals een wekelijks verslag aan je team;
- nieuwsbrieven en updateberichten die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- e-mails die je één voor één doorstuurt naar dezelfde persoon, zoals e-mails van school en clubs naar je partner. Een wekelijks overzicht voor die persoon bespaart je het doorsturen;
- hetzelfde verzoek waarop je regelmatig antwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Bij elke suggestie staat wat de routine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 e-mails in 3 weken naar Sam doorgestuurd". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk aan een terugblik voor je team, een briefing voor een wekelijks gesprek, een overzicht van support of ontwikkeling, een update over je cijfers of een overzicht van de nieuwsbrieven die je ontvangt.

De routine stelt alleen dingen voor die specifiek voor jou zijn en duidelijk nuttig: een nieuwsoverzicht bevat alleen je eigen nieuwsbrieven, nooit een algemeen overzicht. Als niets geschikt is, wordt er geen suggestie gedaan.

De routine kijkt maximaal één keer per dag en doet maximaal één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw aangeboden. Doorgestuurde e-mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en Persoonlijk niet worden gecombineerd. Alles blijft op je Machine. Een to-do die je volgens een vast patroon sluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelfstandig uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "de huur betalen op de eerste van de maand" en een routine voor "elke vrijdag vertellen welke deals zijn stilgevallen".
