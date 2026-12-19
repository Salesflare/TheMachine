---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en volgens een vast ritme uitvoert, zoals elke maandag een overzicht van je openstaande deals. Hij leest alleen.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: f778e30313d2c38d
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: “elke maandag om 9 uur een overzicht maken van mijn openstaande deals” of “elke werkdag ’s ochtends de mails tonen waarop ik nog moet antwoorden”. Klik daarna op **Toevoegen**.

Zonder tijdstip wordt de routine om 8.00 uur uitgevoerd. De tijd is gebaseerd op de klok van je Machine. Na de eerste uitvoering krijgt de routine een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd. Zo zie je wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** laat je de routine daarna volgens het ingestelde ritme uitvoeren. Met **Wijzigen** probeer je andere woorden of een nieuwe naam. Met **Annuleren** verwijder je de routine.

## Als er iets gebeurt

Een routine kan ook worden uitgevoerd wanneer er een bericht binnenkomt. Begin met “telkens wanneer”, beschrijf daarna wat er gebeurt, zet er een komma achter en beschrijf wat de routine moet doen: “telkens wanneer een klant een bug meldt, bestaande meldingen op GitHub controleren en een follow-up voorbereiden”. Voeg een voorwaarde toe met “alleen als”: “telkens wanneer er een factuur binnenkomt, alleen als die hoger is dan 1.000, deze aan mijn spreadsheet toevoegen”.

De test is **Testen op basis van geschiedenis**: je ziet welke berichten van de afgelopen 14 dagen de routine zouden hebben gestart. Er wordt niets uitgevoerd. In een drukke inbox controleert de routine de nieuwste paar honderd berichten en geeft hij aan hoe ver terug dat was. Als je berichten pas later beginnen, bijvoorbeeld omdat je een mailbox net hebt gekoppeld, zie je waar ze beginnen. Met **Testen op basis van geschiedenis** op de kaart van de routine voer je de test opnieuw uit. Op de kaart staat **Wanneer** en wat er gebeurt, in plaats van een vast ritme.

Met **Probeer het met het nieuwste bericht** wordt de routine echt uitgevoerd voor het nieuwste bericht dat hij heeft gevonden. Je ziet het resultaat, wat de routine heeft gelezen en wat hij heeft weggelaten. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** wordt een ander bericht gebruikt.

Wil je een skill op deze manier uitvoeren, kies dan **Uitvoeren wanneer…** bij die skill onder Leren > Skills. Op de kaart staat de naam van de skill.

De routine bekijkt mails en chats, tenzij je een dienst noemt (“op Slack”, “via mail”) of meetings (“een meetinguitnodiging”). Noem een adres of domein (“iedereen bij acme.com”) om alleen die berichten te volgen. Noem een bedrijf, Werk of Persoonlijk om binnen dat gebied te blijven.

De routine bekijkt alleen berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, voor de berichten die als eerste binnenkomen van een nieuw gekoppeld account, voor je eigen berichten of voor iets wat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft binnen het gebied van de berichten die de routine hebben gestart: hij leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten worden, net als bij elke routine, als to-do voor je klaargezet.

Eerst worden eenvoudige controles uitgevoerd: het soort bericht, de afzender en het gebied. Alleen wanneer je woorden een beoordeling vereisen, zoals “meldt een bug”, leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een daglimiet, zodat het goedkoop blijft.

Berichten in één gesprek starten samen één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start 12 uur lang geen nieuwe. Een privébericht op Slack telt als één gesprek; bij een kanaal wordt gekeken naar de threads. Een nieuw antwoord van een klant in een Intercom-gesprek telt als een nieuw bericht, en het kleine model leest dat antwoord. Als een uitvoering nog bezig is, worden de nieuwe berichten meegenomen.

Op de kaart staat hoeveel uitvoeringen per dag kunnen starten: maximaal 50, tenzij je een ander aantal kiest. Bij **Wanneer wijzigen** kun je Runs per dag instellen op 20, 50, 100 of Geen limiet. Als het daglimiet is bereikt, staat er op de kaart Gepauzeerd voor vandaag en zie je hoeveel berichten zijn overgeslagen. Verhoog je de limiet, dan wordt de routine meteen hervat.

Ook met Geen limiet gelden het daglimiet voor het aantal berichten dat het kleine model controleert en je gebruiksbudget. Daarnaast geldt het eigen dagelijkse gebruiksbudget van elke routine. Als dat op is, wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** schakel je tussen een vast ritme en woorden als “telkens wanneer …”. Met **Pauzeren** stopt de routine met controleren. Na **Hervatten** gaat hij verder met wat daarna binnenkomt.

## Sjablonen

Onderaan Routines kun je onder **Sjablonen** met **Toevoegen** een kant-en-klare routine inschakelen. De routine wordt meteen één keer uitgevoerd en daarna elke ochtend om 7.30 uur. Spam opruimen wordt elk uur uitgevoerd, Tweedehandsvondsten elke 3 uur, Verbanden leggen, Wat is er veranderd? en Ontdekkingen één keer per week, en Abonnementen en proefperiodes één keer per maand. Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** wijzig je die woorden of de naam.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer per week, van minstens 5 afzenders), staat er boven je to-do’s een melding met het aantal nieuwsbrieven en wat de routine zou doen. Je kunt kiezen voor **Aanzetten** of **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als er in een week 5 of meer mails handmatig naar spam zijn verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen** hier. Kies je **Nee, bedankt**, dan wordt de routine niet opnieuw aangeboden. Een sjabloon dat je eerder hebt afgewezen, wordt nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** maakt de routine één to-do per gebied (werk en persoonlijk) voor de nieuwsbrieven van de afgelopen dag. Je kunt voor elke nieuwsbrief kiezen uit **Houden** of **Afmelden**. Afmelden gebruikt de eenkliklink van de mailinglijst, of stuurt vanaf jouw adres een afmeldmail als versturen is ingeschakeld. Anders meldt The Machine je af op de pagina van de mailinglijst, in zijn eigen browser. Een login, captcha of keuzes op die pagina zijn aan jou. Op de regel staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do’s van een mailinglijst, maar de mails wel houden? Zeg dan “Voor deze lijst hoeft niets op mijn to-do’s” in de chat bij een van de mails.

Ontvangstbewijzen, bestellingen en betalingsmeldingen worden weggelaten. Mails die via een groepsadres binnenkomen, zoals een Google Group, worden vermeld bij de afzender en melden je nooit af van de groep. Als de afzender zelf geen afmeldmogelijkheid heeft, staat er op de regel **Zelf afmelden**.

Met **Spam opruimen** maakt de routine één to-do per gebied met mails van onbekende afzenders die op spam lijken. Voor elke mail kun je kiezen uit **Spam** of **Geen spam**. Outlook verplaatst spam naar Ongewenst en Gmail markeert de mail als spam. De routine controleert elk uur, zodat spam er meestal al staat voordat je erbij bent. Nieuwe spam wordt aan dezelfde to-do toegevoegd zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de routine mails niet naar spam verplaatsen. Daar geeft **Spam** een link om de mail in Gmail te markeren, en onthoudt The Machine de afzender als spam. Is er geen mailaccount gekoppeld, dan staat er in het sjabloon **Mail koppelen** in plaats van **Toevoegen**.

Onbekend betekent dat je die persoon nooit hebt gemaild. “Re:” telt alleen als gesprek in een thread waarin jij zelf iets hebt geschreven. Mails die via een groepsadres binnenkomen, zoals een Google Group, tellen mee bij de afzender, nooit bij de groep.

Bij een afzender waarvoor je **Geen spam** hebt gekozen, wordt dat in die mailbox niet opnieuw gevraagd. Komt een afzender die je op de to-do of in je mailbox als spam hebt gemarkeerd opnieuw in die mailbox terecht, dan staat die op de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** al geselecteerd. Met één tik bevestig je dat.

**Spam** verplaatst alleen die ene mail, nooit de rest van het gesprek. Mails via een groep of mailinglijst worden elke keer opnieuw beoordeeld. Mails die je zelf naar spam hebt verplaatst, helpen de routine vergelijkbare mails te herkennen.

Er verandert niets totdat je de keuze op de to-do bevestigt of ja zegt in [Praten](talk-live.md). Tik op een afzender om eerst de mail te lezen: hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen worden geladen. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat de mail is geopend.

Afzenders waarover je een keuze hebt gemaakt, worden niet opnieuw voorgelegd. Op een dag zonder nieuwsbrieven of spam wordt geen to-do gemaakt. Deze to-do’s sturen nooit een melding.

Zodra je voor elke afzender een keuze hebt gemaakt, staat er op de to-do dat hij is afgerond en verschijnt **Als gedaan markeren**.

Met **Dagelijks overzicht** kiest de routine één keer per dag de paar stukken uit nieuwsbrieven die je tijd waard zijn, in één to-do. Bij elk stuk staat in één regel waarom het voor jou belangrijk is. Tik erop om de mail te lezen of gebruik **Openen in je mail**. Alleen nieuwsbrieven: nooit mails van mensen, ontvangstbewijzen of afzenders waarvan je je hebt afgemeld, en nooit iets wat je al hebt gelezen. Als niets eruit springt, wordt er geen to-do gemaakt.

De routine leert waar je om geeft op basis van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk gekozen stuk. De onderwerpen waarop de routine zoekt, staan op de routinekaart onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg er zelf een toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het overzicht dat nog openstaat. Er wordt nooit een melding verstuurd.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI er één korte vraag over, met een daglimiet, zodat het goedkoop blijft. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden van de routine wijzigt, wordt hij uitgevoerd zoals elke routine op basis van jouw woorden.

Met **Verjaardagen** maakt de routine een to-do voor elk dierbaar contact dat vandaag jarig is: mensen met wie je zelf contact hebt, zoals vrienden, familie en vaste contacten. Bij elke to-do staat een korte felicitatie, opgesteld op de plek waar je meestal met die persoon praat, zoals diens WhatsApp-chat of je mailthread, en in diens taal. De felicitatie wordt alleen verstuurd als jij dat doet. Op een dag zonder verjaardagen wordt geen to-do gemaakt.

Verjaardagen komen uit je agenda’s (verjaardagsevenementen van Google en de verjaardagsagenda, die elke ochtend wordt gelezen, ook als die niet is gesynchroniseerd, en de verjaardagsagenda van Outlook), je Google-contacten op een zelf gehoste Machine en een datumveld met de naam Birthday bij een persoon in de Graph. Als er nog nergens verjaardagen zijn opgeslagen, staat er bij het resultaat **Nog geen verjaardagsgegevens** en zie je hoe je die kunt toevoegen.

Met **Verjaardagen importeren uit Facebook** biedt een to-do aan om de verjaardagenpagina van Facebook te lezen zodra Verjaardagen is ingeschakeld. Tik op **Importeren** en The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de naam en verjaardag van elke vriend. Je ziet hoeveel verjaardagen de routine heeft gevonden en wie overeenkomt met mensen in je Graph op basis van voor- en achternaam. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard op de pagina van elke persoon: de verjaardag en, als iemand nog geen foto heeft, diens Facebook-profielfoto. Een verjaardag of foto die je daar instelt, blijft staan. Een foto die iemand al heeft, wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de pagina nooit vanzelf opnieuw. Dat doe je met **Opnieuw importeren** op de to-do. In de browser moet je bij Facebook zijn ingelogd. Zo niet, tik dan op **Inloggen bij Facebook** op de to-do en log daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niet in je Graph staan, worden geteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Namen van personen die al in je Graph staan, of van personen die je permanent hebt verwijderd, worden overgeslagen. Je krijgt nog steeds alleen verjaardagsherinneringen voor mensen met wie je contact hebt.

Met **Ongedaan maken** op de to-do verwijder je precies die personen weer, ook na **Opnieuw importeren**.

Met **Abonnementen en proefperiodes** leest de routine één keer per maand je ontvangstbewijzen, facturen en verlengingsmeldingen en zet hij je abonnementen in één to-do. Daarin staat wat elk abonnement kost, wanneer de volgende afschrijving plaatsvindt en of een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies voor elk abonnement **Houden** of **Opzeggen**. Een abonnement dat je houdt, wordt niet opnieuw voorgelegd, tenzij de prijs verandert. Met **Opzeggen** krijg je de pagina om op te zeggen of een concept waarin je vraagt om het abonnement op te zeggen. Dat wordt pas verstuurd als jij dat doet. Tussen de maandelijkse controles door controleert de routine elke dag of een proefperiode of verlenging binnen 7 dagen wordt afgeschreven. Zo ja, dan wordt er een to-do gemaakt.

Wil je het abonnement op de website zelf laten opzeggen, bijvoorbeeld door over te stappen naar een gratis abonnement? Vraag dat dan in de chat van de to-do. Daarmee geef je toestemming: The Machine voert de actie uit in zijn browser. Voor alles wat verder gaat dan wat je hebt gevraagd, wacht hij op je bevestiging. Zie [Doe het](do-it.md).

Met **Contact houden** krijg je af en toe een zetje om contact op te nemen met iemand die je dierbaar is, maar alleen als daar een echte reden voor is. Kies op de routinekaart wie erbij hoort uit een korte lijst met mensen met wie je zelf, over en weer, al maanden contact hebt. Of tik op **Iemand anders** om in je Graph iemand anders te zoeken op naam of adres. Met Enter voeg je de bovenste overeenkomst toe; met Esc sluit je het venster. Werkcontacten en collega’s worden hier niet getoond. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je iemand veel langer dan normaal niet hebt gesproken en er iets specifieks is om over te praten: nieuws dat die persoon heeft gedeeld, ook uit het overzicht op diens pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Bij nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, controleert de routine de situatie opnieuw vlak na die datum en bekijkt hij de nieuwste berichten. Er wordt één to-do gemaakt met de reden en een kort bericht, opgesteld op de plek waar je meestal met die persoon praat, in diens taal. Het wordt alleen verstuurd als jij dat doet. Als er niets te zeggen is, wordt er geen to-do gemaakt.

De routine stuurt maximaal twee herinneringen per week, maximaal één per persoon per maand en geen herinnering aan iemand met wie je onlangs hebt gepraat. Met **Niet nodig** bij een herinnering wacht de routine langer voordat hij die persoon opnieuw voorstelt. Elke keer wordt die wachttijd langer.

De routine stuurt nooit een melding en blijft Persoonlijk: hij wordt nooit gedeeld met een Werk-Fleet, is nooit gebaseerd op werk (wat in je werkaccounts is binnengekomen of een belofte of feit over werk) en stelt een bericht op in een gesprek buiten het werk als je dat hebt.

Met **Tweedehandsvondsten** volgt de routine een zoekopdracht op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Voeg eventueel filters in je eigen woorden toe, zoals “onder de 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een aparte routine. Voeg de routine dus opnieuw toe voor een volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. Prijs, afstand en woorden die je hebt uitgesloten, worden eerst in eenvoudige code gecontroleerd.

Elke nieuwe advertentie die door de controle komt, wordt geopend. Je AI beoordeelt de staat op basis van de foto en beschrijving, en de verkoper op basis van reviews, beoordeling en leeftijd van het account. De goede advertenties komen in één to-do, elk met een foto, titel, prijs en oordeel in één regel. Tik op een advertentie om die te openen in de browser van The Machine.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding. Goede deals zijn immers snel weg. Markeer de to-do als gedaan en de volgende vondst komt in een nieuwe to-do. Een uitvoering zonder goede vondsten verandert niets.

De routine houdt het netjes en goedkoop: per uitvoering wordt de zoekopdracht één keer gelezen, er worden maximaal 6 advertenties geopend met telkens een pauze ertussen en er worden maximaal 40 advertenties per dag gecontroleerd voor al je zoekopdrachten samen. Elke controle bestaat uit één korte vraag aan je AI met één foto. Bij de eerste uitvoering worden de nieuwste advertenties gecontroleerd en de rest als gezien gemarkeerd. Latere uitvoeringen tonen daardoor alleen nieuwe advertenties.

Als de site je vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat op een to-do met **Openen**, zodat je het in de browser van The Machine kunt bekijken. Log daar zelf in of voer de controle uit. Bij de volgende uitvoering wordt de pagina opnieuw gelezen. The Machine logt nooit voor je in en voert nooit een controle voor je uit. Hij neemt nooit contact op met een verkoper, biedt nergens op en koopt niets.

Met **Zoekopdracht wijzigen** op de routinekaart voer je een nieuw adres of nieuwe filters in. Met **Wanneer wijzigen** stel je een ander ritme in, bijvoorbeeld “elke 6 uur”.

Met **Nabestellingen** leest de routine bestelbevestigingen van webwinkels in je mail. Hij merkt op wat je steeds opnieuw koopt, zoals koffie, dierenvoeding of vitamines. Als je iets waarschijnlijk weer nodig hebt, maakt hij een to-do met het artikel, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** opent de routine [de checkout van de winkel](shop.md) met hetzelfde artikel en dezelfde hoeveelheid, als The Machine kan controleren of het om hetzelfde artikel gaat. Lukt dat niet, dan opent hij de pagina van het artikel. Controleer je bestelling en betaal op de pagina van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde artikel met een regelmatig interval nodig. Een eenmalige aankoop of een ongebruikelijk lange tussenperiode levert dus geen to-do op. Voorlopig leest de routine winkels die Shopify gebruiken. Je AI leest alleen nieuwe bestelmails van die winkels, met één korte vraag per uitvoering. Deze to-do’s sturen nooit een melding. Als je het artikel opnieuw bestelt, wordt de openstaande to-do gesloten.

Met **Verbanden leggen** bekijkt de routine één keer per week je recente threads naast elkaar. Hij zoekt naar werk dat alleen zichtbaar wordt wanneer afzonderlijke threads samen worden bekeken. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing. Of een familiedatum valt samen met een boeking.

De routine maakt maximaal vier to-do’s per week. In elke to-do staan de berichten die met elkaar in verband zijn gebracht, plus een concept of plan. Werk en Persoonlijk worden nooit gecombineerd. Een zwak verband, een datum die al voorbij is of iets wat al op een to-do staat, levert geen to-do op. Threads die eenmaal met elkaar in verband zijn gebracht, worden niet opnieuw gecombineerd. Als er een week lang niets duidelijks is, staat er **Niets nieuws**.

De routine leest elke thread één keer en daarna alleen opnieuw als er een nieuw bericht binnenkomt. Een week kost je AI daardoor maar een paar korte vragen. Met **Nu uitvoeren** controleer je meteen. Met **Probeer het** in **Bewerken** zie je wat de routine zou maken, zonder dat er to-do’s worden aangemaakt.

Met **Wat is er veranderd?** vergelijkt de routine elke week nieuwe mails met oudere mails in dezelfde mailbox. De routine is nog niet voor iedereen beschikbaar. Hij staat alleen onder Sjablonen op Machines waarop hij is ingeschakeld. Een functie die je hebt uitgebracht, kan bijvoorbeeld een bezwaar van een koper wegnemen. Een aanbeveling kan aansluiten bij een nieuwe behoefte. Of een besluit dat je hebt uitgelegd, kan gebaseerd zijn op een aanname die niet meer klopt.

In de to-do staat duidelijk wat er is veranderd en waarmee het wordt vergeleken, bijvoorbeeld “Acme zegt nu dat de export beschikbaar is; in hun mail van maart stond dat die ontbrak”. De to-do bevat beide berichten en een concept of vergelijking.

Er wordt niets automatisch verstuurd. Check-ins, verjaardagen, nieuwsbrieven en nieuws zonder verandering leveren geen to-do op. Met **Niet nodig** sluit je die eerdere thread uit, ook als er nog een update binnenkomt. De routine controleert een steekproef en maakt maximaal vier to-do’s per week. Daardoor kan hij een overeenkomst missen. Met **Stoppen** beëindig je de controles.

Met **Ontdekkingen** zoekt de routine één keer per week op het web naar dingen die kunnen veranderen wat je doet: een beurs of deadline die bij je werk past, een regel die gevolgen heeft voor een project of een betere tool voor een probleem op je to-do’s. De routine gebruikt je projecten, to-do’s die al dagen openstaan, wat hij over je heeft geleerd en je interesses voor het overzicht. Het is heel normaal dat er niets wordt gevonden. Dan wordt er geen to-do gemaakt.

Werk en Persoonlijk worden apart bekeken. Elke vondst wordt daar een stille to-do, met een korte uitleg en links naar de bronnen. De routine zoekt niet twee keer per week naar hetzelfde en toont je nooit twee keer dezelfde pagina. Met **Niet nodig** en een reden stuur je de routine bij. Twee vondsten over hetzelfde onderwerp stoppen hem. Met **Doe het** bij een vondst wordt alleen informatie gelezen en een concept opgesteld. Inschrijven of iets versturen gebeurt pas na jouw toestemming.

Bij een zoekopdracht worden alleen gewone Engelse woorden verstuurd, woorden uit de onderwerpen van je overzicht en dit jaar of volgend jaar. Bijvoorbeeld: “small software firm innovation grant”. Alle andere woorden worden weggelaten: namen van personen, bedrijven, projecten en plaatsen, e-maildomeinen, nummers en adressen. Gewijzigde woorden sturen waar de routine naar zoekt, maar hij blijft zijn eigen code gebruiken. Die woorden veranderen nooit wat een zoekopdracht mag versturen.

Zoekopdrachten verlopen via de webzoekfunctie die je Machine al heeft. Elke uitvoering heeft een limiet voor zoekopdrachten en AI-gebruik en stopt zodra die limiet is bereikt.

Zolang de routine van een sjabloon de woorden van het sjabloon gebruikt, werkt hij met eigen code, zonder je AI-abonnement. (Spam opruimen vermeldt nieuwe mails van onbekende afzenders eerst met code en stelt je AI alleen één korte vraag als dat nodig is. Contact houden stelt alleen vragen over de een of twee personen die de routine heeft gekozen.) Een nieuwe naam verandert dat niet. Zodra je de woorden van de routine wijzigt, wordt hij uitgevoerd zoals elke routine op basis van jouw woorden.

Nieuwsbrieven opruimen en Spam opruimen eindigen nog steeds in dezelfde to-do, met een keuze voor elke mail. Een aangepaste Verjaardagen-routine toont het resultaat en maximaal één concept, niet één to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** zet je de oorspronkelijke woorden terug.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Elk resultaat heeft de status **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die eindigt zonder resultaat telt als mislukt, nooit als geslaagd.

Routines lezen alleen: je berichten, webpagina’s, GitHub en sites zoals X in de browser. Ze versturen geen berichten, antwoorden niet, plaatsen niets en wijzigen niets. Ze openen pagina’s die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende sites. Ze openen nooit een adres dat is gemaakt om gelezen informatie door te sturen. Alleen een sjabloon kan mail wijzigen, en alleen wat je op de bijbehorende to-do bevestigt.

Als een routine een bericht moet plaatsen of versturen, voert hij alles uit tot aan die stap en toont hij het concept, bijvoorbeeld **Zou op X plaatsen:**. Na een echte uitvoering krijg je dat als to-do om goed te keuren. Bij een test wordt het alleen getoond.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop noemt de stap, bijvoorbeeld **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waar je dat zelf kunt doen.

De to-do staat in het gebied van het account van waaruit het bericht wordt verstuurd, bijvoorbeeld Werk voor het X-account van je bedrijf. Je hoeft dus nooit te vragen om de to-do te verplaatsen.

Een uitvoering kan de ingeschakelde [skills](skills.md) volgen die bij het werk van de routine passen. Alleen passende skills worden volledig gelezen. De gebruikte skills staan bij het resultaat onder **Gebruikt:**. Een skill zorgt er nooit voor dat een routine iets verstuurt of wijzigt.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte preview. Met **Meer tonen** of door erop te tikken, open je het resultaat.

Elke uitvoering kent het vorige resultaat en kan daardoor aangeven wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept maken voor leeswerk dat elke keer hetzelfde is, zoals welke mails of GitHub-wijzigingen hij moet bekijken. Bij volgende uitvoeringen leest hij die informatie eerst met gewone code. De AI kiest dan alleen wat belangrijk is en schrijft het resultaat, met minder tokens. Een recept leest alleen. Als het niet meer werkt, voert de routine de stappen zelf uit en repareert hij het recept. Je vindt het recept onder **Geavanceerd: scriptstappen** in het ⋯-menu.

## Dagen overslaan

Als je Machine uitstaat of bezig is, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als je AI-abonnement weinig gebruiksruimte heeft, net als al het werk op de achtergrond. Met **Nu uitvoeren** start je de routine meteen, vóór geplande uitvoeringen. Het resultaat verschijnt op de kaart zodra het klaar is. Als een uitvoering vastloopt of die dag niet kan starten, staat er dat het niet is gelukt. De volgende uitvoering probeert het opnieuw.

## Wijzigen of stoppen

Deze opties staan in het ⋯-menu van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Wanneer de routine wordt uitgevoerd en de resultaten tot nu toe blijven hetzelfde. Met **Wanneer wijzigen** stel je in je eigen woorden een nieuw ritme in, zoals “elke werkdag om 8 uur”. Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** voer je de nieuwe woorden één keer uit en zie je het resultaat daar. De routine blijft ongewijzigd totdat je op **Opslaan** tikt.

Met **Pauzeren** stop je de uitvoeringen totdat je op de kaart van de routine **Hervatten** kiest. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Wat er tijdens het pauzeren is gemist, wordt daarna niet uitgevoerd. Met **Stoppen** beëindig je een routine voorgoed.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om er nog een toe te voegen.

Als je bij de to-do van een routine **Wijzigingen vragen** kiest, of iets in de chat van de routine schrijft, en je opmerking voor elke uitvoering bedoeld is, bijvoorbeeld “gebruik nooit emoji’s”, biedt de to-do **Ook de routine aanpassen** aan. Die optie staat op de to-do en in de chat onder het antwoord. Je ziet welke woorden van de routine worden aangepast. De routine verandert pas als je op **Aanpassen** tikt. Met **Zo laten** blijft alles hetzelfde. Een aanpassing die alleen voor dat concept bedoeld is, leidt niet tot een aanbod.

## Geavanceerd: scriptstappen

Een script is niet nodig. Beschrijf in je eigen woorden wat een routine moet doen en je Machine zoekt de rest uit.

Ervaren gebruikers kunnen een routine ook eigen opdrachten op hun Machine laten uitvoeren. Kies **Geavanceerd: scriptstappen** in het ⋯-menu. **Bewerken** toont de scriptstappen alleen als de routine er al heeft. Met **Gegevens ophalen** wordt eerst een opdracht uitgevoerd in de bijbehorende map, of in je persoonlijke map als er geen map is ingesteld. De opdracht mag maximaal het ingestelde aantal seconden duren. Wat de opdracht uitvoert, wordt aan de routine doorgegeven om mee te werken. Als er geen woorden zijn ingesteld, wordt de uitvoer het resultaat.

Na twee uitvoeringen die op dezelfde manier mislukken, controleert je Machine of een skill uitstaat, een opdracht of map ontbreekt of niet toegankelijk is, of een zoekpagina ontbreekt. Als dat zo is, meldt hij dat één keer en wacht hij. Open de routine om het probleem op te lossen. Automatische uitvoeringen worden hervat zodra de instellingen weer werken. Een routine die je hebt gepauzeerd, blijft gepauzeerd.

Tijdelijke storingen, gebruikslimieten, time-outs van de browser en **Niets nieuws** zetten een routine niet stil. **Probeer het** telt niet mee voor de twee mislukte uitvoeringen.

Met **Controle** krijgt de routine de uitvoer na de uitvoering als invoer. Als de controle eindigt met een fout, toont de uitvoering **Lukte niet** en de melding van de controle. Een mislukte opdracht bij Gegevens ophalen wordt op dezelfde manier getoond.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: je kunt geen pipes of variabelen gebruiken. Scriptstappen zijn van jou en worden alleen op je dashboard ingesteld. Een testuitvoering en **Probeer het** voeren ook de opdracht voor Gegevens ophalen uit en geven dat aan. Er wordt nog steeds niets verstuurd of bewaard. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Vanuit je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine ze (hij wijzigt ze nooit) en biedt hij de taken die geschikt zijn als routines aan onder **Voorgesteld**. Elke taak is één keer uitgevoerd, dus je ziet een echt resultaat.

Je Machine neemt je aanpassingen aan de taak over en laat weg wat de taak heeft verstuurd of geplaatst. Een taak die een script uitvoerde of gegevens las die door een scripttaak waren verzameld, neemt dat mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er nooit meer naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, wordt in plaats daarvan op To-do’s aangeboden als terugkerende to-do.

Voordat je een suggestie toevoegt, kun je die aanpassen zoals elke routine. Met **Bewerken** en **Wanneer wijzigen** in het ⋯-menu pas je hem aan. Met **Opnieuw uitvoeren** voer je hem meteen uit met de huidige woorden, zodat je nieuwere resultaten kunt zien, bijvoorbeeld na een rustig weekend. De routine leest alleen, wordt één keer per tik uitgevoerd en het nieuwe resultaat vervangt het oude.

Er staan maximaal drie suggesties tegelijk klaar. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem daarna weer inschakelen in OpenClaw. Met **Houden** blijven beide routines actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je volgens een vast ritme doet en biedt dat aan als routine onder **Voorgesteld**, ook als je OpenClaw niet gebruikt. Hij let op:

- dezelfde vraag die je drie keer of vaker achter elkaar stelt, zoals “de openstaande supporttickets samenvatten” elke maandag;
- een mail die je volgens een vast ritme verstuurt, zoals een wekelijks verslag aan je team;
- nieuwsbrieven en updatemails die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je één voor één doorstuurt naar dezelfde persoon, zoals school- en clubmails naar je partner. Een wekelijks overzicht voor die persoon scheelt doorsturen;
- hetzelfde verzoek waarop je volgens een vast ritme antwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Elke suggestie geeft aan wat de routine heeft gezien, bijvoorbeeld “4 keer achter elkaar gevraagd” of “6 mails in 3 weken doorgestuurd naar Sam”. De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk aan een teamoverzicht, een briefing vóór een wekelijkse call, een samenvatting van support of development, een overzicht van je cijfers of een overzicht van de nieuwsbrieven die je ontvangt.

Je krijgt alleen suggesties die specifiek voor jou zijn en duidelijk nuttig lijken. Een nieuwsoverzicht bevat bijvoorbeeld alleen je eigen nieuwsbrieven, nooit algemene nieuwsberichten. Als niets past, wordt er geen suggestie gedaan.

Je Machine controleert dit maximaal één keer per dag en geeft maximaal één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw getoond. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd. Werk en Persoonlijk worden dus niet gecombineerd. Alles blijft op je Machine. Een to-do die je volgens een vast ritme sluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do’s

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelfstandig uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor “de huur betalen op de eerste dag van de maand” en een routine voor “elke vrijdag laten weten welke deals zijn stilgevallen”.
