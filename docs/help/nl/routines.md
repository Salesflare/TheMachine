---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en op vaste momenten uitvoert, zoals elke maandag een overzicht van je openstaande deals. Hij leest alleen.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 43aa386c76410362
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur mijn openstaande deals samenvatten" of "elke werkdag 's ochtends de mails opsommen waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Zonder tijdstip wordt de routine om 8.00 uur uitgevoerd. De tijd is gebaseerd op de klok van je Machine. De eerste uitvoering krijgt een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd, zodat je ziet wat de routine oplevert voordat je hem behoudt. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** laat je de routine daarna op vaste momenten uitvoeren, met **Wijzigen** probeer je andere woorden of een nieuwe naam en met **Annuleren** verwijder je hem.

## Er in een chat om vragen

Vraag het gewoon in de chat van een to-do, in je chat met The Machine of in [Praten](talk-live.md): "kunnen we dit elke week herhalen?", "houd dit in de gaten", "doe dit elke eerste maandag tot 15 juni". De routine gaat meteen aan, zonder test. In de chat zie je de naam, het schema en het volgende tijdstip, met **Openen** en **Wijzigen**.

Een routine die je voor een to-do aanvraagt, bouwt daarop voort: elke keer leest hij wat die to-do heeft opgeleverd en naar wie je al hebt geschreven, zodat niemand hetzelfde bericht twee keer krijgt. De to-do vermeldt "Wordt elke woensdag herhaald", ook als hij is afgerond. Tik erop om de routine te openen.

Als een uitvoering berichten oplevert om te versturen, krijg je er maximaal drie in één to-do, klaar om te lezen en **Versturen**. Er wordt nooit automatisch iets verstuurd. Een resultaat zonder bericht krijg je als melding. Als een uitvoering niets nieuws vindt, hoor je er niets van.

Vraag er op dezelfde manier naar: "wat doe je elke week voor me?", "zet dat op 9 uur", "pauzeer hem", "voer hem nu uit", "stop met herhalen". Als een antwoord zegt dat iets is ingepland, klopt dat: The Machine controleert het antwoord met je routines voordat je het ziet.

## Als er iets gebeurt

Een routine kan ook worden uitgevoerd zodra er een bericht binnenkomt. Begin met "telkens wanneer", beschrijf dan wat er gebeurt, zet er een komma achter en beschrijf wat de routine moet doen: "telkens wanneer een klant een bug meldt, controleer GitHub op bestaande meldingen en bereid een vervolgbericht voor". Voeg een voorwaarde toe met "alleen als": "telkens wanneer er een factuur binnenkomt, alleen als het bedrag hoger is dan 1.000, voeg die dan toe aan mijn spreadsheet".

De test heet **Testen op basis van geschiedenis**. Je ziet welke berichten van de afgelopen 14 dagen de routine hadden gestart. Er wordt niets uitgevoerd. In een drukke inbox controleert hij de nieuwste paar honderd berichten en vermeldt hij hoe ver terug hij daarmee komt. Als je berichten later beginnen, bijvoorbeeld omdat je net een mailbox hebt gekoppeld, vermeldt hij vanaf wanneer. Met **Testen op basis van geschiedenis** op de kaart kun je dit opnieuw doen. Op de kaart staat **Wanneer** en wat er gebeurt, in plaats van een schema.

Met **Probeer het met het nieuwste bericht** wordt de routine echt uitgevoerd voor het nieuwste gevonden bericht. Je ziet het resultaat en wat hij heeft gelezen en overgeslagen. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** wordt een ander bericht gebruikt.

Wil je op deze manier een skill uitvoeren, kies dan **Uitvoeren wanneer…** bij die skill onder Leren > Skills. Op de kaart staat de naam van de skill.

De routine kijkt naar mail en chats, tenzij je een dienst noemt ("op Slack", "via e-mail") of meetings ("een uitnodiging voor een meeting"). Noem een adres of domein ("iedereen bij acme.com") om alleen die berichten te volgen. Noem een bedrijf, Werk of Persoonlijk om binnen dat gebied te blijven.

De routine kijkt alleen naar berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, voor wat een pas gekoppeld account als eerste binnenhaalt, voor je eigen berichten of voor iets dat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft binnen het gebied van de berichten die hem hebben gestart: hij leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten wachten, net als bij elke routine, op een to-do voor je.

Eerst worden eenvoudige controles uitgevoerd: het soort bericht, wie het heeft verstuurd en het gebied. Alleen als je woorden om een oordeel vragen, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een daglimiet, zodat het goedkoop blijft.

Berichten in één gesprek starten één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start 12 uur lang geen nieuwe. Een direct bericht op Slack geldt als één gesprek; bij een kanaal worden threads gebruikt. Een nieuw antwoord van een klant in een Intercom-gesprek geldt als een nieuw bericht en wordt door het kleine model gelezen.

Een uitvoering die nog bezig is, neemt nieuwe berichten in hetzelfde gesprek mee. Als er tegelijk berichten binnenkomen in meerdere gesprekken, krijgt elk gesprek een eigen uitvoering, na elkaar.

Op de kaart staat hoeveel uitvoeringen de routine per dag start: maximaal 50, tenzij je een ander aantal kiest. Bij **Wanneer wijzigen** vind je Runs per dag: 20, 50, 100 of Geen limiet. Als de daglimiet is bereikt, staat er op de kaart Gepauzeerd voor vandaag en hoeveel berichten zijn overgeslagen. Als je de limiet verhoogt, gaat de routine meteen weer aan.

Ook met Geen limiet gelden de daglimiet voor berichten die het kleine model controleert en je gebruiksbudget. Daarnaast geldt het eigen dagelijkse gebruiksbudget van elke routine. Als dat op is, wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** wissel je tussen een vast schema en woorden als "telkens wanneer ...". Met **Pauzeren** stopt de routine met kijken. Na **Hervatten** begint hij weer bij wat daarna binnenkomt.

## Sjablonen

Onderaan Routines vind je **Sjablonen**. Met **Toevoegen** zet je een kant-en-klare routine aan. Die wordt meteen één keer uitgevoerd en daarna elke ochtend om 7.30 uur (Spam opruimen elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen, Wat is er veranderd? en Ontdekkingen één keer per week, Abonnementen en proefperiodes één keer per maand). Op de kaart staat de tekst van de routine, net als bij elke andere routine. Met **Bewerken** pas je de tekst of de naam aan.

Als GitHub of Stripe is gekoppeld, begint de lijst met een voorbeeld van een routine die wordt uitgevoerd zodra er iets gebeurt:

- “Telkens wanneer een controle op main in GitHub mislukt, vertel me wat er misging en waarom”
- “Telkens wanneer een Stripe-betaling mislukt, maak een vriendelijke e-mail voor de klant”

Met **Toevoegen** bekijk je eerst de test op basis van geschiedenis. Klik daar op **Toevoegen** om de routine aan te zetten. Wat de routine je vertelt, staat op de kaart en in een melding. Een concept wacht op je in een to-do. Het voorbeeld verdwijnt zodra een van je eigen routines die dienst gebruikt.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer in een week, van minstens 5 afzenders), verschijnt boven je to-do's een regel met het aantal nieuwsbrieven en wat de routine ermee zou doen, met **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als je in een week minstens 5 mails zelf naar spam hebt verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen**. Met **Nee, bedankt** wordt hij niet opnieuw aangeboden. Een sjabloon dat je eerder had, wordt nooit opnieuw aangeboden.

**Nieuwsbrieven opruimen** maakt per gebied (werk en persoonlijk) één to-do met de nieuwsbrieven van de afgelopen dag. Je kunt voor elke mail **Houden** of **Afmelden** kiezen. Afmelden gebruikt de eenkliklink van de mailinglijst, of verstuurt een afmeldmail vanaf jouw adres als versturen is ingeschakeld. Anders meldt The Machine zich af via de pagina van de mailinglijst in zijn eigen browser. Een login, captcha of keuze op die pagina moet je zelf afhandelen. Bij de mail staat waarom, met **Afmeldpagina openen**.

Wil je alleen geen to-do's van een mailinglijst, maar wel de mails blijven ontvangen? Zeg dan in de chat van een van die mails: "Voor deze lijst hoeft niets in een to-do".

Ontvangstbewijzen, bestellingen en betalingsmeldingen worden overgeslagen. Mails die via een groepsadres binnenkomen, zoals een Google Group, staan onder de naam van de schrijver. Je wordt nooit afgemeld bij de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er bij de mail **Zelf afmelden**.

**Spam opruimen** maakt per gebied één to-do met mails van onbekende afzenders die op spam lijken. Voor elke mail kun je **Spam** of **Geen spam** kiezen. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert de mail als spam. De routine controleert elk uur, dus spam wordt meestal gevonden voordat je eraan toekomt. Nieuwe spam komt op dezelfde to-do zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan The Machine geen mails naar spam verplaatsen. Daar geeft **Spam** een link om de mail in Gmail als spam te markeren. The Machine onthoudt de afzender dan als spam. Als er geen mailaccount is gekoppeld, staat **Mail koppelen** op het sjabloon in plaats van **Toevoegen**.

Onbekend betekent dat je de afzender nooit hebt geschreven. Een "Re:" telt alleen als gesprek in een thread waarin je zelf hebt geschreven. Mails die via een groepsadres binnenkomen, zoals een Google Group, tellen mee onder de naam van de schrijver, nooit onder de groep.

Er wordt niet opnieuw naar een afzender gevraagd als je **Geen spam** hebt gekozen. Komt een afzender die je als spam hebt gemarkeerd, op de to-do of in je mailbox, toch weer door in die mailbox, dan staat de mail op de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** al geselecteerd. Eén tik bevestigt je keuze.

Met **Spam** verplaats je alleen die e-mail, nooit de rest van het gesprek. Mails via een groep of mailinglijst worden elke keer opnieuw beoordeeld. Mails die je zelf naar spam hebt verplaatst, helpen ook om vergelijkbare mails te herkennen.

Er verandert niets totdat je je keuze bevestigt op de to-do of ja zegt in [Praten](talk-live.md). Tik op een afzender om de e-mail eerst te lezen. De mail blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen laden. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat je de mail hebt geopend.

Er wordt niet opnieuw naar afzenders gevraagd waarover je al een beslissing hebt genomen. Op een dag zonder nieuwsbrieven of spam wordt geen to-do gemaakt. Deze to-do's geven nooit een melding.

Zodra je voor elke afzender een keuze hebt gemaakt, staat er op de to-do dat hij klaar is en verschijnt **Als gedaan markeren**.

**Dagelijks overzicht** kiest één keer per dag de paar onderdelen uit nieuwsbrieven die je tijd waard zijn, in één to-do. Bij elk onderdeel staat in één regel waarom het voor jou relevant is. Tik erop om de e-mail te lezen of gebruik **Openen in je mail**. Alleen nieuwsbrieven worden meegenomen, nooit mails van mensen, ontvangstbewijzen of afzenders waarvan je je hebt afgemeld. Ook wat je al hebt gelezen wordt overgeslagen. Als niets opvalt, wordt er geen to-do gemaakt.

De routine leert waar je om geeft op basis van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk onderdeel. De onderwerpen waarop hij selecteert, staan op de kaart van de routine onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg er zelf een toe. Gestreepte onderwerpen heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht en geeft nooit een melding.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Vervolgens stelt hij je AI één korte vraag over de nieuwsbrief, met een daglimiet, zodat het goedkoop blijft. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de tekst aanpast, werkt de routine zoals elke andere routine op basis van jouw tekst.

**Verjaardagen** maakt voor elk dierbaar contact met een verjaardag vandaag een to-do. Het gaat om mensen aan wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Elke to-do bevat een korte felicitatie als concept, op de plek waar je meestal met die persoon praat, zoals diens WhatsApp-chat of jullie e-mailthread, en in diens taal. De felicitatie wordt alleen verstuurd als jij dat doet. Op een dag zonder verjaardagen wordt geen to-do gemaakt.

Verjaardagen komen uit je agenda's (verjaardagsafspraken van Google en de agenda Verjaardagen, die elke ochtend wordt gelezen, ook als de agenda's niet zijn gesynchroniseerd, en de agenda Verjaardagen van Outlook), uit je Google-contacten op een zelf gehoste Machine en uit een datumveld met de naam Birthday bij een persoon in de Graph. Als er nog nergens een verjaardag staat, vermeldt het resultaat **Nog geen verjaardagsgegevens** en hoe je die kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen aanstaat, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de naam en verjaardag van elke vriend. Je ziet hoeveel verjaardagen hij heeft gevonden en wie hij op basis van voor- en achternaam aan personen in je Graph heeft gekoppeld. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard op de pagina van elke persoon: de verjaardag en de Facebook-profielfoto van iemand die nog geen foto heeft. Een verjaardag of foto die je daar instelt, blijft behouden. Een bestaande foto wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De pagina wordt niet vanzelf opnieuw gelezen. Dat doe je met **Opnieuw importeren** op de to-do. In de browser moet je bij Facebook zijn ingelogd. Zo niet, tik dan op **Inloggen bij Facebook** op de to-do en log daar in. Zodra je bent ingelogd, leest The Machine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niemand in je Graph kent, worden meegeteld, met een paar namen erbij. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je op **Opslaan** hebt getikt. Elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Een naam die iemand in je Graph al heeft, of van iemand die je permanent hebt verwijderd, wordt overgeslagen. Je krijgt alleen verjaardagsherinneringen voor mensen aan wie je schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die contacten weer, ook na **Opnieuw importeren**.

**Abonnementen en proefperiodes** leest één keer per maand ontvangstbewijzen, facturen en verlengingsmeldingen en zet je abonnementen in één to-do. Je ziet wat elk abonnement kost, wanneer de volgende betaling is en of een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies **Houden** of **Opzeggen** voor elk abonnement. Over een abonnement dat je houdt, wordt niet opnieuw gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzeggingspagina of een conceptmail waarin je om opzegging vraagt. De mail wordt pas verstuurd als jij dat doet. Tussen de maandelijkse uitvoeringen controleert de routine elke dag of een proefperiode of verlenging binnen 7 dagen wordt afgeschreven. Zo ja, dan maakt hij een to-do.

Wil je dat The Machine het op de website van de aanbieder voor je regelt, bijvoorbeeld door over te stappen naar een gratis abonnement? Vraag dat dan in de chat van de to-do. Daarmee geef je toestemming: The Machine doet het in zijn browser. Voor alles wat verder gaat dan je vraag, wacht hij op je bevestiging. Zie [Doe het](do-it.md).

**Contact houden** herinnert je af en toe eraan om contact op te nemen met iemand die je dierbaar is, maar alleen als daar echt een reden voor is. Kies op de kaart uit een korte lijst met mensen met wie je zelf heen en weer schrijft, verspreid over meerdere maanden. Tik op **Iemand anders** om op naam of adres iemand anders in je Graph te zoeken. Enter voegt de bovenste match toe en Esc sluit het venster. Werkcontacten en collega's worden niet getoond. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je iemand veel langer dan normaal niet hebt gesproken en er iets specifieks te zeggen is: nieuws dat die persoon heeft gedeeld, ook uit het overzicht op diens pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt vlak na die datum opnieuw bekeken aan de hand van de nieuwste berichten. Je krijgt één to-do met de reden en een kort conceptbericht op de plek waar je meestal met die persoon praat, in diens taal. Het wordt alleen verstuurd als jij dat doet. Als er niets te zeggen is, wordt er geen to-do gemaakt.

De routine stuurt maximaal twee herinneringen per week, één per persoon per maand, en geen herinnering aan iemand met wie je onlangs hebt gesproken. Met **Niet nodig** bij een herinnering wacht de routine langer voordat hij die persoon opnieuw voorstelt. Dat duurt elke keer langer.

De routine verstuurt nooit meldingen en blijft Persoonlijk: hij wordt nooit gedeeld met een Werk-Fleet, is nooit gebaseerd op werk (wat je werkaccounts hebben ontvangen of een belofte of feit over werk) en maakt, als dat kan, een concept in een gesprek buiten het werk.

**Tweedehandsvondsten** volgt een zoekopdracht op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Voeg desgewenst filters in je eigen woorden toe, zoals “minder dan 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een eigen routine. Voeg de routine dus opnieuw toe voor een andere zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet eerder heeft gezien. Prijs, afstand en woorden die je hebt uitgesloten, worden eerst gecontroleerd met gewone code.

Elke nieuwe advertentie die aan de voorwaarden voldoet, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving en de verkoper aan de hand van diens beoordelingen, score en hoe lang het account bestaat. De goede advertenties komen in één to-do, elk met een foto, titel, prijs en oordeel van één regel. Tik op een advertentie om die te openen in de browser van The Machine.

Zolang die to-do openstaat, komen nieuwe vondsten bovenaan erbij, loopt het aantal op en krijg je opnieuw een melding. Goede deals zijn snel weg. Markeer de to-do als gedaan en de volgende vondst begint een nieuwe to-do. Een uitvoering zonder goede vondsten verandert niets.

De routine blijft netjes en goedkoop: per uitvoering leest hij de zoekresultaten één keer, opent hij maximaal 6 advertenties met een pauze ertussen en controleert hij maximaal 40 advertenties per dag voor al je zoekopdrachten samen. Elke controle is één korte vraag aan je AI met één foto. De eerste uitvoering controleert de nieuwste advertenties en markeert de rest als gezien, zodat latere uitvoeringen alleen nieuwe advertenties tonen.

Vraagt de site je om in te loggen, toont hij een robotcontrole of blokkeert hij het lezen, dan staat dat op een to-do met **Openen** om de pagina in de browser van The Machine te bekijken. Log zelf in of voer daar de controle uit. Bij de volgende uitvoering leest The Machine de pagina opnieuw. The Machine logt nooit voor je in en lost nooit een controle voor je op. Hij neemt nooit contact op met een verkoper, biedt nergens op en koopt niets.

Met **Zoekopdracht wijzigen** op de kaart van de routine kun je een nieuw adres of andere filters opgeven. Met **Wanneer wijzigen** kun je een ander schema instellen, zoals "elke 6 uur".

**Nabestellingen** leest bestelbevestigingen van webwinkels in je mail en merkt op wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als een nieuwe bestelling waarschijnlijk nodig is, maakt de routine een to-do met het artikel, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** open je [het afrekenproces van de winkel](shop.md) met hetzelfde artikel en dezelfde hoeveelheid, als The Machine de overeenkomst kan bevestigen. Lukt dat niet, dan opent hij de artikelpagina. Controleer je bestelling en betaal op de website van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde artikel met een regelmatig patroon nodig. Een eenmalige bestelling of een lange onderbreking levert dus geen to-do op. Op dit moment leest de routine winkels die Shopify gebruiken. Je AI leest alleen nieuwe bestelmail van die winkels, met één korte vraag per uitvoering. Deze to-do's geven nooit een melding. Als je het artikel opnieuw bestelt, wordt de openstaande to-do gesloten.

**Verbanden leggen** leest één keer per week je recente threads naast elkaar, op zoek naar werk dat alleen zichtbaar wordt als afzonderlijke threads worden gecombineerd. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een reservering.

De routine maakt maximaal vier to-do's per week. Bij elke to-do staan de berichten waarop het verband is gebaseerd, met een concept of plan. Werk en Persoonlijk worden nooit gecombineerd. Een zwak verband, een datum die al voorbij is of iets wat al door een to-do wordt behandeld, levert geen to-do op. Threads die al eens zijn gecombineerd, worden niet opnieuw gecombineerd. Als er een week niets duidelijks wordt gevonden, staat er **Niets nieuws**.

De routine leest elke thread één keer en leest hem alleen opnieuw als er een nieuw bericht binnenkomt. Een week kost je AI dus maar een paar korte vragen. Met **Nu uitvoeren** start je de routine meteen. Met **Probeer het** in **Bewerken** zie je wat de routine zou maken, zonder dat er to-do's worden gemaakt.

**Wat is er veranderd?** vergelijkt wekelijks nieuwe berichten met oudere berichten in je e-mail en chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom en meer), ook onderling. Een WhatsApp-bericht kan zo bijvoorbeeld veranderen wat er maanden geleden in een e-mail stond. Werk en Persoonlijk worden nooit met elkaar vergeleken. De functie is nog niet voor iedereen beschikbaar. Hij staat alleen onder Sjablonen op Machines waarop hij is aangezet.

Een functie die je hebt uitgebracht, kan een bezwaar van een koper wegnemen. Een aanbeveling kan passen bij een nieuwe behoefte. Of een beslissing die je hebt uitgelegd, kan steunen op een aanname die niet meer klopt.

In de to-do staat duidelijk wat er is veranderd en waarmee het wordt vergeleken, bijvoorbeeld "Acme zegt nu dat exporteren werkt; in hun e-mail van maart stond dat het niet werkte" of "je WhatsApp-bericht van maart", met beide berichten en een concept of vergelijking.

Er wordt nooit automatisch iets verstuurd. Afspraakherinneringen, jubilea, nieuwsbrieven en nieuws zonder verandering leveren geen to-do op. Met **Niet nodig** sluit je die eerdere thread uit, ook als er een nieuwe update binnenkomt. De routine controleert een selectie en maakt maximaal vier to-do's per week, dus hij kan een overeenkomst missen. Met **Stoppen** beëindig je de controles.

**Ontdekkingen** zoekt één keer per week op het web naar dingen die je werk kunnen veranderen: een subsidie of deadline die bij je werk past, een regel die invloed heeft op een project of een beter hulpmiddel voor een probleem in je to-do's. De routine gebruikt je projecten, to-do's die dagen openstaan, wat hij over je heeft geleerd en de onderwerpen van je overzicht. Vaak vindt hij niets. Dan wordt er geen to-do gemaakt.

Werk en Persoonlijk worden apart bekeken. Elke vondst is een stille to-do in het bijbehorende gebied, met een korte uitleg en links naar de bronnen. De routine zoekt niet twee keer per week naar hetzelfde en toont je niet twee keer dezelfde pagina. Met **Niet nodig** en een reden stuur je de routine bij. Twee vondsten over hetzelfde onderwerp stoppen de zoekopdracht. Met **Doe het** bij een vondst wordt alleen informatie gelezen en een concept gemaakt. Inschrijven of iets versturen gebeurt pas nadat jij toestemming geeft.

Een zoekopdracht verstuurt alleen gewone Engelse woorden, woorden uit de onderwerpen van je overzicht en dit jaar of volgend jaar, bijvoorbeeld “small software firm innovation grant”. Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, nummers en adressen. Aangepaste woorden sturen de zoekopdracht bij, maar de routine blijft zijn eigen code gebruiken. Die woorden veranderen nooit wat de zoekopdracht mag versturen.

De zoekopdrachten verlopen via de webzoekfunctie die je Machine al heeft. Elke uitvoering heeft een limiet voor zoekopdrachten en AI-gebruik en stopt zodra die limiet is bereikt.

Zolang de routine van een sjabloon de tekst van dat sjabloon gebruikt, werkt hij met eigen code en zonder je AI-abonnement. (Spam opruimen toont eerst met code nieuwe mail van onbekende afzenders en stelt je AI alleen een korte vraag als er iets wordt gevonden. Contact houden stelt alleen een vraag over de een of twee personen die de routine heeft gekozen.) Een nieuwe naam verandert dat niet. Zodra je de tekst aanpast, werkt de routine zoals elke andere routine op basis van jouw tekst.

Nieuwsbrieven opruimen en Spam opruimen leveren nog steeds één to-do op met een keuze per mail. Een aangepaste routine voor Verjaardagen geeft het resultaat en maximaal één concept, geen aparte to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** zet je de oorspronkelijke tekst terug.

## Wat een routine doet

Op het geplande tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Bij elk resultaat staat **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die eindigt zonder resultaat geldt als mislukt, nooit als voltooid.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen, beantwoorden of plaatsen niets en veranderen niets. Ze openen pagina's die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende websites. Ze openen nooit een adres dat is samengesteld om mee te sturen wat ze hebben gelezen. Alleen een sjabloon verandert mail, en alleen wat je bevestigt op de bijbehorende to-do.

Als de routine iets moet plaatsen of versturen, voert hij alle stappen tot dat punt uit en toont hij het concept, zoals **Zou op X plaatsen:**. Na een echte uitvoering krijg je het als to-do om goed te keuren. Bij een test zie je het alleen.

De naam vertelt waar het over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop beschrijft de stap, bijvoorbeeld **Bericht voorbereiden**. Daarmee maak je het bericht klaar, maar plaats je niets. Je plaatst het vanuit het resultaat. Als The Machine dat niet voor je kan doen, opent de knop daar de pagina waarop je het zelf kunt plaatsen.

De to-do begint in het gebied van het account waarmee het resultaat wordt verstuurd, bijvoorbeeld Werk voor het X-account van je bedrijf. Je hoeft hem dus nooit te verplaatsen.

Een uitvoering kan gebruikmaken van je [skills](skills.md) die aanstaan. Op basis van wat de routine doet, worden alleen de passende skills volledig gelezen. Het resultaat vermeldt ze onder **Gebruikt:**. Een skill laat een routine nooit iets versturen of veranderen.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte voorvertoning. Met **Meer tonen** of door erop te tikken, open je het resultaat.

Elke uitvoering weet wat het vorige resultaat was en kan daardoor vertellen wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept schrijven voor het leeswerk dat elke keer hetzelfde is, zoals welke mails of wijzigingen in GitHub hij moet bekijken. Bij volgende uitvoeringen leest hij die eerst met gewone code. De AI kiest dan alleen wat relevant is en schrijft het op, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de routine zelf en lost hij het probleem op. Het recept staat onder **Geavanceerd: scriptstappen** in het ⋯-menu.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Een routine start binnen ongeveer een minuut na het geplande tijdstip. Twee routines die tegelijk moeten starten, worden na elkaar uitgevoerd. Net als al het achtergrondwerk wachten ze allemaal als er nog maar weinig gebruik over is in je AI-abonnement.

Op een kleine computer met OpenClaw kan een routine wachten tot de controle van je berichten klaar is, maximaal een half uur.

Met **Nu uitvoeren** start je de routine meteen, nog vóór geplande uitvoeringen. Het resultaat verschijnt op de kaart zodra het klaar is. Als een uitvoering vastloopt of die dag niet kan starten, wordt dat als mislukt weergegeven. De volgende uitvoering probeert het opnieuw.

Als een uitvoering wordt onderbroken door een herstart, een verbroken verbinding of een overbelaste AI-dienst, probeert je Machine het diezelfde dag opnieuw: na 1, 10, 30 en 120 minuten, en zodra er ruimte is binnen de limiet van je AI-abonnement. Op de kaart staat wanneer. Het blijft de enige uitvoering voor die datum, dus je krijgt nooit twee resultaten. Wil je niet wachten? Klik op **Nu uitvoeren**.

Als het dan nog steeds niet lukt of de dag voorbij is, staat op de kaart waarom. Met **Nu uitvoeren** (bij een routine die start als er iets gebeurt: **Opnieuw uitvoeren**) start je de routine nog een keer.

## Wijzigen of stoppen

Je vindt deze opties in het ⋯-menu van de routine. Met **Bewerken** verander je de naam en wat de routine doet. Het schema en de resultaten tot nu toe blijven behouden. Met **Wanneer wijzigen** geef je een nieuw schema op in je eigen woorden, zoals "elke werkdag om 8 uur". Bij beide opties kun je **Opslaan** of **Annuleren** kiezen. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** voer je de nieuwe tekst één keer uit en zie je daar het resultaat. De routine blijft ongewijzigd totdat je op **Opslaan** klikt.

Met **Pauzeren** stop je de uitvoeringen totdat je op de kaart op **Hervatten** klikt. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Wat tijdens de pauze is gemist, wordt later niet uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, ook als sommige gepauzeerd zijn. Stop een routine om er een toe te voegen.

Als je **Wijzigingen vragen** kiest bij de to-do van een routine of iets in de chat ervan schrijft dat voor elke uitvoering geldt, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Die optie staat op de to-do en in de chat, onder het antwoord. Je ziet wat er in de tekst van de routine verandert. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** blijft alles hetzelfde. Als je alleen dat concept wilt aanpassen, verschijnt deze optie niet.

## Geavanceerd: scriptstappen

Je hebt geen script nodig: beschrijf in je eigen woorden wat een routine moet doen. Je Machine zoekt de rest uit.

Geavanceerde gebruikers kunnen een routine ook eigen opdrachten laten uitvoeren op hun Machine. Kies **Geavanceerd: scriptstappen** in het ⋯-menu. **Bewerken** toont de scriptstappen alleen als de routine er al heeft. Met **Gegevens ophalen** wordt eerst een opdracht uitgevoerd in de bijbehorende map (je thuismap als je geen map opgeeft), maximaal het opgegeven aantal seconden. De uitvoer wordt aan de routine doorgegeven. Zonder verdere instructies is de uitvoer het resultaat.

Als twee uitvoeringen op dezelfde manier mislukken, controleert je Machine of een skill uitstaat, een opdracht of map ontbreekt of ontoegankelijk is, of een zoekpagina ontbreekt. Als dat zo is, meldt hij dat één keer en wacht hij. Open de routine om het op te lossen. Automatische uitvoeringen gaan weer verder zodra alles werkt. Een routine die je hebt gepauzeerd, blijft gepauzeerd.

Tijdelijke storingen, gebruikslimieten, time-outs van de browser en **Niets nieuws** zetten een routine niet stil. **Probeer het** telt niet mee voor de twee mislukte uitvoeringen.

**Controle** gebruikt het resultaat na de uitvoering als invoer. Als de controle met een fout eindigt, toont de routine **Lukte niet** met de melding van de controle. Een mislukte opdracht bij Gegevens ophalen wordt op dezelfde manier weergegeven.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: geen pipes of variabelen. Scriptstappen zijn van jou en worden alleen op je dashboard ingesteld. Bij een test en **Probeer het** wordt ook Gegevens ophalen uitgevoerd. Dat wordt erbij vermeld, maar er wordt nog steeds niets verstuurd of opgeslagen. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Vanuit je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine ze. Hij verandert ze nooit en biedt de taken die geschikt zijn als routines aan onder **Voorgesteld**. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je Machine neemt je aanpassingen aan de taak over, maar laat weg wat de taak heeft verstuurd of geplaatst. Een taak die een script uitvoerde of gegevens las die een scripttaak had verzameld, neemt dat mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er nooit meer naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, verschijnt in plaats daarvan als een aanbod voor een terugkerende to-do onder To-do's.

Voordat je een suggestie toevoegt, kun je hem net als elke routine aanpassen met **Bewerken** en **Wanneer wijzigen** in het ⋯-menu. Met **Opnieuw uitvoeren** voer je hem meteen uit met de huidige tekst, zodat je nieuwere resultaten kunt bekijken, bijvoorbeeld na een rustig weekend. De routine leest alleen en wordt één keer per tik uitgevoerd. Het nieuwe resultaat vervangt het oude.

Als een chat van een to-do eerder zo'n taak voor je heeft gemaakt, verschijnt die ook onder **Voorgesteld**, met een link naar de to-do. Als je op **Toevoegen** tikt, wordt de oude taak in dezelfde handeling uitgezet, zodat er niets twee keer wordt uitgevoerd.

Er kunnen maximaal drie andere suggesties tegelijk klaarstaan. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. Hij wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem in OpenClaw weer aanzetten. Met **Houden** blijven beide taken actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je regelmatig doet en biedt dat als routine aan onder **Voorgesteld**, ook zonder OpenClaw. Hij let op:

- dezelfde vraag die je drie of meer keer achter elkaar stelt, zoals "de openstaande supporttickets samenvatten" elke maandag;
- een mail die je regelmatig verstuurt, zoals een wekelijks verslag aan je team;
- nieuwsbrieven en updatemails die elke week terugkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je één voor één naar dezelfde persoon doorstuurt, zoals mails van school en een club naar je partner. Een wekelijks overzicht bespaart je dan het doorsturen;
- hetzelfde verzoek dat je regelmatig beantwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Elke suggestie vermeldt wat de routine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 mails naar Sam doorgestuurd in 3 weken". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk bijvoorbeeld aan een samenvatting voor je team, een korte voorbereiding op een wekelijks gesprek, een support- of ontwikkeloverzicht, een update over je cijfers of een overzicht van de nieuwsbrieven die je ontvangt.

De routine stelt alleen iets voor als het specifiek voor jou is en duidelijk nuttig is. Een nieuwsoverzicht gaat bijvoorbeeld alleen over je eigen nieuwsbrieven, nooit over algemeen nieuws. Als er niets past, verschijnt er geen suggestie.

De routine kijkt maximaal één keer per dag en biedt maximaal één nieuwe suggestie per week aan, zonder melding. Met **Nee, bedankt** komt die suggestie niet terug. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en Persoonlijk niet worden gemengd. Alles blijft op je Machine. Een to-do die je regelmatig afsluit, wordt in plaats daarvan aangeboden als een terugkerende to-do.

## Routines en terugkerende to-do's

Het hangt ervan af wie het werk elke keer doet. Doe je het zelf, dan komt een [terugkerende to-do](recurring.md) terug. Doet je Machine het, dan is het een routine, ook als je het concept nog moet goedkeuren. Als je het in een chat vraagt, kiest je Machine de juiste optie. Gebruik een terugkerende to-do voor "de huur betalen op de eerste dag van de maand" en een routine voor "vertel me elke vrijdag welke deals stil zijn gevallen".
