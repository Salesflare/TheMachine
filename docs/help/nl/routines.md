---
title: Routines
area: cards
summary: Werk dat je Machine zelf en op vaste momenten uitvoert, zoals elke maandag een overzicht van je openstaande deals. Hij leest alleen.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, mail_cleanup.py, mail_cleanup_app.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 5748955876c052a3
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur mijn openstaande deals samenvatten" of "elke werkdag ’s ochtends de e-mails opsommen waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Zonder tijdstip wordt de routine om 8:00 uitgevoerd. De tijd is gebaseerd op de klok van je Machine. De eerste keer krijgt de routine een korte naam.

**Toevoegen** voert eerst een test uit, zodat je ziet wat het oplevert voordat je de routine bewaart. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** laat je de routine daarna op vaste momenten uitvoeren. Met **Wijzigen** probeer je andere woorden of een nieuwe naam. Met **Annuleren** verwijder je de routine.

## Als er iets gebeurt

Een routine kan ook worden uitgevoerd als er een bericht binnenkomt. Begin met "telkens wanneer", beschrijf wat er gebeurt, zet er een komma achter en beschrijf wat de routine moet doen: "telkens wanneer een klant een bug meldt, controleren of er al meldingen op GitHub staan en een vervolgbericht voorbereiden". Voeg een voorwaarde toe met "alleen als": "telkens wanneer er een factuur binnenkomt, alleen als die hoger is dan 1,000, deze aan mijn spreadsheet toevoegen".

De test is **Testen op basis van geschiedenis**: je ziet welke berichten van de afgelopen 14 dagen de routine zouden hebben gestart. Er wordt niets uitgevoerd. Bij een drukke inbox controleert de routine de nieuwste paar honderd berichten en laat hij zien tot hoe ver terug dat gaat. Als je berichten pas later beginnen, bijvoorbeeld omdat je een mailbox net hebt gekoppeld, laat hij zien waar ze beginnen. Met **Testen op basis van geschiedenis** op de kaart kun je de test opnieuw uitvoeren. In plaats van een ritme staat op de kaart **Wanneer** en wat er gebeurt.

Met **Probeer het met het nieuwste bericht** voer je de routine echt uit voor het nieuwste bericht dat hij heeft gevonden. Je ziet het resultaat, wat de routine heeft gelezen en wat hij heeft weggelaten. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** gebruikt de routine een ander bericht.

Als je op deze manier een skill wilt uitvoeren, kies je die skill bij **Uitvoeren wanneer…** onder Leren > Skills. Op de kaart staat de naam van de skill.

De routine kijkt naar e-mails en chats, tenzij je woorden een dienst noemen ("op Slack", "via e-mail") of meetings ("een meetinguitnodiging"). Noem een adres of domein ("iedereen bij acme.com") om alleen die berichten te volgen. Noem een bedrijf, Werk of Persoonlijk om de routine binnen dat gebied te houden.

De routine kijkt alleen naar berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, voor wat een nieuw gekoppeld account als eerste binnenhaalt, voor je eigen berichten of voor iets wat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft binnen het gebied van de berichten die de routine hebben gestart: hij leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten komen, net als bij andere routines, als to-do bij je terecht.

Eerst controleert de routine eenvoudige dingen: het soort bericht, wie het heeft verstuurd en het gebied waar het bij hoort. Alleen als je woorden om een beoordeling vragen, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een daglimiet, zodat het betaalbaar blijft.

Berichten in één gesprek starten één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start 12 uur lang geen nieuwe. Een privébericht op Slack telt als één gesprek; in een kanaal tellen de threads als gesprekken. Een nieuw antwoord van een klant in een Intercom-gesprek telt als een nieuw bericht en het kleine model leest dat antwoord. Komen er nieuwe berichten binnen terwijl een uitvoering nog wacht, dan neemt die ze mee.

Op de kaart staat hoeveel uitvoeringen de routine per dag start: maximaal 50, tenzij je een ander aantal kiest. Bij **Wanneer wijzigen** staat het aantal Uitvoeringen per dag: 20, 50, 100 of Geen limiet. Als de daglimiet is bereikt, staat er op de kaart Gepauzeerd voor vandaag en wordt geteld hoeveel berichten zijn overgeslagen. Verhoog de limiet om de routine meteen weer te starten.

Ook met Geen limiet gelden de daglimiet voor berichten die het kleine model controleert en je gebruiksbudget. Daarnaast heeft elke routine een eigen dagelijks gebruiksbudget. Is dat op, dan wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** wissel je tussen een ritme en woorden als "telkens wanneer ...". Met **Pauzeren** stopt de routine met kijken. Na **Hervatten** begint hij weer bij wat daarna binnenkomt.

## Sjablonen

Onder **Sjablonen** onderaan Routines kun je met **Toevoegen** een kant-en-klare routine aanzetten. Die wordt meteen één keer uitgevoerd en daarna elke ochtend om 7:30. Spam opruimen gebeurt elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen, Wat is er veranderd? en Ontdekkingen één keer per week, en Abonnementen en proefperiodes één keer per maand. Op de kaart staan de woorden van de routine, net als bij andere routines. Met **Bewerken** kun je die woorden of de naam wijzigen.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer per week, van minstens 5 afzenders), staat er boven je to-do's een regel met hoeveel nieuwsbrieven zijn binnengekomen en wat de routine zou doen. Je kunt kiezen voor **Aanzetten** of **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als er in een week minstens 5 e-mails handmatig naar spam zijn verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen** hier. Kies **Nee, bedankt** en de routine wordt niet opnieuw aangeboden. Dat geldt ook voor een sjabloon dat je eerder hebt gehad.

Met **Nieuwsbrieven opruimen** maakt de routine één to-do per gebied, Werk en Persoonlijk, met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je kiezen voor **Houden** of **Afmelden**. Met Afmelden gebruikt de routine de eenkliklink van de mailinglijst, of stuurt hij vanaf jouw adres een e-mail om je af te melden als versturen is ingeschakeld. Anders meldt The Machine je af via de pagina van de mailinglijst in zijn eigen browser. Jij handelt zelf een login, captcha of keuzes op die pagina af. Op de regel staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do's van een mailinglijst, maar wel de e-mails blijven ontvangen? Zeg dan in de chat bij een bericht van die lijst: "Voor deze lijst is geen enkele to-do nodig".

Ontvangstbewijzen, bestellingen en betalingsmeldingen worden overgeslagen. E-mail die via een groepsadres is binnengekomen, zoals een Google Group, staat onder de naam van de schrijver. De routine meldt je nooit af voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er op de regel **Zelf afmelden**.

Met **Spam opruimen** maakt de routine één to-do per gebied met e-mails van onbekende afzenders die op spam lijken. Bij elke e-mail kun je kiezen voor **Spam** of **Geen spam**. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert die als spam. De routine controleert elk uur, dus spam staat er meestal al voordat je erbij bent. Nieuwe spam komt bij dezelfde to-do zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de routine e-mail niet naar spam verplaatsen. Dan geeft **Spam** een link om de e-mail in Gmail te markeren. The Machine onthoudt de afzender als spam. Als er geen e-mailaccount is gekoppeld, staat er **Mail koppelen** in plaats van **Toevoegen**.

Onbekend betekent dat je die persoon nooit zelf hebt gemaild. Een "Re:" telt alleen als gesprek in een thread waarin je zelf hebt geschreven. E-mail die via een groepsadres is binnengekomen, zoals een Google Group, telt mee onder de naam van de schrijver, nooit onder die van de groep.

Over een afzender waarvoor je **Geen spam** hebt gekozen, wordt je in die mailbox niet opnieuw gevraagd. Komt een afzender die je op de to-do of in je mailbox als spam hebt gemarkeerd toch weer in die mailbox terecht, dan staat de e-mail op de volgende to-do met de melding **Eerder als spam gemarkeerd** en is **Spam** al gekozen. Eén tik bevestigt dit.

Met **Spam** verplaats je alleen die e-mail, nooit de rest van het gesprek. E-mail via een groep of mailinglijst wordt elke keer opnieuw beoordeeld. E-mail die je zelf naar spam hebt verplaatst, helpt de routine ook vergelijkbare e-mails te herkennen.

Er verandert niets totdat je dit bevestigt op de to-do of ja zegt in [Praten](talk-live.md). Tik op een afzender om eerst de e-mail te lezen: hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen laden. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat je de e-mail hebt geopend.

Over afzenders waarover je al hebt beslist, word je niet opnieuw gevraagd. Op een dag zonder nieuwsbrieven of spam wordt geen to-do aangemaakt. Deze to-do's sturen nooit een melding.

Zodra je over alle afzenders hebt beslist, staat er op de to-do dat die klaar is en staat **Als gedaan markeren** erop.

Met **Dagelijks overzicht** kiest de routine één keer per dag de paar onderdelen uit nieuwsbrieven die je tijd waard zijn. Die komen samen in één to-do. Bij elk onderdeel staat in één regel waarom het voor jou relevant is. Tik erop om de e-mail te lezen of gebruik **Openen in je mail**. De routine kijkt alleen naar nieuwsbrieven, nooit naar e-mail van mensen, ontvangstbewijzen of afzenders waarvan je je hebt afgemeld. Ook e-mails die je al hebt gelezen worden overgeslagen. Is er niets bijzonders, dan komt er geen to-do.

De routine leert waar je in geïnteresseerd bent op basis van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk onderdeel. De onderwerpen waarop de routine selecteert, staan op de routinekaart onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg zelf een onderwerp toe. Gestreepte onderwerpen heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht en verstuurt nooit een melding.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI daarover één korte vraag, met een daglimiet om het betaalbaar te houden. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden wijzigt, werkt de routine net als elke andere routine op basis van jouw woorden.

Met **Verjaardagen** maakt de routine een to-do voor elk belangrijk contact dat vandaag jarig is: mensen aan wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elke to-do staat een korte felicitatie die is opgesteld op de plek waar je meestal met die persoon praat, zoals hun WhatsApp-chat of je e-mailthread, en in hun taal. De felicitatie wordt pas verstuurd als jij dat doet. Op een dag zonder verjaardagen komt er geen to-do.

Verjaardagen komen uit je agenda's: verjaardagsevenementen van Google en de verjaardagsagenda, die elke ochtend wordt gelezen, ook als die agenda's niet zijn gesynchroniseerd; de verjaardagsagenda van Outlook; je Google-contacten op een zelfgehoste Machine; en een datumveld met de naam Birthday bij een persoon in de Graph. Als nergens een verjaardag staat, laat het resultaat **Nog geen verjaardagsgegevens** zien en vertelt het hoe je gegevens kunt toevoegen.

Met **Verjaardagen importeren uit Facebook** biedt een to-do, zodra Verjaardagen aanstaat, aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren** en The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de namen en verjaardagen van je vrienden. Hij laat zien hoeveel verjaardagen hij heeft gevonden en wie overeenkomt met mensen in je Graph op basis van voor- en achternaam. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard op de pagina van elke persoon: de verjaardag en de Facebook-profielfoto van iemand die nog geen foto heeft. Een verjaardag of foto die je daar instelt, blijft staan. Een foto die iemand al heeft, wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de pagina niet vanzelf opnieuw. Dat gebeurt met **Opnieuw importeren** op de to-do. In de browser moet je bij Facebook zijn ingelogd. Zo niet, tik dan op **Inloggen bij Facebook** op de to-do en log daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niemand in je Graph heeft, worden geteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Iemand met een naam die al in je Graph voorkomt, of iemand die je permanent hebt verwijderd, wordt overgeslagen. Je krijgt alleen verjaardagsherinneringen voor mensen aan wie je schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die personen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

**Abonnementen en proefperiodes** leest één keer per maand je ontvangstbewijzen, facturen en verlengingsberichten en zet je abonnementen samen in één to-do. Daarin staat wat elk abonnement kost, wanneer de volgende afschrijving is en of een proefperiode afloopt of de prijs omhooggaat. Alleen abonnementen waar de routine zeker van is, worden vermeld. Wordt er niets gevonden, dan komt er geen to-do.

Kies bij elk abonnement **Houden** of **Opzeggen**. Over een abonnement dat je houdt, wordt je niet opnieuw gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzegpagina of een concept waarin je vraagt om het abonnement op te zeggen. Dat wordt pas verstuurd als jij dat doet. Tussen de maandelijkse controles door checkt de routine elke dag en maakt hij een to-do als een proefperiode of verlenging binnen 7 dagen wordt afgeschreven.

Wil je dat The Machine dit op de website van de aanbieder regelt, bijvoorbeeld door over te stappen naar een gratis abonnement? Vraag dat in de chat van de to-do. Dat is jouw toestemming: The Machine doet het in zijn browser. Voor alles wat verder gaat dan je hebt gevraagd, wacht hij op je bevestiging. Zie [Doe het](do-it.md).

Met **Contact houden** krijg je af en toe een herinnering om contact op te nemen met iemand die je na aan het hart ligt, maar alleen als daar een goede reden voor is. Kies op de kaart wie erbij hoort uit een korte lijst van mensen met wie je zelf al maanden heen en weer schrijft. Of tik op **Iemand anders** om op naam of adres iemand anders in je Graph te zoeken. Met Enter voeg je de beste overeenkomst toe, met Esc sluit je het venster. Werkcontacten en collega's staan daar niet tussen. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je veel langer dan normaal geen contact hebt gehad en er iets concreets is om over te praten: nieuws dat die persoon heeft gedeeld, ook uit het overzicht op hun pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum die nog in de toekomst ligt, zoals een verhuizing volgende maand, wordt vlak na die dag opnieuw bekeken, samen met de nieuwste berichten. Er komt één to-do met de reden en een kort bericht, opgesteld op de plek waar je meestal met die persoon praat en in diens taal. Het bericht wordt pas verstuurd als jij dat doet. Is er niets te zeggen, dan komt er geen to-do.

De routine stuurt maximaal twee herinneringen per week, één per persoon per maand en geen herinnering aan iemand met wie je pas nog hebt gepraat. Met **Niet nodig** bij een herinnering wacht de routine langer voordat hij die persoon opnieuw voorstelt. Elke volgende keer wordt die wachttijd langer.

De routine verstuurt nooit een melding en blijft Persoonlijk. Hij wordt nooit gedeeld met een Werk-Fleet, gebruikt nooit werk als basis, zoals wat er in je Werk-accounts is binnengekomen of een belofte of feit over werk, en stelt berichten op in een gesprek buiten het werk als je dat hebt.

**Tweedehandsvondsten** volgt een zoekopdracht op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de filters die je wilt, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt zelf filters in gewone woorden toevoegen, zoals “onder 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een aparte routine. Voeg de routine dus opnieuw toe voor een volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. Prijs, afstand en woorden die je hebt uitgesloten, controleert hij eerst met gewone code.

Elke nieuwe advertentie die aan de voorwaarden voldoet, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving, en de verkoper aan de hand van recensies, beoordeling en accountleeftijd. De goede advertenties komen samen in één to-do, elk met een foto, titel, prijs en oordeel in één regel. Tik op een advertentie om die in de browser van The Machine te openen.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd. Het aantal loopt op en je krijgt opnieuw een melding, want goede deals zijn snel weg. Markeer de to-do als gedaan en de volgende vondst komt in een nieuwe to-do. Een uitvoering zonder goede vondsten verandert niets.

De routine blijft beleefd en goedkoop: per uitvoering wordt de zoekopdracht één keer gelezen, worden maximaal 6 advertenties geopend met een pauze ertussen en worden maximaal 40 advertenties per dag gecontroleerd, voor al je zoekopdrachten samen. Elke controle bestaat uit één korte vraag aan je AI met één foto. De eerste uitvoering controleert de nieuwste advertenties en markeert de rest als gezien. Latere uitvoeringen laten dus alleen nieuwe advertenties zien.

Als de site vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, laat een to-do dat weten. Met **Openen** bekijk je de site in de browser van The Machine. Log zelf in of voer daar zelf de controle uit. Bij de volgende uitvoering leest de routine de site opnieuw. The Machine logt nooit voor je in, lost nooit een controle voor je op en neemt nooit contact op met een verkoper, biedt nooit en koopt nooit.

Met **Zoekopdracht wijzigen** op de routinekaart stel je een nieuw adres of nieuwe filters in. Met **Wanneer wijzigen** kies je een ander ritme, zoals “elke 6 uur”.

**Nabestellingen** leest orderbevestigingen van webwinkels in je mail en merkt op wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je iets waarschijnlijk weer nodig hebt, maakt de routine een to-do met het artikel, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** open je [de checkout van de winkel](shop.md) met hetzelfde artikel en dezelfde hoeveelheid, als The Machine een overeenkomst kan bevestigen. Lukt dat niet, dan opent hij daar de pagina van het artikel. Controleer je bestelling en betaal op de pagina van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde artikel met een regelmatig tussenpoos nodig. Een eenmalige aankoop of een ongewoon lange tussenpoos levert dus geen to-do op. Voorlopig leest de routine bestellingen bij winkels die Shopify gebruiken. Je AI leest per uitvoering alleen nieuwe bestelberichten van die winkels, met één korte vraag. Deze to-do's versturen nooit een melding. Als je het artikel opnieuw bestelt, wordt de openstaande to-do gesloten.

**Verbanden leggen** leest één keer per week recente threads naast elkaar en zoekt naar werk dat alleen opvalt als je verschillende threads met elkaar combineert. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een reservering.

De routine maakt maximaal vier to-do's per week. In elke to-do staan de berichten die met elkaar zijn gecombineerd, met een concept of plan dat klaarstaat. Werk en Persoonlijk worden nooit gecombineerd. Een zwak verband, een datum die al voorbij is of iets waar een to-do al over gaat, levert geen to-do op. Threads die de routine al eens heeft gecombineerd, worden niet opnieuw gecombineerd. Als er een week lang niets duidelijk is, staat er **Niets nieuws**.

De routine leest elke thread één keer en leest die alleen opnieuw als er een nieuw bericht binnenkomt. Zo kost een week je AI maar een paar korte vragen. Met **Nu uitvoeren** kijkt de routine meteen. Met **Probeer het** bij **Bewerken** zie je wat hij zou maken, zonder dat er to-do's worden aangemaakt.

**Wat is er veranderd?** vergelijkt elke week nieuwe berichten met oudere berichten in je e-mail en chats, zoals Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom en meer. De routine vergelijkt ook berichten uit verschillende apps met elkaar: een WhatsApp-bericht kan veranderen wat er maanden geleden in een e-mail stond. Werk en Persoonlijk worden nooit met elkaar vergeleken. De routine is nog niet voor iedereen beschikbaar. Hij staat alleen onder Sjablonen op Machines waar hij is aangezet.

Een functie die je hebt uitgebracht, kan een bezwaar van een koper wegnemen. Een aanbeveling kan aansluiten bij een nieuwe behoefte. Of een besluit dat je hebt uitgelegd, kan gebaseerd zijn op een aanname die niet meer klopt.

In een to-do staat duidelijk wat er is veranderd en waarmee het wordt vergeleken, zoals "Acme zegt nu dat exporteren beschikbaar is; in hun e-mail van maart stond dat het ontbrak" of "je WhatsApp-bericht van maart". De to-do bevat beide berichten en een concept of vergelijking.

Er wordt nooit automatisch iets verstuurd. Check-ins, jubilea, nieuwsbrieven en nieuws waarin niets is veranderd, leveren geen to-do op. Met **Niet nodig** sluit je die eerdere thread uit, ook als er een andere update binnenkomt. De routine controleert een selectie en maakt maximaal vier to-do's per week, dus hij kan een overeenkomst missen. Met **Stoppen** beëindig je de controles.

**Ontdekkingen** zoekt één keer per week op het web naar dingen die je aanpak kunnen veranderen: een subsidie of deadline die bij je werk past, een regel die invloed heeft op een project of een beter hulpmiddel voor een probleem in je to-do's. De routine gebruikt je projecten, to-do's die al dagen openstaan, wat hij over je heeft geleerd en je interesses in het overzicht. Het is heel normaal dat hij niets vindt. Dan komt er geen to-do.

Werk en Persoonlijk worden apart bekeken. Elke vondst wordt daar een rustige to-do met een korte uitleg en links naar de bronnen. De routine zoekt nooit twee keer per week naar hetzelfde en laat je nooit twee keer dezelfde pagina zien. Met **Niet nodig** en een reden kun je de routine bijsturen. Twee vondsten over hetzelfde onderwerp zorgen ervoor dat hij ermee stopt. Met **Doe het** bij een vondst wordt er alleen gelezen en een concept opgesteld. Inschrijven of versturen wacht op jouw toestemming.

Wat een zoekopdracht verstuurt, bestaat alleen uit gewone Engelse woorden, woorden uit je onderwerpen voor het overzicht en dit jaar of volgend jaar, zoals “small software firm innovation grant”. Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, getallen en adressen. Als je de woorden wijzigt, heeft dat invloed op waar de routine naar zoekt, maar hij blijft zijn eigen code gebruiken. De wijzigingen veranderen nooit wat een zoekopdracht mag versturen.

Zoekopdrachten verlopen via de zoekfunctie op het web die je Machine al heeft. Elke uitvoering heeft een limiet voor zoekopdrachten en AI-gebruik en stopt zodra die limiet is bereikt.

Zolang de routine van een sjabloon de woorden van dat sjabloon gebruikt, draait hij op eigen code, zonder je AI-abonnement. Spam opruimen toont bijvoorbeeld eerst nieuwe e-mail van onbekende afzenders met code en stelt je AI alleen één korte vraag als dat nodig is. Contact houden stelt alleen vragen over de een of twee mensen die de routine heeft geselecteerd. Zodra je de woorden wijzigt, werkt de routine net als elke andere routine op basis van jouw woorden.

Nieuwsbrieven opruimen en Spam opruimen blijven één to-do maken met een keuze per e-mail. Een bewerkte Verjaardagen toont het resultaat en maximaal één concept, geen aparte to-do per persoon. Met **Terug naar het sjabloon** bij **Bewerken** herstel je de oorspronkelijke woorden.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Bij elk resultaat staat **Klaargezet**, **Niets nieuws** (met de reden) of **Lukte niet** (met de reden). Een uitvoering die eindigt zonder resultaat telt als mislukt, nooit als voltooid.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen niets, antwoorden niet, plaatsen niets en veranderen niets. Ze openen pagina's die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende sites. Ze openen nooit een adres dat is verzonnen om gelezen informatie mee te sturen. Alleen een sjabloon kan e-mail aanpassen, en alleen wat je bevestigt op de bijbehorende to-do.

Als een routine uiteindelijk een bericht moet plaatsen of versturen, voert hij alles tot die stap uit en toont hij het concept, bijvoorbeeld **Zou plaatsen op X:**. Na een echte uitvoering krijg je het als to-do om goed te keuren. Bij een test zie je het alleen.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop noemt de stap, zoals **Bericht voorbereiden**: die stap maakt het bericht klaar, maar plaatst niets. Je plaatst het vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waar je dat kunt doen.

De to-do begint in het gebied van het account van waaruit het bericht wordt verstuurd, zoals Werk voor het X-account van je bedrijf. Je hoeft dus nooit te kiezen waar de to-do thuishoort.

Een uitvoering kan gebruikmaken van je [skills](skills.md) die aanstaan. De routine kiest ze op basis van wat hij doet en leest alleen de skills die van toepassing zijn helemaal. De gebruikte skills staan bij **Gebruikt:** in het resultaat. Een skill laat een routine nooit iets versturen of veranderen.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte preview. Met **Meer tonen** of een tik erop open je het resultaat.

Elke uitvoering kent het vorige resultaat, zodat de routine kan vertellen wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept maken voor leeswerk dat elke keer hetzelfde is, zoals welke e-mails of wijzigingen op GitHub hij moet bekijken. Bij volgende uitvoeringen controleert hij die eerst met gewone code. De AI kiest alleen wat relevant is en schrijft het op, met minder tokens. Een recept leest alleen. Werkt het niet meer, dan voert de routine de stappen zelf uit en herstelt hij het recept. Je vindt het onder **Geavanceerd: scriptstappen** in het ⋯-menu.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als je AI-abonnement weinig gebruik over heeft, net als al het andere werk op de achtergrond. Met **Nu uitvoeren** voer je de routine meteen uit, vóór geplande uitvoeringen. Het resultaat verschijnt op de kaart zodra het klaar is. Als een uitvoering vastloopt of die dag niet kan starten, staat er dat die niet is gelukt. De volgende uitvoering probeert het opnieuw.

## De routine wijzigen of stoppen

Deze opties staan in het ⋯-menu van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Het tijdstip van uitvoering en de eerdere resultaten blijven behouden. Met **Wanneer wijzigen** stel je een nieuw ritme in je eigen woorden in, zoals "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** voer je de nieuwe woorden één keer uit en zie je het resultaat daar. De routine blijft zoals die was totdat je op **Opslaan** tikt.

Met **Pauzeren** stop je de uitvoeringen tot je op de kaart **Hervatten** kiest. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Wat er tijdens het pauzeren is gemist, wordt daarna niet alsnog uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Er is plek voor maximaal 20 routines, inclusief gepauzeerde routines. Stop een routine om er een toe te voegen.

Als je op de to-do van een routine **Wijzigingen vragen** gebruikt of iets in de chat schrijft dat voor elke uitvoering geldt, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Dat staat op de to-do en in de chat onder het antwoord. Je ziet wat er in de woorden van de routine verandert. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** behoud je de huidige routine. Een aanpassing die alleen voor dat concept geldt, levert geen aanbod op.

## Geavanceerd: scriptstappen

Je hebt geen script nodig. Beschrijf in je eigen woorden wat een routine moet doen en je Machine bedenkt de rest.

Voor ervaren gebruikers kan een routine ook eigen opdrachten uitvoeren op je Machine. Kies **Geavanceerd: scriptstappen** in het ⋯-menu. **Bewerken** toont de stappen alleen als de routine er al een aantal heeft. Met **Gegevens ophalen** wordt eerst een opdracht uitgevoerd, in de bijbehorende map, of in je thuismap als het veld leeg is, gedurende maximaal het opgegeven aantal seconden. Wat de opdracht uitvoert, kan de routine gebruiken. Als er geen tekst is opgegeven, is de uitvoer het resultaat.

Als twee uitvoeringen op dezelfde manier mislukken, controleert je Machine of een skill uitstaat, een opdracht of map ontbreekt of niet toegankelijk is, of een zoekpagina niet beschikbaar is. Als dat zo is, laat hij dat één keer weten en wacht hij. Open de routine om het probleem op te lossen. Automatische uitvoeringen worden hervat zodra de instellingen weer werken. Een routine die je hebt gepauzeerd, blijft gepauzeerd.

Tijdelijke storingen, gebruikslimieten, time-outs van de browser en **Niets nieuws** zetten een routine niet stil. **Probeer het** telt niet mee als een van de twee mislukte uitvoeringen.

Met **Controle** gebruik je het resultaat als invoer na de uitvoering. Als de opdracht eindigt met een fout, toont de uitvoering **Lukte niet** met de melding van de controle. Een mislukte opdracht bij Gegevens ophalen wordt op dezelfde manier weergegeven.

Een opdracht is één regel en wordt zonder shell uitgevoerd: geen pipes of variabelen. Scriptstappen zijn van jou en worden alleen op je dashboard ingesteld. Een testuitvoering en **Probeer het** voeren ook de opdracht voor Gegevens ophalen uit en geven dat aan. Ze versturen en bewaren nog steeds niets. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Vanuit je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine die en biedt hij taken die als routine geschikt zijn aan onder **Voorgesteld**. Hij verandert de taken nooit. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je correcties aan de taak blijven behouden. Wat de taak heeft verstuurd of geplaatst, wordt weggelaten. Een taak die een script uitvoerde of las wat een scripttaak had verzameld, neemt dat mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** vraagt de routine nooit meer naar die taak. Een taak die je eraan herinnerde iets te doen, verschijnt in plaats daarvan als aanbod voor een terugkerende to-do bij To-do's.

Voordat je een suggestie toevoegt, kun je die net als elke andere routine wijzigen via **Bewerken** en **Wanneer wijzigen** in het ⋯-menu. Met **Opnieuw uitvoeren** voer je de routine meteen uit met de huidige woorden, zodat je nieuwere resultaten kunt zien, bijvoorbeeld na een rustig weekend. De routine leest alleen, wordt per tik één keer uitgevoerd en vervangt het oude resultaat door het nieuwe.

Er kunnen maximaal drie suggesties tegelijk klaarstaan. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem weer aanzetten in OpenClaw. Met **Houden** blijven beide taken lopen.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je regelmatig doet en stelt voor om daar een routine van te maken onder **Voorgesteld**, ook zonder OpenClaw. Hij kijkt naar:

- dezelfde opdracht die drie keer of vaker achter elkaar voorkomt, zoals elke maandag "de openstaande supporttickets samenvatten";
- een e-mail die je regelmatig verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en updates die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- e-mails die je een voor een naar dezelfde persoon doorstuurt, zoals school- en clubmails naar je partner. Een wekelijks overzicht voor die persoon voorkomt dat je de mails steeds moet doorsturen;
- hetzelfde verzoek dat je regelmatig beantwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Elke suggestie vertelt wat de routine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 e-mails in 3 weken doorgestuurd naar Sam". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk bijvoorbeeld aan een samenvatting voor je team, een briefing voor een wekelijks gesprek, een overzicht van support- of ontwikkelwerk, inzicht in je cijfers of een overzicht van nieuwsbrieven die je ontvangt.

De routine stelt alleen dingen voor die specifiek voor jou zijn en duidelijk nuttig zijn. Een nieuwsoverzicht is bijvoorbeeld alleen gebaseerd op je eigen nieuwsbrieven, nooit een algemeen overzicht. Past niets, dan komt er geen suggestie.

De routine kijkt maximaal één keer per dag en voegt maximaal één nieuwe suggestie per week toe, zonder melding. Met **Nee, bedankt** komt die suggestie niet opnieuw terug. Doorgestuurde berichten en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en Persoonlijk niet worden vermengd. Alles blijft op je Machine. Een to-do die je regelmatig afsluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelf uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "de huur betalen op de eerste dag van de maand" en een routine voor "elke vrijdag vertellen welke deals stil zijn gevallen".
