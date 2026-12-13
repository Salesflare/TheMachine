---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en volgens een vast ritme doet, zoals elke maandag een overzicht van je openstaande deals. Hij leest alleen.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 536b45578efd6bea
---
## Een routine maken

Open **Routines** in de zijbalk en zeg in één regel wat hij moet doen en wanneer: "elke maandag om 9 uur, geef een overzicht van mijn openstaande deals" of "elke ochtend op werkdagen, geef een lijst van de mails waarop ik nog moet reageren". Klik daarna op **Toevoegen**.

Zonder tijdstip voert hij de routine om 8:00 uit. Hij gebruikt de klok van je Machine. De eerste keer geeft hij de routine een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd, zodat je ziet wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Daarna zorgt **Toevoegen** dat hij volgens het ingestelde ritme wordt uitgevoerd. Met **Wijzigen** probeer je andere woorden of een nieuwe naam. Met **Annuleren** verwijder je de routine.

## Sjablonen

Onder **Sjablonen** onderaan bij Routines zet je met **Toevoegen** een kant-en-klare routine aan. Hij wordt meteen één keer uitgevoerd en daarna elke ochtend om 7:30 (Spam opruimen elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen en Ontdekkingen één keer per week, Abonnementen en proefperiodes één keer per maand). Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** pas je de woorden of de naam aan.

Als je veel nieuwsbrieven krijgt en Nieuwsbrieven opruimen uitstaat (25 of meer in een week, van minstens 5 afzenders), staat er boven je to-do's een regel met hoeveel nieuwsbrieven je hebt gekregen en wat de routine zou doen, met **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier voorgesteld als er in een week 5 of meer mails handmatig naar spam zijn verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen** hier. Met **Nee, bedankt** geef je aan dat je hem niet opnieuw wilt zien. Een sjabloon dat je eerder al hebt gehad, wordt nooit opnieuw voorgesteld.

Met **Nieuwsbrieven opruimen** maakt de routine één to-do per gebied (werk en persoonlijk), met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je kiezen voor **Houden** of **Afmelden**. Met Afmelden gebruikt hij de link waarmee je je met één klik kunt afmelden, of de afmeldmail vanaf jouw adres als versturen is ingeschakeld. Anders meldt The Machine je af op de pagina van de mailinglijst, in zijn eigen browser. Een login, captcha of keuzes op die pagina zijn aan jou. Bij de regel staat waarom, met **Afmeldpagina openen**.

Wil je alleen voorkomen dat een lijst to-do's oplevert, maar wel de mails blijven ontvangen? Zeg dan in de chat van een van die mails: "Voor deze lijst hoef ik geen to-do's".

Ontvangstbewijzen, bestellingen en betaalmeldingen worden overgeslagen. Mails die via een groepsadres binnenkomen, zoals een Google Group, staan onder de naam van de afzender. Je wordt nooit afgemeld voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er bij de regel **Zelf afmelden**.

Met **Spam opruimen** maakt de routine één to-do per gebied met mails van onbekende afzenders die op spam lijken. Bij elke mail kun je kiezen voor **Spam** of **Geen spam**. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert het als spam. De routine controleert elk uur, dus spam staat er meestal al voordat je eraan toekomt. Zolang de to-do openstaat, worden nieuwe spammails eraan toegevoegd.

Gmail dat alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan geen mail naar spam verplaatsen. Daar geeft **Spam** een link om de mail in Gmail te markeren. The Machine onthoudt de afzender dan als spam. Als er geen mailaccount is gekoppeld, staat er bij het sjabloon **Mail koppelen** in plaats van **Toevoegen**.

Onbekend betekent dat je de afzender nooit zelf hebt gemaild. Een "Re:" telt alleen als gesprek in een thread waarin jij hebt geschreven. Mails die via een groepsadres binnenkomen, zoals een Google Group, tellen mee onder de naam van de afzender, nooit onder de groep.

Een afzender waarvoor je **Geen spam** hebt gekozen, wordt in die mailbox niet opnieuw gevraagd. Als een afzender die je op de to-do of in je mailbox als spam hebt gemarkeerd opnieuw in die mailbox terechtkomt, staat die in de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** al geselecteerd. Met één tik bevestig je dat.

Met **Spam** verplaats je alleen die mail, nooit de rest van het gesprek. Mails via een groep of mailinglijst worden elke keer opnieuw beoordeeld. Mails die je zelf naar spam hebt verplaatst, helpen de routine ook om vergelijkbare mails te herkennen.

Er verandert niets totdat je je keuze bevestigt op de to-do of ja zegt in [Praten](talk-live.md). Tik op een afzender om eerst de mail te lezen: hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen laden. Vanuit Spam opruimen worden afbeeldingen van internet niet geladen, zodat de afzender niet kan zien dat je de mail hebt geopend.

Er wordt niet opnieuw gevraagd naar afzenders waarover je al hebt beslist. Op een dag zonder nieuwsbrieven of spam wordt er geen to-do gemaakt. Deze to-do's sturen nooit een melding.

Zodra je voor elke afzender hebt gekozen, staat er op de to-do dat hij klaar is en verschijnt **Als gedaan markeren**.

Met **Dagelijks overzicht** selecteert de routine één keer per dag in één to-do de paar stukken uit nieuwsbrieven die je aandacht waard zijn. Bij elk stuk staat in één regel waarom het voor jou relevant is. Tik erop om de mail te lezen of gebruik **Openen in je mail**. Alleen nieuwsbrieven: nooit mails van mensen, ontvangstbewijzen of afzenders waarvoor je je hebt afgemeld, en ook nooit iets wat je al hebt gelezen. Als niets opvalt, wordt er geen to-do gemaakt.

De routine leert waar je interesse in hebt op basis van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk geselecteerd stuk. De onderwerpen waarop hij zoekt, staan op de kaart van de routine onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg zelf een onderwerp toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht en stuurt nooit een melding.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI één korte vraag erover, met een daglimiet om de kosten laag te houden. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden aanpast, wordt de routine uitgevoerd met jouw tekst, net als elke andere routine.

Met **Verjaardagen** maakt de routine een to-do voor elk belangrijk contact dat vandaag jarig is: mensen die je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elk contact staat een korte felicitatie klaar, opgesteld op de plek waar je meestal met die persoon praat, zoals hun WhatsApp-chat of jullie mailthread, in hun taal. De felicitatie wordt pas verstuurd als jij dat doet. Op een dag zonder verjaardagen wordt er geen to-do gemaakt.

Verjaardagen komen uit je agenda's (de verjaardagsevenementen en verjaardagsagenda van Google, die elke ochtend worden gelezen, ook als ze niet zijn gesynchroniseerd, en de verjaardagsagenda van Outlook), je Google-contacten op een zelfgehoste Machine en een datumveld met de naam Birthday van een persoon in de Graph. Als nergens een verjaardag staat, vermeldt het resultaat **Nog geen verjaardagsgegevens** en hoe je die kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen aanstaat, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de naam en verjaardag van elke vriend. Hij toont hoeveel verjaardagen hij heeft gevonden en wie er op basis van voor- en achternaam overeenkomt met mensen in je Graph. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden gegevens bewaard, op de pagina van elke persoon: de verjaardag en de Facebook-profielfoto van iemand die nog geen foto heeft. Een verjaardag of foto die je daar instelt, blijft behouden. Een foto die iemand al heeft, wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de pagina niet vanzelf opnieuw. Daarvoor gebruik je **Opnieuw importeren** op de to-do. In de browser moet je zijn ingelogd bij Facebook. Als dat niet zo is, tik je op de to-do op **Inloggen bij Facebook** en log je daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niemand in je Graph heeft, worden geteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook na Opslaan. Elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Namen die al bij iemand in je Graph horen, of van iemand die je permanent hebt verwijderd, worden overgeslagen. Je krijgt alleen verjaardagsherinneringen voor mensen die je zelf schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die mensen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

Met **Abonnementen en proefperiodes** leest de routine één keer per maand je ontvangstbewijzen, facturen en verlengingsberichten. Je abonnementen komen in één to-do te staan, met de kosten, de volgende afschrijving en een melding wanneer een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies voor elk abonnement **Houden** of **Opzeggen**. Naar een abonnement dat je behoudt, wordt niet opnieuw gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de pagina waarop je kunt opzeggen, of een concept waarin je vraagt om het abonnement op te zeggen. Dat wordt pas verstuurd als jij dat doet. Tussen uitvoeringen controleert de routine dagelijks of er binnen 7 dagen een proefperiode afloopt of een verlenging wordt afgeschreven. Als dat zo is, maakt hij een to-do.

Wil je dat de routine iets op hun website uitvoert, zoals overstappen naar een gratis abonnement? Vraag dat in de chat van de to-do. Je verzoek geldt als toestemming: The Machine voert het uit in zijn browser. Voor alles wat verder gaat dan je hebt gevraagd, wacht hij op je bevestiging. Zie [Doe het](do-it.md).

Met **Contact houden** krijg je af en toe een herinnering om contact op te nemen met iemand die je na aan het hart ligt, maar alleen als daar echt een reden voor is. Kies op de kaart uit een korte lijst met mensen met wie je zelf al maanden over en weer schrijft, of tik op **Iemand anders** om op naam of adres iemand anders in je Graph te zoeken. Met Enter voeg je de bovenste match toe. Met Esc sluit je de zoekopdracht. Werkcontacten en collega's worden hier niet getoond. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je veel langer dan gewoonlijk niet met iemand hebt gepraat en er iets specifieks is om over te praten: nieuws dat die persoon heeft gedeeld, ook uit het overzicht op hun pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt net na die datum opnieuw bekeken, samen met de nieuwste berichten. Er komt één to-do met de reden en een kort bericht, opgesteld op de plek waar je meestal met die persoon praat, in hun taal. Het bericht wordt pas verstuurd als jij dat doet. Als er niets te zeggen is, wordt er geen to-do gemaakt.

De routine stuurt hooguit twee herinneringen per week en één per persoon per maand. Je krijgt er geen als je pas nog met iemand hebt gepraat. Met **Niet nodig** bij een herinnering wacht de routine langer voordat hij je weer aan die persoon herinnert. Elke keer wordt die periode langer.

De routine stuurt nooit een melding en blijft persoonlijk: hij wordt nooit gedeeld met een Werk-Fleet, gebruikt nooit werk als basis (wat bij je Werk-accounts is binnengekomen, of een belofte of feit over werk) en stelt een bericht op in een gesprek buiten het werk als dat er is.

Met **Tweedehandsvondsten** volgt de routine een zoekopdracht op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek op de site met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Voeg desgewenst filters toe in je eigen woorden, zoals "onder 300, binnen 30 km, geen ‘voor onderdelen’". Elke zoekopdracht is een eigen routine. Voeg de routine dus opnieuw toe voor je volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. Prijs, afstand en woorden die je hebt uitgesloten, worden eerst met eenvoudige code gecontroleerd.

Elke nieuwe advertentie die aan de filters voldoet, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving, en de verkoper aan de hand van reviews, beoordeling en accountleeftijd. De beste advertenties komen in één to-do, elk met een foto, titel, prijs en oordeel in één regel. Tik op een advertentie om die te openen in de browser van The Machine.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding, omdat goede aanbiedingen snel weg zijn. Markeer de to-do als gedaan en de volgende vondst komt in een nieuwe. Als een uitvoering niets goeds vindt, verandert er niets.

De routine blijft zorgvuldig en goedkoop: één keer zoeken per uitvoering, hooguit 6 advertenties openen per uitvoering met een pauze ertussen en hooguit 40 advertenties per dag controleren voor al je zoekopdrachten samen. Elke controle is één korte vraag aan je AI met één foto. De eerste uitvoering controleert de nieuwste advertenties en markeert de rest als gezien. Latere uitvoeringen tonen dus alleen nieuwe advertenties.

Als de site vraagt om in te loggen, een robotcontrole toont of het lezen tegenhoudt, staat dat op een to-do, met **Openen** om de site in de browser van The Machine te bekijken. Log daar zelf in of voer zelf de controle uit. Bij de volgende uitvoering probeert de routine de site opnieuw te lezen. The Machine logt nooit voor je in, lost nooit een controle voor je op en neemt nooit contact op met een verkoper, doet geen bod en koopt niets.

Met **Zoekopdracht wijzigen** op de kaart van de routine stel je een nieuw adres of nieuwe filters in. Met **Wanneer wijzigen** stel je een ander ritme in, zoals "elke 6 uur".

Met **Nabestellingen** leest de routine bevestigingen van online bestellingen in je mail. Zo ontdekt hij wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Wanneer je iets waarschijnlijk weer nodig hebt, maakt hij een to-do met het product, de winkel, de laatste prijs en de datum waarop je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** opent de routine [de betaalpagina van de winkel](shop.md) met hetzelfde product en dezelfde hoeveelheid, als The Machine een overeenkomst kan bevestigen. Zo niet, dan opent hij de productpagina. Controleer je bestelling en betaal op de pagina van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde product met een vast ritme nodig. Een eenmalige aankoop of een ongebruikelijk lange tussenpoos levert dus geen to-do op. Voorlopig leest de routine winkels die Shopify gebruiken. Je AI leest alleen nieuwe bestelbevestigingen van die winkels, met één korte vraag per uitvoering. Deze to-do's sturen nooit een melding. Als je het product opnieuw bestelt, wordt de openstaande to-do gesloten.

Met **Verbanden leggen** leest de routine één keer per week recente threads naast elkaar. Hij zoekt naar werk dat alleen opvalt als je verschillende threads met elkaar combineert. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een boeking.

De routine maakt hooguit vier to-do's per week, elk met de berichten die hij met elkaar in verband brengt en een concept of plan dat klaarstaat. Werk en persoonlijk worden nooit gecombineerd. Bij een zwak verband, een datum die al voorbij is of iets wat al in een to-do staat, wordt er geen to-do gemaakt. Threads die hij al eens heeft gecombineerd, combineert hij niet opnieuw. Als er in een week niets duidelijks is, staat er **Niets nieuws**.

De routine leest elke thread één keer en leest hem alleen opnieuw als er een nieuw bericht binnenkomt. Daardoor kost een week je AI maar een paar korte vragen. Met **Nu uitvoeren** start je de routine meteen. Met **Probeer het** in **Bewerken** zie je wat hij zou maken, zonder dat er to-do's worden gemaakt.

Met **Ontdekkingen** zoekt de routine één keer per week op internet naar dingen die je aanpak kunnen veranderen: een subsidie of deadline die bij je werk past, een regel die gevolgen heeft voor een project of een beter hulpmiddel voor een probleem in je to-do's. De routine gebruikt je projecten, to-do's die al dagen openstaan, wat hij over je heeft geleerd en je interesses voor het overzicht. Het is heel normaal dat hij niets vindt. Dan wordt er geen to-do gemaakt.

Werk en persoonlijk worden apart bekeken. Elke vondst wordt een rustige to-do in het betreffende gebied, met een korte uitleg en links naar de bronnen. De routine zoekt niet twee keer per week naar hetzelfde en toont je niet twee keer dezelfde pagina. Met **Niet nodig** en een reden stuur je de routine bij. Als je twee keer iets over hetzelfde onderwerp aangeeft, stopt hij met dat onderwerp. Met **Doe het** bij een vondst wordt er alleen iets opgezocht en een concept gemaakt. Aanmelden of iets versturen gebeurt pas na jouw toestemming.

Bij een zoekopdracht worden alleen gewone Engelse woorden verstuurd, woorden uit je overzichtsonderwerpen en dit jaar of volgend jaar, bijvoorbeeld "subsidie voor innovatie van kleine softwarebedrijven". Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, getallen en adressen. Als je de woorden aanpast, verandert waar de routine naar zoekt. De routine blijft wel zijn eigen code gebruiken. De aangepaste woorden veranderen nooit welke gegevens een zoekopdracht mag versturen.

Zoekopdrachten lopen via de zoekfunctie op internet die je Machine al gebruikt. Elke uitvoering heeft een limiet voor zoekopdrachten en AI-gebruik. De routine stopt zodra hij die limiet bereikt.

Zolang de routine van een sjabloon de woorden van dat sjabloon gebruikt, draait hij op zijn eigen code en niet op je AI-abonnement. (Spam opruimen toont eerst met code nieuwe mails van onbekende afzenders en stelt je AI alleen één korte vraag als dat nodig is. Contact houden vraagt alleen naar de één of twee mensen die de routine heeft geselecteerd.) Een nieuwe naam verandert dat niet. Zodra je de woorden aanpast, wordt de routine uitgevoerd met jouw tekst, net als elke andere routine.

Nieuwsbrieven opruimen en Spam opruimen blijven dezelfde to-do maken, met een keuze voor elke mail. Een aangepaste Verjaardagen toont het resultaat en hooguit één concept, niet een to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** zet je de oorspronkelijke woorden terug.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Elk resultaat heeft de status **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die eindigt zonder resultaat telt als mislukt, nooit als afgerond.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen, beantwoorden en plaatsen niets en veranderen niets. Ze openen pagina's die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone pagina-adressen en bekende sites. Ze openen nooit een adres dat is verzonnen om de gelezen informatie mee te sturen. Alleen een sjabloon kan mail aanpassen, en alleen wat je bevestigt op de bijbehorende to-do.

Als een routine een bericht of post moet maken, doet hij alles tot aan die stap en toont hij het concept, bijvoorbeeld **Zou plaatsen op X:**. Na een echte uitvoering krijg je het als to-do om goed te keuren. Bij een test wordt het alleen getoond.

De naam vermeldt waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. Op de knop staat wat de volgende stap is, zoals **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waarop je dat zelf kunt doen.

De to-do begint in het gebied van het account waarmee het bericht wordt verstuurd, zoals Werk voor het X-account van je bedrijf. Je hoeft de to-do dus nooit naar een ander gebied te verplaatsen.

Een uitvoering kan de [skills](skills.md) volgen die aanstaan. De routine kiest die op basis van wat hij doet en leest alleen skills die van toepassing zijn volledig. De resultaten vermelden ze onder **Gebruikt:**. Een skill zorgt er nooit voor dat een routine iets verstuurt of verandert.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte voorvertoning. Met **Meer tonen** of door op het resultaat te tikken, open je het.

Elke uitvoering kent het vorige resultaat en kan dus aangeven wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept maken voor leeswerk dat elke keer hetzelfde is, zoals welke mails of GitHub-wijzigingen hij moet bekijken. Bij de volgende uitvoeringen wordt die informatie eerst met gewone code gelezen. Daarna selecteert de AI alleen wat relevant is en schrijft hij het resultaat, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de routine de informatie zelf en herstelt hij het recept. Je vindt het onder **Geavanceerd: scriptstappen** in het menu ⋯.

## Gemiste dagen

Als je Machine uit stond of bezig was, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste uitvoering wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als er weinig gebruiksruimte over is in je AI-abonnement, net als al het werk op de achtergrond. Met **Nu uitvoeren** start je de routine meteen, vóór geplande uitvoeringen. Het resultaat verschijnt op de kaart zodra het klaar is. Als een uitvoering vastloopt of die dag niet kan starten, wordt weergegeven dat het niet is gelukt. Bij de volgende uitvoering probeert de routine het opnieuw.

## Wijzigen of stoppen

Je vindt deze opties in het menu ⋯ van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Het tijdstip en de resultaten tot dan toe blijven behouden. Met **Wanneer wijzigen** stel je een nieuw ritme in, in je eigen woorden, zoals "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** voer je de nieuwe woorden één keer uit en bekijk je het resultaat. De routine blijft hetzelfde totdat je op **Opslaan** tikt.

Met **Pauzeren** stopt de routine totdat je op de kaart **Hervatten** kiest. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Gemiste uitvoeringen worden niet ingehaald. Met **Stoppen** beëindig je een routine definitief.

Er passen maximaal 20 routines in, inclusief gepauzeerde routines. Stop een routine om er een toe te voegen.

Als je op de to-do van een routine **Wijzigingen vragen** gebruikt of iets in de chat schrijft dat voor elke uitvoering geldt, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan, op de to-do en in de chat onder het antwoord. Je ziet wat er in de woorden van de routine verandert. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** behoud je de huidige routine. Als je alleen het concept wilt aanpassen, krijg je deze optie niet.

## Geavanceerd: scriptstappen

Een script is niet nodig. Beschrijf in je eigen woorden wat een routine moet doen. Je Machine bedenkt de rest.

Gevorderde gebruikers kunnen een routine ook eigen opdrachten laten uitvoeren op hun Machine. Kies daarvoor in het menu ⋯ **Geavanceerd: scriptstappen**. **Bewerken** toont de stappen alleen als er al stappen zijn. Met **Gegevens ophalen** voer je eerst een opdracht uit, in de bijbehorende map (je thuismap als die leeg is), voor maximaal het ingestelde aantal seconden. Wat de opdracht uitvoert, wordt aan de routine doorgegeven. Zonder verdere instructies is die uitvoer het resultaat.

Met **Controle** wordt de uitvoer na de uitvoering als invoer gecontroleerd. Als de opdracht eindigt met een fout, toont de uitvoering **Lukte niet** met de melding van de controle. Als een opdracht voor Gegevens ophalen mislukt, wordt dat op dezelfde manier weergegeven.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: geen pipes of variabelen. Scriptstappen zijn van jou en worden alleen op je dashboard ingesteld. Bij een testuitvoering en met **Probeer het** wordt ook Gegevens ophalen uitgevoerd. Dat wordt vermeld, maar er wordt nog steeds niets verstuurd of bewaard. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Vanuit je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine die in (hij verandert ze nooit) en stelt hij de taken die geschikt zijn voor als routines onder **Voorgesteld**. Elke taak is één keer uitgevoerd, dus je ziet een echt resultaat.

Je Machine behoudt je aanpassingen aan de taak en laat weg wat de taak heeft verstuurd of geplaatst. Als een taak een script heeft uitgevoerd of informatie heeft gelezen die door een scripttaak is verzameld, neemt hij die mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er nooit meer naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, wordt op To-do's aangeboden als een terugkerende to-do.

Voordat je een suggestie toevoegt, kun je met **Bewerken** en **Wanneer wijzigen** in het menu ⋯ de suggestie aanpassen, net als elke andere routine. Met **Opnieuw uitvoeren** voer je de taak nu uit met de huidige woorden, zodat je nieuwere resultaten ziet, bijvoorbeeld na een rustig weekend. De taak leest alleen en wordt één keer per tik uitgevoerd. Het nieuwe resultaat vervangt het oude.

Er kunnen maximaal drie suggesties tegelijk klaarstaan. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De taak wordt pas uitgezet als je op **Uitzetten** tikt. Je kunt hem weer aanzetten in OpenClaw. Met **Houden** blijven beide actief.

## Op basis van wat je doet

Je Machine merkt ook terugkerend werk op en stelt dat voor als routine onder **Voorgesteld**, ook als je OpenClaw niet gebruikt. Hij let op:

- dezelfde vraag, minstens drie keer achter elkaar, zoals "geef elke maandag een overzicht van de openstaande supporttickets";
- een mail die je regelmatig verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en updates die elke week terugkomen;
- een druk Slack-kanaal waar anderen elke week in schrijven;
- mails die je één voor één doorstuurt naar dezelfde persoon, zoals school- en clubmails naar je partner. Een wekelijks overzicht bespaart je het doorsturen;
- dezelfde vraag die je regelmatig beantwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Bij elke suggestie staat wat de routine heeft opgemerkt, zoals "4 keer achter elkaar gevraagd" of "6 mails naar Sam doorgestuurd in 3 weken". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk aan een samenvatting voor je team, een briefing voor een wekelijks gesprek, een overzicht van support of development, een momentopname van je cijfers of een overzicht van je nieuwsbrieven.

Je krijgt alleen suggesties die specifiek voor jou en duidelijk nuttig zijn: een nieuwsoverzicht bevat alleen je eigen nieuwsbrieven, nooit algemene nieuwsberichten. Als er niets bij past, krijg je geen suggestie.

De routine kijkt hooguit één keer per dag en toont hooguit één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw getoond. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en persoonlijk gescheiden blijven. Alles blijft op je Machine. Een to-do die je regelmatig afsluit, wordt aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelfstandig uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "de huur betalen op de eerste van de maand" en een routine voor "vertel me elke vrijdag welke deals al een tijd stil liggen".
