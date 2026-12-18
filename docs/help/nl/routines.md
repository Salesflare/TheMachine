---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en volgens een vast ritme uitvoert, zoals elke maandag een overzicht van je open deals. Hij leest alleen.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: ca907ca675d6b334
---
## Een routine maken

Open **Routines** in de zijbalk en zeg in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur, geef een overzicht van mijn open deals" of "elke doordeweekse ochtend, geef een lijst van de mails waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Als je geen tijd opgeeft, wordt de routine om 8:00 uitgevoerd. De tijd is gebaseerd op de klok van je Machine. De eerste keer krijgt de routine een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd, zodat je ziet wat de routine oplevert voordat je hem behoudt. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** laat je de routine daarna volgens het ingestelde ritme uitvoeren. Met **Wijzigen** kun je andere woorden of een nieuwe naam proberen. Met **Annuleren** verwijder je de routine.

## Wanneer er iets gebeurt

Een routine kan ook worden uitgevoerd wanneer er een bericht binnenkomt. Begin met "telkens wanneer", noem daarna wat er gebeurt, zet er een komma achter en zeg wat de routine moet doen: "telkens wanneer een klant een bug meldt, controleer GitHub op bestaande meldingen en bereid een vervolgbericht voor". Voeg een voorwaarde toe met "alleen als": "telkens wanneer er een factuur binnenkomt, alleen als het bedrag hoger is dan 1.000, voeg hem toe aan mijn spreadsheet".

De test is een **Testen op basis van geschiedenis**: je ziet welke berichten van de afgelopen 14 dagen de routine zouden hebben gestart. Er wordt niets uitgevoerd. In een drukke inbox controleert de routine de meest recente paar honderd berichten en geeft hij aan tot hoever terug dat was. Als je berichten pas later beginnen, bijvoorbeeld omdat je een mailbox net hebt gekoppeld, geeft hij aan waar ze beginnen. Met **Testen op basis van geschiedenis** op de kaart kun je de test opnieuw uitvoeren. Op de kaart staat **Wanneer** en wat er gebeurt, in plaats van een ritme.

Met **Probeer het met het nieuwste bericht** wordt de routine echt uitgevoerd voor het nieuwste gevonden bericht. Je ziet het resultaat, wat de routine heeft gelezen en wat hij heeft overgeslagen. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** wordt een ander bericht gebruikt.

Als je op deze manier een skill wilt uitvoeren, kies je **Uitvoeren wanneer…** bij de skill onder Leren > Skills. Op de kaart staat de naam van de skill.

De routine bekijkt mails en chats, tenzij je woorden een dienst noemen ("op Slack", "via e-mail") of meetings ("een uitnodiging voor een meeting"). Noem een adres of domein ("iedereen bij acme.com") om alleen die berichten te volgen. Noem een bedrijf, Werk of Persoonlijk om binnen dat gebied te blijven.

De routine bekijkt alleen berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, wat een nieuw gekoppeld account de eerste keer binnenhaalt, je eigen berichten of iets wat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft in het gebied van de berichten die de routine hebben gestart: hij leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten komen, net als bij elke routine, als to-do voor je klaar te staan.

Eerst voert de routine eenvoudige controles uit: het soort bericht, wie het heeft gestuurd en het gebied. Alleen wanneer je woorden beoordeeld moeten worden, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in groepen en met een daglimiet, zodat het goedkoop blijft.

Berichten in één gesprek starten één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start 12 uur lang geen nieuwe. Een direct bericht op Slack telt als één gesprek; bij een kanaal wordt gekeken naar de threads. Een nieuw antwoord van een klant in een Intercom-gesprek telt als een nieuw bericht, en het kleine model leest dat antwoord. Berichten die binnenkomen terwijl een uitvoering nog wacht, worden meegenomen.

Op de kaart staat hoeveel uitvoeringen de routine per dag mag starten: maximaal 50, tenzij je een ander aantal kiest. Bij **Wanneer wijzigen** kun je Runs per dag instellen op 20, 50, 100 of Geen limiet. Als de daglimiet is bereikt, staat er op de kaart 'Vandaag gepauzeerd' en zie je hoeveel berichten zijn overgeslagen. Als je de limiet verhoogt, wordt de routine meteen weer gestart.

Ook met Geen limiet gelden de daglimiet voor berichten die het kleine model controleert en je gebruiksbudget. Daarnaast geldt voor elke routine een eigen dagelijks gebruiksbudget. Als dat op is, wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** wissel je tussen een ritme en woorden als "telkens wanneer ...". Met **Pauzeren** stopt de routine met kijken. Na **Hervatten** gaat hij verder met nieuwe berichten die binnenkomen.

## Sjablonen

Onder **Sjablonen** onderaan Routines kun je met **Toevoegen** een kant-en-klare routine inschakelen. Hij wordt meteen één keer uitgevoerd en daarna elke ochtend om 7:30. Spam opruimen gebeurt elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen en Ontdekkingen één keer per week, en Abonnementen en proefperiodes één keer per maand. Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** kun je die woorden of de naam wijzigen.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer in een week, van minstens 5 afzenders), staat er boven je to-do's een regel met het aantal nieuwsbrieven en wat de routine zou doen. Je kunt kiezen voor **Aanzetten** of **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als er in een week 5 of meer mails handmatig naar spam zijn verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen**. Met **Nee, bedankt** wordt de routine niet meer aangeboden. Een sjabloon dat je eerder hebt gehad, wordt nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** krijg je één to-do per gebied (werk en persoonlijk) met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je kiezen voor **Houden** of **Afmelden**. Afmelden gebruikt de eenkliklink van de mailinglijst of, als versturen is ingeschakeld, een afmeldmail vanaf jouw adres. Anders meldt The Machine zich af via de pagina van de mailinglijst in zijn eigen browser. Een login, captcha of keuze op die pagina moet je zelf afhandelen. Bij het bericht staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do's meer van een mailinglijst, maar wel de mails blijven ontvangen? Zeg dan in de chat van een van die mails: "Voor deze lijst hoeft niets een to-do te worden".

Bonnen, bestellingen en betaalmeldingen worden overgeslagen. Mails via een groepsadres, zoals een Google Group, worden vermeld onder de naam van de schrijver. Je wordt nooit afgemeld voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er bij de mail **Zelf afmelden**.

Met **Spam opruimen** krijg je één to-do per gebied met mails van onbekende afzenders die op spam lijken. Bij elke mail kun je kiezen voor **Spam** of **Geen spam**. Outlook verplaatst spam naar Ongewenst en Gmail markeert de mail als spam. De routine controleert elk uur, dus spam staat er meestal al voordat je erbij kunt. Nieuwe spam komt bij dezelfde to-do zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan spam niet worden verplaatst. Daar geeft **Spam** een link om de mail in Gmail te markeren, en onthoudt The Machine de afzender als spam. Als er geen e-mailaccount is gekoppeld, staat er in het sjabloon **Mail koppelen** in plaats van **Toevoegen**.

Onbekend betekent dat je nooit met die afzender hebt gemaild. Een "Re:" telt alleen als gesprek in een thread waarin jij hebt geschreven. Mails via een groepsadres, zoals een Google Group, tellen mee onder de naam van de schrijver, nooit onder de groep.

Je krijgt in die mailbox geen vraag meer over een afzender waarvoor je **Geen spam** hebt gekozen. Komt een afzender die je als spam hebt gemarkeerd, op de to-do of in je mailbox, opnieuw door in die mailbox, dan staat hij op de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** al geselecteerd. Met één tik bevestig je dat.

Met **Spam** wordt alleen die e-mail verplaatst, nooit de rest van het gesprek. Mails via een groep of mailinglijst worden elke keer opnieuw beoordeeld. Mails die je zelf naar spam hebt verplaatst, helpen ook om vergelijkbare mails te herkennen.

Er verandert niets totdat je de keuze op de to-do bevestigt of ja zegt in [Praten](talk-live.md). Tik op een afzender om eerst de e-mail te lezen: hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen laden. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat je de mail hebt geopend.

Over afzenders waarover je een keuze hebt gemaakt, krijg je geen nieuwe vraag. Op een dag zonder nieuwsbrieven of spam wordt er geen to-do aangemaakt. Deze to-do's sturen nooit een melding.

Als je een keuze hebt gemaakt voor elke afzender, geeft de to-do aan dat hij klaar is en staat **Als gedaan markeren** erop.

Met **Dagelijks overzicht** krijg je één keer per dag één to-do met de paar nieuwsbriefartikelen die je tijd waard zijn. Bij elk artikel staat in één regel waarom het voor jou belangrijk is. Tik erop om de e-mail te lezen of gebruik **Openen in je mail**. Het gaat alleen om nieuwsbrieven, nooit om mails van mensen, ontvangstbewijzen of afzenders waarvan je je hebt afgemeld. Ook mails die je al hebt gelezen worden overgeslagen. Is er niets bijzonders, dan wordt er geen to-do aangemaakt.

De routine leert waar je in geïnteresseerd bent op basis van wat je opent, een ster geeft of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk artikel. De onderwerpen waarop de routine selecteert, staan op de kaart van de routine onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg er zelf een toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht. Er wordt nooit een melding verstuurd.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Hij stelt je AI er één korte vraag over, met een daglimiet, zodat het goedkoop blijft. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden wijzigt, werkt de routine zoals elke andere routine op basis van jouw woorden.

Met **Verjaardagen** krijg je een to-do voor elk nauw contact dat vandaag jarig is: mensen aan wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elke verjaardag staat een korte felicitatie klaar in de taal van die persoon, opgesteld op de plek waar je gewoonlijk met hem praat, zoals zijn WhatsApp-chat of je e-mailthread. Het bericht wordt pas verstuurd als jij dat doet. Op een dag zonder verjaardagen wordt er geen to-do aangemaakt.

Verjaardagen komen uit je agenda's (de verjaardagsevenementen en verjaardagsagenda van Google, die elke ochtend worden gelezen, ook als ze niet zijn gesynchroniseerd, en de verjaardagsagenda van Outlook), je Google-contacten op een zelf gehoste Machine en een datumveld met de naam Birthday bij een persoon in de Graph. Als er nergens verjaardagen staan, meldt het resultaat **Nog geen verjaardagsgegevens** en hoe je die kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen is ingeschakeld, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de naam en verjaardag van elke vriend. Je ziet hoeveel verjaardagen er zijn gevonden en wie overeenkomt met mensen in je Graph op basis van voor- en achternaam. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de verjaardagen bewaard, op de pagina van elke persoon. Het gaat om de verjaardag en, voor iemand die nog geen foto heeft, de profielfoto van Facebook. Een verjaardag of foto die je daar instelt, blijft staan. Een bestaande foto wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de gegevens niet vanzelf opnieuw. Dat doe je met **Opnieuw importeren** op de to-do. De browser moet bij Facebook zijn ingelogd. Is dat niet zo, tik dan op **Inloggen bij Facebook** op de to-do en log daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niemand in je Graph kent, worden geteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Voor elk contact worden de naam en verjaardag toegevoegd. Ze worden nooit gedeeld met een Werk-Fleet. Een naam die al voorkomt in je Graph of van iemand die je definitief hebt verwijderd, wordt overgeslagen. Je krijgt alleen verjaardagsherinneringen voor mensen aan wie je schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die mensen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

Met **Abonnementen en proefperiodes** worden je ontvangstbewijzen, facturen en verlengingsberichten één keer per maand gelezen. Je abonnementen komen in één to-do te staan, met de prijs, de volgende afschrijfdatum en een melding als een proefperiode afloopt of een prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do aangemaakt.

Kies **Houden** of **Opzeggen** voor elk abonnement. Over een abonnement dat je houdt, krijg je geen nieuwe vraag, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzegpagina of een concept waarin je vraagt om opzegging. Het wordt pas verstuurd als jij dat doet. Tussen de maandelijkse controles kijkt de routine elke dag of een proefperiode of verlenging binnen 7 dagen wordt afgeschreven. Dan wordt er een to-do aangemaakt.

Wil je dat de routine iets op de website doet, zoals overstappen naar een gratis abonnement? Vraag dat in de chat van de to-do. Dat geldt als jouw toestemming: The Machine doet het in zijn browser. Alles wat verder gaat dan je hebt gevraagd, wacht op jouw bevestiging. Zie [Doe het](do-it.md).

Met **Contact houden** krijg je af en toe een herinnering om contact op te nemen met iemand die je dierbaar is, maar alleen als daar een goede reden voor is. Kies op de kaart een persoon uit een korte lijst met mensen met wie je zelf al maandenlang over en weer schrijft. Tik op **Iemand anders** om op naam of adres iemand anders in je Graph te zoeken. Met Enter voeg je de bovenste overeenkomst toe; met Esc sluit je de lijst. Werkcontacten en collega's staan er niet bij. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je iemand veel langer dan gewoonlijk niet hebt gesproken en er iets specifieks is om te zeggen: nieuws dat die persoon heeft gedeeld, ook uit het overzicht op zijn pagina, een belofte die nog openstaat of een bericht dat je nooit hebt beantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt vlak na die datum opnieuw bekeken, samen met de nieuwste berichten. Je krijgt één to-do met de reden en een kort bericht in de taal van die persoon, opgesteld op de plek waar je gewoonlijk praat. Het wordt pas verstuurd als jij dat doet. Is er niets om te zeggen, dan wordt er geen to-do aangemaakt.

De routine stuurt maximaal twee herinneringen per week, maximaal één per persoon per maand en niets naar iemand met wie je onlangs hebt gesproken. Met **Niet nodig** bij een herinnering wordt langer gewacht voordat je weer een herinnering over die persoon krijgt. Elke keer wordt die periode langer.

De routine stuurt nooit een melding en blijft Persoonlijk: hij wordt nooit gedeeld met een Werk-Fleet, is nooit gebaseerd op werk (wat je Werk-accounts hebben ontvangen, of een belofte of feit over werk) en wordt opgesteld in een gesprek buiten het werk als je dat hebt.

Met **Tweedehandsvondsten** volg je een zoekopdracht op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt filters in je eigen woorden toevoegen, bijvoorbeeld “onder de 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een aparte routine. Voeg de routine dus opnieuw toe voor je volgende zoekopdracht.

Elke 3 uur opent The Machine de zoekopdracht in zijn eigen browser en zoekt hij naar advertenties die hij nog niet eerder heeft gezien. Prijs, afstand en uitgesloten woorden worden eerst gecontroleerd met gewone code.

Elke nieuwe advertentie die aan de voorwaarden voldoet, wordt geopend. Je AI beoordeelt de staat op basis van de foto en beschrijving, en de verkoper op basis van recensies, beoordeling en accountleeftijd. De goede advertenties komen in één to-do te staan, elk met een foto, titel, prijs en oordeel van één regel. Tik op een advertentie om hem in de browser van The Machine te openen.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding, omdat goede aanbiedingen snel weg kunnen zijn. Markeer de to-do als gedaan en de volgende vondst komt in een nieuwe to-do. Als een uitvoering niets goeds vindt, verandert er niets.

De routine blijft netjes en goedkoop: per uitvoering wordt de zoekopdracht één keer gelezen. Er worden per uitvoering maximaal 6 advertenties geopend, met een pauze ertussen, en per dag worden maximaal 40 advertenties gecontroleerd voor al je zoekopdrachten samen. Elke controle is één korte vraag aan je AI met één foto. De eerste uitvoering controleert de nieuwste advertenties en markeert de rest als gezien, zodat latere uitvoeringen alleen nieuwe advertenties opleveren.

Als de site je vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat op een to-do met **Openen** om de pagina in de browser van The Machine te bekijken. Log daar zelf in of voer de controle zelf uit. Bij de volgende uitvoering wordt de pagina opnieuw gelezen. The Machine logt nooit voor je in, lost nooit een controle voor je op en neemt nooit contact op met een verkoper, biedt nooit en koopt nooit iets.

Met **Zoekopdracht wijzigen** op de kaart van de routine kun je een nieuw adres of nieuwe filters opgeven. Met **Wanneer wijzigen** kies je een ander ritme, zoals "elke 6 uur".

Met **Nabestellingen** worden de orderbevestigingen van webwinkels in je mail gelezen. De routine merkt op welke producten je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je waarschijnlijk weer bijna toe bent aan een product, wordt er een to-do aangemaakt met het product, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** wordt [de checkout van de winkel](shop.md) geopend met hetzelfde product en dezelfde hoeveelheid, als The Machine de overeenkomst kan controleren. Lukt dat niet, dan wordt de productpagina geopend. Controleer je bestelling en betaal op de pagina van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde product met een vast interval nodig. Een eenmalige aankoop of een afwijkend interval levert dus geen to-do op. Voorlopig leest de routine winkels die op Shopify draaien. Je AI leest alleen nieuwe bestelberichten van die winkels, met één korte vraag per uitvoering. Deze to-do's sturen nooit een melding. Als je het product opnieuw bestelt, wordt de openstaande to-do gesloten.

Met **Verbanden leggen** worden je recente threads één keer per week naast elkaar gelegd. De routine zoekt naar werk dat alleen zichtbaar wordt als afzonderlijke threads samen worden bekeken. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een reservering.

Er worden maximaal vier to-do's per week aangemaakt. Bij elke to-do staan de berichten waarop het verband is gebaseerd, met een concept of plan dat klaarstaat. Werk en Persoonlijk worden nooit gecombineerd. Bij een zwak verband, een datum die al voorbij is of iets wat al in een to-do staat, wordt geen to-do aangemaakt. Threads die al eens zijn gecombineerd, worden niet opnieuw gecombineerd. Als er een week niets duidelijks is, staat er **Niets nieuws**.

Elke thread wordt één keer gelezen en daarna alleen opnieuw als er een nieuw bericht binnenkomt. Zo kost een week maar een paar korte vragen aan je AI. Met **Nu uitvoeren** wordt de routine meteen uitgevoerd. Met **Probeer het** in **Bewerken** zie je wat de routine zou maken, zonder dat er to-do's worden aangemaakt.

Met **Ontdekkingen** wordt er één keer per week op het web gezocht naar dingen die je aanpak kunnen veranderen: een subsidie of deadline die bij je werk past, een regel die van invloed is op een project of een beter hulpmiddel voor een probleem in je to-do's. De routine kijkt naar je projecten, to-do's die al dagen openstaan, wat hij over je heeft geleerd en je interesses voor het overzicht. Er wordt vaak niets gevonden. In dat geval wordt er geen to-do aangemaakt.

Werk en Persoonlijk worden apart bekeken. Elke vondst wordt een rustige to-do in het bijbehorende gebied, met een korte uitleg en links naar de bronnen. De routine zoekt niet twee keer per week naar hetzelfde en laat je dezelfde pagina nooit twee keer zien. Met **Niet nodig** en een reden stuur je de routine bij. Als er twee vondsten over hetzelfde onderwerp zijn, stopt hij met zoeken naar meer. Met **Doe het** bij een vondst wordt alleen informatie opgezocht en een concept gemaakt. Aanmelden of versturen gebeurt pas na jouw toestemming.

Zoekopdrachten bevatten alleen gewone Engelse woorden, woorden uit de onderwerpen van je overzicht en dit jaar of volgend jaar. Bijvoorbeeld: “small software firm innovation grant”. Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, nummers en adressen. Als je de woorden wijzigt, beïnvloedt dat waar de routine naar zoekt. De routine blijft echter werken met zijn eigen code, en de woorden veranderen nooit wat een zoekopdracht mag versturen.

Zoekopdrachten worden uitgevoerd via de webzoekfunctie die je Machine al heeft. Elke uitvoering heeft een limiet voor zoekopdrachten en AI-gebruik. Zodra die is bereikt, stopt de uitvoering.

Zolang een routine uit een sjabloon de woorden van dat sjabloon gebruikt, werkt hij met zijn eigen code en niet met je AI-abonnement. (Spam opruimen vermeldt eerst nieuwe mail van onbekende afzenders met code en stelt je AI pas één korte vraag als er zulke mail is. Contact houden stelt alleen vragen over de een of twee personen die de routine heeft uitgekozen.) Zodra je de woorden wijzigt, werkt de routine zoals elke andere routine op basis van jouw woorden.

Nieuwsbrieven opruimen en Spam opruimen leveren nog steeds dezelfde to-do op, met een keuze voor elke mail. Een aangepaste Verjaardagen-routine geeft het resultaat en maximaal één concept, niet één to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** zet je de oorspronkelijke woorden terug.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat nodig is, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Bij elk resultaat staat **Klaargezet**, **Niets nieuws** (met een reden) of **Lukte niet** (met een reden). Een uitvoering die eindigt zonder resultaat telt als mislukt, nooit als voltooid.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen, beantwoorden of plaatsen niets en veranderen niets. Ze openen pagina's die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende sites. Ze openen nooit een adres dat speciaal is gemaakt om informatie mee te versturen die ze hebben gelezen. Alleen een sjabloon verandert mail, en alleen wat je op de bijbehorende to-do bevestigt.

Als een routine eindigt met een bericht of post, voert hij alles tot die stap uit en laat hij het concept zien, bijvoorbeeld **Zou plaatsen op X:**. Na een echte uitvoering krijg je het als to-do om goed te keuren. Bij een test zie je het alleen.

De naam geeft aan waar het over gaat en waar het naartoe gaat. Met **Van je routine** eronder open je de routine. De knop noemt de stap, bijvoorbeeld **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine dat niet voor je kan doen, opent de knop daar de pagina waarop je het zelf kunt doen.

De to-do begint in het gebied van het account waarmee het bericht wordt verstuurd, bijvoorbeeld Werk voor het X-account van je bedrijf. De routine vraagt je dus nooit om de to-do te verplaatsen.

Een uitvoering kan je ingeschakelde [skills](skills.md) volgen die passen bij de taak van de routine. Alleen passende skills worden volledig gelezen. Het resultaat vermeldt ze onder **Gebruikt:**. Een skill laat een routine nooit iets versturen of veranderen.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte voorvertoning. Met **Meer tonen** of een tik op het resultaat open je het.

Elke uitvoering onthoudt het vorige resultaat, zodat de routine kan aangeven wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept maken voor informatie die elke keer op dezelfde manier wordt gelezen, zoals mails of wijzigingen in GitHub. Bij de volgende uitvoeringen wordt die informatie eerst met gewone code gelezen. De AI kiest daarna alleen wat belangrijk is en schrijft het uit, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de routine zelf de informatie en herstelt hij het recept. Je vindt het onder **Geavanceerd: scriptstappen** in het menu ⋯.

## Gemiste dagen

Als je Machine uitgeschakeld was of bezig was, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als er weinig gebruik over is in je AI-abonnement, net als al het werk op de achtergrond. Met **Nu uitvoeren** wordt de routine meteen gestart, vóór geplande uitvoeringen. Het resultaat staat op de kaart zodra het klaar is. Als een uitvoering vastloopt of die dag niet kan starten, staat er dat het niet is gelukt. De volgende uitvoering probeert het opnieuw.

## Een routine wijzigen of stoppen

Deze opties staan in het menu ⋯ van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Het tijdstip en de resultaten tot nu toe blijven hetzelfde. Met **Wanneer wijzigen** stel je een nieuw ritme in je eigen woorden in, zoals "elke doordeweekse dag om 8 uur". Bij beide opties kun je kiezen voor **Opslaan** of **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** wordt de nieuwe tekst één keer uitgevoerd en zie je het resultaat daar. De routine blijft ongewijzigd totdat je op **Opslaan** tikt.

Met **Pauzeren** worden de uitvoeringen gestopt totdat je op de kaart op **Hervatten** tikt. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Uitvoeringen die tijdens het pauzeren zijn gemist, worden daarna niet alsnog uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, ook als sommige zijn gepauzeerd. Stop een routine om er een toe te voegen.

Als je **Wijzigingen vragen** gebruikt op de to-do van een routine of iets in de chat van die routine schrijft, en je opmerking voor elke uitvoering bedoeld is, bijvoorbeeld "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Die optie staat op de to-do en in de chat onder het antwoord. Je ziet wat er in de tekst van de routine verandert. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** laat je hem ongewijzigd. Als een aanpassing alleen voor dat concept bedoeld is, wordt deze optie niet aangeboden.

## Geavanceerd: scriptstappen

Je hoeft geen script te schrijven: vertel in je eigen woorden wat een routine moet doen en je Machine bedenkt de rest.

Voor gevorderde gebruikers kan een routine ook eigen opdrachten uitvoeren op je Machine. Kies daarvoor **Geavanceerd: scriptstappen** in het menu ⋯. **Bewerken** toont de scriptstappen alleen als de routine er al heeft. Met **Gegevens ophalen** wordt eerst een opdracht uitgevoerd, in de map van die opdracht (of je thuismap als er geen map is opgegeven) en maximaal het ingestelde aantal seconden. Wat de opdracht uitvoert, wordt meegegeven aan de routine. Als er geen verdere instructies zijn, wordt die uitvoer het resultaat.

Met **Controle** wordt de uitvoer na de uitvoering als invoer gecontroleerd. Als de opdracht eindigt met een fout, toont de uitvoering **Lukte niet** met de melding van de controle. Als een opdracht voor Gegevens ophalen mislukt, wordt dat op dezelfde manier weergegeven.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: je kunt geen pipes of variabelen gebruiken. Scriptstappen zijn van jou en worden alleen ingesteld op je dashboard. Een test en **Probeer het** voeren ook de opdracht voor Gegevens ophalen uit en vermelden dat. Ze versturen en bewaren nog steeds niets. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Van je OpenClaw-taken

Als je eerder geplande taken hebt gemaakt in OpenClaw, leest je Machine die taken (hij verandert ze nooit) en biedt hij de taken die geschikt zijn als routines aan onder **Voorgesteld**. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je aanpassingen aan de taak blijven behouden. Wat de taak heeft verstuurd of geplaatst, wordt weggelaten. Een taak die een script heeft uitgevoerd of informatie heeft gelezen die door een scripttaak was verzameld, neemt dat mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er nooit meer naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, wordt in plaats daarvan aangeboden als terugkerende to-do onder To-do's.

Voordat je een suggestie toevoegt, kun je hem net als elke routine aanpassen met **Bewerken** en **Wanneer wijzigen** in het menu ⋯. Met **Opnieuw uitvoeren** wordt de taak nu uitgevoerd met de huidige woorden, zodat je nieuwere resultaten kunt zien, bijvoorbeeld na een rustig weekend. De routine leest alleen en wordt één keer per tik uitgevoerd. Het nieuwe resultaat vervangt het oude.

Er kunnen maximaal drie suggesties tegelijk klaarstaan. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem in OpenClaw weer aanzetten. Met **Houden** blijven beide actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je regelmatig doet en biedt dat aan als routine onder **Voorgesteld**, ook zonder OpenClaw. Hij let op:

- dezelfde opdracht drie keer of vaker achter elkaar, zoals "geef elke maandag een overzicht van de openstaande supporttickets";
- een mail die je volgens een vast ritme verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en update-mails die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je een voor een doorstuurt naar dezelfde persoon, zoals school- en clubmails naar je partner. Een wekelijks overzicht voor die persoon scheelt doorsturen;
- dezelfde terugkerende vraag die je beantwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Bij elke suggestie staat wat de routine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 mails in 3 weken doorgestuurd naar Sam". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk aan een teamoverzicht, een korte voorbereiding voor een wekelijks gesprek, een overzicht van support of development, een update over je cijfers of een overzicht van de nieuwsbrieven die je ontvangt.

De routine stelt alleen iets voor als het specifiek voor jou is en duidelijk nuttig is. Een nieuwsoverzicht bevat bijvoorbeeld alleen je eigen nieuwsbrieven, nooit een algemeen overzicht. Als niets geschikt is, wordt er geen suggestie gedaan.

De routine kijkt maximaal één keer per dag en voegt maximaal één nieuwe suggestie per week toe, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw getoond. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en Persoonlijk niet worden vermengd. Alles blijft op je Machine. Een to-do die je regelmatig afsluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelfstandig uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "betaal de huur op de eerste" en een routine voor "vertel me elke vrijdag welke deals zijn stilgevallen".
