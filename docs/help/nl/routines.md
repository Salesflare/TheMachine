---
title: Routines
area: cards
summary: Werk dat je Machine zelf en volgens een vast ritme uitvoert, zoals elke maandag een overzicht van je openstaande deals. Hij leest alleen.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: bb080dc28d63bb65
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur, geef me een overzicht van mijn openstaande deals" of "elke werkdagmorgen, geef me een lijst met de mails waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Zonder opgegeven tijd wordt de routine om 8:00 uitgevoerd. De tijd op je Machine is bepalend. Bij de eerste keer krijgt de routine een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd, zodat je ziet wat de routine oplevert voordat je hem behoudt. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** zet je de routine vervolgens aan, met **Wijzigen** probeer je andere woorden of een nieuwe naam en met **Annuleren** verwijder je hem.

## Een routine aanvragen in een chat

Vraag het gewoon in de chat van een to-do, in je chat met The Machine of in [Chatten](talk-live.md): "kunnen we dit elke week herhalen?", "houd dit in de gaten" of "doe dit elke eerste maandag tot en met 15 juni". De routine wordt meteen aangezet, zonder test. In de chat zie je de naam, het ritme en het volgende uitvoermoment, met **Openen** en **Wijzigen**.

Een routine die je voor een to-do aanvraagt, bouwt daarop voort: elke keer leest hij wat er uit die to-do is gekomen en wie je al hebt geschreven, zodat niemand twee keer hetzelfde bericht krijgt. Bij de to-do staat "Wordt elke woensdag herhaald", ook als de to-do is afgerond. Tik erop om de routine te openen.

Als een uitvoering berichten oplevert die je kunt versturen, verschijnen er maximaal drie samen in één to-do, klaar om te lezen en **Versturen**. Er wordt niets vanzelf verstuurd. Een resultaat zonder bericht krijg je als melding. Als de routine niets nieuws vindt, hoor je niets.

Vraag er op dezelfde manier naar: "wat doe je elke week voor me?", "zet dat op 9 uur", "pauzeer hem", "voer hem nu uit" of "stop met herhalen". Als een antwoord zegt dat iets is ingepland, klopt dat: The Machine controleert het antwoord aan de hand van je routines voordat je het ziet.

## Wanneer er iets gebeurt

Een routine kan ook worden uitgevoerd als er een bericht binnenkomt. Begin met "telkens wanneer", beschrijf daarna wat er gebeurt, zet er een komma en beschrijf wat de routine moet doen: "telkens wanneer een klant een bug meldt, kijk op GitHub of die al is gemeld en bereid een vervolgbericht voor". Voeg een voorwaarde toe met "alleen als": "telkens wanneer er een factuur binnenkomt, alleen als die hoger is dan 1.000, voeg hem toe aan mijn spreadsheet".

De test heet **Testen op basis van geschiedenis**. Je ziet welke berichten van de afgelopen 14 dagen de routine zouden hebben gestart. Er wordt niets uitgevoerd. In een drukke inbox controleert de routine de nieuwste paar honderd berichten en geeft aan hoe ver terug dat gaat. Als je berichten pas later beginnen, bijvoorbeeld omdat je net een mailbox hebt gekoppeld, zie je waar ze beginnen. Met **Testen op basis van geschiedenis** op de kaart kun je de test opnieuw uitvoeren. Op de kaart staat **Wanneer** en wat er gebeurt, in plaats van een ritme.

Met **Probeer het met het nieuwste bericht** wordt de routine echt uitgevoerd voor het nieuwste bericht dat hij heeft gevonden. Je ziet het resultaat, wat de routine heeft gelezen en wat hij heeft overgeslagen. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** wordt een ander bericht gebruikt.

Wil je een skill op deze manier uitvoeren, kies dan **Uitvoeren wanneer…** bij de skill onder Leren > Skills. Op de kaart staat de naam van de skill.

De routine kijkt naar mails en chats, tenzij je in je opdracht een dienst noemt ("op Slack", "via mail") of meetings ("een meetinguitnodiging"). Noem een adres of domein ("iedereen bij acme.com") om alleen die berichten te volgen. Noem een bedrijf, Werk of Privé om de routine binnen dat gebied te houden.

De routine kijkt alleen naar berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, gegevens die als eerste binnenkomen van een nieuw gekoppeld account, je eigen berichten of iets wat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft binnen het gebied van de berichten die de routine hebben gestart. Hij leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten staan, net als bij elke andere routine, voor je klaar in een to-do.

Eerst voert de routine gewone controles uit: het soort bericht, wie het heeft verstuurd en het gebied. Alleen als je opdracht om interpretatie vraagt, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een dagelijkse limiet, zodat het goedkoop blijft.

Berichten in hetzelfde gesprek starten één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start gedurende 12 uur geen nieuwe. Een rechtstreeks Slack-bericht telt als één gesprek; bij een kanaal worden de threads afzonderlijk behandeld. Een nieuw antwoord van een klant in een Intercom-gesprek telt als een nieuw bericht. Het kleine model leest dat antwoord. Een uitvoering die nog bezig is, neemt nieuwe berichten mee.

Op de kaart staat hoeveel uitvoeringen per dag de routine start: maximaal 50, tenzij je een ander aantal kiest. Bij **Wanneer wijzigen** kun je kiezen uit Runs per dag: 20, 50, 100 of Onbeperkt. Als het dagelijkse aantal uitvoeringen op is, staat er op de kaart Gepauzeerd voor vandaag en zie je hoeveel berichten zijn overgeslagen. Verhoog de limiet om de routine meteen weer te starten.

Ook met Onbeperkt gelden de dagelijkse limiet voor berichten die het kleine model controleert en je gebruiksbudget. Daarnaast heeft elke routine een eigen dagelijks gebruiksbudget. Is dat op, dan wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** wissel je tussen een ritme en opdrachten met "telkens wanneer ...". Met **Pauzeren** stopt de routine met kijken. Na **Hervatten** gaat hij verder met wat er daarna binnenkomt.

## Sjablonen

Onderaan Routines vind je **Sjablonen**. Met **Toevoegen** zet je een kant-en-klare routine aan. Die wordt meteen één keer uitgevoerd en daarna elke ochtend om 7:30 (Spam opruimen elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen, Wat is er veranderd? en Ontdekkingen één keer per week, Abonnementen en proefperiodes één keer per maand). Op de kaart staan de opdrachten, net als bij elke routine. Met **Bewerken** pas je ze aan of wijzig je de naam.

Als GitHub of Stripe is gekoppeld, begint de lijst met een voorbeeld van een routine die wordt uitgevoerd als er iets gebeurt:

- “Telkens wanneer een controle op main in GitHub mislukt, vertel me wat er misging en waarom”
- “Telkens wanneer een Stripe-betaling mislukt, maak een vriendelijke mail aan de klant”

Met **Toevoegen** zie je eerst de test op basis van de geschiedenis. Klik daar op **Toevoegen** om de routine te behouden. Wat de routine je vertelt, staat op de kaart en in een melding. Een concept staat voor je klaar in een to-do. Het voorbeeld verdwijnt zodra een van je routines op die dienst wordt uitgevoerd.

Als je veel nieuwsbrieven krijgt en Nieuwsbrieven opruimen uitstaat (25 of meer per week, van minstens 5 afzenders), staat er boven je to-do's hoeveel nieuwsbrieven je hebt ontvangen en wat de routine ermee zou doen, met **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als je in een week minstens 5 mails handmatig naar spam hebt verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen**. Als je op **Nee, bedankt** klikt, wordt de routine niet opnieuw aangeboden. Een sjabloon dat je eerder had, wordt nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** krijg je per gebied (werk en privé) één to-do met de nieuwsbrieven van de afgelopen dag. Voor elke nieuwsbrief kun je kiezen uit **Houden** en **Afmelden**. Met Afmelden gebruikt de routine de eenkliklink van de mailinglijst, of stuurt hij een afmeldmail vanaf jouw adres als versturen is ingeschakeld. Anders meldt The Machine je af op de pagina van de mailinglijst, in zijn eigen browser. Als je daar moet inloggen, een captcha moet invullen of keuzes moet maken, doe je dat zelf. In de rij staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do's meer van een mailinglijst, maar wel de mails blijven ontvangen? Zeg dan in de chat van een bericht uit die lijst: "Deze lijst hoeft geen to-do's op te leveren".

Ontvangstbewijzen, bestellingen en betalingsmeldingen worden overgeslagen. Mails die via een groepsadres binnenkomen, zoals een Google Group, worden getoond bij de afzender en melden je nooit af van de groep. Heeft de afzender geen eigen afmeldmogelijkheid, dan staat er in de rij **Zelf afmelden**.

Met **Spam opruimen** krijg je per gebied één to-do met mails van onbekende afzenders die op spam lijken. Je kunt per mail kiezen uit **Spam** en **Geen spam**. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert de mail als spam. De routine controleert elk uur, zodat spam er meestal staat voordat je eraan toekomt. Nieuwe spam wordt toegevoegd aan dezelfde to-do zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de routine geen mail naar spam verplaatsen. Daar geeft **Spam** een link om de mail in Gmail te markeren en onthoudt The Machine de afzender als spam. Als er geen mailaccount is gekoppeld, staat er in het sjabloon **Mail koppelen** in plaats van **Toevoegen**.

Onbekend betekent dat je de afzender nooit hebt geschreven. Een "Re:" telt alleen als een gesprek in een thread waarin je zelf hebt geschreven. Mails die via een groepsadres binnenkomen, zoals een Google Group, tellen mee bij de afzender, nooit bij de groep.

Je krijgt niet opnieuw de vraag wat je wilt doen met een afzender waarvoor je **Geen spam** hebt gekozen in die mailbox. Komt een afzender die je als spam hebt gemarkeerd, via de to-do of in je mailbox, opnieuw in die mailbox terecht, dan staat die in de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** al geselecteerd. Eén tik is genoeg om dit te bevestigen.

**Spam** verplaatst alleen die mail, nooit de rest van het gesprek. Mails via een groep of mailinglijst worden elke keer opnieuw beoordeeld. Mails die je zelf naar spam verplaatst, helpen de routine ook soortgelijke mails te herkennen.

Er verandert niets totdat je je keuze bevestigt in de to-do of ja zegt in [Chatten](talk-live.md). Tik op een afzender om de mail eerst te lezen. Hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen laden. Bij Spam opruimen worden webafbeeldingen niet geladen, zodat de afzender niet kan zien dat je de mail hebt geopend.

Er wordt niet opnieuw gevraagd naar afzenders waarover je al hebt beslist. Een dag zonder nieuwsbrieven of spam levert geen to-do op. Deze to-do's geven nooit een melding.

Als je voor alle afzenders een keuze hebt gemaakt, geeft de to-do aan dat hij klaar is en staat **Als gedaan markeren** erbij.

Met **Dagelijks overzicht** krijg je één keer per dag één to-do met de paar artikelen uit nieuwsbrieven die je tijd waard zijn. Bij elk artikel staat in één regel waarom het voor jou relevant is. Tik erop om de mail te lezen of kies **Openen in je mail**. De routine kijkt alleen naar nieuwsbrieven, nooit naar mails van mensen, ontvangstbewijzen of afzenders van wie je je hebt afgemeld. Ook mails die je al hebt gelezen worden overgeslagen. Als niets eruit springt, krijg je geen to-do.

De routine leert waar je interesse in hebt op basis van wat je opent, een ster geeft of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk artikel. Op de kaart van de routine staan de onderwerpen waarop de routine zich richt onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg er zelf een toe. Gestreepte onderwerpen heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht en geeft nooit een melding.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI één korte vraag over de nieuwsbrief, met een dagelijkse limiet om de kosten laag te houden. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de opdrachten aanpast, werkt de routine net als elke andere routine op basis van jouw opdrachten.

Met **Verjaardagen** krijg je voor elke naaste contactpersoon die vandaag jarig is een to-do. Dat zijn mensen aan wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elke to-do staat een korte begroeting, opgesteld op de plek waar je meestal met die persoon praat, zoals diens WhatsApp-chat of jullie mailthread, en in diens taal. De begroeting wordt pas verstuurd als jij dat doet. Een dag zonder verjaardagen levert geen to-do op.

Verjaardagen komen uit je agenda's (de verjaardagsevenementen en verjaardagsagenda van Google, die elke ochtend worden gelezen, ook als ze niet zijn gesynchroniseerd, en de verjaardagsagenda van Outlook), je Google-contacten op een zelfgehoste Machine en een datumveld met de naam Birthday bij een persoon in de Graph. Als er nog nergens een verjaardag is opgeslagen, staat er in het resultaat **Nog geen verjaardagsgegevens** en lees je hoe je die kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen aanstaat, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de namen en verjaardagen van je vrienden. Je ziet hoeveel verjaardagen hij heeft gevonden en wie overeenkomt met mensen in je Graph op basis van voor- en achternaam. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard op de pagina van elke persoon: de verjaardag en, als iemand nog geen foto heeft, diens Facebook-profielfoto. Een verjaardag of foto die je daar instelt, blijft staan. Een bestaande foto wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de gegevens niet vanzelf opnieuw. Daarvoor gebruik je **Opnieuw importeren** in de to-do. Je moet in Facebook zijn ingelogd in de browser. Is dat niet zo, tik dan op **Inloggen bij Facebook** in de to-do en log daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niemand in je Graph heeft, worden meegeteld en er worden een paar namen getoond. Met **… toevoegen als privécontacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Ze krijgen elk een naam en verjaardag en worden nooit gedeeld met een Werk-Fleet. Namen die iemand in je Graph al heeft, of die iemand had voordat die permanent werd verwijderd, worden overgeslagen. Je krijgt alleen verjaardagsherinneringen voor mensen aan wie je schrijft.

Met **Ongedaan maken** in de to-do verwijder je precies die mensen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

Met **Abonnementen en proefperiodes** worden je ontvangstbewijzen, facturen en berichten over verlengingen één keer per maand gelezen. Je abonnementen komen samen in één to-do. Daarin staat wat elk abonnement kost, wanneer de volgende betaling wordt afgeschreven en of er een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden getoond. Als er niets wordt gevonden, krijg je geen to-do.

Kies voor elk abonnement **Houden** of **Opzeggen**. Naar een abonnement dat je houdt, wordt niet opnieuw gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzegpagina of een concept waarin je om opzegging vraagt. Dat wordt pas verstuurd als jij dat doet. Tussen de maandelijkse controles door kijkt de routine elke dag of er binnen 7 dagen een proefperiode afloopt of een verlenging wordt afgeschreven. Zo nodig maakt hij een to-do.

Wil je dat de routine iets op de website van de aanbieder doet, bijvoorbeeld overstappen naar een gratis abonnement? Vraag dat dan in de chat van de to-do. Dat is jouw toestemming. The Machine doet het in zijn browser. Alles wat verder gaat dan je hebt gevraagd, wacht op jouw bevestiging. Zie [Doe het](do-it.md).

Met **Contact houden** krijg je af en toe een herinnering om contact op te nemen met iemand die je na aan het hart ligt, maar alleen als daar een goede reden voor is. Kies op de kaart uit een korte lijst met mensen met wie je zelf over en weer schrijft, al maandenlang. Tik op **Iemand anders** om op naam of adres naar iemand anders in je Graph te zoeken. Druk op Enter om de eerste match toe te voegen of op Esc om het venster te sluiten. Werkcontacten en collega's staan hier niet. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je veel langer dan gewoonlijk geen contact hebt gehad en er iets concreets is om over te praten: nieuws dat die persoon heeft gedeeld, ook uit het overzicht op diens pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws over een datum in de toekomst, zoals een verhuizing volgende maand, wordt net na die datum opnieuw bekeken, samen met de nieuwste berichten. Je krijgt één to-do met de reden en een kort bericht, opgesteld op de plek waar je meestal met die persoon praat, in diens taal. Het bericht wordt pas verstuurd als jij dat doet. Is er niets te zeggen, dan komt er geen to-do.

De routine stuurt maximaal twee herinneringen per week, één per persoon per maand en niets naar iemand met wie je onlangs hebt gepraat. Met **Niet nodig** wacht de routine langer voordat je die persoon opnieuw een herinnering stuurt. Elke keer wordt die wachttijd langer.

De routine stuurt nooit een melding en blijft privé. Hij wordt nooit gedeeld met een Werk-Fleet, gebruikt nooit werk als basis (wat er in je werkaccounts is binnengekomen of een belofte of feit over werk) en stelt het bericht op in een gesprek buiten het werk als je dat hebt.

Met **Tweedehandsvondsten** volg je een zoekopdracht op een tweedehandswebsite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de filters die je wilt, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt zelf filters toevoegen, bijvoorbeeld "onder 300, binnen 30 km, geen ‘voor onderdelen’". Elke zoekopdracht is een aparte routine. Voeg de routine dus opnieuw toe voor een andere zoekopdracht.

Elke 3 uur opent The Machine de zoekopdracht in zijn eigen browser en zoekt hij naar advertenties die hij nog niet heeft gezien. Prijs, afstand en woorden die je hebt uitgesloten, worden eerst gecontroleerd met gewone code.

Elke nieuwe advertentie die aan de voorwaarden voldoet, wordt geopend. Je AI beoordeelt de staat op basis van de foto en beschrijving, en de verkoper op basis van diens recensies, beoordeling en accountleeftijd. De interessante advertenties komen samen in één to-do, met bij elke advertentie de foto, titel, prijs en een oordeel in één regel. Tik op een advertentie om die in de browser van The Machine te openen.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding. Goede deals zijn vaak snel weg. Markeer de to-do als gedaan om de volgende vondst in een nieuwe to-do te zetten. Een uitvoering zonder interessante vondsten verandert niets.

De routine blijft voorzichtig en goedkoop: per uitvoering wordt de zoekopdracht één keer gelezen en worden maximaal 6 advertenties geopend, met een pauze ertussen. Over al je zoekopdrachten samen worden maximaal 40 advertenties per dag gecontroleerd. Elke controle bestaat uit één korte vraag aan je AI met één foto. De eerste uitvoering controleert de nieuwste advertenties en markeert de rest als gezien. Latere uitvoeringen tonen daardoor alleen nieuwe advertenties.

Als de website vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat in een to-do met **Openen** om de pagina in de browser van The Machine te bekijken. Log daar zelf in of voer de controle uit. Bij de volgende uitvoering wordt de pagina opnieuw gelezen. The Machine logt nooit voor je in, lost nooit een controle voor je op en neemt nooit contact op met een verkoper, brengt geen bod uit en koopt niets.

Met **Zoekopdracht wijzigen** op de kaart van de routine kun je een nieuw adres of andere filters instellen. Met **Wanneer wijzigen** kies je een ander ritme, zoals "elke 6 uur".

Met **Nabestellingen** worden de orderbevestigingen van webwinkels in je mail gelezen. De routine houdt bij welke producten je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je een product waarschijnlijk weer nodig hebt, krijg je een to-do met het product, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** opent de routine [de betaalpagina van de winkel](shop.md) met hetzelfde product en dezelfde hoeveelheid, als The Machine de overeenkomst kan controleren. Lukt dat niet, dan opent hij de productpagina. Controleer je bestelling en betaal op de pagina van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde product met een regelmatig tussenpoos nodig. Daardoor levert een eenmalige aankoop of een ongebruikelijke onderbreking geen to-do op. Voorlopig leest de routine winkels die Shopify gebruiken. Je AI leest alleen nieuwe ordermails van die winkels, met één korte vraag per uitvoering. Deze to-do's geven nooit een melding. Als je het product opnieuw bestelt, wordt de openstaande to-do gesloten.

Met **Verbanden leggen** worden recente threads één keer per week naast elkaar gelegd. De routine zoekt naar werk dat alleen zichtbaar wordt als je verschillende threads met elkaar combineert. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een boeking.

Je krijgt maximaal vier to-do's per week. In elke to-do staan de berichten die de routine met elkaar in verband brengt en een concept of plan. Werk en privé worden nooit gecombineerd. Een zwak verband, een datum die al voorbij is of iets dat al in een to-do staat, levert geen to-do op. Threads die al eens zijn gecombineerd, worden niet opnieuw gecombineerd. Als er een week niets duidelijks is, staat er **Niets nieuws**.

De routine leest elke thread één keer en leest hem alleen opnieuw als er een nieuw bericht binnenkomt. Daardoor zijn er voor je AI per week maar een paar korte vragen nodig. Met **Nu uitvoeren** start de routine meteen. Met **Probeer het** in **Bewerken** zie je wat de routine zou opleveren, zonder dat er to-do's worden gemaakt.

Met **Wat is er veranderd?** worden nieuwe berichten elke week vergeleken met oudere berichten in je e-mail en chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom en meer), ook met elkaar. Een WhatsApp-bericht kan bijvoorbeeld veranderen wat iemand maanden geleden in een mail zei. Werk en privé worden nooit met elkaar vergeleken. De functie is nog niet voor iedereen beschikbaar. Hij staat alleen onder Sjablonen op Machines waarop hij is aangezet.

Een functie die je hebt uitgebracht, kan een bezwaar van een koper wegnemen. Een aanbeveling kan aansluiten bij een nieuwe behoefte. Of een beslissing die je hebt uitgelegd, kan gebaseerd blijken op een aanname die niet langer klopt.

In een to-do staat duidelijk wat er is veranderd en waarmee, bijvoorbeeld "Acme zegt nu dat de export beschikbaar is; in hun mail van maart stond dat die ontbrak" of "je WhatsApp-bericht van maart". De to-do bevat beide berichten en een concept of vergelijking.

Er wordt niets automatisch verstuurd. Check-ins, verjaardagen, nieuwsbrieven en nieuws zonder verandering leveren geen to-do op. Met **Niet nodig** sluit je die eerdere thread uit, ook als er een nieuwe update binnenkomt. De routine controleert een selectie van berichten en maakt maximaal vier to-do's per week. Daardoor kan hij iets missen. Met **Stoppen** beëindig je de controles.

Met **Ontdekkingen** zoekt de routine één keer per week op het web naar dingen die je aanpak kunnen veranderen: een subsidie of deadline die bij je werk past, een regel die invloed heeft op een project of een betere oplossing voor een probleem in je to-do's. De routine gebruikt je projecten, to-do's die al dagen openstaan, wat hij over je heeft geleerd en je interesses voor je overzichten. Vaak vindt de routine niets. Dan krijg je geen to-do.

Werk en privé worden apart bekeken. Elke vondst komt als een stille to-do in het bijbehorende gebied, met een korte uitleg en links naar de bronnen. De routine zoekt niet twee keer in dezelfde week naar hetzelfde en toont je een pagina nooit twee keer. Met **Niet nodig** en een reden stuur je de routine bij. Twee vondsten over hetzelfde onderwerp zorgen dat de routine daarmee stopt. Met **Doe het** bij een vondst wordt alleen iets gelezen of een concept gemaakt. Aanmelden of versturen gebeurt pas nadat je toestemming geeft.

Bij een zoekopdracht worden alleen gewone Engelse woorden verstuurd, woorden uit de onderwerpen van je overzichten en dit jaar of volgend jaar, bijvoorbeeld "small software firm innovation grant". Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, getallen en adressen. Als je de opdrachten wijzigt, stuur je de routine bij in wat hij zoekt. De routine blijft zijn eigen code gebruiken. De opdrachten veranderen nooit wat een zoekopdracht mag versturen.

Zoekopdrachten lopen via de webzoekfunctie die je Machine al heeft. Elke uitvoering heeft een limiet voor zoekopdrachten en AI-gebruik en stopt zodra die limiet is bereikt.

Zolang de routine van een sjabloon de opdrachten van het sjabloon gebruikt, draait hij op eigen code, zonder je AI-abonnement. Spam opruimen zet nieuwe mails van onbekende afzenders eerst op een lijst met code en stelt je AI alleen één korte vraag als dat nodig is. Contact houden vraagt alleen naar de persoon of personen die de routine heeft geselecteerd. Zodra je de opdrachten wijzigt, werkt de routine net als elke andere routine op basis van jouw opdrachten.

Nieuwsbrieven opruimen en Spam opruimen leveren nog steeds dezelfde to-do op, met een keuze per mail. Een aangepaste routine voor Verjaardagen toont het resultaat en maximaal één concept, geen aparte to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** herstel je de oorspronkelijke opdrachten.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Elk resultaat is **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die eindigt zonder resultaat telt als mislukt, nooit als voltooid.

Routines lezen alleen: je berichten, webpagina's, GitHub en websites zoals X in de browser. Ze versturen geen berichten, antwoorden niet, plaatsen niets en veranderen niets. Ze openen pagina's die ze hebben gevonden in de gelezen inhoud of in een zoekopdracht, gewone webadressen en bekende websites. Ze openen nooit een verzonnen adres om gelezen informatie mee te sturen. Alleen een sjabloon kan mails wijzigen, en alleen nadat je de wijziging in de bijbehorende to-do hebt bevestigd.

Als een routine een bericht of post moet opleveren, voert hij alles uit tot aan die stap en toont hij het concept, bijvoorbeeld **Zou op X plaatsen:**. Na een echte uitvoering krijg je het als to-do om goed te keuren. Bij een testrun wordt het alleen getoond.

De naam van de to-do zegt waar het over gaat en waar die terechtkomt. Met **Van je routine** eronder open je de routine. De knop heet naar de stap, zoals **Bericht voorbereiden**. Die stap maakt het bericht klaar, maar plaatst niets. Je plaatst het vanuit het resultaat. Kan The Machine dat niet voor je doen, dan opent de knop daar de pagina waarop je het zelf kunt doen.

De to-do begint in het gebied van het account van waaruit het bericht wordt verstuurd, bijvoorbeeld Werk voor het X-account van je bedrijf. Je hoeft hem dus nooit naar een ander gebied te verplaatsen.

Een uitvoering kan je [skills](skills.md) gebruiken die aanstaan. De routine kiest ze op basis van wat hij doet en leest alleen de skills die van toepassing zijn helemaal door. De resultaten noemen ze onder **Gebruikt:**. Een skill verstuurt of wijzigt nooit iets namens een routine.

Je routines staan onder **Je routines**, onder eventuele suggesties. Lange resultaten worden ingeklapt tot een korte voorbeeldweergave. Met **Meer tonen** of door erop te tikken, open je het volledige resultaat.

Elke uitvoering kent het vorige resultaat, zodat de routine kan vertellen wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept maken voor leeswerk dat elke keer hetzelfde is, zoals welke mails of wijzigingen op GitHub moeten worden bekeken. Bij volgende uitvoeringen wordt dat eerst met gewone code gelezen. De AI selecteert alleen wat belangrijk is en schrijft het resultaat, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de routine zelfstandig verder en herstelt hij het recept. Het recept staat onder **Geavanceerd: scriptstappen** in het menu ⋯.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste uitvoering wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Een routine start ongeveer binnen een minuut na de ingestelde tijd. Twee routines die tegelijk moeten starten, worden na elkaar uitgevoerd. Net als al het achtergrondwerk wachten ze als je AI-abonnement weinig gebruiksruimte heeft.

Op een kleine computer met OpenClaw kan een routine wachten tot de controle van je berichten is afgelopen, maximaal een half uur.

Met **Nu uitvoeren** start je de routine meteen, vóór geplande uitvoeringen. Zodra het resultaat klaar is, staat het op de kaart. Als een uitvoering vastloopt of die dag niet kan starten, staat er dat het niet is gelukt. De volgende uitvoering probeert het opnieuw.

Als een uitvoering wordt onderbroken door een herstart, een verbroken verbinding of een overbelaste AI-dienst, probeert je Machine het diezelfde dag opnieuw: na 1, 10, 30 en 120 minuten, en zodra er weer ruimte is binnen de limiet van je AI-abonnement. Op de kaart staat wanneer dat gebeurt. Het blijft de enige uitvoering voor die datum, dus je krijgt nooit twee resultaten. Wil je niet wachten? Klik op **Nu uitvoeren**.

Lukt het nog steeds niet, of is de dag voorbij, dan staat op de kaart waarom. Met **Nu uitvoeren** start je de routine nog een keer. Bij een routine die wordt uitgevoerd wanneer er iets gebeurt, staat er **Opnieuw uitvoeren**.

## Wijzigen of stoppen

Deze opties staan in het menu ⋯ van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Het uitvoermoment en de resultaten blijven behouden. Met **Wanneer wijzigen** stel je een nieuw ritme in je eigen woorden in, zoals "elke werkdag om 8 uur". Bij beide opties staan **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** voer je de nieuwe opdrachten één keer uit en zie je daar het resultaat. De routine blijft hetzelfde totdat je op **Opslaan** klikt.

Met **Pauzeren** stop je de uitvoering tot je op de kaart op **Hervatten** klikt. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Uitvoeringen die tijdens de pauze zijn gemist, worden daarna niet alsnog uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om een nieuwe toe te voegen.

Als je **Wijzigingen vragen** gebruikt bij een to-do van een routine of iets in de chat schrijft dat voor elke uitvoering geldt, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Je ziet die optie bij de to-do en in de chat onder het antwoord. De routine toont wat er in de opdrachten verandert. Hij wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** blijft alles hetzelfde. Een aanpassing aan alleen dat concept levert geen aanbod op.

## Geavanceerd: scriptstappen

Je hebt geen script nodig. Beschrijf in je eigen woorden wat een routine moet doen en je Machine bedenkt de rest.

Ervaren gebruikers kunnen een routine ook eigen opdrachten op hun Machine laten uitvoeren. Kies **Geavanceerd: scriptstappen** in het menu ⋯. **Bewerken** verschijnt pas als de routine scriptstappen heeft. Met **Gegevens ophalen** voer je eerst een opdracht uit, in de bijbehorende map (je thuismap als je geen map opgeeft) en maximaal het opgegeven aantal seconden. De uitvoer wordt doorgegeven aan de routine. Zonder verdere opdracht wordt de uitvoer zelf het resultaat.

Na twee uitvoeringen die op dezelfde manier mislukken, controleert je Machine of een skill uitstaat, een opdracht of map ontbreekt of ontoegankelijk is, of een zoekpagina ontbreekt. Als dat zo is, meldt hij dat één keer en wacht hij. Open de routine om het probleem op te lossen. Automatische uitvoeringen worden hervat zodra de instellingen weer werken. Een routine die je hebt gepauzeerd, blijft gepauzeerd.

Tijdelijke storingen, gebruikslimieten, time-outs van de browser en **Niets nieuws** zetten een routine niet stil. **Probeer het** telt niet mee bij de twee mislukte uitvoeringen.

Met **Controle** gebruik je het resultaat als invoer na de uitvoering. Als de controle eindigt met een fout, toont de uitvoering **Lukte niet** met de melding van de controle. Als een opdracht voor Gegevens ophalen mislukt, wordt dat op dezelfde manier getoond.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd. Pipes en variabelen zijn niet toegestaan. Scriptstappen zijn van jou en worden alleen ingesteld op je dashboard. Een testrun en **Probeer het** voeren Gegevens ophalen ook uit en melden dat. Er wordt nog steeds niets verstuurd of bewaard. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Uit OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine ze en biedt hij taken die geschikt zijn als routines aan onder **Voorgesteld**. Hij verandert de taken nooit. Elke taak is één keer uitgevoerd, zodat je een echt resultaat kunt zien.

De aanpassingen die je aan de taak hebt gedaan, blijven behouden. Wat de taak heeft verstuurd of geplaatst, wordt weggelaten. Een taak die een script uitvoerde of gegevens las die door een scripttaak zijn verzameld, neemt die mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er niet opnieuw naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, verschijnt in To-do's als een aanbod voor een terugkerende to-do.

Voordat je een suggestie toevoegt, kun je hem met **Bewerken** en **Wanneer wijzigen** in het menu ⋯ aanpassen, net als elke routine. Met **Opnieuw uitvoeren** voer je hem nu uit met de huidige opdrachten, zodat je nieuwere resultaten ziet, bijvoorbeeld na een rustig weekend. De routine leest alleen en wordt één keer per tik uitgevoerd. Het nieuwe resultaat vervangt het oude.

Als de chat van een to-do eerder zo'n taak voor je heeft gemaakt, wordt die ook onder **Voorgesteld** aangeboden, met een link naar de to-do. Als je op **Toevoegen** tikt, wordt de oude taak meteen uitgezet, zodat hij niet twee keer wordt uitgevoerd.

Er kunnen maximaal drie andere suggesties tegelijk klaarstaan. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem in OpenClaw weer aanzetten. Met **Houden** blijven beide taken actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je volgens een vast ritme doet en stelt een routine voor onder **Voorgesteld**, ook als je OpenClaw niet gebruikt. Hij let op:

- dezelfde opdracht, drie keer of vaker achter elkaar, zoals "geef me een overzicht van de openstaande supporttickets" elke maandag;
- een mail die je regelmatig verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en update-mails die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je één voor één doorstuurt naar dezelfde persoon, zoals mails van school en verenigingen naar je partner. Een wekelijks overzicht bespaart je het doorsturen;
- hetzelfde verzoek dat je regelmatig beantwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Elke suggestie vertelt wat de routine heeft gezien, bijvoorbeeld "4 keer achter elkaar gevraagd" of "6 mails naar Sam doorgestuurd in 3 weken". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk bijvoorbeeld aan een samenvatting voor je team, een briefing vóór een wekelijks gesprek, een overzicht van support of ontwikkeling, een update over je cijfers of een overzicht van je nieuwsbrieven.

De routine stelt alleen dingen voor die specifiek voor jou zijn en duidelijk nuttig zijn. Een nieuwsoverzicht bevat bijvoorbeeld alleen je eigen nieuwsbrieven, nooit algemene nieuwsberichten. Als er niets past, komt er geen suggestie.

De routine kijkt maximaal één keer per dag en voegt maximaal één nieuwe suggestie per week toe, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw getoond. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat werk en privé niet door elkaar lopen. Alles blijft op je Machine. Een to-do die je regelmatig afrondt, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Het hangt ervan af wie het werk elke keer doet. Doe jij het zelf? Dan zorgt een [terugkerende to-do](recurring.md) ervoor dat hij terugkomt. Doet je Machine het? Dan maak je een routine, ook als je het concept nog moet goedkeuren. Als je ernaar vraagt in een chat, kiest de routine de juiste optie. Gebruik een terugkerende to-do voor "betaal de huur op de eerste dag van de maand" en een routine voor "vertel me elke vrijdag welke deals stil zijn gevallen".
