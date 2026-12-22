---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en op vaste momenten doet, zoals elke maandag een overzicht van je openstaande deals. Hij leest alleen.
covers: tab:routines
code: routines.py, machine/app/routines.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, machine/app/birthdays.py, birthdays_facebook.py, machine/app/birthdays_facebook.py, reading_digest.py, machine/app/reading_digest.py, subscriptions.py, machine/app/subscriptions.py, stay_in_touch.py, machine/app/stay_in_touch.py, secondhand.py, machine/app/secondhand.py, reorder.py, machine/app/reorder.py, discoveries.py, machine/app/discoveries.py, opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 4ffb1efd4f537bf3
---
## Een routine maken

Open **Routines** in de zijbalk en schrijf in één regel wat hij moet doen en wanneer: "elke maandag om 9 uur een overzicht van mijn openstaande deals" of "elke werkdag de mails opsommen waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Als je geen tijd opgeeft, wordt de routine om 8.00 uur uitgevoerd. De tijd is gebaseerd op de klok van je Machine. De eerste keer krijgt de routine een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd, zodat je ziet wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** blijft de routine daarna op vaste momenten actief. Met **Wijzigen** kun je andere woorden of een nieuwe naam proberen. Met **Annuleren** verwijder je de routine.

## Als er iets gebeurt

Een routine kan ook worden uitgevoerd als er een bericht binnenkomt. Begin met "telkens wanneer", beschrijf daarna wat er gebeurt, zet er een komma achter en schrijf wat de routine moet doen: "telkens wanneer een klant een bug meldt, controleer GitHub op bestaande meldingen en bereid een vervolgbericht voor". Voeg een voorwaarde toe met "alleen als": "telkens wanneer er een factuur binnenkomt, maar alleen als het bedrag hoger is dan 1.000, voeg je die toe aan mijn spreadsheet".

De test is **Testen op basis van geschiedenis**: je ziet welke berichten van de afgelopen 14 dagen de routine zouden hebben gestart. Er wordt niets uitgevoerd. In een drukke inbox controleert hij de recentste paar honderd berichten en geeft hij aan hoe ver terug dat is. Als je berichten pas later beginnen, bijvoorbeeld omdat je een mailbox net hebt gekoppeld, laat hij zien vanaf wanneer. Met **Testen op basis van geschiedenis** op de kaart van de routine kun je de test opnieuw uitvoeren. Op de kaart staan **Wanneer** en wat er gebeurt, in plaats van een vast ritme.

Met **Probeer het met het nieuwste bericht** wordt de routine echt uitgevoerd voor het nieuwste bericht dat hij heeft gevonden. Je ziet het resultaat, wat hij heeft gelezen en wat hij heeft weggelaten. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** wordt een volgend bericht gebruikt.

Als je op deze manier een skill wilt uitvoeren, kies je **Uitvoeren wanneer…** bij die skill onder Leren > Skills. Op de kaart staat de naam van de skill.

De routine kijkt naar mail en chats, tenzij je een dienst noemt ("op Slack", "via mail") of meetings ("een uitnodiging voor een meeting"). Noem een adres of domein ("iedereen bij acme.com") om alleen die berichten te volgen. Noem een bedrijf, Werk of Persoonlijk om het bij dat gebied te houden.

De routine kijkt alleen naar berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, wat een nieuw gekoppeld account als eerste binnenhaalt, je eigen berichten of iets wat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft in het gebied van de berichten die hem hebben gestart: hij leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten komen, net als bij elke routine, als to-do voor je klaar te staan.

Eerst worden eenvoudige controles uitgevoerd: het soort bericht, wie het heeft gestuurd en het gebied. Alleen als je woorden om een beoordeling vragen, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een dagelijkse limiet, zodat het betaalbaar blijft.

Berichten in één gesprek starten één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start 12 uur lang geen nieuwe. Een rechtstreeks bericht op Slack telt als één gesprek; in een kanaal worden threads apart behandeld. Een nieuw antwoord van een klant in een Intercom-gesprek telt als een nieuw bericht en wordt door het kleine model gelezen. Als een uitvoering nog bezig is, worden de nieuwe berichten meegenomen.

Op de kaart staat hoeveel uitvoeringen de routine per dag start: maximaal 50, tenzij je een ander aantal kiest. Onder **Wanneer wijzigen** staat Runs per dag: 20, 50, 100 of Geen limiet. Als de daglimiet is bereikt, staat op de kaart **Gepauzeerd** voor vandaag en wordt het aantal overgeslagen berichten vermeld. Als je de limiet verhoogt, gaat de routine meteen weer verder.

Ook met Geen limiet gelden de dagelijkse limiet voor berichten die het kleine model controleert en je gebruiksbudget. Elke routine heeft bovendien een eigen dagelijks gebruiksbudget. Als dat op is, wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** wissel je tussen een vast ritme en woorden als "telkens wanneer ...". Met **Pauzeren** stopt de routine met kijken. Na **Hervatten** verwerkt hij de berichten die daarna binnenkomen.

## Sjablonen

Onder **Sjablonen**, onderaan bij Routines, zet je met **Toevoegen** een kant-en-klare routine aan. Hij wordt meteen één keer uitgevoerd en daarna elke ochtend om 7.30 uur (Spam opruimen elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen, Wat is er veranderd? en Ontdekkingen één keer per week, Abonnementen en proefperiodes één keer per maand). De kaart bevat de woorden van de routine, net als bij elke andere routine. Met **Bewerken** kun je die woorden of de naam aanpassen.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer per week, van minstens 5 afzenders), verschijnt er boven je to-do's een regel met het aantal nieuwsbrieven en wat de routine zou doen, met **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als er in een week 5 of meer mails handmatig als spam zijn gemarkeerd. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen** hier. Kies **Nee, bedankt** als je hem niet opnieuw aangeboden wilt krijgen. Een sjabloon dat je eerder had, wordt nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** wordt per gebied (werk en persoonlijk) één to-do gemaakt met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je **Houden** of **Afmelden** kiezen. Met Afmelden wordt de eenkliklink van de mailinglijst gebruikt, of wordt vanaf jouw adres een afmeldmail verstuurd als verzenden is ingeschakeld. Anders meldt The Machine je via de pagina van de mailinglijst af in zijn eigen browser. Jij handelt zelf een login, captcha of keuze op die pagina af. In de regel staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do's van een lijst, maar wel de mail ervan blijven ontvangen? Zeg dan "Voor deze lijst hoef ik geen to-do" in de chat van een van die mails.

Ontvangstbewijzen, bestellingen en betaalberichten worden overgeslagen. Mail die via een groepsadres binnenkwam, zoals een Google Group, wordt vermeld onder de naam van de schrijver. Je wordt nooit afgemeld bij de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat bij de mail **Zelf afmelden**.

Met **Spam opruimen** wordt per gebied één to-do gemaakt met mail van onbekende afzenders die op spam lijkt. Bij elke mail kun je **Spam** of **Geen spam** kiezen. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert mail als spam. De routine controleert elk uur, dus spam staat meestal al klaar voordat je erbij komt. Nieuwe spam wordt toegevoegd aan dezelfde to-do zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de routine geen mail naar spam verplaatsen. Met **Spam** krijg je daar een link om de mail in Gmail te markeren. The Machine onthoudt de afzender dan als spam. Als er geen mailaccount is gekoppeld, staat **Mail koppelen** op het sjabloon in plaats van **Toevoegen**.

Onbekend betekent dat je de afzender nooit zelf hebt gemaild. Een "Re:" telt alleen als gesprek in een thread waarin jij hebt geschreven. Mail die via een groepsadres binnenkwam, zoals een Google Group, telt onder de naam van de schrijver, nooit onder de groep.

Je krijgt niet opnieuw een vraag over een afzender waarvoor je **Geen spam** hebt gekozen in die mailbox. Als mail van een afzender die je op een to-do of in je mailbox als spam hebt gemarkeerd toch weer in die mailbox terechtkomt, staat die op de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** al geselecteerd. Eén tik bevestigt dit.

Met **Spam** wordt alleen die mail verplaatst, nooit de rest van het gesprek. Mail via een groep of mailinglijst wordt telkens opnieuw beoordeeld. Mail die je zelf naar spam hebt verplaatst, helpt de routine ook vergelijkbare mail te herkennen.

Er verandert niets tot je iets bevestigt op de to-do of ja zegt in [Praten](talk-live.md). Tik op een afzender om eerst de mail te lezen: hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen laden. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat je de mail hebt geopend.

Over afzenders waarover je een keuze hebt gemaakt, wordt niet opnieuw gevraagd. Op een dag zonder nieuwsbrieven of spam wordt geen to-do gemaakt. Deze to-do's sturen nooit een melding.

Als je over elke afzender een keuze hebt gemaakt, staat op de to-do dat hij klaar is en verschijnt **Als gedaan markeren**.

Met **Dagelijks overzicht** worden één keer per dag de paar nieuwsbriefartikelen geselecteerd die je tijd waard zijn, allemaal in één to-do. Bij elk artikel staat in één regel waarom het voor je relevant is. Tik erop om de mail te lezen of gebruik **Openen in je mail**. Alleen nieuwsbrieven: nooit mail van mensen, ontvangstbewijzen of afzenders waarvan je je hebt afgemeld. Ook mail die je al hebt gelezen wordt overgeslagen. Als niets eruit springt, wordt er geen to-do gemaakt.

De routine leert waar je in geïnteresseerd bent aan de hand van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk artikel. De gekozen onderwerpen staan op de kaart van de routine onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg er zelf een toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht. Er wordt nooit een melding verstuurd.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI één korte vraag over de nieuwsbrief, met een dagelijkse limiet zodat het betaalbaar blijft. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden aanpast, wordt de routine uitgevoerd zoals elke andere routine die jouw woorden gebruikt.

Met **Verjaardagen** wordt een to-do gemaakt voor elk contact met wie je nauw contact hebt en die vandaag jarig is: mensen aan wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elk contact staat een korte felicitatie die is opgesteld op de plek waar je meestal met diegene praat, zoals diens WhatsApp-chat of je mailthread, in diens taal. De felicitatie wordt pas verstuurd als je hem zelf verstuurt. Op een dag zonder verjaardagen wordt geen to-do gemaakt.

Verjaardagen komen uit je agenda's (de verjaardagafspraken en verjaardagsagenda van Google, die elke ochtend worden gelezen, ook als ze niet zijn gesynchroniseerd, en de verjaardagsagenda van Outlook), je Google-contacten op een zelfgehoste Machine en een datumveld met de naam Birthday bij een persoon in de Graph. Als er nog nergens een verjaardag staat, vermeldt het resultaat **Nog geen verjaardagsgegevens** en hoe je die kunt toevoegen.

Met **Verjaardagen importeren uit Facebook** biedt een to-do aan om de verjaardagenpagina van Facebook te lezen zodra Verjaardagen is ingeschakeld. Tik op **Importeren** en The Machine opent de pagina in zijn browser, scrolt tot alle maanden geladen zijn en leest de naam en verjaardag van elke vriend. Hij laat zien hoeveel verjaardagen hij heeft gevonden en wie overeenkomt met mensen in je Graph op basis van voor- en achternaam. Namen die bij meerdere mensen horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard op de pagina van elke persoon: de verjaardag en de profielfoto van Facebook voor iemand die nog geen foto heeft. Een verjaardag of foto die je daar instelt, blijft staan. Een bestaande foto wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de gegevens niet vanzelf opnieuw. Dat doe je met **Opnieuw importeren** op de to-do. In de browser moet je bij Facebook zijn ingelogd. Zo niet, tik dan op **Inloggen bij Facebook** op de to-do en log daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niemand in je Graph kent, worden geteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Personen met een naam die al in je Graph voorkomt, of die je eerder permanent hebt verwijderd, worden overgeslagen. Je krijgt nog steeds alleen verjaardagsherinneringen voor mensen aan wie je zelf schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die personen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

Met **Abonnementen en proefperiodes** worden je ontvangstbewijzen, facturen en verlengingsberichten één keer per maand gelezen. Je abonnementen komen in één to-do te staan, met de prijs, de volgende afschrijfdatum en een waarschuwing als een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt geen to-do gemaakt.

Kies voor elk abonnement **Houden** of **Opzeggen**. Over abonnementen die je wilt houden, wordt niet opnieuw gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzegpagina of een concept waarin je om opzegging vraagt. Dat wordt pas verstuurd als je het zelf verstuurt. Tussen de maandelijkse controles door wordt elke dag gecontroleerd. Als een proefperiode of verlenging binnen 7 dagen wordt afgeschreven, wordt een to-do gemaakt.

Wil je dat de routine iets op de website doet, zoals overstappen naar een gratis abonnement? Vraag dit dan in de chat van de to-do. Dat geldt als jouw toestemming: The Machine doet het in zijn browser. Alles wat verder gaat dan je hebt gevraagd, wacht op jouw bevestiging (zie [Doe het](do-it.md)).

Met **Contact houden** krijg je af en toe een herinnering om contact op te nemen met iemand die je na aan het hart ligt, maar alleen als daar echt een reden voor is. Kies op de kaart van de routine wie erbij hoort uit een korte lijst van mensen met wie je zelf heen en weer schrijft, verspreid over meerdere maanden. Of tik op **Iemand anders** om op naam of adres iemand anders in je Graph te zoeken. Met Enter voeg je de beste match toe; met Esc sluit je het venster. Werkcontacten en collega's worden daar niet getoond. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je al veel langer dan gebruikelijk geen contact hebt gehad en er iets specifieks is om te zeggen: nieuws dat diegene heeft gedeeld, ook uit het overzicht op diens pagina, een belofte die nog niet is nagekomen of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt net na die datum opnieuw bekeken, samen met de nieuwste berichten. Er wordt één to-do gemaakt met de reden en een kort bericht, opgesteld op de plek waar je meestal met diegene praat, in diens taal. Het bericht wordt pas verstuurd als je het zelf verstuurt. Als er niets te zeggen is, wordt geen to-do gemaakt.

De routine stuurt maximaal twee herinneringen per week, één per persoon per maand en geen herinnering aan iemand met wie je onlangs contact had. Met **Niet nodig** bij een herinnering wacht de routine langer voordat hij die persoon opnieuw voorstelt. Elke keer wordt die wachttijd langer.

De routine stuurt nooit een melding en blijft Persoonlijk: hij wordt nooit gedeeld met een Werk-Fleet, is nooit gebaseerd op werk (wat je Werk-accounts hebben ontvangen, of een belofte of feit over werk) en stelt een bericht op buiten het werk als je daar met diegene praat.

Met **Tweedehandsvondsten** volg je een zoekopdracht op een tweedehandswebsite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt ook filters in je eigen woorden toevoegen, zoals “onder de 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een eigen routine, dus voeg de routine opnieuw toe voor een volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. De prijs, afstand en woorden die je wilt uitsluiten, worden eerst met eenvoudige code gecontroleerd.

Elke nieuwe advertentie die aan de filters voldoet, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving, en de verkoper aan de hand van reviews, beoordeling en accountleeftijd. De goede advertenties komen in één to-do te staan, elk met een foto, titel, prijs en oordeel in één regel. Tik op een advertentie om die te openen in de browser van The Machine.

Terwijl de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding, omdat goede deals snel weg zijn. Markeer de to-do als gedaan om met de volgende vondsten een nieuwe to-do te maken. Als een uitvoering niets goeds oplevert, verandert er niets.

De routine houdt het netjes en betaalbaar: per uitvoering wordt de zoekopdracht één keer gelezen, er worden maximaal 6 advertenties per uitvoering geopend met een pauze ertussen en er worden maximaal 40 advertenties per dag gecontroleerd, verdeeld over al je zoekopdrachten. Elke controle bestaat uit één korte vraag aan je AI met één foto. De eerste uitvoering controleert de nieuwste advertenties en markeert de rest als gezien, zodat latere uitvoeringen alleen nieuwe advertenties bevatten.

Als de website vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, krijg je een to-do met uitleg en **Openen** om de pagina in de browser van The Machine te bekijken. Log zelf in of voltooi daar de controle. Bij de volgende uitvoering wordt de pagina opnieuw gelezen. The Machine logt nooit voor je in, lost nooit een controle voor je op en neemt nooit contact op met een verkoper, biedt nooit op een artikel en koopt nooit iets.

Met **Zoekopdracht wijzigen** op de kaart van de routine kun je een nieuw adres of andere filters instellen. Met **Wanneer wijzigen** kies je een ander ritme, zoals "elke 6 uur".

Met **Nabestellingen** worden orderbevestigingen van webwinkels in je mail gelezen. De routine merkt op welke artikelen je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je een artikel waarschijnlijk weer nodig hebt, wordt er een to-do gemaakt met het artikel, de winkel, de laatste prijs en de datum van je laatste aankoop.

Met **Afrekenen in de winkel** wordt [de winkelwagen van de winkel](shop.md) geopend met hetzelfde artikel en dezelfde hoeveelheid, als The Machine zeker weet dat hij het juiste artikel heeft gevonden. Anders wordt de pagina van het artikel geopend. Controleer je bestelling en betaal op de website van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde artikel met regelmatige tussenpozen nodig. Daarom wordt er geen to-do gemaakt voor een eenmalige bestelling of een ongebruikelijk lange pauze. Voorlopig worden alleen winkels gelezen die Shopify gebruiken. Je AI leest alleen nieuwe ordermails van die winkels en stelt per uitvoering één korte vraag. Deze to-do's sturen nooit een melding. Als je het artikel opnieuw bestelt, wordt de open to-do gesloten.

Met **Verbanden leggen** worden recente threads één keer per week naast elkaar gelegd, op zoek naar werk dat alleen zichtbaar wordt als je afzonderlijke threads combineert. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een boeking.

Er worden maximaal vier to-do's per week gemaakt, elk met de berichten die aan elkaar zijn gekoppeld en een concept of plan dat klaarstaat. Werk en Persoonlijk worden nooit gecombineerd. Als er weinig verband is, de datum al voorbij is of een to-do het onderwerp al behandelt, wordt er geen to-do gemaakt. Threads die al eens zijn gecombineerd, worden niet opnieuw gecombineerd. Als er een week niets duidelijks wordt gevonden, staat er **Niets nieuws**.

Elke thread wordt één keer gelezen en daarna alleen opnieuw als er een nieuw bericht binnenkomt. Zo kost een week je AI maar een paar korte vragen. Met **Nu uitvoeren** wordt de routine meteen uitgevoerd. Met **Probeer het** onder **Bewerken** zie je wat de routine zou maken, zonder dat er to-do's worden gemaakt.

Met **Wat is er veranderd?** worden nieuwe berichten elke week vergeleken met oudere berichten in je mail en chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom en meer), ook met elkaar: een WhatsApp-bericht kan veranderen hoe een mail van maanden geleden wordt opgevat. Werk en Persoonlijk worden nooit vergeleken. De routine is nog niet voor iedereen beschikbaar. Hij staat alleen onder Sjablonen op Machines waarop hij is ingeschakeld.

Een functie die je hebt uitgebracht, kan een bezwaar van een koper wegnemen. Een aanbeveling kan aansluiten bij een nieuwe behoefte. Of een beslissing die je hebt uitgelegd, kan steunen op een aanname die niet meer klopt.

In een to-do staat duidelijk wat er is veranderd en waarmee het wordt vergeleken, zoals "Acme zegt nu dat exporteren werkt; in hun mail van maart stond dat het niet werkte" of "je WhatsApp-bericht van maart". De to-do bevat beide berichten en een concept of vergelijking.

Er wordt nooit automatisch iets verstuurd. Check-ins, jubilea, nieuwsbrieven en nieuws zonder verandering leveren geen to-do op. Met **Niet nodig** sluit je die eerdere thread uit, ook als er een nieuwe update binnenkomt. De routine controleert een selectie en maakt maximaal vier to-do's per week, dus hij kan iets missen. Met **Stoppen** beëindig je de controles.

Met **Ontdekkingen** zoekt de routine één keer per week op het web naar dingen die je werk kunnen veranderen: een subsidie of deadline die bij je werk past, een regel die invloed heeft op een project of een betere tool voor een probleem in je to-do's. De routine gebruikt je projecten, to-do's die dagenlang openstaan, wat hij over je heeft geleerd en je interesses voor het overzicht. Er wordt vaak niets gevonden. Dan wordt er geen to-do gemaakt.

Werk en Persoonlijk worden apart bekeken. Elke vondst wordt een rustige to-do in dat gebied, met een korte uitleg en links naar bronnen. De routine zoekt niet twee keer per week naar hetzelfde en toont je dezelfde pagina niet opnieuw. Met **Niet nodig** en een reden stuur je de routine bij. Twee vondsten over hetzelfde onderwerp zorgen ervoor dat hij ermee stopt. Met **Doe het** bij een vondst worden alleen dingen gelezen en concepten opgesteld. Een account aanmaken of iets versturen wacht op jouw toestemming.

Bij zoekopdrachten worden alleen gewone Engelse woorden verstuurd, woorden uit je overzichtsonderwerpen en dit jaar of volgend jaar, zoals “small software firm innovation grant”. Alle andere woorden worden weggelaten: namen van personen, bedrijven, projecten en plaatsen, e-maildomeinen, nummers en adressen. Aangepaste woorden sturen de zoekopdracht bij, maar de routine blijft zijn eigen code gebruiken. De woorden veranderen nooit wat er in een zoekopdracht mag worden verstuurd.

Zoekopdrachten verlopen via de webzoekfunctie die je Machine al gebruikt. Elke uitvoering heeft een limiet voor zoekopdrachten en AI-gebruik. Zodra die is bereikt, stopt de uitvoering.

Zolang de routine van een sjabloon de woorden van het sjabloon gebruikt, draait hij op zijn eigen code en niet op je AI-abonnement. (Bij Spam opruimen worden nieuwe mailberichten van onbekende afzenders eerst met code geselecteerd. Je AI krijgt alleen een korte vraag als er iets wordt gevonden. Bij Contact houden wordt alleen naar de één of twee geselecteerde personen gekeken.) Een nieuwe naam verandert dat niet. Zodra je de woorden aanpast, wordt de routine uitgevoerd zoals elke andere routine die jouw woorden gebruikt.

Nieuwsbrieven opruimen en Spam opruimen blijven dezelfde to-do opleveren, met een keuze per mail. Een aangepaste Verjaardagen-routine geeft het resultaat en maximaal één concept, geen to-do per persoon. Met **Terug naar het sjabloon** onder **Bewerken** herstel je de oorspronkelijke woorden.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat nodig is, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Elk resultaat heeft de status **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die stopt zonder resultaat telt als mislukt, nooit als geslaagd.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen, beantwoorden of plaatsen niets en veranderen niets. Ze openen pagina's die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende websites. Ze openen nooit een adres dat is verzonnen om de gelezen informatie mee te sturen. Alleen een sjabloon verandert mail, en alleen wat je bevestigt op de bijbehorende to-do.

Als een routine uiteindelijk iets moet plaatsen of versturen, doet hij alles tot aan die stap en toont hij het concept, bijvoorbeeld **Zou plaatsen op X:**. Na een echte uitvoering krijg je het als to-do ter goedkeuring. Een test toont het alleen.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop benoemt de stap, zoals **Bericht voorbereiden**. Die maakt het bericht klaar, maar plaatst niets. Je plaatst het vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waar je dat zelf kunt doen.

De to-do begint in het gebied van het account van waaruit het bericht wordt verstuurd, zoals Werk voor het X-account van je bedrijf. Je hoeft hem dus nooit naar een ander gebied te verplaatsen.

Een uitvoering kan gebruikmaken van je ingeschakelde [skills](skills.md), gekozen op basis van wat de routine doet. Alleen skills die van toepassing zijn, worden volledig gelezen. In het resultaat staan ze onder **Gebruikt:**. Een skill zorgt er nooit voor dat een routine iets verstuurt of verandert.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte preview. Met **Meer tonen** of door erop te tikken, open je het hele resultaat.

Elke uitvoering kent het vorige resultaat en kan daardoor vertellen wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept maken voor leeswerk dat elke keer hetzelfde is, zoals welke mails of GitHub-wijzigingen hij moet bekijken. Bij volgende uitvoeringen worden die eerst met gewone code gelezen. De AI selecteert alleen wat belangrijk is en schrijft het resultaat, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de uitvoering zelf de gegevens en herstelt hij het recept. Je vindt het recept onder **Geavanceerd: scriptstappen** in het menu ⋯.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste wordt één keer uitgevoerd. Elke datum wordt één keer verwerkt, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als het gebruik van je AI-abonnement beperkt is, net als al het achtergrondwerk. Met **Nu uitvoeren** wordt een routine meteen uitgevoerd, vóór geplande uitvoeringen. Het resultaat verschijnt op de kaart zodra het klaar is. Als een uitvoering vastloopt of die dag niet kan starten, staat er dat het niet is gelukt. De volgende uitvoering probeert het opnieuw.

## Wijzigen of stoppen

Deze opties staan in het menu ⋯ van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Wanneer hij wordt uitgevoerd en de resultaten tot nu toe blijven hetzelfde. Met **Wanneer wijzigen** stel je in je eigen woorden een nieuw ritme in, zoals "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** wordt de nieuwe tekst één keer uitgevoerd en wordt het resultaat daar getoond. De routine blijft zoals hij was tot je op **Opslaan** tikt.

Met **Pauzeren** worden de uitvoeringen gestopt tot je op de kaart op **Hervatten** tikt. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Er worden achteraf geen uitvoeringen gedaan die tijdens het pauzeren zijn gemist. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om een nieuwe toe te voegen.

Als je op een to-do van een routine **Wijzigingen vragen** kiest of iets in de chat van de routine schrijft, en je opmerking bedoeld is voor elke uitvoering, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Die optie staat op de to-do en in de chat onder het antwoord. Je ziet welke woorden van de routine worden aangepast. De routine verandert pas als je op **Aanpassen** tikt. Met **Zo laten** blijft alles hetzelfde. Voor een aanpassing aan alleen dat concept wordt deze optie niet aangeboden.

## Geavanceerd: scriptstappen

Je hebt geen script nodig: beschrijf in je eigen woorden wat de routine moet doen, dan zoekt je Machine uit wat er verder nodig is.

Ervaren gebruikers kunnen een routine ook eigen opdrachten laten uitvoeren op hun Machine. Kies hiervoor **Geavanceerd: scriptstappen** in het menu ⋯. **Bewerken** verschijnt alleen als er al scriptstappen zijn. Met **Gegevens ophalen** wordt eerst een opdracht uitgevoerd, in de eigen map (of in je thuismap als er geen map is opgegeven), voor maximaal het ingestelde aantal seconden. Wat de opdracht toont, wordt meegegeven aan de uitvoering. Als je geen tekst hebt opgegeven, wordt die uitvoer het resultaat.

Als twee uitvoeringen achter elkaar op dezelfde manier mislukken, controleert je Machine of een skill uitstaat, een opdracht of map ontbreekt of niet toegankelijk is, of een zoekpagina ontbreekt. Als dat zo is, meldt hij dat één keer en wacht hij. Open de routine om het probleem op te lossen. Automatische uitvoeringen worden hervat zodra de instellingen weer werken. Een routine die je hebt gepauzeerd, blijft gepauzeerd.

Tijdelijke storingen, gebruikslimieten, time-outs van de browser en **Niets nieuws** zetten een routine niet stil. **Probeer het** telt niet mee voor de twee mislukte uitvoeringen.

Met **Controle** wordt het resultaat na de uitvoering als invoer gebruikt. Als de controle eindigt met een fout, staat er **Lukte niet** bij de uitvoering, met de melding van de controle. Als een opdracht voor Gegevens ophalen mislukt, wordt dat op dezelfde manier getoond.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: geen pipes of variabelen. Je scriptstappen stel je zelf in, alleen op je dashboard. Een testuitvoering en **Probeer het** voeren ook Gegevens ophalen uit en vermelden dat. Er wordt nog steeds niets verstuurd of bewaard. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Van je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine ze en biedt hij de taken die als routine geschikt zijn aan onder **Voorgesteld**. Hij verandert de taken nooit. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je Machine neemt je aanpassingen aan de taak over en laat weg wat de taak heeft verstuurd of geplaatst. Een taak die een script uitvoerde of las wat een scripttaak had verzameld, neemt dat mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er nooit meer naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, wordt op To-do's aangeboden als terugkerende to-do.

Voordat je een suggestie toevoegt, kun je die net als elke routine aanpassen met **Bewerken** en **Wanneer wijzigen** in het menu ⋯. Met **Opnieuw uitvoeren** voer je hem nu uit met de huidige woorden, zodat je nieuwere resultaten ziet, bijvoorbeeld na een rustig weekend. De routine leest alleen en wordt één keer per tik uitgevoerd. Het nieuwe resultaat vervangt het oude.

Er staan maximaal drie suggesties tegelijk klaar. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De taak wordt pas uitgezet als je op **Uitzetten** tikt. Je kunt hem in OpenClaw weer aanzetten. Met **Houden** blijven beide actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je volgens een vast ritme doet en stelt dat als routine voor onder **Voorgesteld**, ook zonder OpenClaw. Hij zoekt naar:

- dezelfde vraag die je drie keer of vaker achter elkaar stelt, zoals "vat de openstaande supporttickets samen" elke maandag;
- een mail die je regelmatig verstuurt, zoals een wekelijks verslag aan je team;
- nieuwsbrieven en updates die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je één voor één naar dezelfde persoon doorstuurt, zoals mails van school en verenigingen naar je partner. Een wekelijks overzicht voor diegene scheelt doorsturen;
- hetzelfde verzoek waarop je regelmatig antwoord geeft, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Elke suggestie beschrijft wat hij heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 mails in 3 weken doorgestuurd naar Sam", en is één keer uitgevoerd zodat je een echt resultaat ziet. Denk aan een samenvatting voor je team, een briefing voor een wekelijks gesprek, een overzicht van support of ontwikkeling, inzicht in je cijfers of een overzicht van de nieuwsbrieven die je krijgt.

Alleen dingen die specifiek voor jou zijn en duidelijk nuttig zijn, worden voorgesteld. Een nieuwsoverzicht bevat bijvoorbeeld alleen je eigen nieuwsbrieven, nooit een algemeen overzicht. Als niets past, krijg je geen suggestie.

De routine zoekt maximaal één keer per dag en doet maximaal één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw getoond. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en Persoonlijk niet door elkaar lopen. Alles blijft op je Machine. Een to-do die je regelmatig sluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelfstandig uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "de huur betalen op de eerste van de maand" en een routine voor "vertel me elke vrijdag welke deals zijn stilgevallen".
