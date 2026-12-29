---
title: Routines
area: cards
summary: Werk dat je Machine zelf op vaste momenten uitvoert, zoals elke maandag een overzicht van je openstaande deals. Hij leest alleen.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/routines/spam_auto.py, machine/app/mail_cleanup.py, machine/routines/inbox_cleanup.py, machine/app/inbox_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-inbox-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: fa6e650f133e1c9e
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur mijn openstaande deals samenvatten" of "elke werkdag ’s ochtends de mails op een rij zetten waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Als je geen tijd opgeeft, wordt de routine om 8:00 uitgevoerd. De tijd is gebaseerd op de klok van je Machine. De eerste keer krijgt de routine een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd, zodat je kunt zien wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** laat je de routine daarna volgens schema uitvoeren. Met **Wijzigen** kun je andere woorden of een nieuwe naam proberen. Met **Annuleren** verwijder je de routine.

## Er in een chat om vragen

Vraag er gewoon om in de chat van een to-do, in je chat met The Machine of in [Praten](talk-live.md): "kunnen we dit elke week herhalen?", "houd dit in de gaten" of "doe dit elke eerste maandag tot en met 15 juni". De routine wordt meteen ingeschakeld, zonder test. In de chat zie je de naam, het schema en het volgende uitvoermoment, met **Openen** en **Wijzigen**.

Een routine die je voor een to-do vraagt, bouwt daarop voort. Bij elke uitvoering leest hij wat er uit die to-do is gekomen en met wie je al hebt geschreven, zodat niemand twee keer hetzelfde bericht krijgt. Op de to-do staat "Wordt elke woensdag herhaald", ook als die is afgerond. Tik erop om de routine te openen.

Als er bij een uitvoering berichten moeten worden geschreven, verschijnen er maximaal drie samen in één to-do, klaar om te lezen en te **Versturen**. Er wordt nooit automatisch iets verstuurd. Krijg je een resultaat zonder bericht, dan ontvang je een melding. Levert een uitvoering niets nieuws op, dan hoor je niets.

Vraag er op dezelfde manier naar: "wat doe je elke week voor me?", "zet dat op 9 uur", "pauzeer dit", "voer dit nu uit" of "stop met herhalen". Als een antwoord zegt dat iets is ingepland, is dat ook zo. The Machine controleert antwoorden aan de hand van je routines voordat je ze ziet.

## Als er iets gebeurt

Je kunt een routine ook laten uitvoeren als er een bericht binnenkomt. Begin met "telkens wanneer", beschrijf daarna wat er gebeurt, gevolgd door een komma en wat de routine moet doen: "telkens wanneer een klant een bug meldt, zoek in GitHub naar bestaande meldingen en bereid een vervolgbericht voor". Voeg een voorwaarde toe met "alleen als": "telkens wanneer er een factuur binnenkomt, alleen als die hoger is dan 1.000, voeg hem dan toe aan mijn spreadsheet".

De test is **Testen op basis van geschiedenis**. Je ziet welke berichten van de afgelopen 14 dagen de routine zouden hebben gestart. Er wordt niets uitgevoerd. In een drukke inbox controleert de routine de meest recente paar honderd berichten en vertelt hij hoe ver terug dat gaat. Als je berichten later beginnen, bijvoorbeeld omdat je net een mailbox hebt gekoppeld, zie je vanaf welk punt de controle begint. Met **Testen op basis van geschiedenis** op de kaart kun je dit opnieuw doen. Op de kaart staat **Wanneer** en wat er gebeurt, in plaats van een schema.

Met **Probeer het bij de laatste** wordt de routine echt uitgevoerd voor het nieuwste gevonden bericht. Je ziet het resultaat en wat de routine heeft gelezen en weggelaten. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** wordt een ander bericht gebruikt.

Wil je een skill op deze manier uitvoeren, kies dan **Uitvoeren wanneer…** bij de skill onder Leren > Skills. Op de kaart staat de naam van de skill.

De routine kijkt naar mail en chats, tenzij je een dienst noemt ("op Slack", "via e-mail") of meetings ("een meetinguitnodiging"). Noem een adres of domein ("iedereen bij acme.com") om alleen die berichten te volgen. Noem een bedrijf, Werk of Persoonlijk om de routine binnen dat gebied te houden.

De routine kijkt alleen naar berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, berichten die als eerste binnenkomen wanneer je een account koppelt, je eigen berichten of iets dat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft binnen het gebied van de berichten die hem hebben gestart. De routine leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten verschijnen, net als bij elke routine, op een to-do.

Eerst worden eenvoudige dingen gecontroleerd: het soort bericht, de afzender en het gebied. Alleen als je woorden om een beoordeling vragen, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een daglimiet, zodat het goedkoop blijft.

Berichten in één gesprek starten één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start 12 uur lang geen nieuwe. Een privébericht op Slack geldt als één gesprek; bij een kanaal wordt gekeken naar de threads. Een nieuw antwoord van een klant in een Intercom-gesprek geldt als een nieuw bericht, en het kleine model leest dat antwoord.

Als een uitvoering nog bezig is, neemt hij nieuwe berichten in hetzelfde gesprek mee. Komen er tegelijk berichten binnen in meerdere gesprekken, dan krijgt elk gesprek een eigen uitvoering, de een na de ander.

Op de kaart staat hoeveel uitvoeringen de routine per dag start: maximaal 50, tenzij je een ander aantal kiest. Bij **Moment wijzigen** kun je het aantal uitvoeringen per dag instellen op 20, 50, 100 of Geen limiet. Als de uitvoeringen voor die dag op zijn, staat er op de kaart Gepauzeerd voor vandaag en zie je hoeveel berichten zijn overgeslagen. Verhoog de limiet om de routine meteen weer te starten.

Ook met Geen limiet gelden de daglimiet voor berichten die het kleine model controleert en je gebruiksbudget. Daarnaast geldt het dagelijkse gebruiksbudget van elke routine. Als dat op is, wordt de routine tot morgen gepauzeerd.

Met **Moment wijzigen** wissel je tussen een schema en de instructie "telkens wanneer ...". Met **Pauzeren** stop je het controleren. Na **Hervatten** begint de routine weer bij wat er daarna binnenkomt.

## Sjablonen

Onderaan Routines kun je onder **Sjablonen** met **Toevoegen** een kant-en-klare routine inschakelen. Hij wordt meteen één keer uitgevoerd en daarna elke ochtend om 7:30 (Spam opruimen elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen, Wat is er veranderd? en Ontdekkingen één keer per week, Abonnementen en proefperiodes één keer per maand). Op de kaart staat de instructie, net als bij elke routine. Met **Bewerken** kun je de instructie of naam aanpassen.

Wordt getest, dus misschien zie je dit nog niet: op een nieuwe Machine kunnen Verjaardagen, Abonnementen en proefperiodes en Ontdekkingen al aanstaan. Elk sjabloon wordt vanzelf ingeschakeld zodra er iets voor is: een verjaardag die The Machine kent, afschrijvingen in oudere mail of iets om op te zoeken en een AI die op internet kan zoeken.

Op de kaart van een sjabloon dat vanzelf is ingeschakeld, staat **The Machine heeft dit voor je aangezet**. Op de eerste to-do staat **Uitzetten**. Een sjabloon dat je ooit hebt gehad, gepauzeerd of gestopt, wordt nooit vanzelf opnieuw ingeschakeld.

Als GitHub of Stripe is gekoppeld, begint de lijst met een voorbeeld van een routine die wordt uitgevoerd als er iets gebeurt:

- “Telkens wanneer een controle op main in GitHub mislukt, vertel me wat er misging en waarom”
- “Telkens wanneer een Stripe-betaling mislukt, maak een vriendelijk conceptbericht voor de klant”

Met **Toevoegen** zie je eerst de test op basis van de geschiedenis. Met **Toevoegen** daar voeg je de routine toe. Wat de routine je vertelt, staat op de kaart en in een melding. Een concept verschijnt op een to-do. Het voorbeeld verdwijnt zodra een van je routines op die dienst wordt uitgevoerd.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer per week, van minstens 5 afzenders), verschijnt er boven je to-do's een regel met hoeveel er zijn binnengekomen en wat de routine zou doen, met **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als je in een week minstens 5 mails zelf naar spam hebt verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen**. Met **Nee, bedankt** wordt de routine niet opnieuw aangeboden. Een sjabloon dat je eerder hebt gehad, wordt nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** wordt er één to-do per gebied gemaakt (werk en persoonlijk), met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je **Houden** of **Afmelden** kiezen. Afmelden gebruikt de eenkliklink van de mailinglijst of, als verzenden is ingeschakeld, een afmeldmail vanaf jouw adres. Anders meldt The Machine je af op de pagina van de mailinglijst in zijn eigen browser. Als je daar moet inloggen, een captcha moet invullen of keuzes moet maken, moet je dat zelf doen. Bij de nieuwsbrief staat waarom, met **Afmeldpagina openen**.

Wil je alleen geen to-do's van een mailinglijst, maar de mail wel blijven ontvangen? Zeg dan in de chat van een bericht van die lijst: "Voor deze lijst hoeft niets op een to-do".

Ontvangstbewijzen, bestellingen en betaalmeldingen worden overgeslagen. Mail die via een groepsadres binnenkomt, zoals een Google Group, staat bij de afzender en meldt je nooit af voor de groep. Heeft de afzender geen eigen afmeldmogelijkheid, dan staat er bij de nieuwsbrief **Zelf afmelden**.

**Spam opruimen** controleert elk uur op mail van onbekende afzenders die door je spamfilter is gekomen. Mail die op spam lijkt, komt op één to-do te staan. Kies daar **Spam** of **Geen spam**: Outlook verplaatst spam naar Ongewenste e-mail, Gmail markeert de mail als spam. Zolang de to-do openstaat, komen nieuwe berichten erbij. Bij een afzender die je eerder als spam hebt gemarkeerd, is **Spam** alvast geselecteerd.

Automatisch verplaatsen van spam wordt getest, dus misschien kun je dit nog niet gebruiken. Duidelijke spam wordt dan zonder te vragen naar je spammap verplaatst (in Outlook naar Ongewenste e-mail): reclame die naar iedereen wordt gestuurd, oplichting, phishing, valse facturen en mail van afzenders die je in die mailbox eerder als spam hebt gemarkeerd. Er wordt niets verwijderd. Mail van iemand die je kent wordt nooit verplaatst, net zomin als mail via een mailinglijst of groep.

Wat misschien het bekijken waard is, komt op de to-do te staan, telkens met een korte uitleg: iets uit je vakgebied, een artikel uit de media, een evenement of iets dat iemand speciaal voor je heeft geschreven.

Wat is verplaatst, staat 30 dagen op de kaart van de routine onder **Verplaatst naar spam**, met de nieuwste berichten bovenaan. Je ziet de afzender, het onderwerp en waarom het bericht is verplaatst. Met **Geen spam** zet je het terug in je inbox. Berichten van die afzender worden daarna nooit meer verplaatst. Hetzelfde gebeurt als je het bericht zelf uit je spammap haalt. Na **Geen spam** vraagt de routine een week lang opnieuw naar dat soort mail.

Er worden maximaal 25 e-mails per dag verplaatst. De rest komt op de to-do. Je krijgt geen melding. In het ochtendoverzicht staat in één regel hoeveel berichten zijn verplaatst.

Een Gmail-account dat alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan geen mail naar spam verplaatsen. In dat geval blijft spam op de to-do staan. Met **Spam** krijg je een link om het bericht in Gmail te markeren. The Machine vraagt daarna niet meer naar die afzender. Als er geen mailaccount is gekoppeld, staat er in het sjabloon **Mail koppelen** in plaats van **Toevoegen**.

Onbekend betekent dat je de afzender nooit hebt geschreven. Een "Re:" telt alleen als gesprek in een thread waarin je zelf hebt geschreven. Mail via een groepsadres, zoals een Google Group, telt mee onder de afzender en nooit onder de groep.

Naar een afzender waarvoor je **Geen spam** hebt gekozen, wordt in die mailbox niet meer gevraagd en diens mail wordt ook niet meer verplaatst. Berichten die je zelf naar spam hebt verplaatst, helpen de routine ook om soortgelijke mail te herkennen.

Met **Spam** wordt alleen die e-mail verplaatst, nooit de rest van het gesprek. Mail via een groep of mailinglijst wordt elke keer opnieuw beoordeeld.

Er verandert niets aan een opruim-to-do totdat je je keuze daar bevestigt of ja zegt in [Praten](talk-live.md). Tik op een afzender om de e-mail eerst te lezen. Die blijft ongelezen en er verandert niets. Als je een nieuwsbrief opent, worden de afbeeldingen geladen. Bij Spam opruimen blijven afbeeldingen van internet uitgeschakeld, zodat de afzender niet kan zien dat je de mail hebt geopend.

Over afzenders waarover je een keuze hebt gemaakt, wordt niet opnieuw gevraagd. Een dag zonder nieuwsbrieven of spam levert geen to-do op. Deze to-do's sturen nooit een melding.

### Inbox opruimen

Wordt getest, dus misschien zie je dit nog niet. Deze routine vervangt Nieuwsbrieven opruimen en Spam opruimen: één routine en één to-do voor al je mailboxen. Die to-do staat onder Privé en bij elke regel staat **Werk** of **Privé**.

Op de kaart staan vier schakelaars: **Spam markeren**, **Afmelden voor nieuwsbrieven**, **Archiveren wat geen aandacht nodig heeft** en **Lezen, samenvatten en daarna archiveren**. Als je de routine toevoegt, staan alle schakelaars aan, behalve de laatste. Bij een mailbox die alleen-lezen is gekoppeld, staat dat erbij: spam moet je daar zelf markeren en er wordt niets gearchiveerd.

Elke regel wordt meegenomen, tenzij je op **Houden** tikt. Er staat bij waarom, bijvoorbeeld: “Nooit geopend, 12 deze maand”. Bij een nieuwsbrief die je vaak opent, is **Houden** alvast geselecteerd. Tik op een regel om de e-mail te lezen. Bij spam blijven afbeeldingen van internet uitgeschakeld.

Als **Spam markeren** aanstaat, kan duidelijke spam vanzelf naar je spammap worden verplaatst, net als bij Spam opruimen. Op de kaart staat elk bericht 30 dagen, met **Geen spam** om het terug te zetten. Alleen spam waarover de routine twijfelt, komt op de to-do.

De rest blijft staan tot je op **Opruimen** tikt. Met **Ongedaan maken** zet je alles een dag lang terug, behalve een afmelding. Die is definitief. Nieuwe vondsten komen op dezelfde to-do zolang die openstaat. Er staan maximaal 25 regels op; de rest volgt daarna.

**Archiveren wat geen aandacht nodig heeft** stelt nieuwsbrieven en automatische e-mails voor die je 3 dagen ongelezen hebt gelaten, van afzenders die je bijna nooit opent. E-mails van iemand die je kent of met een ster worden nooit meegenomen. Ook berichten die op een factuur, beveiligingsmelding, boeking of vraag lijken, worden overgeslagen.

**Lezen, samenvatten en daarna archiveren** is bedoeld voor nieuwsbrieven die je wel leest, maar nog niet hebt kunnen lezen: maximaal 8 per dag, elk samengevat in twee regels op de to-do.

Een gesprek met iets dat nog openstaat, blijft in je inbox: een andere to-do, een belofte, een antwoord dat nog verstuurd moet worden of een nieuwer bericht dat je nog niet hebt gezien. Vlak voor het archiveren controleert de routine dit opnieuw. Bij de regel staat dan dat het bericht in je inbox is gebleven.

Als je bij spam of een nieuwsbrief op **Houden** tikt, wordt die afzender niet opnieuw voorgesteld. Bij archiveren gebeurt dat nadat je het drie keer hebt gedaan.

Als je Nieuwsbrieven opruimen of Spam opruimen gebruikte, worden ze vanzelf overgezet, met alleen hun eigen schakelaars aan. Je eerdere keuzes voor afzenders blijven staan en een gepauzeerde routine blijft gepauzeerd. Een routine waarvan je de instructie hebt aangepast, blijft zoals hij is. Op de kaart staat **Verplaatsen**.

Zodra je voor elke afzender een keuze hebt gemaakt, staat er op de to-do dat hij is afgerond en verschijnt **Als gedaan markeren**.

Met **Dagelijks overzicht** worden één keer per dag de paar artikelen uit nieuwsbrieven gekozen die je tijd waard zijn, allemaal in één to-do. Bij elk artikel staat in één regel waarom het relevant voor je is. Tik erop om de e-mail te lezen of gebruik **Openen in je mail**. De routine kijkt alleen naar nieuwsbrieven, nooit naar mail van mensen, ontvangstbewijzen of afzenders waarvoor je je hebt afgemeld, en nooit naar iets wat je al hebt gelezen. Als niets opvalt, wordt er geen to-do gemaakt.

De routine leert waar je om geeft aan de hand van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk gekozen artikel. De onderwerpen waarop de routine selecteert, staan op de kaart onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg er zelf een toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht en er wordt nooit een melding verstuurd.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI één korte vraag over de nieuwsbrief. Er geldt een daglimiet, zodat het goedkoop blijft. Met **Moment wijzigen** stel je het tijdstip in. Zodra je de instructie verandert, wordt de routine net als elke andere routine met jouw instructie uitgevoerd.

**Verjaardagen** maakt een to-do voor elke dierbare van wie je verjaardag vandaag is: mensen met wie je zelf contact hebt, zoals vrienden, familie en vaste contacten. Bij elke to-do staat een korte felicitatie als concept op de plek waar je meestal met die persoon praat, zoals diens WhatsApp-chat of je e-mailgesprek, in diens taal. Het bericht wordt alleen verstuurd als jij dat doet. Voor iemand die je die dag al hebt gefeliciteerd, wordt geen to-do gemaakt.

Verjaardagen komen uit je agenda's (verjaardagen in Google Agenda en de agenda Verjaardagen, die elke ochtend wordt gelezen, ook als ze niet zijn gesynchroniseerd, en de agenda Verjaardagen in Outlook), je Google-contacten op een zelfgehoste Machine en een datumveld met de naam Birthday bij een persoon in de Graph. Als er nog nergens een verjaardag staat, vertelt het resultaat **Nog geen verjaardagsgegevens** en hoe je die kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen is ingeschakeld, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de naam en verjaardag van elke vriend. Je ziet hoeveel verjaardagen zijn gevonden en wie overeenkomt met personen in je Graph op basis van voor- en achternaam. Namen die bij meer dan één persoon passen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden ze bewaard, op de pagina van elke persoon: de verjaardag en de profielfoto van Facebook als iemand nog geen foto heeft. Een verjaardag of foto die je daar instelt, blijft staan. Een foto die iemand al heeft, wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de pagina niet vanzelf opnieuw. Dat doe je met **Opnieuw importeren** op de to-do. Je moet in de browser zijn ingelogd bij Facebook. Is dat niet zo, tik dan op de to-do op **Inloggen bij Facebook** en log daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niet in je Graph staan, worden meegeteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je ze hebt opgeslagen. Ze krijgen elk hun naam en verjaardag en worden nooit met een Werk-Fleet gedeeld. Namen die al bij iemand in je Graph staan, of die permanent verwijderde personen eerder hadden, worden overgeslagen. Verjaardagsherinneringen worden nog steeds alleen verstuurd voor mensen aan wie je schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die personen weer, ook na **Opnieuw importeren**.

**Abonnementen en proefperiodes** leest één keer per maand je ontvangstbewijzen, facturen en berichten over verlengingen. Je abonnementen komen samen op één to-do, met de prijs, de volgende afschrijfdatum en een melding als een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden getoond. Als er niets wordt gevonden, komt er geen to-do. Als [Administratie](admin.md) is ingeschakeld, staan ze ook allemaal in de lijst daar.

Kies voor elk abonnement **Houden** of **Opzeggen**. Naar een abonnement dat je houdt, wordt niet opnieuw gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzegpagina of een conceptbericht waarin je om opzegging vraagt. Dat wordt alleen verstuurd als jij dat doet. Tussen de maandelijkse uitvoeringen controleert de routine elke dag of er binnen 7 dagen een proefperiode of verlenging wordt afgeschreven. In dat geval wordt er een to-do gemaakt.

Wil je het abonnement op de website laten opzeggen, bijvoorbeeld door over te stappen op een gratis abonnement? Vraag dat dan in de chat van de to-do. Dat is je toestemming: The Machine doet het in zijn browser. Voor alles buiten je verzoek vraagt hij eerst om bevestiging. Zie [Doe het](do-it.md).

Met **Contact houden** krijg je af en toe een herinnering om contact op te nemen met iemand die je na aan het hart ligt, maar alleen als daar een echte reden voor is. Kies op de kaart uit een korte lijst met mensen met wie je zelf, over en weer, al maanden contact hebt, of tik op **Iemand anders** om iemand anders in je Graph op naam of adres te zoeken. Met Enter voeg je de eerste treffer toe. Met Esc sluit je het venster. Werkcontacten en collega's staan er niet bij. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je veel langer dan gewoonlijk geen contact hebt gehad en er iets concreets is om te zeggen: nieuws dat die persoon heeft gedeeld, ook uit het overzicht op diens pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt vlak na die datum opnieuw bekeken, samen met de nieuwste berichten. Het komt in één to-do met de reden en een kort bericht als concept op de plek waar je meestal met die persoon praat, in diens taal. Het wordt alleen verstuurd als jij dat doet. Is er niets te zeggen, dan wordt er geen to-do gemaakt.

De routine stuurt maximaal twee herinneringen per week, hoogstens één per persoon per maand, en geen herinnering voor iemand met wie je onlangs contact had. Met **Niet nodig** wacht de routine langer voordat hij je weer aan die persoon herinnert. Elke keer wordt die wachttijd langer.

De routine stuurt nooit een melding en blijft Persoonlijk. Hij wordt nooit gedeeld met een Werk-Fleet, gebruikt nooit werk als basis (wat je werkaccounts hebben ontvangen of een belofte of feit over werk) en maakt een concept in een gesprek buiten het werk als je zo'n gesprek hebt.

**Tweedehandsvondsten** houdt een zoekopdracht op een tweedehandssite in de gaten, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt zelf filters in gewone woorden toevoegen, zoals “minder dan 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een eigen routine. Voeg de routine dus opnieuw toe voor een volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. Prijs, afstand en uitgesloten woorden worden eerst gecontroleerd met gewone code.

Elke nieuwe advertentie die aan de voorwaarden voldoet, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving, en de verkoper aan de hand van recensies, beoordeling en accountleeftijd. De goede advertenties komen op één to-do, elk met een foto, titel, prijs en oordeel van één regel. Tik op een advertentie om hem in de browser van The Machine te openen.

Zolang de to-do openstaat, komen nieuwe vondsten bovenaan erbij, loopt het aantal op en krijg je opnieuw een melding, omdat goede deals snel weg zijn. Markeer de to-do als gedaan om de volgende vondst op een nieuwe to-do te zetten. Een uitvoering zonder goede vondsten verandert niets.

De routine is zorgvuldig en goedkoop: één keer per uitvoering wordt de zoekopdracht gelezen, er worden maximaal 6 advertenties per uitvoering geopend met een pauze ertussen en er worden maximaal 40 advertenties per dag gecontroleerd voor al je zoekopdrachten samen. Elke controle is één korte vraag aan je AI met één foto. De eerste uitvoering controleert de nieuwste advertenties en markeert de rest als gezien. Latere uitvoeringen nemen daardoor alleen nieuwe advertenties mee.

Als de site je vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat op een to-do, met **Openen** om de site in de browser van The Machine te bekijken. Log zelf in of voltooi daar de controle. Bij de volgende uitvoering wordt de site opnieuw gelezen. The Machine logt nooit voor je in en lost nooit een controle voor je op. Hij neemt nooit contact op met een verkoper, biedt niet en koopt niets.

Met **Zoekopdracht wijzigen** op de kaart van de routine kun je een nieuw adres of andere filters instellen. Met **Moment wijzigen** kies je een ander schema, zoals "elke 6 uur".

**Nabestellingen** leest orderbevestigingen van webwinkels in je mail en merkt op wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je iets waarschijnlijk weer nodig hebt, maakt de routine een to-do met het artikel, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** opent de routine [het afrekenen in de winkel](shop.md) met hetzelfde artikel en dezelfde hoeveelheid als The Machine de overeenkomst kan bevestigen. Lukt dat niet, dan opent hij de pagina van het artikel. Controleer je bestelling en betaal op de website van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde artikel met een regelmatig interval nodig. Een eenmalige bestelling of een ongewoon lange tussenpoos levert dus geen to-do op. Voorlopig leest de routine bestellingen van winkels die Shopify gebruiken. Je AI leest alleen nieuwe bestelmail van die winkels, met één korte vraag per uitvoering. Deze to-do's sturen nooit een melding. Als je het artikel opnieuw bestelt, wordt de openstaande to-do gesloten.

**Verbanden leggen** leest één keer per week recente threads naast elkaar en zoekt naar werk dat alleen opvalt als je verschillende threads met elkaar in verband brengt. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een boeking.

De routine maakt maximaal vier to-do's per week. In elke to-do staan de berichten die met elkaar in verband zijn gebracht, met een concept of plan dat klaarstaat. Werk en Persoonlijk worden nooit gecombineerd. Een zwak verband, een datum die al voorbij is of iets dat al op een to-do staat, levert geen to-do op. Threads die de routine al eens heeft gecombineerd, worden niet opnieuw gecombineerd. Als er in een week niets duidelijk is, staat er **Niets nieuws**.

De routine leest elke thread één keer en leest hem alleen opnieuw als er een nieuw bericht binnenkomt. Je AI krijgt daardoor maar een paar korte vragen per week. Met **Nu uitvoeren** zoekt de routine meteen. Met **Probeer het** in **Bewerken** zie je wat de routine zou maken, zonder dat er to-do's worden gemaakt.

**Wat is er veranderd?** vergelijkt elke week nieuwe berichten met oudere berichten in je e-mail en chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom en meer), ook met elkaar. Een WhatsApp-bericht kan bijvoorbeeld veranderen wat er maanden geleden in een e-mail stond. Werk en Persoonlijk worden nooit met elkaar vergeleken. De routine is nog niet voor iedereen beschikbaar. Hij staat alleen onder Sjablonen op Machines waarop hij is ingeschakeld.

Een functie die je hebt uitgebracht, kan een bezwaar van een koper wegnemen. Een aanbeveling past misschien bij een nieuwe behoefte. Of een besluit dat je hebt toegelicht, steunt misschien op een aanname die niet meer klopt.

Op een to-do staat duidelijk wat er is veranderd en ten opzichte waarvan, zoals "Acme zegt nu dat de export beschikbaar is; in de e-mail van maart stond dat die ontbrak" of "je WhatsApp-bericht van maart", met beide berichten en een concept of vergelijking.

Ook een nieuwe baan telt mee als LinkedIn aangeeft dat iemand bij een ander bedrijf is gaan werken en diegene eerder zelf een reden heeft gegeven om nu iets te schrijven, zoals „mijn manager keurde het budget niet goed”. Dit gebeurt hoogstens één keer per week, met een kort bericht als concept. Alleen een nieuwe baan levert hier geen to-do op. Dit werkt alleen op plekken waar [LinkedIn](linkedin.md#job-changes-and-birthdays) Bijpraten leest.

Er wordt nooit automatisch iets verstuurd. Check-ins, jubilea, nieuwsbrieven en nieuws zonder verandering leveren geen to-do op. Met **Niet nodig** wordt die eerdere thread uitgesloten, ook als er een nieuwe update binnenkomt. De routine controleert een selectie en maakt maximaal vier to-do's per week. Daardoor kan hij een overeenkomst missen. Met **Stoppen** beëindig je de controles.

**Ontdekkingen** zoekt één keer per week op het web naar dingen die kunnen veranderen hoe je werkt: een subsidie of deadline die bij je werk past, een regel die van invloed is op een project of een beter hulpmiddel voor een probleem op je to-do's. De routine gebruikt je projecten, to-do's die al dagen openstaan, wat hij over je heeft geleerd en je interesses in je overzicht. Het komt vaak voor dat er niets wordt gevonden. In dat geval wordt er geen to-do gemaakt.

Werk en Persoonlijk worden apart bekeken. Elke vondst komt als een stille to-do in het betreffende gebied, met een korte uitleg en links naar de bronnen. De routine zoekt niet twee keer in één week naar hetzelfde en toont je een pagina nooit twee keer. Met **Niet nodig** en een reden stuur je de routine bij. Twee vondsten over hetzelfde onderwerp stoppen hem. Met **Doe het** bij een vondst wordt alleen informatie gelezen en een concept gemaakt. Aanmelden of versturen gebeurt pas als jij toestemming geeft.

De zoekopdracht bevat alleen gewone Engelse woorden, woorden uit de onderwerpen van je overzicht en dit of volgend jaar, zoals “small software firm innovation grant”. Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, nummers en adressen. Als je woorden wijzigt, wordt de zoekopdracht aangepast. De routine blijft wel op zijn eigen code draaien. Je wijzigingen veranderen nooit wat een zoekopdracht mag versturen.

Als er niet kan worden gezocht, staat dat op de kaart, met wat je moet aanzetten: een AI die op internet kan zoeken, of **Werkcontacten opzoeken** in **Instellingen**, onder Beveiliging. Die optie staat uit bij [Voorzichtig](security-levels.md).

De zoekopdrachten lopen via de zoekfunctie die je Machine al heeft: je eigen login bij ChatGPT of Claude, of een zoekprovider die je in OpenClaw hebt ingesteld, als je dat gebruikt. Voor elke uitvoering geldt een limiet voor zoekopdrachten en AI-gebruik. De routine stopt zodra die limiet is bereikt.

De inbegrepen AI en een API-sleutel kunnen niet voor de routine zoeken. In dat geval wordt er niets opgezocht en geen AI gebruikt. Het resultaat vertelt je wat je moet inschakelen.

Zolang de routine van een sjabloon de instructie van het sjabloon gebruikt, draait hij op zijn eigen code, zonder je AI-abonnement. (Spam opruimen zet nieuwe mail van onbekende afzenders eerst op een lijst met code en stelt je AI alleen één korte vraag als dat nodig is. Contact houden vraagt alleen naar de één of twee personen die de routine heeft uitgekozen.) Een nieuwe naam verandert dat niet. Zodra je de instructie verandert, wordt de routine net als elke andere routine met jouw instructie uitgevoerd.

Nieuwsbrieven opruimen en Spam opruimen blijven één to-do maken met een keuze voor elke e-mail. Een aangepaste versie van Spam opruimen verplaatst zelf niets. Een aangepaste versie van Verjaardagen geeft het resultaat en hoogstens één concept, niet één to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** zet je de oorspronkelijke instructie terug.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat nodig is, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Elk resultaat heeft de status **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die eindigt zonder resultaat, geldt als mislukt, nooit als voltooid.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen, beantwoorden of plaatsen niets en veranderen niets. Ze openen pagina's die ze vinden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende sites. Ze openen nooit een zelf samengesteld adres waarin de gelezen informatie is verwerkt. Alleen een sjabloon verandert iets aan mail: wat je op de to-do bevestigt en duidelijke spam als die automatisch wordt verplaatst.

Als een routine een bericht of post moet plaatsen, voert hij alles tot die stap uit en toont hij het concept, bijvoorbeeld **Zou plaatsen op X:**. Na een echte uitvoering krijg je dit als to-do om goed te keuren. Een test toont het alleen.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop noemt de stap, zoals **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine niet voor je kan plaatsen, opent de knop daar de pagina waarop je dat zelf kunt doen.

De to-do begint in het gebied van het account waarmee het bericht wordt verstuurd, bijvoorbeeld Werk voor het X-account van je bedrijf. Je hoeft hem dus nooit naar een ander gebied te verplaatsen.

Een uitvoering kan gebruikmaken van je ingeschakelde [skills](skills.md), geselecteerd op basis van wat de routine doet. Alleen skills die van toepassing zijn, worden volledig gelezen. Het resultaat vermeldt ze onder **Gebruikt:**. Een skill laat een routine nooit iets versturen of veranderen.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte voorvertoning. Met **Meer tonen** of een tik erop open je het resultaat.

Elke uitvoering kent het laatste resultaat en kan dus aangeven wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept schrijven voor informatie die elke keer op dezelfde manier wordt gelezen, zoals welke mails of GitHub-wijzigingen moeten worden bekeken. Bij volgende uitvoeringen wordt die informatie eerst met gewone code gelezen. De AI kiest alleen wat belangrijk is en schrijft daarover, met minder tokens. Een recept leest alleen. Werkt het niet meer, dan leest de routine zelf de informatie en herstelt hij het recept. Je vindt het onder **Geavanceerd: scriptstappen** in het ⋯-menu.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Een routine start ongeveer binnen een minuut na het ingestelde tijdstip. Twee routines die tegelijk moeten starten, worden na elkaar uitgevoerd. Als je AI-abonnement weinig gebruik over heeft, wachten alle routines, net als ander werk op de achtergrond.

Op een kleine computer met OpenClaw kan een routine tot een halfuur wachten tot het controleren van je berichten is afgerond.

Met **Nu uitvoeren** start je de routine meteen, vóór geplande uitvoeringen. Zodra het resultaat klaar is, staat het op de kaart. Als een uitvoering vastloopt of die dag niet kan starten, staat er dat het niet is gelukt. De volgende uitvoering probeert het opnieuw.

Als een uitvoering wordt onderbroken door een herstart, verbroken verbinding of overbelaste AI-dienst, probeert je Machine het diezelfde dag opnieuw: na 1, 10, 30 en 120 minuten, en zodra er weer ruimte is binnen de limiet van je AI-abonnement. Op de kaart staat wanneer. Dit blijft de enige uitvoering voor die datum, zodat je nooit twee resultaten krijgt. Wil je niet wachten? Druk dan op **Nu uitvoeren**.

Lukt het nog steeds niet, of is de dag voorbij, dan staat de reden op de kaart. Met **Nu uitvoeren** voer je de routine nog een keer uit. Bij een routine die wordt uitgevoerd als er iets gebeurt, staat er **Opnieuw uitvoeren**.

## Wijzigen of stoppen

Deze opties staan in het ⋯-menu van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Wanneer hij wordt uitgevoerd en de resultaten tot nu toe blijven hetzelfde. Met **Moment wijzigen** stel je een nieuw schema in gewone woorden in, zoals "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** voer je de nieuwe instructie één keer uit en zie je het resultaat daar. De routine blijft zoals hij was totdat je op **Opslaan** tikt.

Met **Pauzeren** stop je de uitvoeringen totdat je op de kaart op **Hervatten** tikt. Gepauzeerde routines staan onder je routines bij **Gepauzeerd**. Uitvoeringen die tijdens het pauzeren zijn gemist, worden daarna niet alsnog uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om ruimte te maken voor een andere.

Als je op de to-do van een routine **Wijzigingen vragen** gebruikt of iets in de chat schrijft dat voor elke uitvoering geldt, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Dat kan op de to-do en in de chat onder het antwoord. Je ziet wat er in de instructie van de routine verandert. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** blijft alles hetzelfde. Een correctie die alleen voor dat concept geldt, leidt niet tot zo'n aanbod.

## Geavanceerd: scriptstappen

Je hebt geen script nodig. Beschrijf in je eigen woorden wat de routine moet doen. Je Machine regelt de rest.

Gevorderde gebruikers kunnen een routine ook hun eigen opdrachten laten uitvoeren op hun Machine. Kies **Geavanceerd: scriptstappen** in het ⋯-menu. **Bewerken** toont de stappen alleen als de routine er al een paar heeft. Met **Gegevens ophalen** voer je eerst een opdracht uit, in de opgegeven map (of je thuismap als er geen map is opgegeven), gedurende maximaal het opgegeven aantal seconden. Wat de opdracht afdrukt, wordt aan de uitvoering doorgegeven. Zonder instructie is die uitvoer het resultaat.

Als twee uitvoeringen op dezelfde manier mislukken, controleert je Machine of een skill uitstaat, een opdracht of map ontbreekt of niet toegankelijk is, of een zoekpagina ontbreekt. Als dat zo is, vertelt hij je dat één keer en wacht hij. Open de routine om het probleem op te lossen. Automatische uitvoeringen worden hervat zodra de instellingen weer werken. Een gepauzeerde routine blijft gepauzeerd.

Tijdelijke storingen, gebruikslimieten, time-outs van de browser en **Niets nieuws** zetten een routine niet stil. **Probeer het** telt niet mee bij de twee mislukte uitvoeringen.

Met **Controle** krijgt de routine het resultaat als invoer na de uitvoering. Eindigt de controle met een fout, dan staat er bij het resultaat **Lukte niet** met de melding van de controle. Een opdracht voor Gegevens ophalen die mislukt, wordt op dezelfde manier weergegeven.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd. Je kunt dus geen pipes of variabelen gebruiken. Scriptstappen zijn van jou en worden alleen op je dashboard ingesteld. Een testuitvoering en **Probeer het** voeren Gegevens ophalen ook uit en geven dat aan. Ze versturen of bewaren nog steeds niets. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Van je OpenClaw-opdrachten

Als je eerder geplande opdrachten in OpenClaw hebt gemaakt, leest je Machine die (hij verandert ze nooit) en biedt hij de geschikte opdrachten als routines aan onder **Voorgesteld**. Elke opdracht is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je Machine neemt je aanpassingen aan de opdracht mee en laat weg wat die heeft verstuurd of geplaatst. Een opdracht die een script heeft uitgevoerd of heeft gelezen wat een scriptopdracht heeft verzameld, wordt als Gegevens ophalen meegenomen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er nooit meer naar die opdracht gevraagd. Een opdracht die je aan iets moest herinneren, wordt op To-do's aangeboden als terugkerende to-do.

Voordat je een suggestie toevoegt, kun je hem net als elke routine aanpassen met **Bewerken** en **Moment wijzigen** in het ⋯-menu. Met **Opnieuw uitvoeren** wordt de routine nu uitgevoerd met de huidige instructie, zodat je nieuwere resultaten kunt bekijken, bijvoorbeeld na een rustig weekend. De routine leest alleen, wordt één keer per tik uitgevoerd en het nieuwe resultaat vervangt het oude.

Als de chat van een to-do eerder zo'n opdracht voor je heeft gemaakt, wordt die ook onder **Voorgesteld** aangeboden, met een link naar de to-do. Met **Toevoegen** wordt de oude opdracht meteen uitgezet, zodat er niets twee keer wordt uitgevoerd.

Er staan op elk moment maximaal drie andere suggesties klaar. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De oude opdracht wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem weer aanzetten in OpenClaw. Met **Houden** blijven beide actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je regelmatig doet en biedt dat als routine aan onder **Voorgesteld**, ook zonder OpenClaw. Hij zoekt naar:

- dezelfde vraag die je minstens drie keer achter elkaar stelt, zoals "vat de openstaande supporttickets samen" elke maandag;
- een mail die je regelmatig verstuurt, zoals een wekelijks verslag aan je team;
- nieuwsbrieven en updates die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je één voor één naar dezelfde persoon doorstuurt, zoals school- en clubmails naar je partner. Een wekelijks overzicht voor die persoon scheelt doorsturen;
- hetzelfde verzoek waarop je regelmatig antwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Elke suggestie vertelt wat de routine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 mails in 3 weken doorgestuurd naar Sam", en is één keer uitgevoerd zodat je een echt resultaat ziet. Denk aan een teamsamenvatting, een briefing voor een wekelijks gesprek, een support- of ontwikkeloverzicht, een overzicht van je cijfers of een overzicht van de nieuwsbrieven die je ontvangt.

Je Machine stelt alleen routines voor die specifiek voor jou zijn en duidelijk nuttig zijn: een nieuwsoverzicht bevat bijvoorbeeld alleen jouw eigen nieuwsbrieven, nooit algemene nieuwsberichten. Als niets geschikt is, wordt er geen suggestie gedaan.

Je Machine zoekt hoogstens één keer per dag en toont maximaal één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie nooit opnieuw getoond. Doorgestuurde berichten en antwoorden blijven bij het account waarmee ze zijn verstuurd. Werk en Persoonlijk worden dus niet gemengd. Alles blijft op je Machine. Een to-do die je regelmatig afsluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Het hangt ervan af wie het werk elke keer doet. Doe je het zelf, dan komt het terug als een [terugkerende to-do](recurring.md). Doet je Machine het, dan is het een routine, ook als je het concept nog moet goedkeuren. Als je er in een chat om vraagt, kiest de routine de juiste optie. Gebruik een terugkerende to-do voor "de huur betalen op de eerste van de maand" en een routine voor "vertel me elke vrijdag welke deals stil zijn gevallen".
