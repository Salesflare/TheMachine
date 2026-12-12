---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en volgens een vast ritme doet, zoals elke maandag een overzicht van je openstaande deals. Je Machine leest alleen.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities
translated: 87fe1cee596fb9c3
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur een overzicht van mijn openstaande deals" of "elke doordeweekse ochtend de mails opsommen waarop ik nog moet antwoorden". Tik daarna op **Toevoegen**.

Zonder tijdstip wordt de routine om 8:00 uitgevoerd. De tijd is gebaseerd op de klok van je Machine. De eerste keer krijgt de routine een korte naam.

Met **Toevoegen** wordt eerst een testrun uitgevoerd, zodat je ziet wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** laat je de routine daarna volgens het ingestelde ritme lopen. Met **Wijzigen** probeer je andere woorden of een nieuwe naam. Met **Annuleren** verwijder je de routine.

## Sjablonen

Met **Toevoegen** onder **Sjablonen**, onderaan bij Routines, zet je een kant-en-klare routine aan. Hij wordt meteen één keer uitgevoerd en daarna elke ochtend om 7:30 (Spam opruimen elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen één keer per week, Abonnementen en proefperiodes één keer per maand). Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** kun je die woorden of de naam aanpassen.

Als je veel nieuwsbrieven ontvangt en Nieuwsbrieven opruimen uitstaat (25 of meer in een week, van minstens 5 afzenders), staat er boven je to-do's hoeveel je er hebt gekregen en wat de routine zou doen. Je ziet de opties **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier voorgesteld als er in een week minstens 5 mails handmatig naar spam zijn verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen** hierboven. Kies je **Nee, bedankt**, dan wordt deze routine niet opnieuw voorgesteld. Een sjabloon dat je eerder hebt gehad, wordt nooit opnieuw voorgesteld.

Met **Nieuwsbrieven opruimen** wordt één to-do per gebied gemaakt (werk en privé) met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je **Houden** of **Afmelden** kiezen. Afmelden gebeurt via de eenkliklink van de mailinglijst of, als versturen is ingeschakeld, via een afmeldmail vanaf jouw adres. Anders meldt The Machine je af op de pagina van de mailinglijst, in zijn eigen browser. Een login, captcha of keuze op die pagina moet je zelf afhandelen. Bij de nieuwsbrief staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do's van een mailinglijst, maar wel de mails blijven ontvangen? Zeg dan in de chat van een mail van die lijst: "Voor deze lijst hoeft niets op mijn to-do's."

Ontvangstbewijzen, bestellingen en betalingsberichten worden overgeslagen. Mails via een groepsadres, zoals een Google Group, worden weergegeven onder de naam van de afzender. Je wordt nooit afgemeld voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er **Zelf afmelden** bij de mail.

Met **Spam opruimen** wordt één to-do per gebied gemaakt met mails van onbekende afzenders die op spam lijken. Bij elke mail kun je **Spam** of **Geen spam** kiezen. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert de mail als spam. De routine controleert elk uur, dus spam staat er meestal al voordat je erbij komt. Nieuwe spam wordt toegevoegd aan dezelfde to-do zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de mail niet naar spam worden verplaatst. In dat geval geeft **Spam** een link om de mail in Gmail te markeren en onthoudt The Machine de afzender als spam. Als er geen mailaccount is gekoppeld, staat **Mail koppelen** in het sjabloon in plaats van **Toevoegen**.

Onbekend betekent dat je nooit naar die afzender hebt gemaild. Een onderwerp met “Re:” telt alleen als gesprek in een thread waarin je zelf hebt geschreven. Mails via een groepsadres, zoals een Google Group, tellen mee onder de naam van de afzender, nooit onder die van de groep.

Je krijgt in die mailbox geen nieuwe vraag over een afzender waarvoor je **Geen spam** hebt gekozen. Komt een afzender die je op de to-do of in je mailbox als spam hebt gemarkeerd opnieuw in die mailbox terecht, dan staat de mail op de volgende to-do met **Eerder als spam gemarkeerd**. **Spam** is dan al geselecteerd. Eén tik bevestigt je keuze.

Met **Spam** verplaats je alleen die e-mail, nooit de rest van het gesprek. Mails via een groep of mailinglijst worden elke keer opnieuw beoordeeld. Mails die je zelf naar spam hebt verplaatst, helpen ook om vergelijkbare mails te herkennen.

Er verandert niets totdat je je keuze op de to-do bevestigt of ja zegt in [Chat](talk-live.md). Tik op een afzender om eerst de mail te lezen. De mail blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen laden. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat je de mail hebt geopend.

Over afzenders waarover je een keuze hebt gemaakt, krijg je geen nieuwe vraag. Op een dag zonder nieuwsbrieven of spam wordt geen to-do gemaakt. Deze to-do's sturen nooit een melding.

Als je voor elke afzender een keuze hebt gemaakt, staat er op de to-do dat hij klaar is, met **Als gedaan markeren**.

Met **Dagelijks overzicht** krijg je één keer per dag één to-do met de paar artikelen uit nieuwsbrieven die je tijd waard zijn. Bij elk artikel staat in één regel waarom het voor jou relevant is. Tik op een artikel om de mail te lezen of kies **Openen in je mail**. Alleen nieuwsbrieven: nooit mails van mensen, ontvangstbewijzen of afzenders waarvan je je hebt afgemeld, en nooit iets wat je al hebt gelezen. Als niets eruit springt, wordt er geen to-do gemaakt.

De routine leert waar je belangstelling voor hebt op basis van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk artikel. De onderwerpen waarop de routine zoekt, staan op de routinekaart onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg zelf een onderwerp toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht. De routine stuurt nooit een melding.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI één korte vraag over de nieuwsbrief, met een daglimiet om de kosten laag te houden. Met **Wanneer wijzigen** pas je het tijdstip aan. Zodra je de tekst wijzigt, werkt de routine zoals elke andere routine op basis van jouw tekst.

Met **Verjaardagen** wordt voor elke goede bekende die vandaag jarig is een to-do gemaakt: mensen aan wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elke to-do staat een korte felicitatie als concept, op de plek waar je meestal met die persoon praat, zoals in diens WhatsApp-chat of in je e-mailthread, en in diens taal. De felicitatie wordt alleen verstuurd als je hem zelf verstuurt. Op een dag zonder verjaardagen wordt geen to-do gemaakt.

Verjaardagen komen uit je agenda's (de verjaardagsevenementen en verjaardagsagenda van Google, die elke ochtend worden gelezen, ook als ze niet zijn gesynchroniseerd, en de verjaardagsagenda van Outlook), uit je Google-contacten op een zelfgehoste Machine en uit een datumveld met de naam Birthday bij een persoon in de Graph. Als er nog nergens verjaardagen zijn, staat er in het resultaat **Nog geen verjaardagsgegevens** met uitleg over hoe je die kunt toevoegen.

Met **Verjaardagen importeren uit Facebook** biedt een to-do, zodra Verjaardagen aanstaat, aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de naam en verjaardag van elke vriend. Je ziet hoeveel verjaardagen zijn gevonden en wie er op basis van voor- en achternaam aan personen in je Graph zijn gekoppeld. Namen die bij meerdere personen horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard, op de pagina van elke persoon: de verjaardag en, als iemand nog geen foto heeft, diens Facebook-profielfoto. Een verjaardag of foto die je daar instelt, blijft behouden. Een foto die iemand al heeft, wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De pagina wordt niet vanzelf opnieuw gelezen. Dat gebeurt alleen als je op de to-do **Opnieuw importeren** kiest. Je moet in de browser bij Facebook zijn ingelogd. Zo niet, tik dan op **Inloggen bij Facebook** op de to-do en log daar in. Zodra je bent ingelogd, wordt de pagina vanzelf gelezen. The Machine logt nooit voor je in.

Vrienden die niemand in je Graph zijn, worden geteld en er worden enkele namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Iemand die al een naam in je Graph heeft, of die je eerder permanent hebt verwijderd, wordt overgeslagen. Je krijgt nog steeds alleen verjaardagsherinneringen voor mensen aan wie je schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die personen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

Met **Abonnementen en proefperiodes** worden je ontvangstbewijzen, facturen en berichten over verlengingen één keer per maand gelezen. Je abonnementen komen in één to-do te staan, met de kosten, de volgende afschrijfdatum en een melding als een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies bij elk abonnement **Houden** of **Opzeggen**. Over een abonnement dat je houdt, krijg je geen nieuwe vraag tenzij de prijs verandert. Met **Opzeggen** krijg je de opzegpagina of een conceptbericht waarin je om opzegging vraagt. Dat bericht wordt alleen verstuurd als je het zelf verstuurt. Tussen de maandelijkse runs controleert de routine elke dag of een proefperiode of verlenging binnen 7 dagen wordt afgeschreven. Dan wordt er een to-do gemaakt.

Wil je dat de routine iets op de website doet, zoals overstappen naar een gratis abonnement? Vraag dat dan in de chat van de to-do. Dat geldt als jouw toestemming: The Machine doet het in zijn browser. Alles wat verder gaat dan je verzoek, wacht op jouw bevestiging (zie [Doe het](do-it.md)).

Met **Contact houden** krijg je af en toe een herinnering om contact op te nemen met iemand die je goed kent, maar alleen als daar een echte reden voor is. Kies op de kaart wie erbij hoort uit een korte lijst met mensen met wie je zelf heen en weer schrijft, verspreid over meerdere maanden. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je veel langer dan normaal geen contact hebt gehad en er iets specifieks is om over te praten: nieuws dat iemand heeft gedeeld, ook uit het overzicht op diens pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt net na die datum opnieuw bekeken, samen met de nieuwste berichten van die persoon. Er wordt één to-do gemaakt met de reden en een kort bericht als concept op de plek waar je meestal met die persoon praat, in diens taal. Het bericht wordt alleen verstuurd als je het zelf verstuurt. Als er niets te zeggen is, wordt er geen to-do gemaakt.

De routine stuurt hoogstens twee herinneringen per week en één per persoon per maand. Je krijgt geen herinnering voor iemand met wie je onlangs hebt gepraat. Met **Niet nodig** op een herinnering wacht de routine langer voordat hij je opnieuw aan die persoon herinnert. Elke keer wordt die wachttijd langer.

De routine stuurt nooit een melding en blijft Persoonlijk: hij wordt nooit gedeeld met een Werk-Fleet, is nooit gebaseerd op werk (wat je Werk-accounts hebben ontvangen, of een belofte of feit over werk) en maakt een concept in een gesprek buiten het werk als je dat hebt.

Met **Tweedehandsvondsten** volg je een zoekopdracht op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek op de site met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt desgewenst zelf filters in gewone woorden toevoegen, zoals “onder 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een aparte routine. Voeg de routine dus opnieuw toe voor de volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet eerder heeft gezien. Prijs, afstand en woorden die je hebt uitgesloten, worden eerst gecontroleerd met eenvoudige code.

Elke nieuwe advertentie die door de eerste controle komt, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving, en de verkoper aan de hand van diens reviews, beoordeling en hoe lang het account bestaat. De goede advertenties komen samen in één to-do, met bij elke advertentie de foto, titel, prijs en een oordeel van één regel. Tik op een advertentie om hem in de browser van The Machine te openen.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding. Goede deals zijn snel weg. Markeer de to-do als gedaan en de volgende vondst komt in een nieuwe to-do. Als een run niets goeds vindt, verandert er niets.

De routine blijft terughoudend en houdt de kosten laag: één keer per run wordt de zoekopdracht gelezen, per run worden hoogstens 6 advertenties geopend met een pauze ertussen, en per dag worden hoogstens 40 advertenties voor al je zoekopdrachten gecontroleerd. Elke controle bestaat uit één korte vraag aan je AI met één foto. De eerste run controleert de nieuwste advertenties en registreert de rest als gezien. Latere runs tonen dus alleen nieuwe advertenties.

Als de site je vraagt in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat op een to-do, met **Openen** om de pagina in de browser van The Machine te bekijken. Log daar zelf in of voer de controle zelf uit. Bij de volgende run wordt de pagina opnieuw gelezen. The Machine logt nooit voor je in en lost nooit een controle voor je op. Hij neemt nooit contact op met een verkoper, biedt nooit mee en koopt nooit iets.

Met **Zoekopdracht wijzigen** op de routinekaart pas je het adres of de filters aan. Met **Wanneer wijzigen** kies je een ander ritme, zoals “elke 6 uur”.

Met **Nabestellingen** leest de routine orderbevestigingen van webwinkels in je mail en herkent hij wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je iets waarschijnlijk weer nodig hebt, wordt er een to-do gemaakt met het artikel, de winkel, de laatste prijs en de datum waarop je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** opent de routine [de afrekenpagina van de winkel](shop.md) met hetzelfde artikel en dezelfde hoeveelheid, als The Machine de overeenkomst kan controleren. Lukt dat niet, dan wordt de pagina van het artikel geopend. Controleer je bestelling en betaal op de website van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde artikel met een regelmatig interval nodig. Een eenmalige aankoop of een ongebruikelijk lange tussenpoos levert dus geen to-do op. Voorlopig leest de routine bestellingen van winkels die Shopify gebruiken. Je AI leest alleen nieuwe bestelmails van die winkels, met één korte vraag per run. Deze to-do's sturen nooit een melding. Als je het artikel opnieuw bestelt, wordt de openstaande to-do gesloten.

Met **Verbanden leggen** leest de routine één keer per week recente threads naast elkaar, op zoek naar werk dat pas opvalt als je aparte threads samen bekijkt. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een boeking.

De routine maakt hoogstens vier to-do's per week. In elke to-do staan de berichten waar de routine het verband tussen heeft gelegd, met een concept of plan dat klaarstaat. Werk en privé worden nooit gecombineerd. Een zwak verband, een datum die al voorbij is of iets wat al in een to-do staat, levert geen to-do op. Threads die al eens aan elkaar zijn gekoppeld, worden niet opnieuw gekoppeld. Als er een week lang niets duidelijks wordt gevonden, staat er **Niets nieuws**.

Elke thread wordt één keer gelezen en daarna alleen opnieuw als er een nieuw bericht binnenkomt. Zo kost een week je AI maar een paar korte vragen. Met **Nu uitvoeren** wordt de routine meteen uitgevoerd. Met **Probeer het** onder **Bewerken** zie je wat de routine zou maken, zonder dat er to-do's worden aangemaakt.

Zolang de routine van een sjabloon de tekst van het sjabloon gebruikt, draait hij op eigen code, zonder je AI-abonnement. (Spam opruimen toont eerst nieuwe mails van onbekende afzenders met code en stelt je AI alleen één korte vraag als er mails zijn. Contact houden vraagt alleen naar de een of twee mensen die de routine heeft geselecteerd.) Als je een nieuwe naam instelt, blijft dat zo. Zodra je de tekst wijzigt, werkt de routine zoals elke andere routine op basis van jouw tekst.

Nieuwsbrieven opruimen en Spam opruimen maken nog steeds één to-do met een keuze per mail. Een aangepaste Verjaardagen geeft het resultaat en hoogstens één concept, geen to-do per persoon. Met **Terug naar het sjabloon** onder **Bewerken** herstel je de oorspronkelijke tekst.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Elk resultaat heeft de status **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een run die eindigt zonder resultaat telt als mislukt, nooit als voltooid.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen, beantwoorden of plaatsen niets en veranderen niets. Ze openen pagina's die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende sites. Ze openen nooit een adres dat is verzonnen om meegelezen informatie door te sturen. Alleen een sjabloon kan mail aanpassen, en alleen wat je op de bijbehorende to-do bevestigt.

Als de taak van een routine eindigt met een bericht of post, voert de routine alles uit tot aan die stap en toont hij het concept, bijvoorbeeld **Zou plaatsen op X:**. Na een echte run krijg je dit als to-do om goed te keuren. Bij een testrun wordt het alleen getoond.

De naam vermeldt waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop noemt de stap, zoals **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine dat niet voor je kan doen, opent de knop daar de pagina waar je het zelf kunt plaatsen.

De to-do komt in het gebied van het account van waaruit het bericht wordt verstuurd, bijvoorbeeld Werk voor het X-account van je bedrijf. Je hoeft hem dus nooit te verplaatsen.

Een run kan gebruikmaken van je [skills](skills.md) die aanstaan, geselecteerd op basis van wat de routine doet. Alleen passende skills worden volledig gelezen. Het resultaat vermeldt ze onder **Gebruikt:**. Een skill laat een routine nooit iets versturen of aanpassen.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte preview. Met **Meer tonen** of door erop te tikken, open je het resultaat.

Elke run kent het vorige resultaat en kan dus aangeven wat er sindsdien is veranderd.

Na een geslaagde run kan je Machine zelf een stappenplan schrijven voor leeswerk dat elke keer hetzelfde is, zoals welke mails of GitHub-wijzigingen moeten worden bekeken. Bij volgende runs wordt dat eerst met eenvoudige code gelezen. De AI selecteert alleen wat belangrijk is en schrijft het resultaat, met minder tokens. Een stappenplan leest alleen. Als het niet meer werkt, leest de run zelfstandig de gegevens en lost hij het probleem op. Het stappenplan staat onder **Geavanceerd: scriptstappen** in het menu ⋯.

## Gemiste dagen

Als je Machine uitstaat of bezet is, worden gemiste runs niet opgestapeld. Alleen de nieuwste run wordt één keer uitgevoerd. Elke datum wordt maar één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als je AI-abonnement weinig gebruiksruimte over heeft, net als al het achtergrondwerk. Met **Nu uitvoeren** start je de routine meteen. Het resultaat verschijnt op de kaart zodra het klaar is.

## Wijzigen of stoppen

Deze opties staan in het menu ⋯ van de routine. Met **Bewerken** pas je de naam en de taak aan. Het uitvoermoment en de resultaten tot dan toe blijven behouden. Met **Wanneer wijzigen** stel je een nieuw ritme in je eigen woorden in, zoals "elke doordeweekse dag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** onder **Bewerken** voer je de nieuwe tekst één keer uit en zie je het resultaat daar. De routine blijft ongewijzigd totdat je op **Opslaan** tikt.

Met **Pauzeren** worden runs stopgezet totdat je op de kaart van de routine **Hervatten** kiest. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Runs die tijdens de pauze zijn gemist, worden daarna niet uitgevoerd. Met **Stoppen** beëindig je een routine voorgoed.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om er nog een toe te voegen.

Als je **Wijzigingen vragen** kiest op een to-do van een routine, of iets in de chat ervan schrijft dat voor elke run geldt, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Die optie staat op de to-do en in de chat onder het antwoord. Je ziet welke woorden van de routine veranderen. De routine verandert pas als je op **Aanpassen** tikt. Met **Zo laten** blijft alles zoals het is. Als je alleen een concept wilt laten aanpassen, krijg je deze optie niet.

## Geavanceerd: scriptstappen

Een script is niet nodig. Beschrijf in je eigen woorden wat de routine moet doen, dan bedenkt je Machine de rest.

Voor gevorderde gebruikers kan een routine ook eigen opdrachten uitvoeren op je Machine. Kies daarvoor **Geavanceerd: scriptstappen** in het menu ⋯. **Bewerken** toont de stappen alleen als een routine er al heeft. Met **Gegevens ophalen** voer je eerst een opdracht uit, in de bijbehorende map (je thuismap als de map leeg is), gedurende maximaal het opgegeven aantal seconden. De uitvoer wordt naar de run gestuurd om mee te werken. Zonder tekst als opdracht wordt de uitvoer het resultaat.

Met **Controle** krijgt de opdracht na de run het resultaat als invoer. Als de opdracht eindigt met een fout, toont de run **Lukte niet** met de foutmelding van de controle. Als een opdracht voor Gegevens ophalen mislukt, gebeurt hetzelfde.

Een opdracht is één regel en wordt zonder shell uitgevoerd: geen pipes of variabelen. Scriptstappen zijn van jou en worden alleen op je dashboard ingesteld. Bij een testrun of **Probeer het** wordt Gegevens ophalen ook uitgevoerd en zie je dat erbij staan. Er wordt nog steeds niets verstuurd of opgeslagen. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Uit je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine die uit. Hij verandert ze nooit en stelt taken die geschikt zijn voor als routines onder **Voorgesteld**. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

De routine neemt je aanpassingen aan de taak over en laat weg wat de taak heeft verstuurd of geplaatst. Een taak die een script uitvoerde, of las wat een scripttaak had verzameld, neemt dat script mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt niet opnieuw naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, verschijnt op To-do's als aanbod voor een terugkerende to-do.

Voordat je een suggestie toevoegt, kun je die via **Bewerken** en **Wanneer wijzigen** in het menu ⋯ aanpassen, net als elke routine. Met **Opnieuw uitvoeren** wordt de taak nu uitgevoerd met de huidige tekst, zodat je nieuwere resultaten kunt bekijken, bijvoorbeeld na een rustig weekend. De taak leest alleen en wordt één keer per tik uitgevoerd. Het nieuwe resultaat vervangt het oude.

Er staan maximaal drie suggesties tegelijk klaar. Na een week met geslaagde runs vraagt de routine **De oude OpenClaw-taak uitzetten?** De taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem weer aanzetten in OpenClaw. Met **Houden** blijven beide taken lopen.

## Op basis van wat je doet

Je Machine merkt ook terugkerend werk op en stelt dat voor als routine onder **Voorgesteld**, ook zonder OpenClaw. Hij zoekt naar:

- dezelfde vraag drie keer of vaker achter elkaar, zoals "vat elke maandag de openstaande supporttickets samen";
- een mail die je regelmatig verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en updatemails die elke week binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je één voor één naar dezelfde persoon doorstuurt, zoals school- en clubmails naar je partner. Een wekelijks overzicht voor die persoon scheelt doorsturen;
- hetzelfde verzoek waarop je regelmatig reageert, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Elke suggestie vermeldt wat de routine heeft opgemerkt, zoals "4 keer achter elkaar gevraagd" of "6 mails in 3 weken doorgestuurd naar Sam". De routine is ook één keer uitgevoerd, zodat je een echt resultaat ziet. Denk aan een teamoverzicht, een briefing voor een wekelijks gesprek, een samenvatting van support of ontwikkeling, inzicht in je cijfers of een overzicht van de nieuwsbrieven die je ontvangt.

De routine stelt alleen iets voor als het specifiek voor jou is en duidelijk nuttig: een nieuwsoverzicht bevat alleen je eigen nieuwsbrieven, nooit algemene nieuwsberichten. Als niets past, komt er geen suggestie.

De routine kijkt hoogstens één keer per dag en geeft hoogstens één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw getoond. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en privé niet door elkaar lopen. Alles blijft op je Machine. Een to-do die je regelmatig afsluit, verschijnt in plaats daarvan als aanbod voor een terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelfstandig uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "de huur betalen op de eerste van de maand" en een routine voor "vertel me elke vrijdag welke deals stil zijn gevallen".
