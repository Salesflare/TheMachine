---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en op vaste momenten doet, zoals elke maandag een overzicht van je openstaande deals. Hij leest alleen.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 14a9ab1cb7cf756e
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur mijn openstaande deals samenvatten" of "elke werkdag ’s ochtends de mails opsommen waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Zonder tijdstip wordt de routine om 8:00 uur uitgevoerd. De tijd op je Machine bepaalt het tijdstip. De eerste keer dat hij wordt uitgevoerd, krijgt de routine een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd, zodat je ziet wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** wordt de routine daarna volgens schema uitgevoerd. Met **Wijzigen** probeer je andere woorden of een nieuwe naam. Met **Annuleren** wordt de routine verwijderd.

## Sjablonen

Met **Toevoegen** onder **Sjablonen** onderaan Routines zet je een kant-en-klare routine aan. Die wordt meteen één keer uitgevoerd en daarna elke ochtend om 7:30 uur. Spam opruimen wordt elk uur uitgevoerd, Tweedehandsvondsten elke 3 uur, Verbanden leggen en Ontdekkingen één keer per week en Abonnementen en proefperiodes één keer per maand. Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** pas je die woorden of de naam aan.

Als je veel nieuwsbrieven ontvangt en Nieuwsbrieven opruimen uitstaat (25 of meer per week, van minstens 5 afzenders), verschijnt er boven je to-do’s een melding met het aantal nieuwsbrieven en wat de routine zou doen. Je kunt kiezen voor **Aanzetten** of **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als er in een week minstens 5 mails handmatig naar spam zijn verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen** hier. Met **Nee, bedankt** wordt de routine niet opnieuw aangeboden. Een sjabloon dat je eerder hebt gehad, wordt nooit opnieuw aangeboden.

**Nieuwsbrieven opruimen** maakt één to-do per gebied (werk en persoonlijk) met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je kiezen voor **Houden** of **Afmelden**. Afmelden gebruikt de eenkliklink van de mailinglijst, of verstuurt namens jou een afmeldmail als versturen is ingeschakeld. Anders meldt The Machine je af via de pagina van de mailinglijst in zijn eigen browser. Als je daar moet inloggen, een captcha moet invullen of keuzes moet maken, doe je dat zelf. In de regel staat waarom, met de knop **Afmeldpagina openen**.

Wil je alleen geen to-do’s meer van een mailinglijst, maar wel de mails houden? Zeg dan "Van deze lijst hoeft niets een to-do te worden" in de chat van een van die mails.

Ontvangstbewijzen, bestellingen en betalingsberichten worden overgeslagen. Mails die via een groepsadres binnenkomen, zoals een Google Group, worden vermeld bij de afzender en melden je nooit af voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er **Zelf afmelden** in de regel.

**Spam opruimen** maakt één to-do per gebied met mails van onbekende afzenders die op spam lijken. Bij elke mail kun je kiezen voor **Spam** of **Geen spam**. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert de mail als spam. De routine controleert elk uur, zodat spam er meestal al staat voordat je erbij bent. Nieuwe spam wordt toegevoegd aan dezelfde to-do zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de routine geen mails naar spam verplaatsen. In dat geval bevat **Spam** een link om de mail in Gmail te markeren. The Machine onthoudt de afzender dan als spam. Als er geen mailaccount is gekoppeld, staat **Mail koppelen** in het sjabloon in plaats van **Toevoegen**.

Onbekend betekent dat je de afzender nooit hebt gemaild. Een "Re:" telt alleen als een gesprek in een thread waarin je zelf hebt geschreven. Mails die via een groepsadres binnenkomen, zoals een Google Group, worden gekoppeld aan de afzender, nooit aan de groep.

Een afzender waarvoor je **Geen spam** hebt gekozen, wordt in die mailbox niet opnieuw voorgelegd. Als er opnieuw een mail binnenkomt van een afzender die je op de to-do of in je mailbox als spam hebt gemarkeerd, staat die op de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** al geselecteerd. Met één tik bevestig je dit.

**Spam** verplaatst alleen die ene mail, nooit de rest van het gesprek. Mails via een groep of mailinglijst worden elke keer opnieuw beoordeeld. Mails die je zelf naar spam hebt verplaatst, helpen de routine ook om vergelijkbare mails te herkennen.

Er verandert niets totdat je de keuze op de to-do bevestigt of ja zegt in [Chat](talk-live.md). Tik op een afzender om eerst de mail te lezen. De mail blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen worden geladen. Bij Spam opruimen worden afbeeldingen van internet niet geladen, zodat de afzender niet kan zien dat je de mail hebt geopend.

Er wordt niet opnieuw naar je keuze voor een afzender gevraagd. Een dag zonder nieuwsbrieven of spam levert geen to-do op. Deze to-do’s sturen nooit een melding.

Als je voor elke afzender een keuze hebt gemaakt, staat er op de to-do dat je klaar bent. De knop **Als gedaan markeren** staat erbij.

**Dagelijks overzicht** selecteert één keer per dag in één to-do de paar onderdelen uit nieuwsbrieven die je tijd waard zijn. Bij elk onderdeel staat in één regel waarom het voor jou relevant is. Tik erop om de mail te lezen of kies **Openen in je mail**. Alleen nieuwsbrieven, nooit mails van mensen, ontvangstbewijzen of afzenders waarvoor je je hebt afgemeld, en nooit iets wat je al hebt gelezen. Als niets opvalt, wordt er geen to-do gemaakt.

De routine leert waar je belangstelling voor hebt aan de hand van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk onderdeel. De onderwerpen waarop hij selecteert, staan op de kaart van de routine onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg er zelf een toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht. De routine stuurt nooit een melding.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI één korte vraag over die nieuwsbrief, met een dagelijkse limiet om de kosten laag te houden. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de tekst aanpast, wordt de routine uitgevoerd zoals elke andere routine, op basis van jouw tekst.

**Verjaardagen** maakt een to-do voor elke goede bekende die vandaag jarig is: mensen met wie je zelf contact hebt, zoals vrienden, familie en vaste contacten. Bij elke verjaardag staat een korte felicitatie, opgesteld op de plek waar je meestal met die persoon praat, zoals hun WhatsApp-chat of de mailthread, en in hun taal. De felicitatie wordt alleen verstuurd als jij dat doet. Een dag zonder verjaardagen levert geen to-do op.

Verjaardagen komen uit je agenda’s (de verjaardagsafspraken en verjaardagsagenda van Google, die elke ochtend worden uitgelezen, ook als ze niet gesynchroniseerd zijn, en de verjaardagsagenda van Outlook), je Google-contacten op een zelfgehoste Machine en een datumveld met de naam Birthday bij een persoon in Graph. Als er nog nergens verjaardagen staan, staat er in het resultaat **Nog geen verjaardagsgegevens** met uitleg over hoe je die toevoegt.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen aanstaat, biedt een to-do aan de verjaardagenpagina van Facebook uit te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de naam en verjaardag van elke vriend. Hij laat zien hoeveel verjaardagen hij heeft gevonden en wie hij op basis van voor- en achternaam aan personen in je Graph heeft gekoppeld. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard op de pagina van elke persoon: de verjaardag en de profielfoto van Facebook, als die persoon nog geen foto heeft. Een verjaardag of foto die je daar hebt ingesteld, blijft staan. Een bestaande foto wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de gegevens niet vanzelf opnieuw uit. Dat doe je met **Opnieuw importeren** op de to-do. Je moet in de browser bij Facebook zijn ingelogd. Is dat niet het geval, tik dan op **Inloggen bij Facebook** op de to-do en log daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf uit. The Machine logt nooit namens jou in.

Vrienden die niemand in je Graph heeft, worden meegeteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook na Opslaan. Ze krijgen elk een naam en verjaardag en worden nooit gedeeld met een Werk-Fleet. Een naam die iemand in je Graph al heeft, of die van iemand die je permanent hebt verwijderd, wordt overgeslagen. Herinneringen voor verjaardagen krijg je nog steeds alleen voor mensen met wie je contact hebt.

Met **Ongedaan maken** op de to-do verwijder je precies die personen weer, ook na **Opnieuw importeren**.

**Abonnementen en proefperiodes** leest één keer per maand je ontvangstbewijzen, facturen en verlengingsberichten. Je abonnementen komen in één to-do te staan, met de prijs, de volgende afschrijfdatum en een melding als een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies voor elk abonnement **Houden** of **Opzeggen**. Als je een abonnement houdt, wordt er niet opnieuw naar gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzeggingspagina of een concept waarin je vraagt om het abonnement op te zeggen. Dat wordt alleen verstuurd als jij dat doet. Tussen de maandelijkse uitvoeringen controleert de routine elke dag of een proefperiode of verlenging binnen 7 dagen afloopt. In dat geval maakt hij een to-do.

Wil je dat de routine iets op de website doet, zoals overstappen naar een gratis abonnement? Vraag dat dan in de chat van de to-do. Daarmee geef je toestemming: The Machine voert het uit in zijn browser. Voor alles wat verder gaat dan je hebt gevraagd, wacht hij op je bevestiging. Zie [Doe het](do-it.md).

**Contact houden** herinnert je er af en toe aan om contact op te nemen met iemand die je goed kent, maar alleen als daar een echte aanleiding voor is. Kies op de kaart wie erbij hoort, uit een korte lijst met mensen met wie je zelf al maandenlang heen en weer schrijft. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je veel langer dan gebruikelijk geen contact hebt gehad én er iets concreets is om te zeggen: nieuws dat die persoon heeft gedeeld, ook uit de samenvatting op diens pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt vlak na die datum opnieuw bekeken, samen met de nieuwste berichten van die persoon. Er komt één to-do met de reden en een kort bericht dat is opgesteld op de plek waar je meestal met die persoon praat, in diens taal. Het wordt alleen verstuurd als jij dat doet. Als er niets te zeggen is, wordt er geen to-do gemaakt.

De routine stuurt hoogstens twee herinneringen per week, maximaal één per persoon per maand en geen herinneringen aan iemand met wie je onlangs contact had. Met **Niet nodig** bij een herinnering wacht de routine langer voordat hij die persoon opnieuw voorstelt. Elke keer wordt die wachttijd langer.

De routine stuurt nooit een melding en blijft persoonlijk: hij wordt nooit gedeeld met een Werk-Fleet, is nooit gebaseerd op werk (wat er in je werkaccounts binnenkomt, of een belofte of feit over werk) en stelt een bericht op in een gesprek buiten het werk als je dat hebt.

**Tweedehandsvondsten** houdt een zoekopdracht op een tweedehandssite bij, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt desgewenst zelf filters toevoegen, zoals “onder 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een aparte routine. Voeg de routine dus opnieuw toe voor een volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. Eerst controleert hij prijs, afstand en woorden die je hebt uitgesloten. Dat gebeurt met gewone code.

Elke nieuwe advertentie die door de controle komt, wordt geopend. Je AI beoordeelt de staat op basis van de foto en beschrijving, en de verkoper op basis van recensies, beoordeling en hoe lang het account bestaat. De interessante advertenties komen in één to-do, elk met een foto, titel, prijs en oordeel van één regel. Tik op een advertentie om die in de browser van The Machine te openen.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding. Goede deals zijn namelijk snel weg. Als je de to-do als gedaan markeert, komt de volgende vondst in een nieuwe to-do. Een uitvoering zonder goede vondsten verandert niets.

De routine blijft netjes en zuinig: per uitvoering wordt de zoekopdracht één keer gelezen, er worden per uitvoering hoogstens 6 advertenties geopend met een pauze ertussen en er worden voor al je zoekopdrachten samen hoogstens 40 advertenties per dag gecontroleerd. Elke controle bestaat uit één korte vraag aan je AI met één foto. Bij de eerste uitvoering worden de nieuwste advertenties gecontroleerd en worden de rest als gezien beschouwd. Latere uitvoeringen tonen dus alleen nieuwe advertenties.

Als de site vraagt om in te loggen, een robotcontrole toont of het uitlezen tegenhoudt, meldt de to-do dat met **Openen**, zodat je de pagina in de browser van The Machine kunt bekijken. Log daar zelf in of voer zelf de controle uit. Bij de volgende uitvoering wordt de pagina opnieuw uitgelezen. The Machine logt niet voor je in en lost geen controles voor je op. Hij neemt ook nooit contact op met een verkoper, biedt nergens op en koopt niets.

Met **Zoekopdracht wijzigen** op de kaart van de routine stel je een nieuw adres of andere filters in. Met **Wanneer wijzigen** kies je een ander schema, zoals “elke 6 uur”.

**Nabestellingen** leest orderbevestigingen van webwinkels in je mail en merkt op wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je waarschijnlijk weer iets nodig hebt, maakt de routine een to-do met het artikel, de winkel, de laatste prijs en de datum van je laatste aankoop.

Met **Afrekenen in de winkel** open je [de checkout van de winkel](shop.md) met hetzelfde artikel en dezelfde hoeveelheid, als The Machine een overeenkomst kan bevestigen. Zo niet, dan opent hij de artikelpagina van de winkel. Controleer je bestelling en betaal op de pagina van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde artikel met een regelmatig interval nodig. Een eenmalige aankoop of een ongebruikelijk lange pauze levert dus geen to-do op. Voorlopig leest de routine winkels die Shopify gebruiken. Je AI leest per uitvoering alleen nieuwe ordermails van die winkels, met één korte vraag. Deze to-do’s sturen nooit een melding. Als je het artikel opnieuw bestelt, wordt de openstaande to-do gesloten.

**Verbanden leggen** leest één keer per week recente threads naast elkaar en zoekt naar werk dat alleen zichtbaar wordt als je afzonderlijke threads samen bekijkt. Bijvoorbeeld: drie klanten melden dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een boeking.

De routine maakt hoogstens vier to-do’s per week. In elke to-do staan de berichten die het verband laten zien, met een concept of plan dat klaarstaat. Werk en persoonlijk worden nooit gecombineerd. Een zwak verband, een datum die al voorbij is of iets wat al in een to-do staat, levert geen nieuwe to-do op. Threads die al eens zijn gecombineerd, worden niet opnieuw gecombineerd. Als er in een week niets duidelijks is, staat er **Niets nieuws**.

Elke thread wordt één keer gelezen en daarna alleen opnieuw als er een nieuw bericht binnenkomt. Je AI krijgt dus per week maar een paar korte vragen. Met **Nu uitvoeren** wordt de routine meteen uitgevoerd. Met **Probeer het** in **Bewerken** zie je wat de routine zou maken, zonder dat er to-do’s worden aangemaakt.

**Ontdekkingen** zoekt één keer per week op internet naar dingen die je werk kunnen veranderen: een subsidie of deadline die bij je werk past, een regel die invloed heeft op een project of een beter hulpmiddel voor een probleem in je to-do’s. De routine gebruikt je projecten, to-do’s die dagenlang openstaan, wat hij over je heeft geleerd en je interesses voor het overzicht. Er wordt vaak niets gevonden. In dat geval komt er geen to-do.

Werk en persoonlijk worden apart bekeken. Elke vondst wordt een rustige to-do in het juiste gebied, met een korte uitleg en links naar bronnen. De routine zoekt niet twee keer per week naar hetzelfde en laat je dezelfde pagina niet twee keer zien. Met **Niet nodig** en een reden stuur je de routine bij. Als je twee vondsten over hetzelfde onderwerp afwijst, stopt hij met zoeken naar dat onderwerp. Met **Doe het** bij een vondst wordt alleen informatie opgezocht en een concept opgesteld. Aanmelden of iets versturen gebeurt pas nadat je toestemming hebt gegeven.

Een zoekopdracht bevat alleen gewone Engelse woorden, woorden uit de onderwerpen van je overzicht en dit jaar of volgend jaar, zoals “small software firm innovation grant”. Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, nummers en adressen. Als je de tekst wijzigt, stuur je de routine bij in wat hij zoekt. De routine blijft wel zijn eigen code gebruiken. Je wijzigingen veranderen nooit wat een zoekopdracht mag versturen.

Zoekopdrachten lopen via de webzoekfunctie die je Machine al heeft. Elke uitvoering heeft een limiet voor het aantal zoekopdrachten en het AI-gebruik, en stopt zodra die limiet is bereikt.

Zolang een routine uit een sjabloon de tekst van dat sjabloon gebruikt, draait hij op eigen code en niet op je AI-abonnement. Bij Spam opruimen worden nieuwe mails van onbekende afzenders eerst met code vermeld. Alleen als er mails zijn, stelt de routine je AI één korte vraag. Contact houden vraagt alleen naar de een of twee personen die de routine heeft geselecteerd. Zodra je de tekst wijzigt, wordt de routine uitgevoerd zoals elke andere routine, op basis van jouw tekst.

Nieuwsbrieven opruimen en Spam opruimen leveren nog steeds dezelfde to-do op, met een keuze voor elke mail. Een aangepaste verjaardagsroutine geeft het resultaat en hoogstens één concept, geen aparte to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** zet je de oorspronkelijke tekst terug.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en Graph, en zet het resultaat op de pagina Routines. Elk resultaat heeft de status **Klaargezet**, **Niets nieuws** (met een uitleg) of **Lukte niet** (met een uitleg). Een uitvoering die eindigt zonder resultaat geldt als mislukt, nooit als voltooid.

Routines lezen alleen: je berichten, webpagina’s, GitHub en sites zoals X in de browser. Ze versturen, beantwoorden en plaatsen niets en veranderen niets. Ze openen pagina’s die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende sites. Ze openen nooit een adres dat is verzonnen om informatie uit wat ze lezen mee te sturen. Alleen een sjabloon kan mail wijzigen, en alleen wat je op de bijbehorende to-do bevestigt.

Als een routine normaal eindigt met een bericht of bericht op een site, voert hij alles tot die stap uit en toont hij het concept, bijvoorbeeld **Zou plaatsen op X:**. Na een echte uitvoering krijg je het als to-do om goed te keuren. Bij een testuitvoering wordt het alleen getoond.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop noemt de stap, bijvoorbeeld **Bericht voorbereiden**. Die stap maakt het bericht klaar, maar plaatst het niet. Je plaatst het zelf vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waarop je dat kunt doen.

De to-do komt eerst in het gebied van het account waarmee het bericht wordt verstuurd, bijvoorbeeld Werk voor het X-account van je bedrijf. Je hoeft hem dus nooit te verplaatsen.

Een routine kan de ingeschakelde [skills](skills.md) volgen die bij de taak passen. Welke skills worden gekozen, hangt af van wat de routine doet. Alleen passende skills worden volledig gelezen. De gebruikte skills staan onder **Gebruikt:** in het resultaat. Een skill laat een routine nooit iets versturen of wijzigen.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte preview. Met **Meer tonen** of door erop te tikken, open je het resultaat.

Elke uitvoering onthoudt het vorige resultaat en kan daardoor vertellen wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept schrijven voor leeswerk dat elke keer hetzelfde is, zoals welke mails of wijzigingen in GitHub moeten worden bekeken. Bij volgende uitvoeringen wordt dat eerst met gewone code gelezen. Daarna selecteert de AI alleen wat relevant is en schrijft hij het resultaat, met minder tokens. Een recept leest alleen. Als het niet meer werkt, voert de routine het leeswerk zelf uit en herstelt hij het recept. Het recept staat onder **Geavanceerd: scriptstappen** in het menu ⋯.

## Gemiste dagen

Als je Machine uitstaat of bezig is, wordt een gemiste uitvoering niet opgespaard. Alleen de meest recente gemiste uitvoering wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als je AI-abonnement nog maar weinig gebruik over heeft, net als al het andere werk op de achtergrond. Met **Nu uitvoeren** start je de routine meteen. Het resultaat verschijnt op de kaart zodra het klaar is.

## Wijzigen of stoppen

Je vindt deze opties in het menu ⋯ van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Het tijdstip en de eerdere resultaten blijven behouden. Met **Wanneer wijzigen** stel je met je eigen woorden een nieuw schema in, zoals "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** voer je de nieuwe tekst één keer uit en zie je het resultaat daar. De routine blijft ongewijzigd totdat je op **Opslaan** klikt.

Met **Pauzeren** stop je de uitvoering totdat je op de kaart op **Hervatten** klikt. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Gemiste uitvoeringen worden na het pauzeren niet alsnog uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om er een toe te voegen.

Als je bij de to-do van een routine **Wijzigingen vragen** gebruikt of iets schrijft in de chat van die routine, en je opmerking voor elke uitvoering bedoeld is, bijvoorbeeld "gebruik nooit emoji’s", biedt de to-do **Ook de routine aanpassen** aan. Die optie staat op de to-do en in de chat onder het antwoord. Je ziet wat er in de tekst van de routine wordt gewijzigd. De routine verandert pas als je op **Aanpassen** tikt. Met **Zo laten** blijft alles zoals het is. Voor een aanpassing aan alleen dat concept wordt deze optie niet aangeboden.

## Geavanceerd: scriptstappen

Je hebt geen script nodig. Beschrijf in je eigen woorden wat een routine moet doen, dan bedenkt je Machine de rest.

Ervaren gebruikers kunnen een routine ook eigen opdrachten laten uitvoeren op hun Machine. Kies daarvoor **Geavanceerd: scriptstappen** in het menu ⋯. **Bewerken** wordt alleen getoond als de routine al scriptstappen heeft. Met **Gegevens ophalen** voer je eerst een opdracht uit, in de map van die opdracht (of je thuismap als er geen map is opgegeven), voor maximaal het opgegeven aantal seconden. De uitvoer wordt aan de routine doorgegeven. Zonder verdere tekst is de uitvoer het resultaat.

Met **Controle** wordt de uitvoer na afloop als invoer gebruikt. Als de opdracht met een fout eindigt, toont de routine **Lukte niet** met de melding van de controle. Als een opdracht voor Gegevens ophalen mislukt, wordt dat op dezelfde manier getoond.

Een opdracht is één regel en wordt zonder shell uitgevoerd. Je kunt dus geen pipes of variabelen gebruiken. Scriptstappen zijn van jou en worden alleen op je dashboard ingesteld. Bij een testuitvoering en met **Probeer het** wordt Gegevens ophalen ook uitgevoerd, en dat wordt erbij vermeld. Er wordt nog steeds niets verstuurd of bewaard. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Vanuit je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine die uit. Hij verandert ze nooit, maar biedt passende taken onder **Voorgesteld** aan als routines. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je correcties aan de taak blijven behouden. Wat de taak heeft verstuurd of geplaatst, wordt weggelaten. Als een taak een script uitvoerde of informatie las die door een scripttaak was verzameld, wordt dat als Gegevens ophalen meegenomen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er niet opnieuw naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, wordt in plaats daarvan als terugkerende to-do aangeboden bij To-do’s.

Voordat je een suggestie toevoegt, kun je die aanpassen zoals elke andere routine. Gebruik daarvoor **Bewerken** en **Wanneer wijzigen** in het menu ⋯. Met **Opnieuw uitvoeren** voer je de taak nu uit met de huidige tekst, zodat je nieuwere resultaten ziet, bijvoorbeeld na een rustig weekend. De routine leest alleen, wordt één keer per tik uitgevoerd en vervangt het oude resultaat door het nieuwe.

Er kunnen maximaal drie suggesties tegelijk klaarstaan. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De oude taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem weer aanzetten in OpenClaw. Met **Houden** blijven beide actief.

## Op basis van wat je doet

Je Machine merkt ook op welk werk je regelmatig doet en biedt dat onder **Voorgesteld** aan als routine, ook zonder OpenClaw. Hij kijkt naar:

- dezelfde vraag die je drie keer of vaker achter elkaar stelt, zoals elke maandag "de openstaande supporttickets samenvatten";
- een mail die je regelmatig verstuurt, zoals een wekelijks verslag aan je team;
- nieuwsbrieven en updateberichten die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je één voor één naar dezelfde persoon doorstuurt, zoals mails van school en verenigingen naar je partner. Een wekelijks overzicht voor die persoon scheelt doorsturen;
- dezelfde aanvraag die je regelmatig beantwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Elke suggestie vermeldt wat de routine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 mails doorgestuurd naar Sam in 3 weken". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk bijvoorbeeld aan een samenvatting voor het team, een briefing voor een wekelijkse meeting, een overzicht van support of development, een update over je cijfers of een overzicht van de nieuwsbrieven die je ontvangt.

De routine stelt alleen iets voor dat specifiek voor jou is en duidelijk nuttig is, zoals een nieuwsoverzicht van alleen je eigen nieuwsbrieven, nooit een algemeen overzicht. Als niets past, komt er geen suggestie.

De routine kijkt hoogstens één keer per dag en doet hoogstens één nieuwe suggestie per week. Je krijgt geen melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw aangeboden. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en persoonlijk niet worden gecombineerd. Alles blijft op je Machine. Een to-do die je regelmatig afsluit, wordt in plaats daarvan als terugkerende to-do aangeboden.

## Routines en terugkerende to-do’s

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelf uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "de huur betalen op de eerste van de maand" en een routine voor "elke vrijdag vertellen welke deals zijn stilgevallen".
