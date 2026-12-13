---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en volgens een vast ritme doet, zoals elke maandag een overzicht van je open deals. Hij leest alleen.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: a4464241bbed8708
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur, geef een overzicht van mijn open deals" of "elke werkdag ’s ochtends, geef een lijst van de mails waarop ik nog moet antwoorden". Kies daarna **Toevoegen**.

Als je geen tijd opgeeft, wordt de routine om 8:00 uitgevoerd. De tijd is gebaseerd op de klok van je Machine. De eerste keer krijgt de routine een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd, zodat je ziet wat de routine oplevert voordat je hem behoudt. Er wordt niets verstuurd of opgeslagen. Daarna zorgt **Toevoegen** ervoor dat de routine volgens het ingestelde ritme blijft werken. Met **Wijzigen** probeer je andere woorden of een nieuwe naam. Met **Annuleren** verwijder je de routine.

## Wanneer er iets gebeurt

Een routine kan ook worden uitgevoerd wanneer er een bericht binnenkomt. Begin met "elke keer dat", beschrijf daarna wat er gebeurt, zet er een komma achter en beschrijf wat de routine moet doen: "elke keer dat een klant een bug meldt, zoek naar bestaande meldingen op GitHub en bereid een vervolgbericht voor". Voeg een voorwaarde toe met "alleen als": "elke keer dat er een factuur binnenkomt, alleen als die hoger is dan 1.000, voeg hem toe aan mijn spreadsheet".

De test is een **Testen op basis van geschiedenis**: je ziet welke berichten van de afgelopen 14 dagen de routine hadden gestart, maar er wordt niets uitgevoerd. In een drukke inbox controleert de routine de nieuwste paar honderd berichten en geeft aan hoe ver terug dat was. Als je berichten later beginnen, bijvoorbeeld omdat je net een mailbox hebt gekoppeld, laat de routine zien waar ze beginnen. Met **Testen op basis van geschiedenis** op de kaart voer je de test opnieuw uit. Op de kaart staat **Wanneer** en wat er gebeurt, in plaats van een ritme.

De routine kijkt naar mail en chats, tenzij je een dienst noemt ("op Slack", "via mail") of meetings ("een meetinguitnodiging"). Noem een adres of domein ("iedereen bij acme.com") om alleen die berichten te volgen. Noem een bedrijf, Werk of Privé om binnen dat gebied te blijven.

De routine kijkt alleen naar berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, wat een nieuw gekoppeld account eerst binnenhaalt, je eigen berichten of iets wat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft binnen het gebied van de berichten die hem hebben gestart: de routine leest alleen de berichten in dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. De concepten wachten op een to-do voor je, net als bij elke andere routine.

Eerst worden eenvoudige controles uitgevoerd: het soort bericht, wie het heeft verstuurd en het gebied waartoe het behoort. Alleen als je woorden om een beoordeling vragen, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een dagelijkse limiet, zodat het goedkoop blijft.

Berichten in één gesprek starten samen één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start 12 uur lang geen nieuwe. Een privébericht op Slack telt als één gesprek; in een kanaal worden threads apart behandeld. Een nieuw antwoord van een klant in een Intercom-gesprek telt als een nieuw bericht en wordt door het kleine model gelezen. Berichten die binnenkomen terwijl een uitvoering nog bezig is, worden meegenomen.

Op de kaart staat hoeveel uitvoeringen de routine per dag start: maximaal 50, tenzij je een ander aantal kiest. Bij **Wanneer wijzigen** kun je bij Uitvoeringen per dag kiezen uit 20, 50, 100 of Geen limiet. Als het daglimiet is bereikt, staat er op de kaart Gepauzeerd voor vandaag, met het aantal berichten dat is overgeslagen. Verhoog het limiet om de routine meteen weer te starten.

Ook met Geen limiet gelden het dagelijkse limiet voor berichten die het kleine model controleert en je gebruiksbudget. Daarnaast geldt voor elke routine een eigen dagelijks gebruiksbudget. Als dat op is, wordt de routine gepauzeerd tot morgen.

Met **Wanneer wijzigen** wissel je tussen een ritme en woorden als "elke keer dat ...". Met **Pauzeren** stopt de routine met kijken. Na **Hervatten** begint hij weer bij wat daarna binnenkomt.

## Sjablonen

Bij **Sjablonen** onderaan Routines zet **Toevoegen** een kant-en-klare routine aan. Die wordt meteen één keer uitgevoerd en daarna elke ochtend om 7:30 (Spam opruimen elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen en Ontdekkingen één keer per week, Abonnementen en proefperiodes één keer per maand). De kaart toont de woorden van de routine, net als bij elke andere routine. Met **Bewerken** pas je die woorden of de naam aan.

Als er veel nieuwsbrieven binnenkomen terwijl Nieuwsbrieven opruimen uitstaat (25 of meer per week, van minstens 5 afzenders), verschijnt er boven je to-do's een regel met hoeveel nieuwsbrieven er zijn binnengekomen en wat de routine ermee zou doen. Je kunt kiezen voor **Aanzetten** of **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als je in één week minstens 5 mails handmatig naar spam hebt verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen** hier. Als je **Nee, bedankt** kiest, wordt de routine niet opnieuw aangeboden. Een sjabloon dat je eerder hebt gehad, wordt nooit opnieuw aangeboden.

**Nieuwsbrieven opruimen** maakt één to-do per gebied (werk en privé) met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je kiezen voor **Houden** of **Afmelden**. Afmelden gebruikt de eenkliklink van de mailinglijst of, als versturen aanstaat, een afmeldmail vanaf jouw adres. Anders meldt The Machine je af via de pagina van de mailinglijst in zijn eigen browser. Je moet zelf inloggen, een captcha invullen of keuzes maken. Op de regel staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do's van een mailinglijst, maar wel de mails blijven ontvangen? Zeg dan "Voor deze lijst hoeft niets op een to-do" in de chat van een van die mails.

Bonnetjes, bestellingen en betaalmeldingen worden overgeslagen. Mails die via een groepsadres binnenkomen, zoals een Google Group, worden vermeld onder de naam van de schrijver. Je wordt nooit afgemeld voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er **Zelf afmelden** op de regel.

**Spam opruimen** maakt één to-do per gebied met mails van onbekende afzenders die op spam lijken. Bij elke mail kun je kiezen voor **Spam** of **Geen spam**. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert die als spam. De routine controleert elk uur, dus spam staat er meestal al voordat je erbij bent. Nieuwe spam wordt toegevoegd aan dezelfde to-do zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan The Machine geen mail naar spam verplaatsen. In dat geval geeft **Spam** een link om de mail in Gmail te markeren, en onthoudt The Machine de afzender als spam. Als er geen mailaccount is gekoppeld, staat er **Mail koppelen** in het sjabloon in plaats van **Toevoegen**.

Een afzender is onbekend als je diegene nooit zelf hebt gemaild. Een "Re:" telt alleen als gesprek in een thread waarin jij hebt geschreven. Mails die via een groepsadres binnenkomen, zoals een Google Group, tellen onder de naam van de schrijver, nooit onder de groep.

Over een afzender waarvoor je **Geen spam** hebt gekozen, wordt in die mailbox niet opnieuw gevraagd. Als een afzender die je op de to-do of in je mailbox als spam hebt gemarkeerd weer in die mailbox terechtkomt, staat die op de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** alvast geselecteerd. Je hoeft maar één keer te tikken om dit te bevestigen.

**Spam** verplaatst alleen die mail, nooit de rest van het gesprek. Mails via een groep of mailinglijst worden elke keer opnieuw beoordeeld. Mails die je zelf naar spam hebt verplaatst, helpen ook om vergelijkbare mails te herkennen.

Er verandert niets totdat je de keuze op de to-do bevestigt of ja zegt in [Praten](talk-live.md). Tik op een afzender om eerst de mail te lezen: hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen worden geladen. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat je de mail hebt geopend.

Van afzenders waarover je een keuze hebt gemaakt, wordt niet opnieuw gevraagd. Als er op een dag geen nieuwsbrieven of spam zijn, wordt er geen to-do gemaakt. Deze to-do's versturen nooit een melding.

Zodra je voor elke afzender een keuze hebt gemaakt, staat er op de to-do dat die is afgerond en verschijnt **Als gedaan markeren**.

**Dagelijks overzicht** kiest één keer per dag de nieuwsbriefartikelen die je tijd waard zijn en zet ze samen in één to-do. Bij elk artikel staat in één regel waarom het voor jou relevant is. Tik erop om de mail te lezen of kies **Openen in je mail**. Alleen nieuwsbrieven worden meegenomen, nooit mails van mensen, ontvangstbewijzen of afzenders waarvoor je je hebt afgemeld. Ook wat je al hebt gelezen, wordt overgeslagen. Als niets eruit springt, wordt er geen to-do gemaakt.

De routine leert waar je in geïnteresseerd bent op basis van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk artikel. De onderwerpen waarvoor de routine zoekt, staan op de kaart onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg er zelf een toe. Gestreepte onderwerpen heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht. Er wordt nooit een melding verstuurd.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief, en stelt je AI er één korte vraag over, met een dagelijkse limiet zodat het goedkoop blijft. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden aanpast, werkt de routine net als elke andere routine op basis van jouw woorden.

**Verjaardagen** maakt een to-do voor elk contact dat je goed kent en vandaag jarig is: mensen aan wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elk contact staat een korte felicitatie, opgesteld op de plek waar je meestal met diegene praat, zoals hun WhatsApp-chat of jullie mailthread, in hun taal. De felicitatie wordt alleen verstuurd als jij dat doet. Op een dag zonder verjaardagen wordt er geen to-do gemaakt.

Verjaardagen komen uit je agenda's (de verjaardagsevenementen en verjaardagsagenda van Google, die elke ochtend worden gelezen, ook als ze niet zijn gesynchroniseerd, en de verjaardagsagenda van Outlook), je Google-contacten op een zelf gehoste Machine en een datumveld met de naam Birthday op een persoon in de Graph. Als er nergens een verjaardag staat, vermeldt het resultaat **Nog geen verjaardagsgegevens** en hoe je die kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen aanstaat, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt totdat alle maanden zijn geladen en leest de naam en verjaardag van elke vriend. Je ziet hoeveel verjaardagen zijn gevonden en wie er op basis van voor- en achternaam overeenkomt met mensen in je Graph. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden ze bewaard op de pagina van elke persoon: de verjaardag en, als iemand nog geen foto heeft, diens Facebook-profielfoto. Een verjaardag of foto die je daar instelt, blijft behouden. Een foto die iemand al heeft, wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de pagina niet vanzelf opnieuw. Dat doe je met **Opnieuw importeren** op de to-do. In de browser moet je bij Facebook zijn ingelogd. Als dat niet zo is, tik je op **Inloggen bij Facebook** op de to-do en log je daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niemand in je Graph kent, worden geteld en er worden enkele namen getoond. Met **… toevoegen als privécontacten** voeg je ze allemaal tegelijk toe, ook na Opslaan: elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Namen die iemand in je Graph al heeft of die iemand die je definitief hebt verwijderd had, worden overgeslagen. Verjaardagsherinneringen zijn alleen voor mensen aan wie je zelf schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die mensen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

**Abonnementen en proefperiodes** leest één keer per maand je ontvangstbewijzen, facturen en verlengingsmails en zet je abonnementen in één to-do. Daarin staan de kosten, de volgende betaaldatum en een melding als een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies voor elk abonnement **Houden** of **Opzeggen**. Over een abonnement dat je behoudt, wordt niet opnieuw gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzegpagina of een concept waarin je vraagt om op te zeggen. Dat wordt pas verstuurd als jij dat doet. Tussen de maandelijkse controles door controleert de routine elke dag of een proefperiode of verlenging binnen 7 dagen wordt betaald. Als dat zo is, wordt er een to-do gemaakt.

Wil je dat de routine dit op de website van de aanbieder doet, bijvoorbeeld overstappen naar een gratis abonnement? Vraag dat dan in de chat van de to-do. Daarmee geef je toestemming: The Machine doet het in zijn browser. Alles wat verder gaat dan je hebt gevraagd, wacht op jouw bevestiging. Zie [Doe het](do-it.md).

**Contact houden** herinnert je af en toe eraan om contact op te nemen met iemand die je goed kent, maar alleen als daar een echte reden voor is. Kies op de kaart wie erbij hoort uit een korte lijst met mensen met wie je zelf over een periode van maanden heen schrijft, in beide richtingen. Tik op **Iemand anders** om iemand anders in je Graph te zoeken op naam of adres. Enter voegt het bovenste resultaat toe, Esc sluit het venster. Werkcontacten en collega's worden daar niet getoond. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je veel langer dan gebruikelijk geen contact hebt gehad en er iets specifieks is om over te praten: nieuws dat diegene heeft gedeeld, ook uit de samenvatting op diens pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt vlak na die datum opnieuw bekeken, samen met de nieuwste berichten van diegene. Er wordt één to-do gemaakt met de reden en een kort bericht dat is opgesteld op de plek waar je meestal praat, in diens taal. Het bericht wordt alleen verstuurd als jij dat doet. Als er niets te zeggen is, wordt er geen to-do gemaakt.

De routine verstuurt maximaal twee herinneringen per week, één per persoon per maand en geen herinneringen voor iemand met wie je kort geleden hebt gepraat. Met **Niet nodig** op een herinnering wacht de routine langer voordat die persoon opnieuw wordt genoemd. Elke keer wacht hij langer.

De routine verstuurt nooit een melding en blijft privé: hij wordt nooit gedeeld met een Werk-Fleet, is nooit gebaseerd op werk (wat er in je werkaccounts binnenkwam of een belofte of feit over werk) en stelt berichten op in een gesprek buiten het werk als je dat hebt.

**Tweedehandsvondsten** volgt een zoekopdracht op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt desgewenst filters in je eigen woorden toevoegen, zoals “onder 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een aparte routine. Voeg de routine dus opnieuw toe voor een volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. Prijs, afstand en woorden die je hebt uitgesloten, worden eerst gecontroleerd met eenvoudige code.

Elke nieuwe advertentie die aan de voorwaarden voldoet, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving, en de verkoper op basis van diens recensies, beoordeling en hoe lang het account bestaat. De goede advertenties komen in één to-do, elk met een foto, titel, prijs en oordeel van één regel. Tik op een advertentie om die in de browser van The Machine te openen.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd. Het aantal loopt op en je krijgt opnieuw een melding, omdat goede deals snel weg zijn. Markeer de to-do als gedaan en de volgende vondst begint een nieuwe to-do. Als er tijdens een uitvoering niets goeds wordt gevonden, verandert er niets.

De routine blijft beleefd en goedkoop: per uitvoering wordt de zoekopdracht één keer gelezen, worden maximaal 6 advertenties geopend met een pauze ertussen en worden maximaal 40 advertenties per dag gecontroleerd voor al je zoekopdrachten samen. Elke controle bestaat uit één korte vraag aan je AI met één foto. De eerste uitvoering controleert de nieuwste paar advertenties en markeert de rest als gezien, zodat latere uitvoeringen alleen nieuwe advertenties opleveren.

Als de site vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat op een to-do, met **Openen** om de site in de browser van The Machine te bekijken. Log daar zelf in of voer de controle uit. Bij de volgende uitvoering wordt de site opnieuw gelezen. The Machine logt nooit voor je in en lost nooit een controle voor je op. Hij neemt nooit contact op met een verkoper, biedt niet en koopt niets.

Met **Zoekopdracht wijzigen** op de routinekaart kun je een nieuw adres of andere filters instellen. Met **Wanneer wijzigen** stel je een ander ritme in, zoals "elke 6 uur".

**Nabestellingen** leest orderbevestigingen van webwinkels in je mail en merkt op wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je iets waarschijnlijk weer nodig hebt, maakt de routine een to-do met het product, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** opent de routine [de checkout van de winkel](shop.md) met hetzelfde product en dezelfde hoeveelheid, als The Machine de overeenkomst kan bevestigen. Zo niet, dan opent hij de productpagina. Controleer je bestelling en betaal op de website van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde product met een regelmatig interval nodig. Een eenmalige bestelling of een ongebruikelijk lange pauze levert dus geen to-do op. Voorlopig worden alleen winkels gelezen die Shopify gebruiken. Je AI leest alleen nieuwe bestelbevestigingen van die winkels, met één korte vraag per uitvoering. Deze to-do's versturen nooit een melding. Als je het product opnieuw bestelt, wordt de openstaande to-do gesloten.

**Verbanden leggen** leest één keer per week je recente threads naast elkaar en zoekt naar werk dat alleen zichtbaar wordt als je verschillende threads samen bekijkt. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een boeking.

De routine maakt maximaal vier to-do's per week. Bij elke to-do staan de berichten die met elkaar worden verbonden, met een concept of plan dat klaarstaat. Werk en privé worden nooit gecombineerd. Een zwak verband, een datum die al voorbij is of iets wat een to-do al behandelt, levert geen to-do op. Threads die al eens zijn gecombineerd, worden niet opnieuw gecombineerd. Als er die week niets duidelijks is, staat er **Niets nieuws**.

Elke thread wordt één keer gelezen en alleen opnieuw als er een nieuw bericht binnenkomt. Zo kost een week maar een paar korte vragen aan je AI. Met **Nu uitvoeren** controleer je meteen. Met **Probeer het** in **Bewerken** zie je wat de routine zou opleveren, zonder dat er to-do's worden gemaakt.

**Ontdekkingen** zoekt één keer per week op het web naar dingen die je plannen kunnen veranderen: een subsidie of deadline die bij je werk past, een regel die van invloed is op een project of een betere tool voor een probleem op je to-do's. De routine gebruikt je projecten, to-do's die al dagen openstaan, wat hij over je heeft geleerd en je interesses voor het overzicht. Het is heel normaal dat er niets wordt gevonden. In dat geval wordt er geen to-do gemaakt.

Werk en privé worden apart bekeken. Elke vondst wordt een rustige to-do in het bijbehorende gebied, met een korte uitleg en links naar de bronnen. De routine zoekt niet twee keer per week naar hetzelfde en toont je niet twee keer dezelfde pagina. Met **Niet nodig** en een reden stuur je de routine bij. Twee vondsten over hetzelfde onderwerp zorgen ervoor dat de routine ermee stopt. **Doe het** bij een vondst betekent dat de routine alleen informatie leest en een concept opstelt. Aanmelden of iets versturen gebeurt pas nadat je toestemming hebt gegeven.

Wat een zoekopdracht verstuurt, bestaat alleen uit gewone Engelse woorden, woorden uit de onderwerpen van je overzicht en dit jaar of volgend jaar, zoals “small software firm innovation grant”. Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, getallen en adressen. Als je de woorden aanpast, stuur je bij waar de routine naar zoekt. De routine blijft echter op zijn eigen code draaien en de aangepaste woorden veranderen nooit wat een zoekopdracht mag versturen.

Zoekopdrachten gebruiken de webzoekfunctie die je Machine al heeft. Elke uitvoering heeft een limiet voor zoekopdrachten en AI-gebruik. Zodra die is bereikt, stopt de routine.

Zolang de routine van een sjabloon de woorden van dat sjabloon gebruikt, draait hij op eigen code, zonder je AI-abonnement. (Spam opruimen zet eerst nieuwe mail van onbekende afzenders op een lijst met code en stelt je AI alleen één korte vraag als er iets op die lijst staat. Contact houden stelt alleen vragen over de een of twee personen die de routine heeft geselecteerd.) Een nieuwe naam verandert dat niet. Zodra je de woorden aanpast, werkt de routine net als elke andere routine op basis van jouw woorden.

Nieuwsbrieven opruimen en Spam opruimen eindigen nog steeds met één to-do waarop je per mail een keuze maakt. Een aangepaste Verjaardagen toont het resultaat en maximaal één concept, niet één to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** herstel je de oorspronkelijke woorden.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat nodig is, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Elk resultaat heeft de status **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die eindigt zonder resultaat telt als mislukt, nooit als afgerond.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen niets, beantwoorden of plaatsen geen berichten en veranderen niets. Ze openen pagina's die zijn gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende sites, maar nooit een adres dat is samengesteld om de gelezen informatie mee te sturen. Alleen een sjabloon verandert mail, en alleen wat je bevestigt op de bijbehorende to-do.

Als een routine eindigt met het plaatsen van een bericht of een post, voert hij alles tot die stap uit en toont hij het concept, bijvoorbeeld **Zou op X plaatsen:**. Na een echte uitvoering krijg je het als to-do ter goedkeuring. Bij een test wordt het alleen getoond.

De naam vertelt waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop geeft aan welke stap wordt uitgevoerd, bijvoorbeeld **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop de pagina waarop je dat zelf kunt doen.

De to-do begint in het gebied van het account van waaruit het bericht wordt verstuurd, zoals Werk voor het X-account van je bedrijf. Je hoeft de to-do dus nooit te verplaatsen.

Een uitvoering kan de [skills](skills.md) volgen die aanstaan. De routine kiest ze op basis van wat hij doet en leest alleen de skills die van toepassing zijn volledig. Het resultaat noemt ze onder **Gebruikt:**. Een skill zorgt er nooit voor dat een routine iets verstuurt of verandert.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte preview. Met **Meer tonen** of door erop te tikken, open je het resultaat.

Elke uitvoering kent het vorige resultaat en kan daardoor aangeven wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept schrijven voor leeswerk dat elke keer hetzelfde is, zoals welke mails of GitHub-wijzigingen moeten worden gecontroleerd. Bij volgende uitvoeringen wordt dat eerst met eenvoudige code gelezen. De AI kiest alleen wat belangrijk is en schrijft het resultaat, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de uitvoering zelfstandig de informatie en herstelt hij het recept. Het recept staat onder **Geavanceerd: scriptstappen** in het ⋯-menu.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste uitvoering wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden een voor een uitgevoerd en wachten als het gebruiksbudget van je AI-abonnement laag is, net als ander achtergrondwerk. Met **Nu uitvoeren** start je de routine meteen, vóór geplande uitvoeringen. Zodra het resultaat klaar is, staat het op de kaart. Als een uitvoering vastloopt of die dag niet kan starten, staat er dat het niet is gelukt. De volgende uitvoering probeert het opnieuw.

## Een routine aanpassen of stoppen

Deze opties staan in het ⋯-menu van de routine. Met **Bewerken** pas je de naam en de taak aan. Wanneer de routine wordt uitgevoerd en de resultaten tot nu toe blijven behouden. Met **Wanneer wijzigen** stel je een nieuw ritme in je eigen woorden in, zoals "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** voer je de nieuwe woorden één keer uit en zie je het resultaat daar. De routine blijft zoals hij was totdat je **Opslaan** kiest.

Met **Pauzeren** stop je de uitvoeringen totdat je **Hervatten** kiest op de kaart. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Gemiste uitvoeringen worden niet alsnog gestart nadat je de routine hervat. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, ook als sommige zijn gepauzeerd. Stop een routine om ruimte te maken voor een andere.

Als je **Wijzigingen vragen** kiest op de to-do van een routine of iets schrijft in de chat van die routine, en je opmerking geldt voor elke uitvoering, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan, op de to-do en in de chat onder het antwoord. Je ziet welke woorden in de routine veranderen. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** blijft alles zoals het is. Als een aanpassing alleen voor dat concept geldt, wordt deze optie niet aangeboden.

## Geavanceerd: scriptstappen

Je hebt geen script nodig: beschrijf in je eigen woorden wat een routine moet doen en je Machine bedenkt de rest.

Voor ervaren gebruikers kan een routine ook eigen opdrachten uitvoeren op je Machine. Kies daarvoor **Geavanceerd: scriptstappen** in het ⋯-menu. **Bewerken** verschijnt alleen als er al scriptstappen zijn. Met **Gegevens ophalen** wordt eerst een opdracht uitgevoerd in de map van die opdracht, of in je thuismap als er geen map is opgegeven, gedurende maximaal het ingestelde aantal seconden. Wat de opdracht toont, wordt doorgegeven aan de uitvoering. Als je geen woorden opgeeft, wordt wat de opdracht toont het resultaat.

**Controle** krijgt het resultaat na de uitvoering als invoer. Als de opdracht met een fout eindigt, toont de uitvoering **Lukte niet** met de melding van de controle. Als een opdracht voor Gegevens ophalen mislukt, wordt dat op dezelfde manier getoond.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: geen pipes of variabelen. Scriptstappen zijn van jou en worden alleen op je dashboard ingesteld. Een testuitvoering en **Probeer het** voeren Gegevens ophalen ook uit en geven dat aan. Ze versturen en bewaren nog steeds niets. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Vanuit je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine die (hij verandert ze nooit) en biedt hij taken die geschikt zijn aan als routines onder **Voorgesteld**. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je Machine behoudt je aanpassingen aan de taak en laat weg wat de taak heeft verstuurd of geplaatst. Een taak die een script uitvoerde of informatie las die een scripttaak had verzameld, neemt dat mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er niet opnieuw naar die taak gevraagd. Een taak die je ergens aan herinnerde, wordt in plaats daarvan aangeboden als terugkerende to-do bij To-do's.

Voordat je een suggestie toevoegt, kun je hem net als elke andere routine aanpassen met **Bewerken** en **Wanneer wijzigen** in het ⋯-menu. Met **Opnieuw uitvoeren** voer je hem nu uit met de huidige woorden, zodat je nieuwere resultaten kunt bekijken, bijvoorbeeld na een rustig weekend. De routine leest alleen, wordt één keer per tik uitgevoerd en vervangt het oude resultaat door het nieuwe.

Er staan maximaal drie suggesties tegelijk klaar. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem in OpenClaw weer aanzetten. Met **Houden** blijven beide actief.

## Op basis van wat je doet

Je Machine merkt ook op wanneer je regelmatig hetzelfde werk doet en biedt dat aan als routine onder **Voorgesteld**, ook zonder OpenClaw. Hij let op:

- dezelfde vraag die je minstens drie keer achter elkaar stelt, zoals elke maandag "geef een overzicht van de openstaande supporttickets";
- een mail die je regelmatig verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en updates die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je een voor een naar dezelfde persoon doorstuurt, zoals mails van school en clubs naar je partner. Een wekelijks overzicht voor diegene bespaart je het doorsturen;
- hetzelfde verzoek dat je regelmatig beantwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Elke suggestie vermeldt wat de routine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 mails in 3 weken naar Sam doorgestuurd". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk bijvoorbeeld aan een samenvatting voor je team, een briefing voor een wekelijks gesprek, een overzicht van support of ontwikkeling, een update over je cijfers of een overzicht van de nieuwsbrieven die je ontvangt.

De routine stelt alleen iets voor als het specifiek voor jou is en duidelijk nuttig is: een nieuwsoverzicht gaat bijvoorbeeld alleen over je eigen nieuwsbrieven, nooit over algemene nieuwsberichten. Als niets past, wordt er geen suggestie gedaan.

De routine controleert dit maximaal één keer per dag en doet maximaal één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw getoond. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd. Werk en privé worden dus niet gemengd. Alles blijft op je Machine. Een to-do die je regelmatig sluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelfstandig uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "huur betalen op de eerste dag van de maand" en een routine voor "vertel me elke vrijdag welke deals zijn stilgevallen".
