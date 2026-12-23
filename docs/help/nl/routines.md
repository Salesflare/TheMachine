---
title: Routines
area: cards
summary: Werk dat je Machine zelf op vaste momenten uitvoert, zoals elke maandag een overzicht van je openstaande deals. Hij leest alleen.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: aa968314cfad718c
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur, geef een overzicht van mijn openstaande deals" of "elke werkdag ’s ochtends, noem de mails waarop ik nog moet antwoorden". Tik daarna op **Toevoegen**.

Zonder tijdstip wordt de routine om 8.00 uur uitgevoerd. De tijd op je Machine bepaalt het tijdstip. De eerste keer krijgt de routine een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd, zodat je ziet wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Daarna zorgt **Toevoegen** ervoor dat de routine op vaste momenten wordt uitgevoerd. Met **Wijzigen** probeer je andere woorden of een nieuwe naam. Met **Annuleren** verwijder je de routine.

## Wanneer er iets gebeurt

Een routine kan ook worden uitgevoerd wanneer er een bericht binnenkomt. Begin met "telkens wanneer", beschrijf daarna wat er gebeurt, zet een komma en beschrijf wat de routine moet doen: "telkens wanneer een klant een bug meldt, controleer GitHub op bestaande meldingen en bereid een opvolgbericht voor". Voeg een voorwaarde toe met "alleen als": "telkens wanneer er een factuur binnenkomt, alleen als die hoger is dan 1.000, voeg hem toe aan mijn spreadsheet".

De testrun is een **Testen op basis van geschiedenis**: je ziet welke berichten van de afgelopen 14 dagen de routine zouden hebben gestart. Er wordt niets uitgevoerd. In een drukke inbox controleert de routine de meest recente paar honderd berichten en geeft hij aan hoe ver terug dat was. Als je berichten later beginnen, bijvoorbeeld bij een pas gekoppelde mailbox, laat hij zien waar ze beginnen. Met **Testen op basis van geschiedenis** op de kaart voer je de test opnieuw uit. Op de kaart staat **Wanneer** en wat er gebeurt, in plaats van een ritme.

Met **Probeer het met het nieuwste bericht** wordt de routine echt uitgevoerd voor het nieuwste bericht dat hij heeft gevonden. Je ziet het resultaat, wat de routine heeft gelezen en wat hij heeft overgeslagen. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** wordt een ander bericht gebruikt.

Wil je op deze manier een skill uitvoeren? Kies dan **Uitvoeren wanneer…** bij die skill onder Leren > Skills. Op de kaart staat de naam van de skill.

De routine kijkt naar mail en chats, tenzij je een dienst noemt ("op Slack", "via mail") of meetings ("een uitnodiging voor een meeting"). Noem een adres of domein ("iedereen bij acme.com") om alleen die berichten te volgen. Noem een bedrijf, Werk of Persoonlijk om binnen dat gebied te blijven.

De routine kijkt alleen naar berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, wat een nieuw gekoppeld account als eerste binnenhaalt, je eigen berichten of iets wat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft binnen het gebied van de berichten die de routine hebben gestart: hij leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten verschijnen, net als bij andere routines, op een to-do.

Eerst worden eenvoudige controles uitgevoerd: het soort bericht, de afzender en het gebied. Alleen als je woorden om een oordeel vragen, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in groepen en met een daglimiet, zodat het goedkoop blijft.

Berichten in één gesprek starten samen één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start 12 uur lang geen nieuwe. Een privébericht op Slack telt als één gesprek; bij een kanaal tellen de threads. Een nieuw antwoord van een klant in een Intercom-gesprek telt als een nieuw bericht en het kleine model leest dat antwoord. Berichten die binnenkomen terwijl een uitvoering nog bezig is, worden daarin meegenomen.

Op de kaart staat hoeveel uitvoeringen de routine per dag start: maximaal 50, tenzij je een ander aantal kiest. Bij **Wanneer wijzigen** kun je bij Uitvoeringen per dag kiezen uit 20, 50, 100 of Geen limiet. Als de daglimiet is bereikt, staat er op de kaart Gepauzeerd voor vandaag en wordt het aantal overgeslagen berichten geteld. Als je de limiet verhoogt, gaat de routine meteen weer verder.

Ook bij Geen limiet gelden de daglimiet voor berichten die het kleine model controleert en je gebruiksbudget. Daarnaast geldt het eigen dagelijkse gebruiksbudget van elke routine. Als dat op is, wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** wissel je tussen een vast ritme en woorden als "telkens wanneer ...". Met **Pauzeren** stopt de routine met kijken. Na **Hervatten** gaat hij verder met wat daarna binnenkomt.

## Sjablonen

Onder **Sjablonen** onderaan Routines zet je met **Toevoegen** een kant-en-klare routine aan. Die wordt meteen één keer uitgevoerd en daarna elke ochtend om 7.30 uur. Spam opruimen gebeurt elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen, Wat is er veranderd? en Ontdekkingen één keer per week, en Abonnementen en proefperiodes één keer per maand. Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** wijzig je de woorden of de naam.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer per week van minstens 5 afzenders), staat er boven je to-do's hoeveel er zijn binnengekomen en wat de routine zou doen, met **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden wanneer je in een week minstens 5 mails handmatig naar spam hebt verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen** hier. Kies **Nee, bedankt** als je de routine niet opnieuw aangeboden wilt krijgen. Een sjabloon dat je eerder hebt afgewezen, wordt nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** wordt per gebied (werk en persoonlijk) één to-do gemaakt met de nieuwsbrieven van de afgelopen dag. Bij elke mail kun je kiezen voor **Houden** of **Afmelden**. Afmelden gebruikt de afmeldlink voor één klik in de mailinglijst, of stuurt vanaf je adres een afmeldmail als versturen is ingeschakeld. Anders meldt The Machine je af via de pagina van de mailinglijst in zijn eigen browser. Een login, captcha of keuze op die pagina is aan jou. Bij de mail staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do's meer van een mailinglijst, maar de mail wel blijven ontvangen? Zeg dan "Voor deze lijst is geen to-do nodig" in de chat van een bericht van die lijst.

Bonnetjes, bestellingen en betaalberichten worden overgeslagen. Mail die via een groepsadres is binnengekomen, zoals een Google Group, wordt vermeld onder de naam van de afzender. Je wordt nooit afgemeld voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er bij de mail **Zelf afmelden**.

Met **Spam opruimen** wordt per gebied één to-do gemaakt met mail van onbekende afzenders die op spam lijkt. Bij elke mail kun je kiezen voor **Spam** of **Geen spam**. Outlook verplaatst spam naar Ongewenst en Gmail markeert de mail als spam. De routine controleert elk uur, dus spam staat er meestal al voordat jij eraan toekomt. Nieuwe spam wordt toegevoegd aan dezelfde to-do zolang die openstaat.

Mail die via een alleen-lezen verbinding met Gmail binnenkomt, zoals op een gehoste Machine, kan niet naar spam worden verplaatst. Daar geeft **Spam** een link waarmee je de mail in Gmail kunt markeren. The Machine onthoudt de afzender dan als spam. Als er geen mailaccount is gekoppeld, staat er bij het sjabloon **Mail koppelen** in plaats van **Toevoegen**.

Onbekend betekent dat je die persoon nooit zelf hebt gemaild. Een "Re:" telt alleen als gesprek in een thread waarin je zelf hebt geschreven. Mail die via een groepsadres is binnengekomen, zoals een Google Group, telt onder de naam van de afzender, nooit onder de groep.

Je krijgt in die mailbox geen nieuwe vraag over een afzender waarvoor je **Geen spam** hebt gekozen. Komt een afzender die je op de to-do of in je mailbox als spam hebt gemarkeerd opnieuw door in die mailbox, dan staat die in de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** al geselecteerd. Met één tik bevestig je dit.

Met **Spam** verplaats je alleen die mail, nooit de rest van het gesprek. Mail via een groep of mailinglijst wordt elke keer opnieuw beoordeeld. Mail die je zelf naar spam hebt verplaatst, helpt de routine ook om vergelijkbare mail te herkennen.

Er verandert niets voordat je de keuze op de to-do bevestigt of ja zegt in [Praten](talk-live.md). Tik op een afzender om de mail eerst te lezen: hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen laden. Bij Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat je de mail hebt geopend.

Over afzenders waarover je een keuze hebt gemaakt, krijg je geen nieuwe vraag. Als er een dag geen nieuwsbrieven of spam zijn, wordt er geen to-do gemaakt. Deze to-do's sturen nooit een melding.

Zodra je voor elke afzender een keuze hebt gemaakt, staat er op de to-do dat die is afgerond en verschijnt **Als gedaan markeren**.

Met **Dagelijks overzicht** worden één keer per dag de paar nieuwsbriefartikelen geselecteerd die je tijd waard zijn, in één to-do. Bij elk artikel staat in één regel waarom het voor jou relevant is. Tik erop om de mail te lezen of gebruik **Openen in je mail**. Alleen nieuwsbrieven worden meegenomen, nooit mail van mensen, ontvangstbewijzen of afzenders van wie je je hebt afgemeld. Ook mail die je al hebt gelezen, wordt overgeslagen. Als er niets uitspringt, wordt er geen to-do gemaakt.

De routine leert waar je in geïnteresseerd bent op basis van wat je opent, een ster geeft of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk artikel. De gekozen onderwerpen staan op de kaart van de routine onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg er zelf een toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht en stuurt nooit een melding.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI er één korte vraag over, met een daglimiet, zodat het goedkoop blijft. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden wijzigt, werkt de routine zoals elke andere routine op basis van jouw woorden.

Met **Verjaardagen** wordt er een to-do gemaakt voor elk dierbaar contact dat vandaag jarig is: mensen die je zelf mailt, zoals vrienden, familie en vaste contacten. Bij elke verjaardag staat een korte begroeting die is opgesteld op de plek waar je meestal met die persoon praat, zoals diens WhatsApp-chat of jullie mailthread, in diens taal. De begroeting wordt alleen verstuurd als jij dat doet. Op dagen zonder verjaardagen wordt er geen to-do gemaakt.

Verjaardagen komen uit je agenda's (de verjaardagsevenementen in Google en de agenda Verjaardagen, die elke ochtend wordt gelezen, ook als die niet is gesynchroniseerd, en de agenda Verjaardagen in Outlook), je Google-contacten op een zelfgehoste Machine en een datumveld met de naam Birthday van een persoon in de Graph. Als er nog nergens een verjaardag staat, meldt het resultaat **Nog geen verjaardagsinformatie** en staat erbij hoe je die toevoegt.

Met **Verjaardagen importeren uit Facebook** wordt er, zodra Verjaardagen aanstaat, een to-do aangeboden om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt totdat alle maanden zijn geladen en leest de namen en verjaardagen van je vrienden. Je ziet hoeveel verjaardagen hij heeft gevonden en welke namen overeenkomen met personen in je Graph, op basis van voor- en achternaam. Namen die bij meerdere personen horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de verjaardagen bewaard, op de pagina van elke persoon. Ook wordt de profielfoto van Facebook toegevoegd als iemand nog geen foto heeft. Een verjaardag of foto die je daar instelt, blijft behouden. Een foto die iemand al heeft, wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de pagina niet vanzelf opnieuw. Dat gebeurt met **Opnieuw importeren** op de to-do. Je moet in de browser bij Facebook zijn ingelogd. Is dat niet zo, tik dan op **Inloggen bij Facebook** op de to-do en log daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die nog niet in je Graph staan, worden geteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Namen die al bij iemand in je Graph horen, of van iemand die je permanent hebt verwijderd, worden overgeslagen. Je krijgt nog steeds alleen verjaardagsherinneringen voor mensen die je zelf mailt.

Met **Ongedaan maken** op de to-do verwijder je precies die contacten weer, ook als je op **Opnieuw importeren** hebt getikt.

Met **Abonnementen en proefperiodes** worden je ontvangstbewijzen, facturen en verlengingsberichten één keer per maand gelezen. Je abonnementen komen in één to-do te staan, met de kosten, de volgende afschrijvingsdatum en een melding als een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waarvan de routine zeker is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies voor elk abonnement **Houden** of **Opzeggen**. Over een abonnement dat je houdt, krijg je geen nieuwe vraag, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzeggingspagina of een concept met een verzoek om het abonnement op te zeggen. Dat wordt alleen verstuurd als jij dat doet. Tussen de maandelijkse controles door wordt dagelijks gecontroleerd of een proefperiode of verlenging binnen 7 dagen wordt afgerekend. Als dat zo is, wordt er een to-do gemaakt.

Wil je dat The Machine het voor je regelt op de website van de aanbieder, bijvoorbeeld door over te stappen naar een gratis abonnement? Vraag dat dan in de chat van de to-do. Je verzoek geldt als toestemming: The Machine doet het in zijn browser. Alles wat verder gaat dan je verzoek, wacht op jouw bevestiging. Zie [Doe het](do-it.md).

Met **Contact houden** word je af en toe eraan herinnerd om contact op te nemen met iemand die je dierbaar is, maar alleen als daar een goede reden voor is. Kies op de kaart de personen die je wilt opnemen uit een korte lijst met mensen met wie je zelf al maandenlang heen en weer mailt of chat. Tik op **Iemand anders** om op naam of adres iemand anders in je Graph te zoeken. Druk op Enter om het bovenste resultaat toe te voegen of op Esc om te sluiten. Werkcontacten en collega's worden niet getoond. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je veel langer dan normaal geen contact hebt gehad en er iets concreets is om te zeggen: nieuws dat iemand heeft gedeeld, ook in het overzicht op diens pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt vlak na die datum opnieuw bekeken, samen met de nieuwste berichten. De routine maakt één to-do met de reden en een kort bericht in de taal van de ontvanger, opgesteld op de plek waar je meestal met die persoon praat. Het bericht wordt alleen verstuurd als jij dat doet. Als er niets te zeggen is, wordt er geen to-do gemaakt.

De routine stuurt maximaal twee herinneringen per week, één per persoon per maand en geen herinnering aan iemand met wie je onlangs hebt gepraat. Met **Niet nodig** bij een herinnering wacht de routine langer voordat hij die persoon opnieuw voorstelt. Elke keer wordt dat langer.

De routine stuurt nooit een melding en blijft Persoonlijk: hij wordt nooit gedeeld met een Werk-Fleet, is nooit gebaseerd op werk (wat je Werk-accounts hebben ontvangen of een belofte of feit over werk) en stelt een bericht op in een gesprek buiten het werk als dat er is.

Met **Tweedehandsvondsten** volg je een zoekopdracht op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt je eigen filters toevoegen, bijvoorbeeld "onder 300, binnen 30 km, geen ‘voor onderdelen’". Elke zoekopdracht is een aparte routine, dus voeg de routine opnieuw toe voor de volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. Prijs, afstand en woorden die je wilt uitsluiten, worden eerst gecontroleerd met gewone code.

Elke nieuwe advertentie die door de eerste controle komt, wordt geopend. Je AI beoordeelt de staat op basis van de foto en beschrijving, en de verkoper op basis van recensies, beoordeling en hoe oud het account is. De goede vondsten komen in één to-do, met bij elke vondst een foto, titel, prijs en oordeel van één regel. Tik op een vondst om de advertentie te openen in de browser van The Machine.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding, omdat goede deals snel weg zijn. Markeer de to-do als gedaan en de volgende vondst komt in een nieuwe to-do. Als een uitvoering niets goeds vindt, verandert er niets.

De routine werkt rustig en houdt de kosten laag: per uitvoering wordt de zoekopdracht één keer gelezen en worden maximaal 6 advertenties geopend, met een pauze ertussen. Over al je zoekopdrachten samen worden maximaal 40 advertenties per dag gecontroleerd. Elke controle is één korte vraag aan je AI met één foto. De eerste uitvoering controleert de nieuwste paar advertenties en markeert de rest als bekeken, zodat volgende uitvoeringen alleen nieuwe advertenties meenemen.

Als de site vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat op een to-do, met **Openen** om de site in de browser van The Machine te bekijken. Log daar zelf in of voer zelf de controle uit. Bij de volgende uitvoering wordt de site opnieuw gelezen. The Machine logt nooit voor je in, lost nooit een controle voor je op en neemt nooit contact op met een verkoper, doet geen bod en koopt niets.

Met **Zoekopdracht wijzigen** op de kaart van de routine stel je een nieuw adres of nieuwe filters in. Met **Wanneer wijzigen** kies je een ander ritme, zoals "elke 6 uur".

Met **Nabestellingen** worden de orderbevestigingen van webwinkels in je mail gelezen. De routine herkent wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je iets waarschijnlijk weer nodig hebt, maakt hij een to-do met het artikel, de winkel, de laatste prijs en de datum van je laatste aankoop.

Met **Afrekenen in de winkel** open je [de kassa van de winkel](shop.md) met hetzelfde artikel en dezelfde hoeveelheid als The Machine de overeenkomst kan bevestigen. Lukt dat niet, dan opent hij de artikelpagina. Controleer de bestelling en betaal op de website van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde artikel met een regelmatig interval nodig. Een eenmalige aankoop of een ongebruikelijk lange tussenpoos levert dus geen to-do op. Voorlopig leest de routine webwinkels die Shopify gebruiken. Je AI leest alleen nieuwe bestelmails van die winkels, met één korte vraag per uitvoering. Deze to-do's sturen nooit een melding. Zodra je het artikel opnieuw bestelt, wordt de openstaande to-do gesloten.

Met **Verbanden leggen** worden je recente threads één keer per week naast elkaar gelegd, om werk te vinden dat alleen zichtbaar wordt als je losse threads combineert. Drie klanten melden bijvoorbeeld dezelfde bug en een andere thread bevat de oplossing, of een familiedatum valt samen met een boeking.

De routine maakt maximaal vier to-do's per week. In elke to-do staan de berichten die met elkaar in verband zijn gebracht, met een concept of plan dat klaarstaat. Werk en Persoonlijk worden nooit gecombineerd. Een zwak verband, een datum die al voorbij is of iets waar een to-do al over gaat, levert geen to-do op. Threads die al eens zijn gecombineerd, worden niet opnieuw gecombineerd. Als er een week lang niets duidelijk naar voren komt, staat er **Niets nieuws**.

Elke thread wordt één keer gelezen, en daarna alleen opnieuw als er een nieuw bericht binnenkomt. Zo kost de routine je AI een paar korte vragen per week. Met **Nu uitvoeren** wordt de routine meteen uitgevoerd. Met **Probeer het** in **Bewerken** zie je wat de routine zou opleveren, zonder dat er to-do's worden gemaakt.

Met **Wat is er veranderd?** worden nieuwe berichten elke week vergeleken met oudere berichten in je mail en chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom en meer), ook onderling. Een WhatsApp-bericht kan bijvoorbeeld veranderen wat er maanden geleden in een mail stond. Werk en Persoonlijk worden nooit met elkaar vergeleken. De functie is nog niet voor iedereen beschikbaar: hij staat alleen onder Sjablonen op Machines waarop hij is ingeschakeld.

Een functie die je hebt uitgebracht, kan een bezwaar van een koper wegnemen. Een aanbeveling past misschien bij een nieuwe behoefte. Of een besluit dat je hebt uitgelegd, kan steunen op een aanname die niet meer klopt.

In een to-do staat duidelijk wat er is veranderd en waarmee het wordt vergeleken, bijvoorbeeld "Acme zegt nu dat de export beschikbaar is; in hun mail van maart stond dat die ontbrak" of "je WhatsApp-bericht van maart". De to-do bevat beide berichten en een concept of vergelijking.

Er wordt nooit automatisch iets verstuurd. Check-ins, jubilea, nieuwsbrieven en nieuws zonder verandering leveren geen to-do op. Met **Niet nodig** sluit je die eerdere thread uit, ook als er een nieuwe update binnenkomt. De routine controleert een selectie en maakt maximaal vier to-do's per week, dus hij kan een verband missen. Met **Stoppen** beëindig je de controles.

Met **Ontdekkingen** wordt één keer per week op het web gezocht naar dingen die je werk kunnen veranderen: een subsidie of deadline die bij je werk past, een regel die invloed heeft op een project of een betere tool voor een probleem in je to-do's. De routine gebruikt je projecten, to-do's die al dagen openstaan, wat hij over je heeft geleerd en je interesses voor overzichten. Het komt vaak voor dat hij niets vindt. In dat geval wordt er geen to-do gemaakt.

Werk en Persoonlijk worden afzonderlijk bekeken. Elke vondst wordt een stille to-do in dat gebied, met een korte uitleg en links naar de bronnen. De routine zoekt nooit twee keer per week naar hetzelfde en toont je nooit twee keer dezelfde pagina. Met **Niet nodig** en een reden stuur je de routine bij. Als je twee vondsten over hetzelfde onderwerp afwijst, stopt hij daarmee. Met **Doe het** bij een vondst worden alleen informatie opgezocht en concepten opgesteld. Aanmelden of iets versturen wacht op jouw toestemming.

Voor zoekopdrachten worden alleen gewone Engelse woorden verstuurd, woorden uit je overzichtsonderwerpen en dit of volgend jaar. Bijvoorbeeld: "small software firm innovation grant". Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, cijfers en adressen. Als je de woorden wijzigt, stuur je bij waar de routine naar zoekt. Hij blijft op zijn eigen code draaien en die woorden veranderen nooit wat een zoekopdracht mag versturen.

Zoekopdrachten worden uitgevoerd via de webzoekfunctie die je Machine al gebruikt. Elke uitvoering heeft een limiet voor zoekopdrachten en AI-gebruik en stopt zodra die limiet is bereikt.

Zolang de routine van een sjabloon de woorden uit het sjabloon behoudt, draait hij op zijn eigen code en gebruikt hij je AI-abonnement niet. Spam opruimen toont eerst met code nieuwe mail van onbekende afzenders en stelt je AI pas één korte vraag als er zulke mail is. Contact houden stelt alleen vragen over de één of twee personen die de routine heeft geselecteerd. Zodra je de woorden wijzigt, werkt de routine zoals elke andere routine op basis van jouw woorden.

Nieuwsbrieven opruimen en Spam opruimen blijven één to-do maken met een keuze per mail. Een aangepaste routine voor Verjaardagen toont het resultaat en maximaal één concept, geen aparte to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** herstel je de oorspronkelijke woorden.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Elk resultaat is **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die eindigt zonder resultaat telt als mislukt, nooit als afgerond.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen geen berichten, antwoorden niet, plaatsen niets en veranderen niets. Ze openen pagina's die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone pagina-adressen en bekende sites. Ze openen nooit een adres dat is verzonnen om de gelezen informatie mee te sturen. Alleen een sjabloon kan mail aanpassen, en alleen als je dat bevestigt op de bijbehorende to-do.

Als een routine uiteindelijk iets moet plaatsen of versturen, voert hij alles uit tot die stap en toont hij het concept, bijvoorbeeld **Zou op X plaatsen:**. Na een echte uitvoering krijg je het als to-do om goed te keuren. Bij een testrun wordt het alleen getoond.

De naam geeft aan waar de routine over gaat en waar het resultaat verschijnt. Met **Van je routine** eronder open je de routine. De knop geeft aan wat de volgende stap is, zoals **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het zelf vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waarop je dat kunt doen.

De to-do begint in het gebied van het account waarmee het resultaat wordt verstuurd, zoals Werk voor het X-account van je bedrijf. Je hoeft hem dus nooit naar een ander gebied te verplaatsen.

Een uitvoering kan gebruikmaken van je [skills](skills.md) die aanstaan. De routine kiest ze op basis van de taak en leest alleen skills die van toepassing zijn volledig. In het resultaat staan ze onder **Gebruikt:**. Een skill zorgt er nooit voor dat een routine iets verstuurt of wijzigt.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte voorvertoning. Met **Meer tonen** of door erop te tikken, open je het.

Elke uitvoering kent het vorige resultaat en kan daardoor aangeven wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept opstellen voor leeswerk dat elke keer hetzelfde is, zoals welke mails of GitHub-wijzigingen hij moet bekijken. Bij volgende uitvoeringen leest hij die eerst met gewone code. De AI selecteert alleen wat belangrijk is en schrijft het op, met minder tokens. Een recept leest alleen. Als het niet meer werkt, voert de routine de leesstappen zelf uit en herstelt hij het recept. Het staat onder **Geavanceerd: scriptstappen** in het ⋯-menu.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als er weinig gebruik over is in je AI-abonnement, net als ander achtergrondwerk. Met **Nu uitvoeren** start je een routine meteen, vóór geplande uitvoeringen. Het resultaat verschijnt op de kaart zodra het klaar is. Als een uitvoering vastloopt of die dag niet kan starten, wordt dat als mislukt weergegeven. De volgende uitvoering probeert het opnieuw.

## Wijzigen of stoppen

Je vindt deze opties in het ⋯-menu van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Het tijdstip en de resultaten tot nu toe blijven behouden. Met **Wanneer wijzigen** stel je een nieuw ritme in je eigen woorden in, zoals "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** voer je de nieuwe woorden één keer uit en zie je het resultaat daar. De routine blijft ongewijzigd totdat je op **Opslaan** tikt.

Met **Pauzeren** stop je de uitvoeringen totdat je op de kaart op **Hervatten** tikt. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Gemiste uitvoeringen tijdens de pauze worden niet alsnog uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om ruimte te maken voor een andere.

Als je op de to-do van een routine **Wijzigingen vragen** gebruikt of iets in de chat ervan schrijft dat voor elke uitvoering bedoeld is, zoals "gebruik nooit emoji's", stelt de to-do **Ook de routine aanpassen** voor. Die optie staat op de to-do en in de chat onder het antwoord. Je ziet wat er in de woorden van de routine verandert. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** blijft alles zoals het is. Als je alleen het concept wilt aanpassen, wordt er niets aangeboden.

## Geavanceerd: scriptstappen

Je hebt geen script nodig. Beschrijf in je eigen woorden wat een routine moet doen en je Machine zoekt uit hoe.

Voor gevorderde gebruikers kan een routine ook eigen opdrachten op je Machine uitvoeren. Kies daarvoor **Geavanceerd: scriptstappen** in het ⋯-menu. **Bewerken** toont de stappen alleen als de routine er al heeft. Met **Gegevens ophalen** wordt eerst een opdracht uitgevoerd, in de bijbehorende map (je thuismap als het veld leeg is), gedurende maximaal het opgegeven aantal seconden. Wat de opdracht afdrukt, wordt aan de uitvoering doorgegeven. Zonder verdere instructies wordt de uitvoer zelf het resultaat.

Als twee uitvoeringen op dezelfde manier mislukken, controleert je Machine of een skill uitstaat, een opdracht of map ontbreekt of niet toegankelijk is, of een zoekpagina ontbreekt. Als dat zo is, laat hij het je één keer weten en wacht hij. Open de routine om het probleem op te lossen. Automatische uitvoeringen gaan weer verder zodra de instellingen werken. Een gepauzeerde routine blijft gepauzeerd.

Tijdelijke storingen, gebruikslimieten, time-outs van de browser en **Niets nieuws** zetten een routine niet stil. **Probeer het** telt niet mee voor de twee mislukte uitvoeringen.

Met **Controle** wordt het resultaat na de uitvoering als invoer gebruikt. Als de opdracht een fout geeft, toont de uitvoering **Lukte niet** met de melding van de controle. Als een opdracht van Gegevens ophalen mislukt, wordt dat op dezelfde manier getoond.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: je kunt geen pipes of variabelen gebruiken. Scriptstappen zijn van jou en worden alleen ingesteld op je dashboard. Bij een testrun en **Probeer het** wordt Gegevens ophalen ook uitgevoerd; dat wordt erbij vermeld. Er wordt nog steeds niets verstuurd of opgeslagen. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Uit je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine die in (hij verandert ze nooit) en stelt hij taken die geschikt zijn voor als routines onder **Voorgesteld**. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je correcties aan de taak blijven behouden. Wat de taak heeft verstuurd of geplaatst, wordt weggelaten. Een taak die een script uitvoerde of las wat een scripttaak had verzameld, neemt dat mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** vraagt de routine nooit meer naar die taak. Een taak die je eraan herinnerde iets te doen, verschijnt in plaats daarvan als een terugkerende to-do op To-do's.

Voordat je een suggestie toevoegt, kun je die net als elke routine wijzigen met **Bewerken** en **Wanneer wijzigen** in het ⋯-menu. Met **Opnieuw uitvoeren** voer je de taak nu uit met de huidige woorden, zodat je nieuwere resultaten ziet, bijvoorbeeld na een rustig weekend. De taak leest alleen, wordt één keer per tik uitgevoerd en het nieuwe resultaat vervangt het oude.

Er kunnen maximaal drie suggesties tegelijk klaarstaan. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem daarna weer aanzetten in OpenClaw. Met **Houden** blijven beide actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je regelmatig doet en stelt het voor als routine onder **Voorgesteld**, ook zonder OpenClaw. Hij zoekt naar:

- dezelfde vraag, drie keer of vaker achter elkaar, zoals elke maandag "geef een overzicht van de openstaande supporttickets";
- een mail die je regelmatig verstuurt, zoals een wekelijks verslag aan je team;
- nieuwsbrieven en updateberichten die elke week terugkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je één voor één doorstuurt naar dezelfde persoon, zoals school- en clubmails naar je partner. Een wekelijks overzicht voor die persoon scheelt doorsturen;
- hetzelfde verzoek waarop je regelmatig antwoord geeft, zoals elke maand dezelfde persoon toestemming geven.

Bij elke suggestie staat wat de routine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 mails naar Sam doorgestuurd in 3 weken". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk aan een samenvatting voor het team, een briefing voor een wekelijks gesprek, een overzicht voor support of development, een momentopname van je cijfers of een overzicht van je nieuwsbrieven.

De routine stelt alleen iets voor als het specifiek voor jou en duidelijk nuttig is: een nieuwsoverzicht gaat alleen over je eigen nieuwsbrieven, nooit over algemeen nieuws. Als niets geschikt is, wordt er geen suggestie gedaan.

De routine kijkt maximaal één keer per dag en toont maximaal één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** komt die suggestie nooit meer terug. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en Persoonlijk niet worden gemengd. Alles blijft op je Machine. Een to-do die je regelmatig afsluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelf uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "betaal de huur op de eerste" en een routine voor "vertel me elke vrijdag welke deals zijn stilgevallen".
