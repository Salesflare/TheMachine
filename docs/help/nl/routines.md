---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en op vaste momenten doet, zoals elke maandag een overzicht van je open deals. Hij leest alleen.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: e1300bc2603b37e8
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één zin wat hij moet doen en wanneer: "vat elke maandag om 9 uur mijn open deals samen" of "zet elke werkdag ’s ochtends de mails op een rij waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Zonder tijdstip wordt de routine om 8:00 uitgevoerd. De tijd is die van je Machine. De eerste uitvoering geeft de routine een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd, zodat je ziet wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** laat je de routine daarna op vaste momenten uitvoeren, met **Wijzigen** probeer je andere woorden of een nieuwe naam en met **Annuleren** verwijder je de routine.

## Een routine aanvragen in een chat

Vraag het gewoon in de chat van een to-do, in je chat met The Machine of in [Praten](talk-live.md): "kunnen we dit elke week herhalen?", "houd dit in de gaten", "doe dit elke eerste maandag tot en met 15 juni". De routine wordt meteen aangezet, zonder test. In de chat zie je de naam, het schema en het volgende tijdstip, met **Openen** en **Wijzigen**.

Een routine die je bij een to-do aanvraagt, bouwt daarop voort: bij elke uitvoering leest hij wat er uit die to-do is gekomen en naar wie je al hebt geschreven, zodat niemand twee keer hetzelfde bericht krijgt. Op de to-do staat "Wordt elke woensdag herhaald", ook als hij is afgerond. Tik erop om de routine te openen.

Als er bij een uitvoering berichten klaarstaan om te schrijven, worden er maximaal drie samengevoegd in één to-do. Je kunt ze controleren en **Versturen**. Er wordt niets automatisch verstuurd. Een resultaat zonder bericht krijg je als melding. Als er niets nieuws is, hoor je niets.

Vraag er op dezelfde manier naar: "wat doe je elke week voor me?", "zet dat op 9 uur", "pauzeer hem", "voer hem nu uit", "stop met herhalen". Als een antwoord zegt dat er iets is ingepland, klopt dat: voordat je het antwoord ziet, controleert The Machine het aan de hand van je routines.

## Wanneer er iets gebeurt

Een routine kan ook worden uitgevoerd wanneer er een bericht binnenkomt. Begin met "telkens wanneer", beschrijf dan wat er gebeurt, gevolgd door een komma en wat er moet gebeuren: "telkens wanneer een klant een bug meldt, controleer GitHub op bestaande meldingen en bereid een vervolgbericht voor". Voeg een voorwaarde toe met "alleen als": "telkens wanneer er een factuur binnenkomt, alleen als die hoger is dan 1.000, voeg je hem toe aan mijn spreadsheet".

De testrun heet **Testen op basis van geschiedenis**: je ziet welke berichten van de afgelopen 14 dagen de routine zouden hebben gestart. Er wordt niets uitgevoerd. In een drukke inbox controleert hij de nieuwste paar honderd berichten en geeft hij aan hoe ver terug hij is gekomen. Als je berichten pas later beginnen, bijvoorbeeld omdat je net een mailbox hebt gekoppeld, geeft hij aan waar ze beginnen. Met **Testen op basis van geschiedenis** op de kaart voer je de test opnieuw uit. Op de kaart staat **Wanneer** en wat er gebeurt, in plaats van een schema.

Met **Probeer het met het nieuwste bericht** wordt de routine vervolgens echt uitgevoerd voor het nieuwste gevonden bericht. Je ziet het resultaat en wat hij heeft gelezen en weggelaten. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** wordt een ander bericht gebruikt.

Kies **Uitvoeren wanneer…** bij een skill onder Leren > Skills om een skill op deze manier uit te voeren. De kaart vermeldt de naam van de skill.

De routine kijkt naar mails en chats, tenzij je een dienst noemt ("op Slack", "via e-mail") of meetings ("een meetinguitnodiging"). Noem een adres of domein ("iedereen bij acme.com") om alleen die berichten in de gaten te houden. Noem een bedrijf, Werk of Persoonlijk om de routine binnen dat gebied te houden.

De routine kijkt alleen naar berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, voor wat een pas gekoppelde account als eerste binnenbrengt, voor je eigen berichten of voor iets wat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft binnen het gebied van de berichten waardoor hij is gestart: hij leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten staan, net als bij andere routines, voor je klaar op een to-do.

Eerst worden eenvoudige voorwaarden gecontroleerd: het soort bericht, wie het heeft verstuurd en het gebied ervan. Alleen als je woorden beoordeling vereisen, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een dagelijkse limiet, zodat het goedkoop blijft.

Berichten in één gesprek starten één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start 12 uur lang geen nieuwe. Een privébericht op Slack telt als één gesprek; bij een kanaal wordt gekeken naar de threads. Een nieuw antwoord van een klant in een Intercom-gesprek telt als een nieuw bericht en het kleine model leest dat antwoord.

Een uitvoering die nog bezig is, neemt nieuwe berichten uit hetzelfde gesprek mee. Als er tegelijk berichten in meerdere gesprekken binnenkomen, krijgt elk gesprek een eigen uitvoering, na elkaar.

Op de kaart staat hoeveel uitvoeringen per dag worden gestart: maximaal 50, tenzij je een ander aantal kiest. Bij **Wanneer wijzigen** kun je bij Uitvoeringen per dag kiezen uit 20, 50, 100 of Geen limiet. Als de dagelijkse limiet is bereikt, staat op de kaart Gepauzeerd voor vandaag en hoeveel berichten zijn overgeslagen. Als je de limiet verhoogt, gaat de routine meteen weer aan.

Ook met Geen limiet gelden de dagelijkse limiet voor berichten die het kleine model controleert en je gebruiksbudget. Daarnaast geldt het dagelijkse gebruiksbudget van elke routine: als dat op is, wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** wissel je tussen een schema en de formulering "telkens wanneer ...". Met **Pauzeren** stopt de routine met kijken. Na **Hervatten** gaat hij verder met wat daarna binnenkomt.

## Sjablonen

Onder **Sjablonen** onderaan Routines zet je met **Toevoegen** een kant-en-klare routine aan. Die wordt meteen één keer uitgevoerd en daarna elke ochtend om 7:30 (Spam opruimen elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen, Wat is er veranderd? en Ontdekkingen één keer per week, Abonnementen en proefperiodes één keer per maand). Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** pas je die woorden of de naam aan.

Op een nieuwe Machine kunnen sommige routines al aanstaan: Verjaardagen, Abonnementen en proefperiodes en Ontdekkingen. Elke routine wordt vanzelf aangezet zodra er iets voor is: een verjaardag die hij kent, afschrijvingen in oudere mail of iets om op te zoeken en een AI die op internet kan zoeken.

Op de kaart staat **The Machine heeft dit voor je aangezet**. De eerste to-do heeft de knop **Uitzetten**. Een routine die je ooit hebt gehad, gepauzeerd of gestopt, komt nooit vanzelf terug.

Als GitHub of Stripe is gekoppeld, begint de lijst met een voorbeeld van een routine die wordt uitgevoerd wanneer er iets gebeurt:

- “Telkens wanneer een controle op main in GitHub mislukt, vertel me wat er kapot is en waarom”
- “Telkens wanneer een Stripe-betaling mislukt, maak een vriendelijke e-mail aan de klant als concept”

Met **Toevoegen** zie je eerst de test op basis van geschiedenis. Met **Toevoegen** daar wordt de routine bewaard. Wat de routine je vertelt, staat op de kaart en in een melding. Een concept staat voor je klaar op een to-do. Het voorbeeld verdwijnt zodra een van je routines op die dienst wordt uitgevoerd.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer per week, van minstens 5 afzenders), staat er boven je to-do’s hoeveel nieuwsbrieven er zijn binnengekomen en wat de routine zou doen, met **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als je in een week minstens 5 mails zelf naar spam hebt verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen** hier. Met **Nee, bedankt** wordt hij niet opnieuw aangeboden. Een sjabloon dat je eerder hebt gehad, wordt nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** wordt per gebied (werk en persoonlijk) één to-do gemaakt met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je **Houden** of **Afmelden** kiezen. Afmelden gebeurt via de eenkliklink van de mailinglijst of, als versturen is ingeschakeld, via een afmeldmail vanaf jouw adres. Anders meldt The Machine je af op de pagina van de mailinglijst in zijn eigen browser. Je moet zelf inloggen, een captcha invullen of keuzes maken. Op de regel staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do’s meer van een mailinglijst, maar de mails wel blijven ontvangen? Zeg dan in de chat bij een nieuwsbrief: "Voor deze lijst hoeft er geen to-do te worden gemaakt".

Ontvangstbewijzen, bestellingen en betalingsmeldingen worden overgeslagen. Mail die via een groepsadres is binnengekomen, zoals een Google Group, wordt vermeld onder de naam van de afzender en meldt je nooit af voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat op de regel **Zelf afmelden**.

Met **Spam opruimen** wordt per gebied één to-do gemaakt met mails van onbekende afzenders die op spam lijken. Bij elke mail kun je **Spam** of **Geen spam** kiezen. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert de mail als spam. De routine controleert elk uur, dus spam staat meestal al klaar voordat je eraan toekomt. Nieuwe spam wordt toegevoegd aan dezelfde to-do zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de routine geen mail naar spam verplaatsen. In dat geval bevat **Spam** een link waarmee je de mail in Gmail kunt markeren. The Machine onthoudt de afzender als spam. Als er geen mailaccount is gekoppeld, staat bij het sjabloon **Mail koppelen** in plaats van **Toevoegen**.

Onbekend betekent dat je de afzender nooit hebt geschreven. Een "Re:" telt alleen als gesprek in een thread waarin jij hebt geschreven. Mail die via een groepsadres is binnengekomen, zoals een Google Group, telt onder de naam van de afzender, nooit onder de groep.

Er wordt niet opnieuw naar een afzender gevraagd als je **Geen spam** hebt gekozen in die mailbox. Als mail van een afzender die je als spam hebt gemarkeerd, op de to-do of in je mailbox, opnieuw in die mailbox terechtkomt, verschijnt die in de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** al geselecteerd. Eén tik bevestigt je keuze.

Met **Spam** wordt alleen die e-mail verplaatst, nooit de rest van het gesprek. Mail via een groep of mailinglijst wordt elke keer opnieuw beoordeeld. Mails die je zelf naar spam hebt verplaatst, helpen ook bij het herkennen van vergelijkbare mails.

Er verandert niets totdat je je keuze bevestigt op de to-do of ja zegt in [Praten](talk-live.md). Tik op een afzender om eerst de e-mail te lezen. Hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen laden. Vanuit Spam opruimen worden afbeeldingen van internet niet geladen, zodat de afzender niet kan zien dat je de mail hebt geopend.

Over afzenders waarover je een keuze hebt gemaakt, wordt je niets meer gevraagd. Een dag zonder nieuwsbrieven of spam levert geen to-do op. Deze to-do’s sturen nooit een melding.

Als je voor alle afzenders een keuze hebt gemaakt, staat er op de to-do dat hij klaar is en verschijnt **Als gedaan markeren**.

Met **Dagelijks overzicht** worden één keer per dag de paar nieuwsbrieffragmenten gekozen die je tijd waard zijn, samengevoegd in één to-do. Bij elk fragment staat in één regel waarom het voor je relevant is. Tik erop om de e-mail te lezen of gebruik **Openen in je mail**. Het gaat alleen om nieuwsbrieven, nooit om mail van mensen, ontvangstbewijzen of afzenders waarvoor je je hebt afgemeld. Ook mail die je al hebt gelezen wordt overgeslagen. Als niets eruit springt, wordt er geen to-do gemaakt.

De routine leert waar je in geïnteresseerd bent op basis van wat je opent, een ster geeft of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk fragment. De onderwerpen waarop de routine zich richt, staan op de kaart van de routine onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg er zelf een toe. Gestreepte onderwerpen heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht en stuurt nooit een melding.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI er één korte vraag over, met een dagelijkse limiet, zodat het goedkoop blijft. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden aanpast, wordt de routine net als elke andere routine uitgevoerd op basis van jouw woorden.

Met **Verjaardagen** wordt voor elk dierbaar contact dat vandaag jarig is een to-do gemaakt: mensen aan wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elke to-do staat een korte felicitatie als concept, op de plek waar je meestal met die persoon praat, zoals hun WhatsApp-chat of je e-mailthread. De felicitatie is in hun taal. Hij wordt alleen verstuurd als jij dat doet. Een dag zonder verjaardagen levert geen to-do op.

Verjaardagen komen uit je agenda’s (de verjaardagsafspraken van Google en de agenda Verjaardagen, die elke ochtend wordt gelezen, ook als die niet is gesynchroniseerd, en de agenda Verjaardagen van Outlook), je Google-contacten op een zelfgehoste Machine en een datumveld met de naam Birthday bij een persoon in Graph. Als er nog geen verjaardag is opgeslagen, staat in het resultaat **Nog geen verjaardagsgegevens** met uitleg over hoe je gegevens kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen aanstaat, biedt een to-do aan om de verjaardagspagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de naam en verjaardag van elke vriend uit. Je ziet hoeveel verjaardagen hij heeft gevonden en met welke personen in Graph de namen overeenkomen, op basis van voor- en achternaam. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard op de pagina van elke persoon: de verjaardag en, voor iemand die nog geen foto heeft, de profielfoto van Facebook. Een verjaardag of foto die je daar hebt ingesteld, blijft staan. Een bestaande foto wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de gegevens niet vanzelf opnieuw. Dat doe je met **Opnieuw importeren** op de to-do. In de browser moet je zijn ingelogd bij Facebook. Zo niet, tik dan op **Inloggen bij Facebook** op de to-do en log daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niemand in Graph kent, worden geteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Namen die al bij iemand in Graph horen, of die van iemand die je permanent hebt verwijderd, worden overgeslagen. Verjaardagsherinneringen krijg je nog steeds alleen voor mensen aan wie je schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die personen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

Met **Abonnementen en proefperiodes** worden je ontvangstbewijzen, facturen en berichten over verlengingen één keer per maand gelezen. Je abonnementen komen in één to-do te staan, met de prijs, de volgende afschrijfdatum en een melding als een proefperiode afloopt of een prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, komt er geen to-do.

Kies voor elk abonnement **Houden** of **Opzeggen**. Naar een abonnement dat je houdt, wordt niet opnieuw gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de pagina waarop je kunt opzeggen of een concept waarin je vraagt om het abonnement op te zeggen. Dat wordt pas verstuurd als jij dat doet. Tussen de maandelijkse controles kijkt de routine elke dag of een proefperiode of verlenging binnen 7 dagen wordt afgeschreven. Als dat zo is, maakt hij een to-do.

Wil je het abonnement op hun website laten aanpassen, bijvoorbeeld naar een gratis abonnement? Vraag dat in de chat van de to-do. Daarmee geef je toestemming: The Machine voert de actie uit in zijn browser. Voor alles wat buiten je verzoek valt, vraagt hij eerst om bevestiging. Zie [Doe het](do-it.md).

Met **Contact houden** krijg je af en toe een seintje om contact op te nemen met iemand die je dierbaar is, maar alleen als daar echt een reden voor is. Kies op de kaart wie erbij hoort uit een korte lijst met mensen met wie je zelf over en weer schrijft, al een paar maanden lang. Tik op **Iemand anders** om op naam of adres te zoeken naar iemand anders in Graph. Met Enter voeg je het bovenste resultaat toe, met Esc sluit je het venster. Werkcontacten en collega’s staan er niet tussen. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je veel langer dan normaal niet met iemand hebt gesproken en er iets specifieks is om te zeggen: nieuws dat die persoon heeft gedeeld, ook uit het overzicht op de bijbehorende pagina, een belofte die nog openstaat of een bericht dat je nooit hebt beantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt net na die datum opnieuw bekeken, samen met de nieuwste berichten. Het komt in één to-do met de reden en een kort bericht als concept op de plek waar je meestal met die persoon praat, in diens taal. Het bericht wordt alleen verstuurd als jij dat doet. Als er niets te zeggen is, komt er geen to-do.

Er worden maximaal twee herinneringen per week verstuurd, maximaal één per persoon per maand en geen herinneringen voor iemand met wie je kort geleden hebt gesproken. Met **Niet nodig** bij een herinnering wordt er langer gewacht voordat je die persoon weer te zien krijgt. Elke keer wordt die wachttijd langer.

De routine stuurt nooit een melding en blijft Persoonlijk. Hij wordt nooit gedeeld met een Werk-Fleet, gebruikt nooit werk als basis (wat er in je Werk-accounts binnenkomt, of een belofte of feit over werk) en maakt een concept in een gesprek buiten het werk als je zo’n gesprek hebt.

Met **Tweedehandsvondsten** houdt de routine een zoekopdracht op een tweedehandssite in de gaten, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de filters die je wilt, kopieer de link naar de resultaten en plak die na **Toevoegen**. Voeg desgewenst filters in je eigen woorden toe, zoals “onder 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een eigen routine, dus voeg hem opnieuw toe voor de volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet eerder heeft gezien. Prijs, afstand en woorden die je hebt uitgesloten, worden eerst gecontroleerd met eenvoudige code.

Elke nieuwe advertentie die aan de voorwaarden voldoet, wordt geopend. Je AI beoordeelt de staat op basis van de foto en beschrijving, en de verkoper op basis van beoordelingen, score en hoe lang het account bestaat. De goede advertenties komen in één to-do, elk met een foto, titel, prijs en oordeel van één regel. Tik op een advertentie om die te openen in de browser van The Machine.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding. Goede deals gaan namelijk snel. Als je de to-do als gedaan markeert, begint de volgende vondst aan een nieuwe to-do. Een uitvoering zonder goede vondsten verandert niets.

De routine blijft terughoudend en goedkoop: per uitvoering wordt de zoekopdracht één keer gelezen, er worden maximaal 6 advertenties per uitvoering geopend met een pauze ertussen, en alle zoekopdrachten samen worden op maximaal 40 advertenties per dag gecontroleerd. Elke controle is één korte vraag aan je AI met één foto. Bij de eerste uitvoering worden de nieuwste advertenties gecontroleerd en de rest als bekeken gemarkeerd. Latere uitvoeringen tonen daardoor alleen wat nieuw is.

Als de site je vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat op een to-do met **Openen** om de site in de browser van The Machine te bekijken. Log daar zelf in of voer de controle zelf uit. Bij de volgende uitvoering leest de routine de site opnieuw. The Machine logt nooit voor je in, lost nooit een controle voor je op en neemt nooit contact op met een verkoper, biedt nooit en koopt nooit.

Met **Zoekopdracht wijzigen** op de kaart van de routine geef je een nieuwe link of filters op. Met **Wanneer wijzigen** kies je een ander schema, bijvoorbeeld “elke 6 uur”.

Met **Nabestellingen** worden orderbevestigingen van webwinkels in je mail gelezen. De routine merkt op wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Wanneer je het waarschijnlijk weer nodig hebt, maakt hij een to-do met het product, de winkel, de laatste prijs en de datum van je laatste aankoop.

Met **Afrekenen in de winkel** opent [de checkout van de winkel](shop.md) met hetzelfde product en dezelfde hoeveelheid, als The Machine een overeenkomst kan bevestigen. Lukt dat niet, dan opent hij de productpagina. Controleer je bestelling en betaal op de pagina van de winkel. The Machine koopt nooit iets voor je.

Er zijn minstens drie bestellingen van hetzelfde product met een regelmatig interval nodig. Een eenmalige bestelling of een afwijkend interval levert dus geen to-do op. Voorlopig leest de routine alleen webwinkels die Shopify gebruiken. Je AI leest alleen nieuwe bestelmail van die winkels, met één korte vraag per uitvoering. Deze to-do’s sturen nooit een melding. Als je het product opnieuw bestelt, wordt de openstaande to-do gesloten.

Met **Verbanden leggen** worden je recente threads één keer per week naast elkaar gelegd. De routine zoekt naar werk dat pas zichtbaar wordt als afzonderlijke threads samen worden bekeken. Bijvoorbeeld: drie klanten melden dezelfde bug en een andere thread bevat de oplossing, of een familiedatum valt samen met een boeking.

De routine maakt maximaal vier to-do’s per week. In elke to-do staan de berichten die met elkaar in verband zijn gebracht, met een concept of plan dat klaarstaat. Werk en Persoonlijk worden nooit gecombineerd. Een zwak verband, een datum die al voorbij is of iets wat al in een to-do staat, levert geen to-do op. Threads die eerder al met elkaar in verband zijn gebracht, worden niet opnieuw gecombineerd. Als er een week lang niets duidelijks is, staat er **Niets nieuws**.

Elke thread wordt één keer gelezen en alleen opnieuw als er een nieuw bericht binnenkomt. Per week kost dat je AI dus maar een paar korte vragen. Met **Nu uitvoeren** wordt de routine meteen uitgevoerd. Met **Probeer het** in **Bewerken** zie je wat de routine zou maken, zonder dat er to-do’s worden aangemaakt.

Met **Wat is er veranderd?** worden nieuwe berichten elke week vergeleken met oudere berichten in je e-mail en chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom en meer), ook onderling. Een WhatsApp-bericht kan bijvoorbeeld veranderen wat er maanden geleden in een e-mail stond. Werk en Persoonlijk worden nooit met elkaar vergeleken. De routine is nog niet voor iedereen beschikbaar. Hij staat alleen onder Sjablonen op Machines waarop hij is aangezet.

Een functie die je hebt uitgebracht kan een bezwaar van een koper wegnemen, een aanbeveling kan aansluiten op een nieuwe behoefte of een beslissing die je hebt uitgelegd kan gebaseerd zijn op een aanname die niet meer klopt.

In een to-do staat duidelijk wat er is veranderd en waarmee het wordt vergeleken, bijvoorbeeld "Acme zegt nu dat de export beschikbaar is. In hun e-mail van maart stond dat die ontbrak" of "je WhatsApp-bericht van maart", met beide berichten en een concept of vergelijking.

Er wordt niets automatisch verstuurd. Check-ins, jubilea, nieuwsbrieven en nieuws zonder veranderingen leveren geen to-do op. Met **Niet nodig** sluit je die eerdere thread uit, ook als er een nieuwe update binnenkomt. De routine controleert een selectie en maakt maximaal vier to-do’s per week. Daardoor kan hij een overeenkomst missen. Met **Stoppen** beëindig je de controles.

Met **Ontdekkingen** wordt één keer per week op internet gezocht naar dingen die invloed kunnen hebben op wat je doet: een subsidie of deadline die bij je werk past, een regel die invloed heeft op een project of een beter hulpmiddel voor een probleem in je to-do’s. De routine gebruikt je projecten, to-do’s die dagenlang openstaan, wat hij over je heeft geleerd en je interesses voor het overzicht. Er wordt vaak niets gevonden. In dat geval komt er geen to-do.

Werk en Persoonlijk worden apart bekeken. Elke vondst wordt daar een stille to-do, met een korte uitleg en links naar de bronnen. De routine zoekt niet twee keer in dezelfde week naar hetzelfde en laat je nooit twee keer dezelfde pagina zien. Met **Niet nodig** en een reden stuur je de routine bij. Als je er twee over hetzelfde onderwerp markeert, stopt de routine ermee. Met **Doe het** bij een vondst wordt er alleen gelezen en een concept gemaakt. Aanmelden of versturen gebeurt pas nadat jij toestemming geeft.

Wat er met een zoekopdracht wordt verstuurd, bestaat alleen uit gewone Engelse woorden, woorden uit je overzichtsonderwerpen en dit of volgend jaar, zoals “small software firm innovation grant”. Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, cijfers en adressen. Aangepaste woorden sturen waar de routine naar zoekt, maar de routine blijft zijn eigen code gebruiken. Die woorden veranderen nooit wat een zoekopdracht mag versturen.

Zoekopdrachten gaan via de zoekfunctie die je Machine al heeft: je eigen ChatGPT- of Claude-login, of een zoekprovider die je in OpenClaw hebt ingesteld, als je die hebt. Elke uitvoering heeft een limiet voor zoekopdrachten en AI-gebruik en stopt zodra die is bereikt.

Inbegrepen AI en een API-sleutel kunnen niet voor de routine zoeken. Er wordt dan niets opgezocht en geen AI gebruikt. In het resultaat staat wat je moet aanzetten.

Zolang een routine uit een sjabloon de woorden van dat sjabloon gebruikt, wordt hij uitgevoerd met zijn eigen code, zonder je AI-abonnement. (Spam opruimen zet nieuwe mail van onbekende afzenders eerst met code op een rij en stelt je AI alleen één korte vraag als dat nodig is. Contact houden stelt alleen een vraag over de een of twee mensen die de routine heeft gekozen.) Een nieuwe naam verandert dat niet. Zodra je de woorden aanpast, wordt de routine net als elke andere routine uitgevoerd op basis van jouw woorden.

Nieuwsbrieven opruimen en Spam opruimen blijven dezelfde to-do met een keuze per e-mail maken. Een aangepaste routine voor Verjaardagen geeft een resultaat en maximaal één concept, niet één to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** zet je de oorspronkelijke woorden terug.

## Wat een routine doet

Op het geplande tijdstip leest je Machine wat nodig is, zoals je berichten, meetings en Graph, en zet hij het resultaat op de pagina Routines. Bij elk resultaat staat **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die eindigt zonder resultaat telt als mislukt, nooit als afgerond.

Routines lezen alleen: je berichten, webpagina’s, GitHub en sites zoals X in de browser. Ze versturen of beantwoorden niets, plaatsen niets en veranderen niets. Ze openen pagina’s die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende sites, nooit een adres dat is gemaakt om informatie uit wat ze hebben gelezen mee te sturen. Alleen een sjabloon verandert e-mail, en alleen wat je bevestigt op de bijbehorende to-do.

Als de taak van een routine eindigt met een bericht of publicatie, voert hij alles tot die stap uit en toont hij het concept, bijvoorbeeld **Zou op X plaatsen:**. Na een echte uitvoering krijg je het als to-do om goed te keuren. Bij een testrun wordt het alleen getoond.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop noemt de stap, bijvoorbeeld **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine dat niet voor je kan doen, opent de knop op die plek de pagina waar je het zelf kunt doen.

De to-do begint in het gebied van de account waarmee het bericht wordt verstuurd, bijvoorbeeld Werk voor het X-account van je bedrijf. Je hoeft hem dus niet te verplaatsen.

Een uitvoering kan je ingeschakelde [skills](skills.md) volgen, gekozen op basis van wat de routine doet. Alleen skills die van toepassing zijn, worden volledig gelezen. In het resultaat staan ze onder **Gebruikt:**. Een skill laat een routine nooit iets versturen of veranderen.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte preview. Met **Meer tonen** of door erop te tikken, open je het.

Elke uitvoering kent het vorige resultaat en kan dus vertellen wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept schrijven voor leeswerk dat elke keer hetzelfde is, zoals welke mails of GitHub-wijzigingen moeten worden bekeken. Bij de volgende uitvoeringen wordt dat eerst met gewone code gelezen. De AI kiest alleen wat belangrijk is en schrijft het op, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de routine zelf de informatie en herstelt hij het recept. Je vindt het onder **Geavanceerd: scriptstappen** in het menu ⋯.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Een routine wordt binnen ongeveer een minuut na het geplande tijdstip gestart. Twee routines die op hetzelfde tijdstip moeten worden uitgevoerd, lopen na elkaar. Net als al het achtergrondwerk wachten ze als je AI-abonnement weinig gebruiksruimte heeft.

Op een kleine computer met OpenClaw kan een routine wachten tot de controle van je berichten klaar is, maximaal een halfuur.

Met **Nu uitvoeren** wordt de routine meteen uitgevoerd, vóór geplande uitvoeringen. Zodra het resultaat klaar is, staat het op de kaart. Als een uitvoering vastloopt of die dag niet kan starten, staat er dat het niet is gelukt. Bij de volgende uitvoering probeert de routine het opnieuw.

Als een uitvoering wordt onderbroken door een herstart, een verbroken verbinding of een AI-dienst die het te druk heeft, probeert je Machine het diezelfde dag opnieuw: na 1, 10, 30 en 120 minuten, en zodra er weer ruimte is binnen de limiet van je AI-abonnement. Op de kaart staat wanneer dat gebeurt. Het blijft de enige uitvoering van die datum, dus je krijgt nooit twee resultaten. Wil je niet wachten? Klik op **Nu uitvoeren**.

Als het nog steeds niet lukt of de dag voorbij is, staat op de kaart waarom. Met **Nu uitvoeren** (bij een routine die wordt uitgevoerd wanneer er iets gebeurt: **Opnieuw uitvoeren**) voer je de routine nog een keer uit.

## Een routine wijzigen of stoppen

Deze opties staan in het menu ⋯ van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Het schema en de resultaten tot nu toe blijven behouden. Met **Wanneer wijzigen** geef je in je eigen woorden een nieuw schema op, bijvoorbeeld "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** voer je de nieuwe woorden één keer uit en zie je het resultaat daar. De routine blijft zoals hij was totdat je op **Opslaan** tikt.

Met **Pauzeren** stop je de uitvoeringen totdat je op de kaart op **Hervatten** tikt. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Uitvoeringen die tijdens de pauze zijn gemist, worden daarna niet alsnog uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om er een toe te voegen.

Als je **Wijzigingen vragen** gebruikt op de to-do van een routine, of iets schrijft in de bijbehorende chat, en je opmerking geldt voor elke uitvoering, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Je ziet die optie op de to-do en in de chat, onder het antwoord. Je ziet wat er in de woorden van de routine wordt veranderd. De routine verandert pas als je op **Aanpassen** tikt. Met **Zo laten** laat je hem ongewijzigd. Voor een aanpassing aan alleen dat concept wordt deze optie niet aangeboden.

## Geavanceerd: scriptstappen

Een script is niet nodig. Beschrijf in je eigen woorden wat de routine moet doen en je Machine bedenkt de rest.

Voor gevorderde gebruikers kan een routine ook eigen opdrachten op je Machine uitvoeren. Kies daarvoor **Geavanceerd: scriptstappen** in het menu ⋯. **Bewerken** toont de scriptstappen alleen als de routine er al heeft. Met **Gegevens ophalen** wordt eerst een opdracht uitgevoerd, in de bijbehorende map (je thuismap als er geen map is ingevuld), maximaal het opgegeven aantal seconden. Wat de opdracht weergeeft, wordt aan de uitvoering doorgegeven. Als er geen verdere instructies zijn, is die uitvoer het resultaat.

Na twee uitvoeringen die op dezelfde manier mislukken, controleert je Machine of een skill uitstaat, een opdracht of map ontbreekt of niet toegankelijk is, of een zoekpagina ontbreekt. Als dat zo is, meldt hij het één keer en wacht hij. Open de routine om het probleem op te lossen. Automatische uitvoeringen worden hervat zodra de instellingen weer werken. Een gepauzeerde routine blijft gepauzeerd.

Tijdelijke storingen, gebruikslimieten, time-outs van de browser en **Niets nieuws** zetten een routine niet stil. **Probeer het** telt niet mee als een van de twee mislukte uitvoeringen.

Met **Controle** krijgt de controle na afloop de uitvoer als invoer. Als die met een fout eindigt, staat er **Lukte niet** bij de uitvoering, met de melding van de controle. Als een opdracht bij Gegevens ophalen mislukt, wordt dat op dezelfde manier weergegeven.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: geen pipes of variabelen. Scriptstappen zijn van jou en stel je alleen in op je dashboard. Een testrun en **Probeer het** voeren Gegevens ophalen ook uit en melden dat. Ze versturen en bewaren nog steeds niets. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Van je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine die uit (hij verandert ze nooit) en biedt hij taken die geschikt zijn als routine aan onder **Voorgesteld**. Elke taak is één keer uitgevoerd, dus je ziet een echt resultaat.

Je Machine neemt je aanpassingen aan de taak over, maar laat weg wat de taak heeft verstuurd of geplaatst. Een taak die een script heeft uitgevoerd, of informatie heeft gelezen die door een scripttaak is verzameld, neemt dat script mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er nooit meer naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, wordt op To-do’s aangeboden als een terugkerende to-do.

Voordat je een suggestie toevoegt, kun je die met **Bewerken** en **Wanneer wijzigen** in het menu ⋯ aanpassen, net als elke andere routine. Met **Opnieuw uitvoeren** voer je de routine nu uit met de huidige woorden, zodat je nieuwere resultaten ziet, bijvoorbeeld na een rustig weekend. De routine leest alleen, wordt één keer per tik uitgevoerd en het nieuwe resultaat vervangt het oude.

Als de chat van een to-do eerder zo’n taak voor je heeft gemaakt, wordt die ook onder **Voorgesteld** aangeboden, met een link naar de to-do. Met **Toevoegen** wordt de oude taak meteen uitgezet, zodat er niets dubbel wordt uitgevoerd.

Er kunnen maximaal drie andere suggesties tegelijk wachten. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem in OpenClaw weer aanzetten. Met **Houden** blijven beide actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je op vaste momenten doet en biedt dat als routine aan onder **Voorgesteld**, ook zonder OpenClaw. Hij let op:

- dezelfde opdracht drie keer of vaker achter elkaar, zoals "vat de openstaande supporttickets samen" elke maandag;
- een mail die je regelmatig verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en updates die elke week terugkomen;
- een druk Slack-kanaal waar anderen elke week in schrijven;
- mails die je één voor één naar dezelfde persoon doorstuurt, zoals school- en clubmails naar je partner. Een wekelijks overzicht voor die persoon scheelt doorsturen;
- hetzelfde verzoek dat je regelmatig beantwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Bij elke suggestie staat wat de routine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 mails naar Sam doorgestuurd in 3 weken". De routine is één keer uitgevoerd, dus je ziet een echt resultaat. Denk bijvoorbeeld aan een samenvatting voor je team, een briefing voor een wekelijks gesprek, een overzicht voor support of development, inzicht in je cijfers of een overzicht van je nieuwsbrieven.

De routine doet alleen suggesties die specifiek voor jou zijn en duidelijk nuttig zijn: een nieuwsoverzicht bevat alleen jouw nieuwsbrieven, nooit algemene nieuwsberichten. Als er niets past, wordt er geen suggestie gedaan.

De routine kijkt maximaal één keer per dag en doet maximaal één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie nooit opnieuw getoond. Doorgestuurde berichten en antwoorden blijven bij de account waarmee ze zijn verstuurd, zodat Werk en Persoonlijk niet door elkaar lopen. Alles blijft op je Machine. Een to-do die je regelmatig sluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do’s

Het hangt ervan af wie het werk elke keer doet. Doe jij het zelf? Dan komt een [terugkerende to-do](recurring.md) steeds terug. Doet je Machine het? Dan is het een routine, ook als je nog goedkeuring geeft voor wat hij als concept heeft opgesteld. Als je het in een chat vraagt, kiest de routine de juiste optie. Gebruik een terugkerende to-do voor "betaal de huur op de eerste" en een routine voor "vertel me elke vrijdag welke deals al een tijd stil liggen".
