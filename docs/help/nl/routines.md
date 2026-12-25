---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en volgens een vast ritme doet, zoals elke maandag een overzicht van je open deals. Hij leest alleen.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 1ae1afb4d1c6e6d0
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur, geef een overzicht van mijn open deals" of "elke werkdag in de ochtend, geef een lijst van de mails waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Zonder tijd voert de routine de taak om 8.00 uur uit. De tijd is gebaseerd op de klok van je Machine. De eerste uitvoering geeft de routine een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd, zodat je kunt zien wat de routine oplevert voordat je hem behoudt. Er wordt niets verstuurd of opgeslagen. Daarna zorgt **Toevoegen** ervoor dat de routine volgens het ingestelde ritme blijft draaien. Met **Wijzigen** probeer je andere woorden of een nieuwe naam. Met **Annuleren** verwijder je de routine.

## Een routine aanvragen in een chat

Vraag het gewoon in de chat van een to-do, in je chat met The Machine of in [Talk](talk-live.md): "kunnen we dit elke week herhalen?", "houd dit in de gaten", "doe dit elke eerste maandag tot 15 juni". De routine wordt meteen ingeschakeld, zonder test. In de chat zie je de naam, het ritme en het volgende uitvoermoment, met **Openen** en **Wijzigen**.

Een routine die je aanvraagt bij een to-do bouwt daarop voort: bij elke uitvoering leest hij wat die to-do heeft opgeleverd en naar wie je al hebt geschreven. Zo krijgt niemand twee keer hetzelfde bericht. Op de to-do staat "Wordt elke woensdag herhaald", ook als de to-do is afgerond. Tik erop om de routine te openen.

Als er bij een uitvoering berichten moeten worden geschreven, verschijnen er maximaal drie samen in één to-do, klaar om te lezen en te **Versturen**. Er wordt niets automatisch verstuurd. Een resultaat zonder bericht krijg je als melding. Als de routine niets nieuws vindt, blijft hij stil.

Vraag er op dezelfde manier naar: "wat doe je elke week voor me?", "zet dat op 9 uur", "pauzeer het", "voer het nu uit", "stop met herhalen". Als een antwoord zegt dat iets is ingepland, is dat ook zo: The Machine controleert het antwoord aan de hand van je routines voordat je het ziet.

## Wanneer er iets gebeurt

Een routine kan ook worden uitgevoerd wanneer er een bericht binnenkomt. Begin met "telkens wanneer", beschrijf daarna wat er gebeurt, zet er een komma achter en beschrijf wat de routine moet doen: "telkens wanneer een klant een bug meldt, controleer GitHub op bestaande meldingen en bereid een vervolgbericht voor". Voeg een voorwaarde toe met "alleen als": "telkens wanneer er een factuur binnenkomt, alleen als die hoger is dan 1.000, voeg hem toe aan mijn spreadsheet".

De test heet **Testen op basis van geschiedenis**. Je ziet welke berichten van de afgelopen 14 dagen de routine zouden hebben gestart. Er wordt niets uitgevoerd. In een drukke inbox controleert hij de nieuwste paar honderd berichten en geeft hij aan hoe ver terug dat komt. Als je berichten pas later beginnen, bijvoorbeeld omdat je een mailbox net hebt gekoppeld, zie je vanaf wanneer. Met **Testen op basis van geschiedenis** op de kaart kun je de test opnieuw uitvoeren. Op de kaart staat **Wanneer** en wat er gebeurt, in plaats van een ritme.

Met **Probeer het met het nieuwste bericht** wordt de routine echt uitgevoerd voor het nieuwste bericht dat hij heeft gevonden. Je ziet het resultaat en wat de routine heeft gelezen en weggelaten. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** wordt een ander bericht gebruikt.

Wil je een skill op deze manier uitvoeren, kies dan **Uitvoeren wanneer…** bij de skill onder Leren > Skills. Op de kaart staat de naam van de skill.

De routine controleert mail en chats, tenzij je een service noemt ("op Slack", "via e-mail") of meetings ("een uitnodiging voor een meeting"). Noem een adres of domein ("iedereen bij acme.com") om alleen die berichten te volgen. Noem een bedrijf, Werk of Privé om het binnen dat gebied te houden.

De routine bekijkt alleen berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, de eerste berichten die een nieuw gekoppeld account binnenhaalt, je eigen berichten of iets wat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft binnen het gebied van de berichten die hem hebben gestart: de routine leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten worden, net als bij elke routine, als to-do voor je klaargezet.

Eerst voert de routine eenvoudige controles uit: het soort bericht, wie het heeft verstuurd en het gebied. Alleen als je beschrijving om een beoordeling vraagt, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een dagelijkse limiet, zodat het betaalbaar blijft.

Berichten in één gesprek starten één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start 12 uur lang geen nieuwe. Een rechtstreeks Slack-bericht telt als één gesprek; bij een kanaal tellen de threads. Een nieuw antwoord van een klant in een Intercom-gesprek geldt als een nieuw bericht. Het kleine model leest dat antwoord.

Als een uitvoering nog bezig is, worden nieuwe berichten in het gesprek eraan toegevoegd. Komen er tegelijk berichten binnen in meerdere gesprekken, dan krijgt elk gesprek een eigen uitvoering, na elkaar.

Op de kaart staat hoeveel uitvoeringen de routine per dag start: maximaal 50, tenzij je een ander aantal kiest. Bij **Wanneer wijzigen** kun je Runs per dag instellen op 20, 50, 100 of Geen limiet. Als de daglimiet is bereikt, staat er op de kaart Gepauzeerd voor vandaag en zie je hoeveel berichten zijn overgeslagen. Verhoog de limiet om de routine meteen weer te starten.

Ook met Geen limiet gelden de dagelijkse limiet voor berichten die het kleine model controleert en je gebruikslimiet. Daarnaast geldt de dagelijkse gebruikslimiet van elke routine afzonderlijk. Is die bereikt, dan wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** schakel je tussen een ritme en een beschrijving met "telkens wanneer ...". Met **Pauzeren** stopt de routine met controleren. Na **Hervatten** begint hij weer met nieuwe berichten.

## Sjablonen

Onder **Sjablonen** onderaan Routines kun je met **Toevoegen** een kant-en-klare routine inschakelen. Die wordt meteen één keer uitgevoerd en daarna elke ochtend om 7.30 uur. Spam opruimen gebeurt elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen, Wat is er veranderd? en Ontdekkingen één keer per week, en Abonnementen en proefperiodes één keer per maand. Op de kaart staan de beschrijving en de naam, net als bij elke routine. Met **Bewerken** pas je die aan.

Als GitHub of Stripe is gekoppeld, begint de lijst met een voorbeeld van een routine die wordt uitgevoerd wanneer er iets gebeurt:

- “Telkens wanneer een controle op main mislukt in GitHub, vertel me wat er kapot is gegaan en waarom”
- “Telkens wanneer een Stripe-betaling mislukt, maak een vriendelijk conceptmailtje voor de klant”

Met **Toevoegen** bekijk je eerst de test op basis van de geschiedenis. Klik daar op **Toevoegen** om de routine te behouden. Wat de routine je vertelt, staat op de kaart en in een melding. Een concept wordt als to-do voor je klaargezet. Het voorbeeld verdwijnt zodra een van je routines op die service wordt uitgevoerd.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen is uitgeschakeld, verschijnt er een regel boven je to-do's. Dat gebeurt bij 25 of meer nieuwsbrieven per week van minstens 5 afzenders. Je ziet hoeveel er zijn binnengekomen en wat de routine zou doen, met **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als je in een week 5 of meer mails zelf naar spam hebt verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen** hier. Met **Nee, bedankt** wordt de routine niet opnieuw aangeboden. Een sjabloon dat je eerder al had, wordt nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** krijg je één to-do per gebied, Werk en Privé, met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je kiezen voor **Houden** of **Afmelden**. Afmelden gebruikt de eenkliklink van de mailinglijst of, als versturen is ingeschakeld, stuurt de routine vanaf jouw adres een afmeldmail. Anders meldt The Machine je af op de pagina van de mailinglijst in zijn eigen browser. Als je daar moet inloggen, een captcha moet invullen of opties moet kiezen, moet jij dat doen. In de regel staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do's meer van een mailinglijst, maar wel de mail blijven ontvangen? Zeg dan in de chat van een van die mails: "Voor deze lijst hoeft niets een to-do te worden".

Ontvangstbewijzen, bestellingen en betalingsmeldingen worden overgeslagen. Mail die via een groepsadres is verstuurd, zoals een Google Group, wordt vermeld onder de naam van de schrijver. Je wordt nooit afgemeld voor de groep. Als de afzender geen eigen afmeldoptie heeft, staat er bij de regel **Zelf afmelden**.

Met **Spam opruimen** krijg je één to-do per gebied met mails van onbekende afzenders die op spam lijken. Bij elke mail kun je kiezen voor **Spam** of **Geen spam**. Outlook verplaatst spam naar Ongewenst en Gmail markeert de mail als spam. De routine controleert elk uur, dus spam is meestal al gevonden voordat je eraan toekomt. Nieuwe spam wordt aan dezelfde to-do toegevoegd zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de routine geen mail naar spam verplaatsen. In dat geval geeft **Spam** een link om de mail in Gmail te markeren. The Machine onthoudt de afzender dan als spam. Als er geen mailaccount is gekoppeld, staat er **Mail koppelen** in plaats van **Toevoegen**.

Een afzender is onbekend als je diegene nooit hebt gemaild. Een "Re:" telt alleen als gesprek in een thread waarin je zelf hebt geschreven. Mail die via een groepsadres is verstuurd, zoals een Google Group, telt onder de naam van de schrijver, nooit onder de groep.

Van een afzender waarvoor je **Geen spam** hebt gekozen, krijg je in die mailbox geen vraag meer. Komt er opnieuw een mail binnen van een afzender die je op de to-do of in je mailbox als spam hebt gemarkeerd, dan staat die op de volgende to-do met **Eerder als spam gemarkeerd**. **Spam** is dan al geselecteerd. Tik één keer om te bevestigen.

Met **Spam** wordt alleen die e-mail verplaatst, nooit de rest van het gesprek. Mail via een groep of mailinglijst wordt elke keer opnieuw beoordeeld. Mail die je zelf naar spam hebt verplaatst, helpt de routine ook vergelijkbare mail te herkennen.

Er verandert niets totdat je het bevestigt op de to-do of ja zegt in [Talk](talk-live.md). Tik op een afzender om de e-mail eerst te lezen. Hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen laden. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat je de mail hebt geopend.

Je krijgt geen nieuwe vraag over afzenders waarover je al hebt beslist. Als er een dag geen nieuwsbrieven of spam binnenkomen, wordt er geen to-do gemaakt. Deze to-do's sturen nooit een melding.

Als je over alle afzenders hebt beslist, staat er op de to-do dat hij is afgerond, met **Als gedaan markeren**.

Met **Dagelijks overzicht** krijg je één keer per dag één to-do met de paar nieuwsbriefartikelen die je tijd waard zijn. Bij elk artikel staat in één regel waarom het voor je van belang is. Tik erop om de e-mail te lezen of kies **Openen in je mail**. De routine bekijkt alleen nieuwsbrieven, nooit mail van mensen, ontvangstbewijzen of afzenders waarvan je je hebt afgemeld. Ook mail die je al hebt gelezen wordt overgeslagen. Als niets eruit springt, wordt er geen to-do gemaakt.

De routine leert waar je belangstelling voor hebt aan de hand van wat je opent, een ster geeft of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk artikel. De onderwerpen waarop de routine let, staan op de kaart onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg je eigen onderwerp toe. Onderwerpen met een stippellijn zijn automatisch geleerd. Een nieuw overzicht vervangt het openstaande overzicht en verstuurt nooit een melding.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI één korte vraag over de nieuwsbrief, met een dagelijkse limiet om de kosten laag te houden. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de beschrijving aanpast, wordt de routine uitgevoerd zoals elke andere routine, op basis van je eigen beschrijving.

Met **Verjaardagen** krijg je een to-do voor elke goede bekende die vandaag jarig is. Het gaat om mensen aan wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elke to-do staat een korte felicitatie die is opgesteld in de plek waar je meestal met diegene praat, zoals hun WhatsApp-chat of je e-mailthread, en in hun taal. De felicitatie wordt alleen verstuurd als jij hem verstuurt. Op dagen zonder verjaardagen wordt er geen to-do gemaakt.

Verjaardagen komen uit je agenda's: verjaardagsevenementen en de verjaardagsagenda van Google worden elke ochtend gelezen, ook als ze niet zijn gesynchroniseerd, en ook de verjaardagsagenda van Outlook. Ze kunnen ook komen uit je Google-contacten op een zelfgehoste Machine en uit een datumveld met de naam Birthday bij een persoon in de Graph. Als er nergens verjaardagen staan, vertelt het resultaat **Nog geen verjaardagsinformatie** en hoe je die kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen is ingeschakeld, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de naam en verjaardag van elke vriend. Je ziet hoeveel verjaardagen zijn gevonden en wie er op basis van voor- en achternaam overeenkomt met mensen in je Graph. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard op de pagina van elke persoon: de verjaardag en, als iemand nog geen foto heeft, diens Facebook-profielfoto. Een verjaardag of foto die je daar instelt, blijft behouden. Een bestaande foto wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de gegevens niet opnieuw uit zichzelf. Daarvoor gebruik je **Opnieuw importeren** op de to-do. In de browser moet je bij Facebook zijn ingelogd. Ben je dat niet, tik dan op **Inloggen bij Facebook** op de to-do en log daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niet in je Graph staan, worden geteld en met een paar namen vermeld. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Van elk contact worden de naam en verjaardag toegevoegd. Ze worden nooit gedeeld met een Werk-Fleet. Een naam die al bij iemand in je Graph hoort, of permanent verwijderd was, wordt overgeslagen. Je krijgt nog steeds alleen verjaardagsherinneringen voor mensen aan wie je schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die mensen weer, ook na **Opnieuw importeren**.

**Abonnementen en proefperiodes** leest één keer per maand je ontvangstbewijzen, facturen en verlengingsmeldingen en zet je abonnementen bij elkaar in één to-do. Je ziet wat elk abonnement kost, wanneer de volgende betaling is en een melding als een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies voor elk abonnement **Houden** of **Opzeggen**. Naar een abonnement dat je behoudt, wordt niet opnieuw gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je een link naar de opzegpagina of een conceptmail waarin je om opzegging vraagt. Die wordt alleen verstuurd als jij hem verstuurt. Tussen uitvoeringen controleert de routine elke dag of een proefperiode of verlenging binnen 7 dagen wordt afgeschreven. In dat geval maakt hij een to-do.

Wil je dat de routine iets op de website van de aanbieder doet, zoals overstappen naar een gratis abonnement? Vraag het dan in de chat van de to-do. Dat geldt als jouw toestemming. The Machine doet het in zijn browser. Alles wat verder gaat dan je hebt gevraagd, wacht op jouw bevestiging. Zie [Doe het](do-it.md).

**Contact houden** herinnert je af en toe eraan om contact op te nemen met iemand die je na aan het hart ligt, maar alleen als daar een goede reden voor is. Kies op de kaart wie erbij hoort uit een korte lijst van mensen met wie je zelf al maandenlang heen en weer schrijft. Tik op **Iemand anders** om op naam of adres iemand anders in je Graph te zoeken. Met Enter voeg je het bovenste resultaat toe. Met Esc sluit je het venster. Werkcontacten en collega's staan hier niet. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je al veel langer dan normaal geen contact hebt gehad en er iets concreets is om over te praten: nieuws dat diegene heeft gedeeld, ook uit het overzicht op hun pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt vlak na die datum opnieuw bekeken, samen met de nieuwste berichten. Je krijgt één to-do met de reden en een kort bericht in de plek waar je meestal met diegene praat, in diens taal. Het bericht wordt alleen verstuurd als jij het verstuurt. Als er niets te zeggen is, wordt er geen to-do gemaakt.

De routine stuurt maximaal twee herinneringen per week, één per persoon per maand en geen herinnering aan iemand met wie je onlangs contact had. Met **Niet nodig** wacht de routine langer voordat hij die persoon opnieuw een herinnering stuurt. Elke keer wordt die periode langer.

De routine stuurt nooit een melding en blijft privé. Hij wordt nooit gedeeld met een Werk-Fleet, is nooit gebaseerd op werk (wat er binnenkomt op je Werk-accounts of een belofte of feit over werk) en maakt, als dat kan, een concept in een gesprek buiten het werk.

**Tweedehandsvondsten** houdt een zoekopdracht op een tweedehandssite in de gaten, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek op de site met de filters die je wilt, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt ook filters in je eigen woorden toevoegen, bijvoorbeeld “onder 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een aparte routine. Voeg de routine dus opnieuw toe voor een volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet eerder heeft gezien. Prijs, afstand en woorden die je hebt uitgesloten, worden eerst gecontroleerd met gewone code.

Elke nieuwe advertentie die door de controle komt, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving, en de verkoper op basis van recensies, beoordeling en hoe lang het account bestaat. De goede advertenties komen in één to-do te staan, elk met een foto, titel, prijs en oordeel van één regel. Tik op een advertentie om die in de browser van The Machine te openen.

Zolang die to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd. Het aantal loopt op en je krijgt opnieuw een melding, want goede deals zijn snel weg. Markeer de to-do als gedaan en de volgende vondst komt in een nieuwe to-do. Als een uitvoering niets goeds vindt, verandert er niets.

De routine blijft zorgvuldig en goedkoop: één keer per uitvoering wordt de zoekopdracht gelezen, er worden maximaal 6 advertenties per uitvoering geopend met een pauze ertussen en per dag worden maximaal 40 advertenties gecontroleerd voor al je zoekopdrachten samen. Elke controle bestaat uit één korte vraag aan je AI met één foto. Bij de eerste uitvoering controleert de routine de nieuwste advertenties en markeert hij de rest als gezien. Zo laten latere uitvoeringen alleen zien wat nieuw is.

Als de site vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, vertelt een to-do dat. Met **Openen** kun je de pagina in de browser van The Machine bekijken. Log daar zelf in of voer zelf de controle uit. Bij de volgende uitvoering leest de routine de pagina opnieuw. The Machine logt nooit voor je in en lost nooit een controle voor je op. Hij neemt nooit contact op met een verkoper, brengt geen biedingen uit en koopt niets.

Met **Zoekopdracht wijzigen** op de routinekaart kun je een nieuw adres of nieuwe filters instellen. Met **Wanneer wijzigen** kies je een ander ritme, bijvoorbeeld "elke 6 uur".

**Nabestellingen** leest orderbevestigingen van webwinkels in je mail en merkt op wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je iets waarschijnlijk weer nodig hebt, maakt de routine een to-do met het artikel, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** opent de routine [de afrekenpagina van de winkel](shop.md) met hetzelfde artikel en dezelfde hoeveelheid, als The Machine de overeenkomst kan controleren. Lukt dat niet, dan wordt de artikelpagina geopend. Controleer je bestelling en betaal op de pagina van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde artikel met een regelmatig patroon nodig. Een eenmalige aankoop of een ongewoon lange tussenpoos levert dus geen to-do op. Voorlopig leest de routine alleen bij winkels die Shopify gebruiken. Je AI leest alleen nieuwe bestelmail van die winkels, met één korte vraag per uitvoering. Deze to-do's sturen nooit een melding. Als je het artikel opnieuw bestelt, wordt de openstaande to-do gesloten.

**Verbanden leggen** leest één keer per week recente threads naast elkaar en zoekt naar werk dat je alleen opmerkt als je losse threads met elkaar in verband brengt. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een boeking.

De routine maakt maximaal vier to-do's per week. In elke to-do staan de berichten die met elkaar in verband zijn gebracht, met een concept of plan dat klaarstaat. Werk en Privé worden nooit gecombineerd. Een zwak verband, een datum die al voorbij is of iets dat al door een to-do wordt behandeld, levert geen to-do op. Threads die de routine eenmaal heeft gecombineerd, worden niet opnieuw gecombineerd. Als er een week lang niets duidelijks is, staat er **Niets nieuws**.

De routine leest elke thread één keer en daarna alleen opnieuw als er een nieuw bericht binnenkomt. Zo kost een week maar een paar korte vragen aan je AI. Met **Nu uitvoeren** wordt de routine meteen gestart. Met **Probeer het** in **Bewerken** zie je wat de routine zou maken, zonder dat er to-do's worden aangemaakt.

**Wat is er veranderd?** vergelijkt elke week nieuwe berichten met oudere berichten in je e-mail en chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom en meer), ook met elkaar. Een WhatsApp-bericht kan bijvoorbeeld veranderen wat er maanden geleden in een e-mail stond. Werk en Privé worden nooit met elkaar vergeleken. De routine is nog niet voor iedereen beschikbaar. Hij staat alleen onder Sjablonen op Machines waarop hij is ingeschakeld.

Een nieuwe functie die je hebt uitgebracht kan een bezwaar van een koper wegnemen, een aanbeveling kan bij een nieuwe behoefte passen of een beslissing die je hebt uitgelegd kan gebaseerd zijn op een aanname die niet meer klopt.

In een to-do staat duidelijk wat er is veranderd en waarmee de informatie wordt vergeleken, bijvoorbeeld "Acme zegt nu dat de export beschikbaar is. In hun e-mail van maart stond dat die ontbrak" of "je WhatsApp-bericht van maart", samen met beide berichten en een concept of vergelijking.

Er wordt niets automatisch verstuurd. Check-ins, jubilea, nieuwsbrieven en nieuws zonder verandering leveren geen to-do op. Met **Niet nodig** sluit je die eerdere thread uit, ook als er een nieuwe update binnenkomt. De routine controleert een selectie en maakt maximaal vier to-do's per week. Daardoor kan hij een overeenkomst missen. Met **Stoppen** beëindig je de controles.

**Ontdekkingen** zoekt één keer per week op het web naar dingen die je werk kunnen veranderen: een subsidie of deadline die bij je werk past, een regel die van invloed is op een project of een beter hulpmiddel voor een probleem in je to-do's. De routine gebruikt je projecten, to-do's die al dagen openstaan, wat hij over je heeft geleerd en je interesses in het overzicht. Het komt vaak voor dat er niets wordt gevonden. In dat geval wordt er geen to-do gemaakt.

Werk en Privé worden apart bekeken. Elke vondst is een stille to-do in het betreffende gebied, met een korte uitleg en links naar de bronnen. De routine zoekt niet twee keer per week naar hetzelfde en toont je niet twee keer dezelfde pagina. Met **Niet nodig** en een reden stuur je de routine bij. Als je twee vondsten over hetzelfde onderwerp markeert, stopt hij daarmee. Met **Doe het** wordt een vondst alleen gelezen en wordt er een concept gemaakt. Inschrijven of iets versturen gebeurt pas na jouw toestemming.

Een zoekopdracht bevat alleen gewone Engelse woorden, woorden uit je onderwerpen in het overzicht en dit jaar of volgend jaar, zoals “small software firm innovation grant”. Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, nummers en adressen. Als je de beschrijving aanpast, stuur je de zoekopdracht bij. De routine gebruikt nog steeds zijn eigen code. De woorden veranderen nooit wat een zoekopdracht mag versturen.

Zoekopdrachten lopen via de webzoekfunctie die je Machine al heeft. Elke uitvoering heeft een limiet voor zoekopdrachten en AI-gebruik en stopt zodra die is bereikt.

Zolang de routine van een sjabloon de woorden van het sjabloon gebruikt, werkt hij met eigen code en niet met je AI-abonnement. Bij Spam opruimen worden bijvoorbeeld eerst nieuwe mailberichten van onbekende afzenders met code geselecteerd. Je AI krijgt alleen een korte vraag als dat nodig is. Contact houden vraagt je AI alleen naar de één of twee mensen die de routine heeft geselecteerd. Een nieuwe naam verandert dat niet. Zodra je de beschrijving aanpast, wordt de routine uitgevoerd zoals elke andere routine, op basis van je eigen beschrijving.

Nieuwsbrieven opruimen en Spam opruimen leveren nog steeds dezelfde to-do op, met een keuze per mail. Als je Verjaardagen aanpast, krijg je het resultaat en maximaal één concept, niet een to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** zet je de oorspronkelijke beschrijving terug.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat nodig is, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Elk resultaat is **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die eindigt zonder resultaat telt als mislukt, nooit als afgerond.

Routines lezen alleen: je berichten, webpagina's, GitHub en websites zoals X in de browser. Ze versturen of beantwoorden niets, plaatsen niets en veranderen niets. Ze openen pagina's die ze hebben gevonden in wat ze lazen of in een zoekopdracht, gewone webadressen en bekende sites. Ze openen nooit een adres dat speciaal is gemaakt om gelezen informatie mee te geven. Alleen een sjabloon kan mail aanpassen, en alleen wat je bevestigt op de bijbehorende to-do.

Als een routine eindigt met een bericht of post, voert hij alles uit tot aan die stap en toont hij het concept, bijvoorbeeld **Zou plaatsen op X:**. Na een echte uitvoering krijg je het als to-do om goed te keuren. Een testrun toont het alleen.

De naam van de routine vertelt waar die over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop geeft aan welke stap volgt, bijvoorbeeld **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waarop je dat zelf kunt doen.

De to-do begint in het gebied van het account van waaruit het bericht wordt verstuurd, zoals Werk voor het X-account van je bedrijf. Je hoeft dus nooit te vragen om hem te verplaatsen.

Een uitvoering kan gebruikmaken van je ingeschakelde [skills](skills.md). Op basis van wat de routine doet, worden alleen de skills gelezen die daarbij passen. Het resultaat vermeldt ze onder **Gebruikt:**. Een skill verstuurt of verandert nooit iets via een routine.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte preview. Met **Meer tonen** of door erop te tikken, open je het hele resultaat.

Elke uitvoering onthoudt het vorige resultaat en kan daardoor vertellen wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept schrijven voor leeswerk dat elke keer hetzelfde is, zoals welke mails of wijzigingen in GitHub moeten worden bekeken. Bij volgende uitvoeringen worden die eerst met gewone code gelezen. De AI kiest alleen wat van belang is en schrijft het op, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de routine de informatie zelf en herstelt hij het recept. Het recept staat onder **Geavanceerd: scriptstappen** in het ⋯-menu.

## Gemiste dagen

Als je Machine uitgeschakeld was of bezig was, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Een routine begint ongeveer binnen een minuut na het ingestelde tijdstip. Routines met hetzelfde tijdstip worden na elkaar uitgevoerd. Als je AI-abonnement weinig gebruiksruimte heeft, wachten ze allemaal, net als al het andere werk op de achtergrond.

Op een kleine computer met OpenClaw kan een routine wachten tot de controle van je berichten is afgelopen. Dat kan maximaal een halfuur duren.

Met **Nu uitvoeren** start je de routine meteen, vóór geplande uitvoeringen. Zodra het resultaat klaar is, staat het op de kaart. Als een uitvoering vastloopt of die dag niet kan starten, staat er dat het niet is gelukt. Bij de volgende uitvoering probeert de routine het opnieuw.

Als een uitvoering wordt onderbroken door een herstart, verbindingsverlies of een te drukke AI-service, probeert je Machine het dezelfde dag opnieuw: na 1, 10, 30 en 120 minuten, en zodra er weer ruimte is binnen de limiet van je AI-abonnement. Op de kaart staat wanneer dat gebeurt. Het blijft de enige uitvoering voor die datum, dus je krijgt nooit twee resultaten. Wil je niet wachten? Klik op **Nu uitvoeren**.

Als het daarna nog steeds niet lukt of de dag voorbij is, staat op de kaart waarom. Met **Nu uitvoeren** voer je de routine opnieuw uit. Bij een routine die wordt gestart wanneer er iets gebeurt, staat **Opnieuw uitvoeren**.

## Een routine wijzigen of stoppen

Je vindt deze opties in het ⋯-menu van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Het tijdstip van uitvoering en de resultaten tot nu toe blijven hetzelfde. Met **Wanneer wijzigen** stel je een nieuw ritme in je eigen woorden in, zoals "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

In **Bewerken** voert **Probeer het** de nieuwe beschrijving één keer uit en toont het resultaat daar. De routine blijft ongewijzigd totdat je op **Opslaan** klikt.

Met **Pauzeren** stop je de uitvoeringen totdat je op de kaart op **Hervatten** klikt. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Uitvoeringen die tijdens het pauzeren zijn gemist, worden daarna niet alsnog gestart. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om er een toe te voegen.

Als je op een to-do van een routine **Wijzigingen vragen** gebruikt of iets schrijft in de bijbehorende chat, en je opmerking bedoeld is voor elke uitvoering, bijvoorbeeld "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Die optie staat op de to-do en in de chat onder het antwoord. Je ziet wat er in de beschrijving van de routine verandert. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** blijft alles hetzelfde. Als je alleen het concept wilt aanpassen, wordt deze optie niet aangeboden.

## Geavanceerd: scriptstappen

Je hebt geen script nodig. Beschrijf met je eigen woorden wat een routine moet doen en je Machine zoekt uit hoe.

Ervaren gebruikers kunnen hun eigen opdrachten op hun Machine uitvoeren met een routine. Kies daarvoor in het ⋯-menu **Geavanceerd: scriptstappen**. **Bewerken** toont de stappen alleen als er al stappen zijn. Met **Gegevens ophalen** voer je eerst een opdracht uit, in de bijbehorende map, of in je thuismap als er geen map is ingesteld, en maximaal het opgegeven aantal seconden. Wat de opdracht weergeeft, gaat naar de uitvoering om mee te werken. Als er geen beschrijving is, is die uitvoer het resultaat.

Als twee uitvoeringen op dezelfde manier mislukken, controleert je Machine of een skill is uitgeschakeld, een opdracht of map ontbreekt of niet toegankelijk is, of een zoekpagina niet bestaat. Als dat het geval is, laat hij je dat één keer weten en wacht hij. Open de routine om het probleem op te lossen. Automatische uitvoeringen worden hervat zodra de instellingen weer werken. Een routine die je hebt gepauzeerd, blijft gepauzeerd.

Tijdelijke storingen, gebruikslimieten, time-outs van de browser en **Niets nieuws** zetten een routine niet stil. **Probeer het** telt niet mee voor de twee mislukte uitvoeringen.

**Controle** gebruikt het resultaat na afloop van de uitvoering als invoer. Als de controle eindigt met een fout, toont de uitvoering **Lukte niet** met de foutmelding. Een mislukte opdracht voor Gegevens ophalen wordt op dezelfde manier weergegeven.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd. Piping en variabelen zijn niet toegestaan. Scriptstappen zijn van jou en worden alleen ingesteld op je dashboard. Een testrun en **Probeer het** voeren Gegevens ophalen ook uit en vermelden dat. Er wordt nog steeds niets verstuurd of opgeslagen. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Van je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine die en biedt hij de taken die geschikt zijn als routine aan onder **Voorgesteld**. Hij verandert de taken nooit. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je Machine behoudt je aanpassingen aan de taak en laat weg wat de taak heeft verstuurd of geplaatst. Een taak die een script uitvoerde of las wat een scripttaak had verzameld, neemt dat mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er nooit meer naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, verschijnt in plaats daarvan als aanbod voor een terugkerende to-do op de pagina To-do's.

Voordat je een suggestie toevoegt, kun je die via **Bewerken** en **Wanneer wijzigen** in het ⋯-menu aanpassen, net als elke andere routine. Met **Opnieuw uitvoeren** voer je de taak nu uit met de huidige beschrijving, zodat je nieuwere resultaten kunt zien, bijvoorbeeld na een rustig weekend. De taak leest alleen en wordt één keer per tik uitgevoerd. Het nieuwe resultaat vervangt het oude.

Als de chat van een to-do eerder zo'n taak voor je heeft gemaakt, wordt die ook aangeboden onder **Voorgesteld**, met een link naar de to-do. Als je op **Toevoegen** tikt, wordt de oude taak met dezelfde tik uitgeschakeld. Zo wordt die niet twee keer uitgevoerd.

Er kunnen maximaal drie andere suggesties tegelijk klaarstaan. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De oude taak wordt alleen uitgeschakeld als je op **Uitzetten** tikt. Je kunt hem in OpenClaw weer inschakelen. Met **Houden** blijven beide taken actief.

## Op basis van wat je doet

Je Machine merkt ook op wanneer je regelmatig hetzelfde werk doet en biedt dat als routine aan onder **Voorgesteld**, ook zonder OpenClaw. Hij let op:

- dezelfde vraag drie keer of vaker achter elkaar, zoals elke maandag "geef een overzicht van de openstaande supporttickets";
- een mail die je regelmatig verstuurt, zoals een wekelijks verslag aan je team;
- nieuwsbrieven en updates die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je één voor één naar dezelfde persoon doorstuurt, zoals mails van school en verenigingen naar je partner. Een wekelijks overzicht voor diegene scheelt doorsturen;
- hetzelfde verzoek waarop je regelmatig antwoord geeft, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Bij elke suggestie staat wat de routine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 mails in 3 weken doorgestuurd naar Sam". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk aan een terugblik voor je team, een briefing voor een wekelijks gesprek, een support- of ontwikkeloverzicht, een overzicht van je cijfers of een overzicht van nieuwsbrieven die je ontvangt.

De routine stelt alleen dingen voor die specifiek voor jou zijn en duidelijk nuttig zijn. Een nieuwsoverzicht bevat bijvoorbeeld alleen je eigen nieuwsbrieven, nooit een algemeen overzicht. Als niets past, verschijnt er geen suggestie.

De routine kijkt maximaal één keer per dag en voegt maximaal één nieuwe suggestie per week toe, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw aangeboden. Doorgestuurde mails en antwoorden blijven bij het account van waaruit ze zijn verstuurd. Werk en Privé worden dus niet gemengd. Alles blijft op je Machine. Een to-do die je regelmatig sluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Het hangt ervan af wie het werk elke keer doet. Doe jij het zelf, dan komt het terug als een [terugkerende to-do](recurring.md). Doet je Machine het, dan is het een routine, ook als je het concept nog goedkeurt. Als je het in een chat vraagt, kiest de routine de juiste optie. Gebruik een terugkerende to-do voor "betaal de huur op de eerste van de maand" en een routine voor "vertel me elke vrijdag welke deals stil zijn gevallen".
