---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en op vaste momenten uitvoert, zoals elke maandag een overzicht van je open deals. Hij leest alleen.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: cd4980d1ae0b0c1e
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur, geef een overzicht van mijn open deals" of "elke doordeweekse ochtend, geef een lijst van de mails waarop ik nog moet antwoorden". Kies daarna **Toevoegen**.

Zonder tijdstip wordt de routine om 8.00 uur uitgevoerd. De tijd is die van je Machine. Na de eerste keer krijgt de routine een korte naam.

Met **Toevoegen** wordt eerst een testrun uitgevoerd, zodat je ziet wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** laat je de routine daarna volgens het schema draaien, met **Wijzigen** probeer je andere woorden of een nieuwe naam en met **Annuleren** verwijder je de routine.

## Sjablonen

Onderaan Routines kun je bij **Sjablonen** met **Toevoegen** een kant-en-klare routine aanzetten. Hij wordt meteen één keer uitgevoerd en daarna elke ochtend om 7.30 uur (Spam opruimen elk uur, Tweedehandsvondsten elke 3 uur, Abonnementen en proefperiodes één keer per maand). Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** kun je die woorden of de naam wijzigen.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer per week, van minstens 5 afzenders), staat er boven je to-do's hoeveel er zijn binnengekomen en wat de routine ermee zou doen. Je ziet ook **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als je in een week 5 of meer mails handmatig naar spam hebt verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen** hier. Als je **Nee, bedankt** kiest, wordt de routine niet opnieuw aangeboden. Een sjabloon dat je eerder hebt gehad, wordt ook nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** wordt één to-do per gebied gemaakt (werk en persoonlijk), met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je kiezen voor **Houden** of **Afmelden**. Afmelden gebeurt via de eenkliklink van de mailinglijst of, als versturen aanstaat, via een afmeldmail vanaf jouw adres. Anders meldt The Machine zich af op de pagina van de lijst, in zijn eigen browser. Een login, captcha of keuzes op die pagina moet je zelf afhandelen. In de rij staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do's van een bepaalde lijst, maar wel de mails houden? Zeg dan in de chat van een mail uit die lijst: "Voor deze lijst hoeft niets op mijn to-do's."

Ontvangstbewijzen, bestellingen en betalingsmeldingen worden overgeslagen. Mails die via een groepsadres binnenkomen, zoals een Google Group, staan bij de afzender. Je wordt nooit afgemeld voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er **Zelf afmelden** in de rij.

Met **Spam opruimen** wordt één to-do per gebied gemaakt met mails van onbekende afzenders die op spam lijken. Je kunt per mail kiezen voor **Spam** of **Geen spam**. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert de mail als spam. De routine controleert elk uur, zodat spam er meestal al staat voordat je erbij komt. Nieuwe spam wordt toegevoegd aan dezelfde to-do zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de routine geen mails naar spam verplaatsen. Daar geeft **Spam** een link om de mail in Gmail te markeren. The Machine onthoudt de afzender dan als spam. Als er geen mailaccount is gekoppeld, staat er **Mail koppelen** in het sjabloon in plaats van **Toevoegen**.

Een afzender is onbekend als je diegene nooit hebt gemaild. Een "Re:" telt alleen als een gesprek in een thread waarin je zelf hebt geschreven. Mails die via een groepsadres binnenkomen, zoals een Google Group, tellen mee onder de afzender, nooit onder de groep.

Van een afzender waarvoor je **Geen spam** hebt gekozen, wordt niet opnieuw gevraagd in die mailbox. Als er weer een mail binnenkomt van een afzender die je als spam hebt gemarkeerd, op de to-do of in je mailbox, staat die op de volgende to-do als **Eerder als spam gemarkeerd**. **Spam** is dan al geselecteerd. Eén tik bevestigt de keuze.

Met **Spam** wordt alleen die mail verplaatst, nooit de rest van het gesprek. Mails via een groep of mailinglijst worden elke keer opnieuw beoordeeld. Mails die je zelf naar spam hebt verplaatst, helpen de routine ook om vergelijkbare mails te herkennen.

Er verandert niets totdat je je keuze bevestigt op de to-do of ja zegt in [Praten](talk-live.md). Tik op een afzender om eerst de mail te lezen. Hij blijft ongelezen en er verandert niets. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat de mail is geopend. Er wordt niet opnieuw gevraagd naar afzenders waarover je al een keuze hebt gemaakt. Op een dag zonder nieuwsbrieven of spam wordt er geen to-do gemaakt. Deze to-do's sturen nooit een melding.

Als je voor elke afzender een keuze hebt gemaakt, staat er dat de to-do klaar is en verschijnt **Als gedaan markeren**.

Met **Dagelijks overzicht** worden één keer per dag de paar nieuwsbriefartikelen geselecteerd die je tijd waard zijn, allemaal in één to-do. Bij elk artikel staat in één regel waarom het voor jou relevant is. Tik erop om de mail te lezen of kies **Openen in je mail**. Alleen nieuwsbrieven, nooit mails van mensen, ontvangstbewijzen of afzenders waarvoor je je hebt afgemeld. Ook nooit iets wat je al hebt gelezen. Als er niets uitspringt, wordt er geen to-do gemaakt.

De routine leert waar je in geïnteresseerd bent op basis van wat je opent, met een ster markeert of als ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk artikel. De onderwerpen waarop de routine selecteert, staan op de kaart onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg er zelf een toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht en stuurt nooit een melding.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Hij stelt je AI er één korte vraag over, met een dagelijkse limiet, zodat het weinig kost. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden wijzigt, draait de routine net als elke andere routine op basis van jouw woorden.

Met **Verjaardagen** wordt er een to-do gemaakt voor elk contact met wie je goed bevriend bent en die vandaag jarig is. Het gaat om mensen met wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elke to-do staat een korte felicitatie, opgesteld op de plek waar je meestal met die persoon praat, bijvoorbeeld in diens WhatsApp-chat of in je mailthread, en in diens taal. De felicitatie wordt alleen verstuurd als je dat zelf doet. Op een dag zonder verjaardagen wordt er geen to-do gemaakt.

Verjaardagen komen uit je agenda's (Google-verjaardagsevenementen en de agenda Verjaardagen, die elke ochtend wordt gelezen, ook als ze niet zijn gesynchroniseerd, en de agenda Verjaardagen in Outlook), je Google-contacten op een zelfgehoste Machine en een datumveld met de naam Birthday voor iemand in de Graph. Als er nog nergens verjaardagen staan, staat er **Nog geen verjaardagsgegevens** met uitleg over hoe je die toevoegt.

Met **Verjaardagen importeren uit Facebook** biedt een to-do aan om de verjaardagenpagina van Facebook te lezen, zodra Verjaardagen aanstaat. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de namen en verjaardagen van je vrienden. Je ziet hoeveel verjaardagen er zijn gevonden en wie er op basis van voor- en achternaam overeenkomt met iemand in je Graph. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard op de pagina van elke persoon: de verjaardag en, als iemand nog geen foto heeft, diens Facebook-profielfoto. Een verjaardag of foto die je daar instelt, blijft staan. Een foto die iemand al heeft, wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de pagina niet vanzelf opnieuw. Dat gebeurt als je op de to-do **Opnieuw importeren** kiest. In de browser moet je bij Facebook zijn ingelogd. Zo niet, tik dan op de to-do op **Inloggen bij Facebook** en log daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niemand in je Graph kent, worden geteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt gedrukt. Ieder contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Namen van mensen die al in je Graph staan, of die je permanent hebt verwijderd, worden overgeslagen. Je krijgt alleen verjaardagsherinneringen voor mensen met wie je zelf schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die mensen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

Met **Abonnementen en proefperiodes** worden je ontvangstbewijzen, facturen en verlengingsberichten één keer per maand gelezen. Je abonnementen komen samen op één to-do, met de kosten, de volgende afschrijfdatum en een melding als een proefperiode afloopt of de prijs omhooggaat. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies voor elk abonnement **Houden** of **Opzeggen**. Naar een abonnement dat je houdt, wordt niet opnieuw gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzeggingspagina of een conceptmail met het verzoek om op te zeggen. De mail wordt alleen verstuurd als je dat zelf doet. Tussen de maandelijkse runs door wordt elke dag gecontroleerd. Als een proefperiode of verlenging binnen 7 dagen wordt afgeschreven, wordt er een to-do gemaakt.

Wil je dat de routine iets op de website van de aanbieder doet, zoals overstappen naar een gratis abonnement? Vraag dit dan in de chat van de to-do. Dat geldt als jouw toestemming. The Machine doet het in zijn browser. Alles wat verder gaat dan wat je hebt gevraagd, wacht op jouw bevestiging. Zie [Doe het](do-it.md).

Met **Contact houden** word je af en toe aangespoord contact op te nemen met iemand die je na aan het hart ligt, maar alleen als daar een goede reden voor is. Kies op de kaart uit een korte lijst met mensen met wie je zelf over een langere periode heen heen en weer schrijft. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je iemand veel langer dan normaal niet hebt gesproken en er iets specifieks is om te zeggen: nieuws dat diegene heeft gedeeld, ook uit de samenvatting op diens pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum die nog in de toekomst ligt, zoals een verhuizing volgende maand, wordt vlak na die datum opnieuw bekeken, samen met de nieuwste berichten. Er wordt één to-do gemaakt met de reden en een kort bericht, opgesteld op de plek waar je meestal met die persoon praat en in diens taal. Het bericht wordt alleen verstuurd als je dat zelf doet. Als er niets te zeggen is, wordt er geen to-do gemaakt.

Je krijgt hooguit twee herinneringen per week en één per persoon per maand, en geen herinnering voor iemand met wie je pas nog hebt gepraat. Met **Niet nodig** bij een herinnering wordt langer gewacht voordat je voor die persoon weer een herinnering krijgt. Elke keer duurt dat langer.

De routine stuurt nooit een melding en blijft persoonlijk. Hij wordt nooit gedeeld met een Werk-Fleet, is nooit gebaseerd op werk (wat er binnenkomt op je werkaccounts of een belofte of feit over werk) en stelt een bericht op in een gesprek buiten het werk als dat er is.

Met **Tweedehandsvondsten** wordt een zoekopdracht op een tweedehandssite gevolgd, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek op de site met de filters die je wilt, kopieer het adres van de resultaten en plak het na **Toevoegen**. Voeg desgewenst filters in je eigen woorden toe, zoals "onder 300, binnen 30 km, geen ‘voor onderdelen’". Elke zoekopdracht is een eigen routine, dus voeg hem opnieuw toe voor de volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. Eerst worden prijs, afstand en woorden die je hebt uitgesloten gecontroleerd, met gewone code.

Elke nieuwe advertentie die aan de voorwaarden voldoet, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving en beoordeelt de verkoper op basis van diens recensies, waardering en hoe oud het account is. De goede advertenties komen op één to-do, elk met een foto, titel, prijs en oordeel van één regel. Tik op een advertentie om die in de browser van The Machine te openen.

Zolang de to-do openstaat, worden nieuwe vondsten eraan toegevoegd. Het aantal loopt op en je krijgt opnieuw een melding, want goede deals zijn snel weg. Als je de to-do als gedaan markeert, begint de volgende vondst aan een nieuwe to-do. Een run zonder goede vondsten verandert niets.

De routine blijft zorgvuldig en goedkoop: per run wordt de zoekopdracht één keer gelezen, er worden hooguit 6 advertenties per run geopend met een pauze ertussen en er worden hooguit 40 advertenties per dag gecontroleerd voor al je zoekopdrachten samen. Elke controle bestaat uit één korte vraag aan je AI met één foto. Tijdens de eerste run worden de nieuwste advertenties gecontroleerd en de rest als gezien gemarkeerd. Latere runs tonen dus alleen nieuwe advertenties.

Als de site je vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat op een to-do, met **Openen** om de pagina in de browser van The Machine te bekijken. Log daar zelf in of voltooi zelf de controle. De volgende run leest de pagina opnieuw. The Machine logt nooit voor je in en lost nooit een controle voor je op. Hij neemt nooit contact op met een verkoper, biedt nooit ergens op en koopt nooit iets.

Met **Zoekopdracht wijzigen** op de routinekaart stel je een nieuw adres of nieuwe filters in. Met **Wanneer wijzigen** stel je een ander schema in, zoals "elke 6 uur".

Met **Nabestellingen** worden orderbevestigingen van webwinkels in je mail gelezen. De routine merkt op welke dingen je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je waarschijnlijk weer iets nodig hebt, wordt er een to-do gemaakt met het product, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht. Met **Openen in de winkel** ga je naar de productpagina om het zelf te kopen. Er wordt niets voor je gekocht.

Er zijn minstens drie bestellingen van hetzelfde product met een regelmatig interval nodig. Daarom wordt er geen to-do gemaakt voor een eenmalige aankoop of een ongewoon lange pauze. De routine leest voorlopig alleen winkels die op Shopify draaien. Je AI leest per run alleen nieuwe ordermails van die winkels, met één korte vraag. Deze to-do's sturen nooit een melding. Als je het product opnieuw bestelt, wordt de openstaande to-do gesloten.

Zolang een routinesjabloon de woorden van het sjabloon gebruikt, draait het op eigen code, zonder je AI-abonnement. (Spam opruimen toont eerst met code nieuwe mails van onbekende afzenders en stelt je AI alleen één korte vraag als dat nodig is. Contact houden vraagt alleen naar de een of twee mensen die de routine heeft geselecteerd.) Als je de naam wijzigt, blijft dat zo. Zodra je de woorden wijzigt, draait de routine net als elke andere routine op basis van jouw woorden.

Nieuwsbrieven opruimen en Spam opruimen leveren nog steeds dezelfde to-do op, met een keuze voor elke mail. Een aangepaste Verjaardagen-routine geeft het resultaat en hooguit één concept, geen aparte to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** zet je de oorspronkelijke woorden terug.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Bij elk resultaat staat **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een run die eindigt zonder resultaat geldt als mislukt, nooit als voltooid.

Routines lezen alleen: je berichten, webpagina's, GitHub en websites zoals X in de browser. Ze versturen, beantwoorden of plaatsen niets en veranderen niets. Ze openen pagina's die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende websites. Ze openen nooit een adres dat is verzonnen om inhoud uit wat ze lezen mee te sturen. Alleen een sjabloon verandert mail en alleen wat je bevestigt op de bijbehorende to-do.

Als een routine als laatste stap iets moet plaatsen of versturen, voert hij alles uit tot die stap en toont hij het concept, bijvoorbeeld **Zou plaatsen op X:**. Na een echte run krijg je het als to-do om goed te keuren. Bij een testrun wordt het alleen getoond.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. Op de knop staat de stap, bijvoorbeeld **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waarop je dat zelf kunt doen.

De to-do komt eerst in het gebied van het account waarmee het resultaat wordt verstuurd, bijvoorbeeld Werk voor het X-account van je bedrijf. Er wordt dus nooit gevraagd om de to-do te verplaatsen.

Een run kan de [skills](skills.md) volgen die aanstaan. Welke skills worden gekozen, hangt af van wat de routine doet. Alleen skills die passen, worden volledig gelezen. Ze worden bij **Gebruikt:** vermeld in het resultaat. Een skill zorgt er nooit voor dat een routine iets verstuurt of verandert.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte voorvertoning. Met **Meer tonen** of door erop te tikken, open je het hele resultaat.

Elke run kent het vorige resultaat en kan aangeven wat er sindsdien is veranderd.

Na een geslaagde run kan je Machine zelf een recept maken voor leeswerk dat elke keer hetzelfde is, zoals welke mails of GitHub-wijzigingen hij moet bekijken. Bij volgende runs worden die eerst met gewone code gelezen. De AI selecteert dan alleen wat belangrijk is en schrijft het op, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de run zelfstandig verder en lost hij het probleem op. Het recept staat onder **Geavanceerd: scriptstappen** in het menu ⋯.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste runs niet opgestapeld. Alleen de nieuwste wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als er weinig gebruik over is in je AI-abonnement, net als alle achtergrondtaken. Met **Nu uitvoeren** start je de routine meteen. Zodra het resultaat klaar is, staat het op de kaart.

## Wijzigen of stoppen

Deze opties staan in het menu ⋯ van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Het uitvoermoment en de eerdere resultaten blijven hetzelfde. Met **Wanneer wijzigen** stel je in je eigen woorden een nieuw schema in, zoals "elke doordeweekse dag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** voer je de nieuwe woorden één keer uit en zie je daar het resultaat. De routine blijft ongewijzigd totdat je **Opslaan** kiest.

Met **Pauzeren** stop je de runs totdat je op de kaart **Hervatten** kiest. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Gemiste runs tijdens de pauze worden niet alsnog uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om er een toe te voegen.

Als je bij de to-do van een routine **Wijzigingen vragen** kiest of iets in de chat van de routine schrijft, en je opmerking voor elke run bedoeld is, zoals "gebruik nooit emoji", biedt de to-do **Ook de routine aanpassen** aan. Die optie staat op de to-do en in de chat onder het antwoord. Je ziet wat er in de woorden van de routine verandert. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** blijft alles hetzelfde. Bij een aanpassing die alleen voor dat concept bedoeld is, wordt deze optie niet aangeboden.

## Geavanceerd: scriptstappen

Je hebt geen script nodig. Beschrijf in je eigen woorden wat een routine moet doen en je Machine bedenkt de rest.

Voor ervaren gebruikers kan een routine ook eigen opdrachten uitvoeren op je Machine. Kies daarvoor in het menu ⋯ **Geavanceerd: scriptstappen**. **Bewerken** toont de stappen alleen als de routine er al heeft. Met **Gegevens ophalen** wordt eerst een opdracht uitgevoerd, in de map van die opdracht (of je thuismap als die leeg is), gedurende maximaal het ingestelde aantal seconden. De uitvoer wordt aan de run gegeven om mee te werken. Als er geen woorden zijn opgegeven, wordt de uitvoer het resultaat.

Met **Controle** krijgt de opdracht na de run het resultaat als invoer. Als de opdracht met een fout eindigt, toont de run **Lukte niet** met de foutmelding. Als een opdracht voor Gegevens ophalen mislukt, wordt dat op dezelfde manier getoond.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: geen pipes of variabelen. Scriptstappen zijn van jou en worden alleen ingesteld op je dashboard. Bij een testrun en **Probeer het** wordt Gegevens ophalen ook uitgevoerd en krijg je daarvan een melding. Er wordt nog steeds niets verstuurd of bewaard. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Vanuit je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine die (hij verandert ze nooit) en biedt hij geschikte taken aan als routines onder **Voorgesteld**. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je Machine neemt je aanpassingen aan de taak over en laat weg wat de taak heeft verstuurd of geplaatst. Als een taak een script uitvoerde of las wat een scripttaak had verzameld, wordt dat meegenomen als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt die taak nooit meer aangeboden. Een taak die je ergens aan herinnerde, wordt in To-do's aangeboden als terugkerende to-do.

Voordat je een suggestie toevoegt, kun je die via **Bewerken** en **Wanneer wijzigen** in het menu ⋯ aanpassen, net als elke routine. Met **Opnieuw uitvoeren** voer je de taak meteen opnieuw uit met de huidige woorden, zodat je nieuwere resultaten kunt bekijken, bijvoorbeeld na een rustig weekend. De taak leest alleen, wordt één keer per tik uitgevoerd en het nieuwe resultaat vervangt het oude.

Er kunnen maximaal drie suggesties tegelijk klaarstaan. Na een week met geslaagde runs vraagt de routine **De oude OpenClaw-taak uitzetten?** Hij wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem in OpenClaw weer aanzetten. Met **Houden** blijven beide taken actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je regelmatig doet en biedt het als routine aan onder **Voorgesteld**, ook zonder OpenClaw. Hij let op:

- dezelfde opdracht die je drie keer of vaker achter elkaar geeft, zoals "geef een overzicht van de openstaande supporttickets" elke maandag;
- een mail die je regelmatig verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en updateberichten die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je één voor één naar dezelfde persoon doorstuurt, zoals mails van school en de club naar je partner. Een wekelijks overzicht bespaart je het doorsturen;
- hetzelfde verzoek dat je regelmatig beantwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Bij elke suggestie staat wat de routine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 mails in 3 weken naar Sam doorgestuurd". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk bijvoorbeeld aan een samenvatting voor je team, een briefing voor een wekelijkse meeting, een overzicht van support of ontwikkeling, inzicht in je cijfers of een overzicht van de nieuwsbrieven die je krijgt.

De routine doet alleen suggesties die specifiek voor jou zijn en duidelijk nuttig zijn. Een nieuwsoverzicht bevat bijvoorbeeld alleen je eigen nieuwsbrieven, nooit algemeen nieuws. Als niets past, krijg je geen suggestie.

Je Machine kijkt hooguit één keer per dag en toont maximaal één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt de suggestie niet opnieuw getoond. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en Persoonlijk gescheiden blijven. Alles blijft op je Machine. Een to-do die je regelmatig afsluit, wordt aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelfstandig uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "de huur betalen op de eerste" en een routine voor "vertel me elke vrijdag welke deals zijn stilgevallen".
