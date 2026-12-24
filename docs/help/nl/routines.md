---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en op vaste momenten doet, zoals elke maandag een overzicht van je openstaande deals. Hij leest alleen.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 3aedb98c1f81442c
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat hij moet doen en wanneer: "elke maandag om 9 uur, geef een overzicht van mijn openstaande deals" of "elke werkdag ’s ochtends, geef een lijst van de e-mails waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Als je geen tijd opgeeft, wordt de routine om 8:00 uitgevoerd. De tijd volgt de klok van je Machine. Bij de eerste uitvoering krijgt de routine een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd, zodat je ziet wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Daarna zorgt **Toevoegen** ervoor dat de routine volgens schema wordt uitgevoerd, probeert **Wijzigen** andere woorden of een nieuwe naam uit en verwijdert **Annuleren** de routine.

## Er in een chat om vragen

Vraag het gewoon in de chat van een to-do, in je chat met The Machine of in [Praten](talk-live.md): "kunnen we dit elke week herhalen?", "houd dit in de gaten", "doe dit elke eerste maandag tot 15 juni". De routine wordt meteen aangezet, zonder test. In de chat zie je de naam, het schema en het volgende tijdstip, met **Openen** en **Wijzigen**.

Een routine die je voor een to-do aanvraagt, bouwt daarop voort: elke keer leest hij wat die to-do heeft opgeleverd en met wie je al contact hebt opgenomen, zodat niemand hetzelfde bericht twee keer krijgt. Op de to-do staat "Wordt elke woensdag herhaald", ook als die is afgerond. Tik erop om de routine te openen.

Als er bij een uitvoering berichten klaarstaan om te versturen, worden er maximaal drie samengevoegd in één to-do. Je kunt ze dan nalezen en **Versturen**. Er wordt nooit automatisch iets verstuurd. Een resultaat zonder bericht krijg je als melding. Als er niets nieuws is, blijft de routine stil.

Vraag er op dezelfde manier naar: "wat doe je elke week voor me?", "zet dat op 9 uur", "pauzeer hem", "voer hem nu uit", "stop met herhalen". Als een antwoord zegt dat iets is ingepland, klopt dat: The Machine controleert het antwoord aan de hand van je routines voordat je het ziet.

## Wanneer er iets gebeurt

Een routine kan ook starten wanneer er een bericht binnenkomt. Begin met "telkens wanneer", beschrijf wat er gebeurt, zet er een komma achter en schrijf wat de routine moet doen: "telkens wanneer een klant een bug meldt, controleer GitHub op bestaande meldingen en bereid een vervolgbericht voor". Voeg een voorwaarde toe met "alleen als": "telkens wanneer er een factuur binnenkomt, alleen als die hoger is dan 1.000, voeg hem toe aan mijn spreadsheet".

De test heet **Testen op basis van geschiedenis**: je ziet welke berichten van de afgelopen 14 dagen de routine zouden hebben gestart. Er wordt niets uitgevoerd. In een drukke inbox controleert hij de laatste paar honderd berichten en vertelt hij hoe ver terug dat kwam. Als je berichten later beginnen, bijvoorbeeld omdat je net een mailbox hebt gekoppeld, vertelt hij vanaf wanneer. Met **Testen op basis van geschiedenis** op de kaart kun je de test opnieuw uitvoeren. Op de kaart staan **Wanneer** en wat er gebeurt, in plaats van een schema.

Met **Probeer het met het nieuwste bericht** wordt de routine echt uitgevoerd voor het nieuwste bericht dat hij heeft gevonden. Je ziet het resultaat, wat hij heeft gelezen en wat hij buiten beschouwing heeft gelaten. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** wordt een ander bericht gebruikt.

Wil je een skill op deze manier uitvoeren? Kies dan **Uitvoeren wanneer…** bij die skill onder Leren > Skills. Op de kaart staat de naam van de skill.

De routine kijkt naar e-mail en chats, tenzij je een dienst noemt ("op Slack", "via e-mail") of meetings ("een meetinguitnodiging"). Noem een adres of domein ("iedereen bij acme.com") om alleen die berichten te volgen. Noem een bedrijf, Werk of Persoonlijk om binnen dat gebied te blijven.

De routine kijkt alleen naar berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, voor wat een nieuw gekoppeld account eerst importeert, voor je eigen berichten of voor iets dat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft binnen het gebied van de berichten die hem hebben gestart: hij leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten staan, net als bij andere routines, voor je klaar in een to-do.

Eenvoudige controles gebeuren eerst: het soort bericht, wie het heeft verstuurd en het gebied. Alleen als de woorden die je hebt gebruikt om een beoordeling vragen, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een dagelijkse limiet, zodat het betaalbaar blijft.

Berichten in één gesprek starten één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start gedurende 12 uur geen nieuwe. Een rechtstreeks Slack-bericht telt als één gesprek; bij een kanaal worden threads apart bekeken. Een nieuw antwoord van een klant in een Intercom-gesprek telt als een nieuw bericht en wordt door het kleine model gelezen. Berichten die binnenkomen terwijl een uitvoering nog bezig is, worden meegenomen.

Op de kaart staat hoeveel uitvoeringen de routine per dag start: maximaal 50, tenzij je een ander aantal kiest. Bij **Wanneer wijzigen** kun je Runs per dag instellen op: 20, 50, 100 of Geen limiet. Als de dagelijkse limiet is bereikt, staat er op de kaart Gepauzeerd voor vandaag en zie je hoeveel berichten zijn overgeslagen. Als je de limiet verhoogt, gaat de routine meteen weer verder.

Ook met Geen limiet gelden de dagelijkse limiet voor berichten die het kleine model controleert en je gebruiksbudget. Daarnaast geldt het eigen dagelijkse gebruiksbudget van elke routine. Is dat op, dan wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** schakel je tussen een schema en woorden als "telkens wanneer ...". Met **Pauzeren** stopt de routine met controleren. Na **Hervatten** gaat hij verder met wat er daarna binnenkomt.

## Sjablonen

Onderaan Routines kun je onder **Sjablonen** met **Toevoegen** een kant-en-klare routine aanzetten. Hij wordt meteen één keer uitgevoerd en daarna elke ochtend om 7:30 (Spam opruimen elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen, Wat is er veranderd? en Ontdekkingen één keer per week, Abonnementen en proefperiodes één keer per maand). Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** pas je die woorden of de naam aan.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer per week, van minstens 5 afzenders), staat er boven je to-do's hoeveel nieuwsbrieven er zijn binnengekomen en wat de routine zou doen, met **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden wanneer er in een week minstens 5 e-mails handmatig naar spam zijn verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen**. Met **Nee, bedankt** wordt hij niet opnieuw aangeboden. Een sjabloon dat je eerder hebt afgewezen, wordt nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** wordt voor elk gebied (Werk en Persoonlijk) één to-do gemaakt met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je **Houden** of **Afmelden** kiezen. Afmelden gebruikt de eenkliklink van de lijst of, als versturen is ingeschakeld, een afmeldmail vanaf jouw adres. Anders meldt The Machine je af via de pagina van de lijst in zijn eigen browser. Een login, captcha of keuze op die pagina moet je zelf afhandelen. Bij de betreffende regel staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do's meer van een lijst, maar de e-mails wel blijven ontvangen? Zeg dan in de chat van een van die e-mails: "Voor deze lijst hoef ik geen to-do's".

Ontvangstbewijzen, bestellingen en betaalmeldingen worden overgeslagen. E-mail die via een groepsadres binnenkomt, zoals een Google Group, wordt vermeld onder de naam van de afzender en meldt je nooit af voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er bij de regel **Zelf afmelden**.

Met **Spam opruimen** wordt per gebied één to-do gemaakt met e-mails van onbekende afzenders die op spam lijken. Bij elke e-mail kun je **Spam** of **Geen spam** kiezen. Outlook verplaatst spam naar Ongewenst en Gmail markeert e-mail als spam. De routine controleert elk uur, zodat spam er meestal al staat voordat je erbij komt. Nieuwe spam wordt aan dezelfde to-do toegevoegd zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de routine e-mail niet naar spam verplaatsen. Daar geeft **Spam** een link om de e-mail in Gmail te markeren. The Machine onthoudt de afzender als spam. Als er geen e-mailaccount is gekoppeld, staat er in het sjabloon **Mail koppelen** in plaats van **Toevoegen**.

Onbekend betekent dat je de afzender nooit zelf hebt gemaild. Een "Re:" telt alleen als gesprek in een thread waarin je zelf hebt geschreven. E-mail die via een groepsadres binnenkomt, zoals een Google Group, telt onder de naam van de afzender, nooit onder de groep.

Van een afzender waarvoor je **Geen spam** hebt gekozen, krijg je in die mailbox niet opnieuw een vraag. Als een afzender die je als spam hebt gemarkeerd, op de to-do of in je mailbox, opnieuw in die mailbox terechtkomt, staat hij op de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** al geselecteerd. Eén tik bevestigt je keuze.

Met **Spam** verplaats je alleen die e-mail, nooit de rest van het gesprek. E-mail via een groep of mailinglijst wordt elke keer opnieuw beoordeeld. E-mail die je zelf naar spam hebt verplaatst, helpt de routine ook om soortgelijke e-mails te herkennen.

Er verandert niets totdat je je keuze bevestigt op de to-do of ja zegt in [Praten](talk-live.md). Tik op een afzender om de e-mail eerst te lezen: hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen laden. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat je de e-mail hebt geopend.

Van afzenders waarvoor je een keuze hebt gemaakt, krijg je niet opnieuw een vraag. Op een dag zonder nieuwsbrieven of spam wordt geen to-do gemaakt. Deze to-do's sturen nooit een melding.

Zodra je voor elke afzender een keuze hebt gemaakt, staat er op de to-do dat hij klaar is en zie je **Als gedaan markeren**.

Met **Dagelijks overzicht** worden één keer per dag de paar nieuwsbrieven geselecteerd die je tijd waard zijn, in één to-do. Bij elke nieuwsbrief staat in één regel waarom die voor jou belangrijk is. Tik erop om de e-mail te lezen of gebruik **Openen in je mail**. Alleen nieuwsbrieven: nooit e-mail van mensen, ontvangstbewijzen of afzenders waarvan je je hebt afgemeld, en nooit iets wat je al hebt gelezen. Als niets opvalt, wordt er geen to-do gemaakt.

De routine leert waar je in geïnteresseerd bent aan de hand van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elke selectie. De onderwerpen waarop de routine let, staan op de kaart onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg er zelf een toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht en stuurt nooit een melding.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Hij stelt je AI één korte vraag over de nieuwsbrief, met een dagelijkse limiet, zodat het betaalbaar blijft. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden aanpast, werkt de routine zoals elke andere routine op basis van jouw woorden.

Met **Verjaardagen** wordt een to-do gemaakt voor elk naaste contact dat vandaag jarig is: mensen die je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elke verjaardag staat een korte begroeting klaar als concept, op de plek waar je meestal contact hebt, zoals hun WhatsApp-chat of je e-mailthread, en in hun taal. Het bericht wordt alleen verstuurd als jij dat doet. Op een dag zonder verjaardagen wordt er geen to-do gemaakt.

Verjaardagen komen uit je agenda's (de verjaardagen in Google en de agenda Verjaardagen, die elke ochtend wordt gelezen, ook als die niet is gesynchroniseerd, en de agenda Verjaardagen in Outlook), uit je Google-contacten op een zelfgehoste Machine en uit een datumveld met de naam Birthday bij een persoon in de Graph. Als er nog nergens verjaardagen staan, vermeldt het resultaat **Nog geen verjaardagsgegevens** en hoe je die kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen aanstaat, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt totdat alle maanden zijn geladen en leest de naam en verjaardag van elke vriend. Je ziet hoeveel verjaardagen zijn gevonden en wie overeenkomt met mensen in je Graph op basis van voor- en achternaam. Namen die bij meerdere mensen horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard op de pagina van elke persoon: de verjaardag en, als iemand nog geen foto heeft, de profielfoto van Facebook. Een verjaardag of foto die je daar hebt ingesteld, blijft staan. Een bestaande foto wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de pagina niet vanzelf opnieuw. Dat doet **Opnieuw importeren** op de to-do. In de browser moet je zijn ingelogd bij Facebook. Zo niet, tik dan op de to-do op **Inloggen bij Facebook** en log daar in. Zodra je bent ingelogd, wordt de pagina vanzelf gelezen. The Machine logt nooit voor je in.

Vrienden die niemand in je Graph kent, worden meegeteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Ze krijgen elk een naam en verjaardag en worden nooit gedeeld met een Werk-Fleet. Een naam die iemand in je Graph al heeft, of die iemand had die je definitief hebt verwijderd, wordt overgeslagen. Verjaardagsherinneringen krijg je nog steeds alleen voor mensen die je zelf schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die mensen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

Met **Abonnementen en proefperiodes** worden je ontvangstbewijzen, facturen en verlengingsberichten één keer per maand gelezen. Je abonnementen komen in één to-do te staan: wat elk abonnement kost, wanneer de volgende betaling is en of een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies voor elk abonnement **Houden** of **Opzeggen**. Naar een abonnement dat je houdt, wordt niet opnieuw gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzegpagina of een conceptbericht waarin je om opzegging vraagt. Dat bericht wordt alleen verstuurd als jij dat doet. Tussen de maandelijkse controles door wordt elke dag gecontroleerd. Als een proefperiode of verlenging binnen 7 dagen wordt betaald, maakt de routine een to-do.

Wil je dat The Machine iets voor je doet op de website, bijvoorbeeld overstappen naar een gratis abonnement? Vraag het dan in de chat van de to-do. Dat geldt als jouw akkoord: The Machine doet het in zijn browser. Voor alles wat verder gaat dan wat je hebt gevraagd, wacht hij op je bevestiging (zie [Doe het](do-it.md)).

**Contact houden** herinnert je af en toe eraan contact op te nemen met iemand in je omgeving, maar alleen als daar een goede reden voor is. Kies op de kaart de mensen die erbij horen uit een korte lijst met mensen met wie je zelf, heen en weer, al maanden schrijft. Tik op **Iemand anders** om op naam of adres iemand anders in je Graph te zoeken. Druk op Enter om het bovenste resultaat toe te voegen of op Esc om te sluiten. Werkcontacten en collega's worden daar niet getoond. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je al veel langer dan gebruikelijk geen contact hebt gehad én er iets concreets is om te zeggen: nieuws dat die persoon heeft gedeeld, ook uit het overzicht op diens pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt vlak na die datum opnieuw bekeken, samen met de nieuwste berichten. Het komt in één to-do te staan met de reden en een kort bericht als concept op de plek waar je meestal contact hebt, in de taal van die persoon. Het wordt alleen verstuurd als jij dat doet. Als er niets te zeggen is, wordt er geen to-do gemaakt.

De routine stuurt maximaal twee herinneringen per week, één per persoon per maand, en geen herinnering aan iemand met wie je onlangs hebt gesproken. Met **Niet nodig** wacht de routine langer voordat hij die persoon opnieuw voorstelt, en elke keer nog langer.

De routine stuurt nooit een melding en blijft Persoonlijk: hij wordt nooit gedeeld met een Werk-Fleet, bouwt nooit voort op werk (wat in je Werk-accounts is binnengekomen of een belofte of feit over werk) en maakt een concept in een gesprek buiten het werk als dat er is.

**Tweedehandsvondsten** volgt een zoekopdracht op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de gewenste filters, kopieer het adres van de resultaten en plak dat na **Toevoegen**. Voeg desgewenst filters in je eigen woorden toe, zoals “onder 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een aparte routine. Voeg de routine dus opnieuw toe voor de volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. Prijs, afstand en woorden die je wilt uitsluiten, worden eerst gecontroleerd met gewone code.

Elke nieuwe advertentie die aan de voorwaarden voldoet, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving, en de verkoper aan de hand van reviews, beoordeling en accountleeftijd. De goede resultaten komen in één to-do, elk met foto, titel, prijs en een oordeel in één regel. Tik op een resultaat om de advertentie in de browser van The Machine te openen.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding, want goede aanbiedingen zijn snel weg. Markeer de to-do als gedaan en de volgende vondst komt in een nieuwe to-do. Als een uitvoering niets goeds oplevert, verandert er niets.

De routine blijft zorgvuldig en goedkoop: één keer per uitvoering wordt de zoekopdracht gelezen, er worden maximaal 6 advertenties per keer geopend met een pauze ertussen en er worden maximaal 40 advertenties per dag gecontroleerd voor al je zoekopdrachten samen. Elke controle bestaat uit één korte vraag aan je AI met één foto. Bij de eerste uitvoering worden de nieuwste resultaten gecontroleerd en de rest als gezien aangemerkt, zodat latere uitvoeringen alleen nieuwe resultaten opleveren.

Als de site vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat op een to-do, met **Openen** om de pagina in de browser van The Machine te bekijken. Log zelf in of doe daar de controle. Bij de volgende uitvoering wordt de pagina opnieuw gelezen. The Machine logt nooit voor je in, lost nooit een controle voor je op en neemt nooit contact op met een verkoper, biedt nergens op en koopt niets.

Met **Zoekopdracht wijzigen** op de kaart van de routine kun je een nieuw adres of andere filters opgeven. Met **Wanneer wijzigen** kies je een ander schema, zoals “elke 6 uur”.

**Nabestellingen** leest orderbevestigingen van webwinkels in je e-mail en merkt op wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je iets waarschijnlijk weer nodig hebt, maakt de routine een to-do met het product, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** wordt, als The Machine een overeenkomst kan bevestigen, [de kassa van de winkel](shop.md) geopend met hetzelfde product en dezelfde hoeveelheid. Zo niet, dan wordt de productpagina geopend. Controleer je bestelling en betaal op de pagina van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde product met regelmatige tussenpozen nodig. Een eenmalige aankoop of een ongebruikelijk lange pauze levert dus geen to-do op. Op dit moment leest de routine webwinkels die op Shopify draaien. Je AI leest alleen nieuwe bestelmails van die winkels, met één korte vraag per uitvoering. Deze to-do's sturen nooit een melding. Als je het product opnieuw bestelt, wordt de openstaande to-do gesloten.

**Verbanden leggen** leest één keer per week je recente threads naast elkaar en zoekt naar werk dat alleen zichtbaar wordt als je verschillende threads met elkaar combineert. Bijvoorbeeld: drie klanten melden dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een boeking.

De routine maakt maximaal vier to-do's per week. In elke to-do staan de berichten die met elkaar in verband zijn gebracht, met een concept of plan dat klaarstaat. Werk en Persoonlijk worden nooit gecombineerd. Bij een zwak verband, een datum die al voorbij is of iets dat al in een to-do staat, wordt geen to-do gemaakt. Threads die eenmaal zijn gecombineerd, worden niet opnieuw gecombineerd. Als er een week lang niets duidelijks is, staat er **Niets nieuws**.

De routine leest elke thread één keer en leest hem alleen opnieuw als er een nieuw bericht binnenkomt. Een week kost je AI dus maar een paar korte vragen. Met **Nu uitvoeren** wordt de routine meteen uitgevoerd. **Probeer het** in **Bewerken** laat zien wat er gemaakt zou worden, zonder to-do's te maken.

**Wat is er veranderd?** vergelijkt elke week nieuwe berichten met oudere berichten in je e-mail en chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom en meer), ook onderling: een WhatsApp-bericht kan iets veranderen aan wat er maanden geleden in een e-mail stond. Werk en Persoonlijk worden nooit vergeleken. De functie is nog niet voor iedereen beschikbaar. Hij staat alleen onder Sjablonen op Machines waarop hij is aangezet.

Een functie die je hebt uitgebracht, kan een bezwaar van een koper wegnemen. Een aanbeveling kan bij een nieuwe behoefte passen. Of een besluit dat je hebt toegelicht, kan berusten op een aanname die niet meer klopt.

In een to-do staat duidelijk wat er is veranderd en waarmee het wordt vergeleken, bijvoorbeeld "Acme zegt nu dat de export beschikbaar is; in hun e-mail van maart stond dat die ontbrak" of "je WhatsApp-bericht van maart", met beide berichten en een concept of vergelijking.

Er wordt nooit automatisch iets verstuurd. Check-ins, jubilea, nieuwsbrieven en nieuws zonder verandering leveren geen to-do op. Met **Niet nodig** sluit je die eerdere thread uit, ook als er een nieuwe update binnenkomt. De routine controleert een selectie en maakt maximaal vier to-do's per week, dus hij kan iets missen. Met **Stoppen** beëindig je de controles.

**Ontdekkingen** zoekt één keer per week op het web naar dingen die je werk kunnen veranderen: een subsidie of deadline die bij je werk past, een regel die van invloed is op een project of een beter hulpmiddel voor een probleem in je to-do's. De routine kijkt naar je projecten, to-do's die dagen openstaan, wat hij over je heeft geleerd en je interesses voor het overzicht. Het komt vaak voor dat er niets wordt gevonden. Dan wordt er geen to-do gemaakt.

Werk en Persoonlijk worden apart bekeken. Elke vondst wordt een stille to-do met een korte uitleg en links naar de bronnen. De routine zoekt nooit twee keer per week naar hetzelfde en laat je nooit twee keer dezelfde pagina zien. Met **Niet nodig** en een reden stuur je de routine bij. Als je twee vondsten over één onderwerp afwijst, stopt hij met dat onderwerp. Met **Doe het** bij een vondst wordt alleen iets gelezen en als concept opgesteld. Aanmelden of iets versturen gebeurt pas na jouw akkoord.

Bij een zoekopdracht worden alleen gewone Engelse woorden verstuurd, woorden uit de onderwerpen van je overzicht en dit jaar of volgend jaar, zoals “small software firm innovation grant”. Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, nummers en adressen. Gewijzigde woorden sturen de zoekopdrachten bij, maar de routine blijft op eigen code draaien. De woorden veranderen nooit wat een zoekopdracht mag versturen.

Zoekopdrachten lopen via de webzoekfunctie die je Machine al heeft. Elke uitvoering heeft een limiet voor zoekopdrachten en AI-gebruik en stopt zodra die is bereikt.

Zolang de routine van een sjabloon de woorden van het sjabloon gebruikt, draait hij op eigen code, zonder je AI-abonnement (Spam opruimen vermeldt nieuwe e-mails van onbekende afzenders eerst met code en stelt je AI alleen een korte vraag als dat nodig is; Contact houden vraagt alleen iets over de één of twee mensen die de routine heeft geselecteerd). Als je de naam wijzigt, blijft dat zo. Zodra je de woorden aanpast, werkt de routine zoals elke andere routine op basis van jouw woorden.

Nieuwsbrieven opruimen en Spam opruimen blijven dezelfde to-do maken, met een keuze per e-mail. Een aangepaste Verjaardagen geeft het resultaat en maximaal één concept, niet een to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** zet je de oorspronkelijke woorden terug.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat nodig is, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Bij elk resultaat staat **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die eindigt zonder resultaat telt als mislukt, nooit als afgerond.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen niets, antwoorden niet, plaatsen niets en veranderen niets. Ze openen pagina's die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende sites. Ze openen nooit een adres dat is verzonnen om inhoud die ze hebben gelezen mee te sturen. Alleen een sjabloon verandert e-mail en alleen wat je bevestigt op de bijbehorende to-do.

Als een routine normaal gesproken een bericht of post zou versturen, voert hij alles tot die stap uit en toont hij het concept, bijvoorbeeld **Zou op X plaatsen:**. Na een echte uitvoering krijg je het als to-do ter goedkeuring. Bij een test zie je het alleen.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. Op de knop staat de stap, zoals **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het zelf vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop de pagina waarop je dat kunt doen.

De to-do komt terecht in het gebied van het account waarmee hij wordt verstuurd, bijvoorbeeld Werk voor het X-account van je bedrijf. Je hoeft hem dus nooit te verplaatsen.

Een uitvoering kan je ingeschakelde [skills](skills.md) gebruiken. De routine kiest ze op basis van wat hij doet en leest alleen skills die van toepassing zijn volledig. In het resultaat staan ze onder **Gebruikt:**. Een skill laat een routine nooit iets versturen of veranderen.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte preview. Met **Meer tonen** of door erop te tikken, open je het resultaat.

Elke uitvoering kent het vorige resultaat en kan dus aangeven wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept schrijven voor leeswerk dat steeds hetzelfde is, zoals welke e-mails of GitHub-wijzigingen hij moet bekijken. Bij volgende uitvoeringen wordt dat eerst met gewone code gelezen. De AI selecteert alleen wat belangrijk is en schrijft het op, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de routine zelf en lost hij het probleem op. Het recept staat onder **Geavanceerd: scriptstappen** in het ⋯-menu.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als er weinig gebruik over is in je AI-abonnement, net als alle achtergrondtaken. Met **Nu uitvoeren** start je de routine meteen, vóór ingeplande uitvoeringen. Het resultaat verschijnt op de kaart zodra het klaar is. Als een uitvoering vastloopt of die dag niet kan starten, wordt aangegeven dat het niet is gelukt. De volgende uitvoering probeert het opnieuw.

## Wijzigen of stoppen

Deze opties staan in het ⋯-menu van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Het tijdstip en de resultaten tot nu toe blijven behouden. Met **Wanneer wijzigen** geef je in je eigen woorden een nieuw schema op, zoals "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** wordt de nieuwe tekst één keer uitgevoerd en zie je het resultaat. De routine blijft ongewijzigd totdat je op **Opslaan** tikt.

Met **Pauzeren** stop je de uitvoeringen totdat je op de kaart **Hervatten** kiest. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Gemiste uitvoeringen worden niet alsnog uitgevoerd. Met **Stoppen** beëindig je een routine voorgoed.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om er een toe te voegen.

Als je **Wijzigingen vragen** gebruikt op de to-do van een routine of iets in de chat schrijft dat voor elke uitvoering geldt, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Die optie staat op de to-do en in de chat onder het antwoord. Je ziet wat er in de woorden van de routine verandert. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** blijft alles hetzelfde. Voor een aanpassing aan alleen dat concept wordt deze optie niet aangeboden.

## Geavanceerd: scriptstappen

Een script is niet nodig: beschrijf in je eigen woorden wat een routine moet doen, dan regelt je Machine de rest.

Voor ervaren gebruikers kan een routine ook eigen opdrachten uitvoeren op je Machine. Kies daarvoor in het ⋯-menu **Geavanceerd: scriptstappen**. **Bewerken** toont de stappen alleen als de routine er al heeft. Met **Gegevens ophalen** wordt eerst een opdracht uitgevoerd in de bijbehorende map (je thuismap als je die leeg laat), maximaal het opgegeven aantal seconden. De uitvoer wordt aan de routine doorgegeven. Als je geen woorden opgeeft, is de uitvoer het resultaat.

Als twee uitvoeringen op dezelfde manier mislukken, controleert je Machine of een skill uitstaat, een opdracht of map ontbreekt of niet toegankelijk is, of een zoekpagina ontbreekt. Zo ja, dan meldt hij dat één keer en wacht hij. Open de routine om het probleem op te lossen. Automatische uitvoeringen worden hervat zodra de instellingen weer werken. Een routine die je zelf hebt gepauzeerd, blijft gepauzeerd.

Tijdelijke storingen, gebruikslimieten, time-outs van de browser en **Niets nieuws** zetten een routine niet stil. **Probeer het** telt niet mee voor de twee mislukte uitvoeringen.

Met **Controle** wordt het resultaat na de uitvoering als invoer gebruikt. Als de controle met een fout eindigt, staat er **Lukte niet** bij de uitvoering, met de melding van de controle. Een mislukte opdracht onder Gegevens ophalen wordt op dezelfde manier weergegeven.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: dus geen pipes of variabelen. Scriptstappen zijn van jou en worden alleen op je dashboard ingesteld. Ook bij een test en met **Probeer het** wordt Gegevens ophalen uitgevoerd. De routine vermeldt dat, maar verstuurt en bewaart nog steeds niets. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Van je OpenClaw-taken

Als je eerder ingeplande taken in OpenClaw hebt gemaakt, leest je Machine die (hij verandert ze nooit) en stelt hij de taken die geschikt zijn voor als routines onder **Voorgesteld**. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je Machine neemt je aanpassingen aan de taak mee en laat weg wat de taak heeft verstuurd of geplaatst. Als een taak een script heeft uitgevoerd of gegevens heeft gelezen die door een scripttaak zijn verzameld, worden die als Gegevens ophalen meegenomen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt niet opnieuw naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, wordt bij To-do's aangeboden als terugkerende to-do.

Voordat je een suggestie toevoegt, kun je die aanpassen zoals elke routine: gebruik **Bewerken** en **Wanneer wijzigen** in het ⋯-menu. Met **Opnieuw uitvoeren** voer je de taak nu uit met de huidige woorden, zodat je nieuwere resultaten kunt zien, bijvoorbeeld na een rustig weekend. De taak leest alleen, wordt één keer per tik uitgevoerd en het nieuwe resultaat vervangt het oude.

Als de chat van een to-do eerder zo'n taak voor je heeft gemaakt, wordt die ook onder **Voorgesteld** aangeboden, met een link naar de to-do. Met **Toevoegen** wordt de oude taak meteen uitgezet, zodat hij niet twee keer wordt uitgevoerd.

Er kunnen maximaal drie andere suggesties tegelijk klaarstaan. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem in OpenClaw weer aanzetten. Met **Houden** blijven beide routines actief.

## Op basis van wat je doet

Je Machine merkt ook terugkerend werk op en stelt dat voor als routine onder **Voorgesteld**, ook als je OpenClaw niet gebruikt. Hij let op:

- hetzelfde verzoek, drie keer of vaker achter elkaar, zoals "geef elke maandag een overzicht van de openstaande supporttickets";
- een e-mail die je regelmatig verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en updateberichten die elke week binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- e-mails die je één voor één naar dezelfde persoon doorstuurt, zoals school- en clubmails naar je partner. Een wekelijks overzicht voor die persoon scheelt het doorsturen;
- hetzelfde verzoek waarop je regelmatig antwoord geeft, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Bij elke suggestie staat wat de routine heeft opgemerkt, zoals "4 keer achter elkaar gevraagd" of "6 e-mails in 3 weken doorgestuurd naar Sam". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk bijvoorbeeld aan een samenvatting van het team, een briefing voor een wekelijks gesprek, een overzicht van support of ontwikkeling, een beeld van je cijfers of een overzicht van de nieuwsbrieven die je krijgt.

Er worden alleen suggesties gedaan die specifiek op jou zijn afgestemd en duidelijk nuttig zijn: een nieuwsoverzicht bevat bijvoorbeeld alleen je eigen nieuwsbrieven, nooit algemene nieuwsberichten. Als niets geschikt is, verschijnt er geen suggestie.

Je Machine kijkt maximaal één keer per dag en maakt maximaal één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw getoond. Doorgestuurde berichten en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en Persoonlijk gescheiden blijven. Alles blijft op je Machine. Een to-do die je regelmatig sluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Het hangt ervan af wie het werk elke keer doet. Doe jij het zelf? Dan brengt een [terugkerende to-do](recurring.md) het terug. Doet je Machine het? Dan is het een routine, ook als je het concept nog zelf goedkeurt. Als je er in een chat om vraagt, kiest The Machine de juiste optie. Gebruik een terugkerende to-do voor "betaal de huur op de eerste" en een routine voor "vertel me elke vrijdag welke deals stil zijn gevallen".
