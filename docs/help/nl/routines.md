---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en op vaste momenten doet, zoals elke maandag een overzicht van je openstaande deals. Je Machine leest alleen.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: e2ba7f2d13f62b18
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer, bijvoorbeeld: "elke maandag om 9 uur, geef een overzicht van mijn openstaande deals" of "elke doordeweekse ochtend, zet de e-mails op een rij waarop ik nog moet antwoorden". Tik daarna op **Toevoegen**.

Zonder opgegeven tijd wordt de routine om 8.00 uur uitgevoerd. De tijd is gebaseerd op de klok van je Machine. De eerste keer dat de routine wordt uitgevoerd, krijgt die een korte naam.

Met **Toevoegen** wordt eerst een testrun uitgevoerd, zodat je ziet wat de routine oplevert voordat je die bewaart. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** wordt de routine daarna volgens het schema uitgevoerd. Met **Wijzigen** probeer je andere woorden of een nieuwe naam. Met **Annuleren** verwijder je de routine.

## Sjablonen

Onderaan Routines kun je onder **Sjablonen** met **Toevoegen** een kant-en-klare routine aanzetten. Die wordt meteen één keer uitgevoerd en daarna elke ochtend om 7.30 uur. Spam opruimen gebeurt elk uur, Tweedehandsvondsten elke 3 uur en Abonnementen en proefperiodes één keer per maand. Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** wijzig je die woorden of de naam.

Als je veel nieuwsbrieven ontvangt en Nieuwsbrieven opruimen uitstaat, verschijnt er boven je to-do's een regel met het aantal nieuwsbrieven en wat de routine ermee zou doen. Dat gebeurt bij 25 of meer nieuwsbrieven per week, van minstens 5 afzenders. Je kunt kiezen voor **Aanzetten** of **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als je in een week minstens 5 e-mails handmatig naar spam hebt verplaatst. Met **Aanzetten** wordt de routine toegevoegd, net als met **Toevoegen**. Als je op **Nee, bedankt** tikt, wordt de routine niet opnieuw aangeboden. Ook een sjabloon dat je eerder had, wordt niet opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** wordt er per gebied, werk en persoonlijk, één to-do gemaakt met de nieuwsbrieven van de afgelopen dag. Je kunt voor elke nieuwsbrief kiezen uit **Houden** of **Afmelden**. Afmelden gaat via de eenkliklink van de mailinglijst of, als versturen is ingeschakeld, via een afmeldmail vanaf jouw adres. Anders meldt The Machine je af op de pagina van de mailinglijst in zijn eigen browser. Als je daar moet inloggen, een captcha moet invullen of keuzes moet maken, doe je dat zelf. In de regel staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do's van een mailinglijst, maar de e-mails wel houden? Zeg dan in de chat van een e-mail van die lijst: "Van deze lijst hoeft niets een to-do te worden."

Bonnetjes, bestellingen en betalingsmeldingen worden overgeslagen. E-mails die via een groepsadres binnenkomen, zoals een Google Group, worden vermeld onder de naam van de afzender. Je wordt nooit afgemeld voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er **Zelf afmelden** in de regel.

Met **Spam opruimen** wordt er per gebied één to-do gemaakt met e-mails van onbekende afzenders die op spam lijken. Je kunt voor elke e-mail kiezen uit **Spam** of **Geen spam**. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert e-mails als spam. De routine controleert elk uur, dus spam staat er meestal al voordat je eraan toekomt. Nieuwe spam wordt aan dezelfde to-do toegevoegd zolang die openstaat.

Gmail dat alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan geen e-mails naar spam verplaatsen. Daar geeft **Spam** een link om de e-mail in Gmail te markeren. The Machine onthoudt de afzender dan als spam. Als er geen e-mailaccount is gekoppeld, staat er **Mail koppelen** in plaats van **Toevoegen**.

Onbekend betekent dat je de afzender nooit hebt gemaild. Een "Re:" telt alleen als gesprek in een e-mailthread waarin je zelf hebt geschreven. Als je opnieuw e-mail ontvangt van een afzender die je als spam hebt gemarkeerd, in de to-do of in je mailbox, staat die in de volgende to-do met het label **Eerder als spam gemarkeerd**. E-mails die je zelf naar spam hebt verplaatst, helpen de routine ook om vergelijkbare e-mails te herkennen.

Er verandert niets totdat je dit in de to-do bevestigt. Tik op een afzender om de e-mail eerst te lezen. De e-mail blijft ongelezen en er verandert niets. In Spam opruimen worden afbeeldingen van internet niet geladen, zodat de afzender niet kan zien dat de e-mail is geopend. Afzenders waarover je al een keuze hebt gemaakt, worden niet opnieuw voorgelegd. Op een dag zonder nieuwsbrieven of spam wordt er geen to-do gemaakt. Deze to-do's sturen nooit een melding.

Zodra je voor elke afzender een keuze hebt gemaakt, staat er in de to-do dat die is afgerond en verschijnt **Als gedaan markeren**.

Met **Dagelijks overzicht** worden één keer per dag de paar nieuwsbriefartikelen uitgekozen die je tijd waard zijn. Ze staan samen in één to-do. Bij elk artikel staat in één regel waarom het voor je relevant is. Tik erop om de e-mail te lezen of gebruik **Openen in je mail**. Alleen nieuwsbrieven worden meegenomen, nooit e-mails van mensen, ontvangstbewijzen of afzenders waarvoor je je hebt afgemeld. Ook e-mails die je al hebt gelezen worden overgeslagen. Als niets opvalt, wordt er geen to-do gemaakt.

De routine leert waar je in geïnteresseerd bent aan de hand van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk artikel. De gekozen onderwerpen staan op de kaart van de routine, onder **Meer over** en **Minder over**. Tik op × om een onderwerp te verwijderen of voeg er zelf een toe. Gestippelde onderwerpen zijn door de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht. Er wordt nooit een melding verstuurd.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt die je AI er één korte vraag over, met een dagelijkse limiet, zodat het goedkoop blijft. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden van de routine wijzigt, wordt die net als elke andere routine uitgevoerd op basis van jouw tekst.

Met **Verjaardagen** wordt er een to-do gemaakt voor elk contact met wie je goed bevriend bent en die vandaag jarig is. Het gaat om mensen met wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elke to-do staat een korte felicitatie als concept, op de plek waar je meestal met die persoon praat, zoals in hun WhatsApp-chat of jullie e-mailthread, en in hun taal. De felicitatie wordt pas verstuurd als jij die verstuurt. Op een dag zonder verjaardagen wordt er geen to-do gemaakt.

Verjaardagen komen uit je agenda's: verjaardagsevenementen en de verjaardagsagenda van Google, die elke ochtend wordt gelezen, ook als die niet is gesynchroniseerd, en de verjaardagsagenda van Outlook. Ze komen ook uit je Google-contacten op een zelfgehoste Machine en uit een datumveld met de naam Birthday bij een persoon in de Graph. Als nergens een verjaardag staat, vermeldt het resultaat **Nog geen verjaardagsgegevens** en staat er hoe je die kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen aanstaat, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de namen en verjaardagen van je vrienden. Je ziet hoeveel verjaardagen zijn gevonden en wie er op basis van voor- en achternaam overeenkomt met mensen in je Graph. Als meerdere mensen dezelfde naam hebben, wordt die naam overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard, op de pagina van elke persoon: de verjaardag en, als iemand nog geen foto heeft, de profielfoto van Facebook. Een verjaardag of foto die je daar instelt, blijft staan. Een foto die iemand al heeft, wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De pagina wordt niet vanzelf opnieuw gelezen. Daarvoor tik je op **Opnieuw importeren** in de to-do. In de browser moet je zijn ingelogd bij Facebook. Zo niet, tik dan op **Inloggen bij Facebook** in de to-do en log daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die nog niet in je Graph staan, worden geteld en er worden een paar namen getoond. Met **... als persoonlijke contacten toevoegen** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Namen die iemand in je Graph al heeft, en namen van mensen die je permanent hebt verwijderd, worden overgeslagen. Herinneringen voor verjaardagen krijg je alleen voor mensen met wie je schrijft.

Met **Ongedaan maken** in de to-do verwijder je precies deze mensen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

Met **Abonnementen en proefperiodes** worden je ontvangstbewijzen, facturen en verlengingsmeldingen één keer per maand gelezen. Je abonnementen komen in één to-do te staan, met de kosten, de volgende afschrijfdatum en een melding als een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies **Houden** of **Opzeggen** voor elk abonnement. Over iets wat je houdt, wordt niet opnieuw gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzegpagina of een concept waarin je om opzegging vraagt. Dat wordt pas verstuurd als jij het verstuurt. Tussen de maandelijkse runs controleert de routine elke dag of een proefperiode of verlenging binnen 7 dagen wordt afgeschreven. In dat geval wordt er een to-do gemaakt.

Wil je dat het abonnement op de website wordt aangepast, bijvoorbeeld naar een gratis abonnement? Vraag dat dan in de chat van de to-do. Met je verzoek geef je toestemming. The Machine doet het in zijn browser. Alles wat verder gaat dan wat je hebt gevraagd, wacht op jouw bevestiging. Zie [Doe het](do-it.md).

Met **Contact houden** krijg je af en toe een herinnering om contact op te nemen met iemand die je na aan het hart ligt, maar alleen als daar een goede reden voor is. Kies op de kaart van de routine uit een korte lijst met mensen met wie je zelf, in beide richtingen, al maanden contact hebt. Tik op × om iemand te verwijderen.

Je krijgt alleen een herinnering als je veel langer dan normaal geen contact hebt gehad en er iets concreets is om over te praten: nieuws dat die persoon heeft gedeeld, ook uit de samenvatting op de pagina van die persoon, een belofte die nog openstaat of een bericht waarop je nooit hebt gereageerd.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt vlak na die datum opnieuw bekeken, samen met de nieuwste berichten. Er wordt één to-do gemaakt met de reden en een kort bericht als concept, op de plek waar je meestal met die persoon praat en in diens taal. Het bericht wordt pas verstuurd als jij het verstuurt. Als er niets te melden is, wordt er geen to-do gemaakt.

Er worden hoogstens twee herinneringen per week verstuurd en hoogstens één per persoon per maand. Iemand met wie je onlangs hebt gepraat, krijgt geen herinnering. Met **Niet nodig** bij een herinnering wacht de routine langer voordat die je weer aan die persoon herinnert. Elke keer wordt die wachttijd langer.

De routine verstuurt nooit meldingen en blijft persoonlijk. Die wordt nooit gedeeld met een Werk-Fleet, is nooit gebaseerd op werk, zoals wat binnenkwam op je werkaccounts of een belofte of feit over werk, en maakt waar mogelijk een concept in een gesprek buiten het werk.

Met **Tweedehandsvondsten** houdt de routine een zoekopdracht op een tweedehandssite in de gaten, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Als je wilt, kun je filters in je eigen woorden toevoegen, zoals "onder 300, binnen 30 km, geen 'voor onderdelen'". Elke zoekopdracht is een eigen routine, dus voeg de routine opnieuw toe voor een volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt naar advertenties die nog niet zijn bekeken. Prijs, afstand en woorden die je wilt uitsluiten, worden eerst gecontroleerd met eenvoudige code.

Elke nieuwe advertentie die aan de filters voldoet, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving en de verkoper op basis van beoordelingen, score en accountleeftijd. De goede advertenties komen in één to-do, elk met een foto, titel, prijs en oordeel van één regel. Tik op een advertentie om die te openen in de browser van The Machine.

Zolang de to-do openstaat, komen nieuwe vondsten bovenaan te staan, loopt het aantal op en krijg je opnieuw een melding. Goede deals zijn namelijk snel weg. Markeer de to-do als gedaan om de volgende vondst in een nieuwe to-do te zetten. Een run zonder goede vondsten verandert niets.

De routine blijft beleefd en goedkoop: per run wordt de zoekopdracht één keer gelezen en worden hoogstens 6 advertenties geopend, met een pauze ertussen. Per dag worden over al je zoekopdrachten samen hoogstens 40 advertenties gecontroleerd. Voor elke controle wordt je AI één korte vraag gesteld met één foto. De eerste run controleert de nieuwste paar advertenties en markeert de rest als bekeken, zodat latere runs alleen nieuwe advertenties opleveren.

Als de site vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat in een to-do met **Openen** om de pagina te bekijken in de browser van The Machine. Log daar zelf in of voltooi de controle. Bij de volgende run wordt de pagina opnieuw gelezen. The Machine logt nooit voor je in, lost nooit een controle voor je op en neemt nooit contact op met een verkoper, biedt nooit op een artikel en koopt nooit iets.

Met **Zoekopdracht wijzigen** op de kaart van de routine wijzig je het adres of de filters. Met **Wanneer wijzigen** stel je een ander schema in, zoals "elke 6 uur".

Met **Nabestellingen** worden orderbevestigingen van webwinkels in je mail gelezen. De routine merkt op welke artikelen je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Wanneer je waarschijnlijk weer iets nodig hebt, wordt er een to-do gemaakt met het artikel, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht. Met **Openen in de winkel** ga je naar de pagina van het artikel om het zelf te kopen. Er wordt niets voor je gekocht.

De routine heeft minstens drie bestellingen van hetzelfde artikel met regelmatige tussenpozen nodig. Een eenmalige aankoop of een ongewoon lange tussenpoos leidt dus niet tot een to-do. Voorlopig leest de routine alleen winkels die Shopify gebruiken. Je AI leest alleen nieuwe bestelmail van die winkels, met één korte vraag per run. Deze to-do's sturen nooit een melding. Als je het artikel opnieuw bestelt, wordt de openstaande to-do gesloten.

Zolang de routine van een sjabloon de woorden van het sjabloon behoudt, wordt die uitgevoerd met eigen code, zonder je AI-abonnement. Spam opruimen toont bijvoorbeeld eerst met code nieuwe e-mails van onbekende afzenders en stelt je AI alleen één korte vraag als er zulke e-mails zijn. Contact houden vraagt alleen naar de een of twee mensen die de routine heeft gekozen. Een nieuwe naam verandert daar niets aan. Zodra je de woorden wijzigt, wordt de routine net als elke andere routine uitgevoerd op basis van jouw tekst.

Nieuwsbrieven opruimen en Spam opruimen leveren nog steeds dezelfde to-do op, met een keuze voor elke e-mail. Een aangepaste routine voor Verjaardagen toont het resultaat en hoogstens één concept, niet één to-do per persoon. Kies **Terug naar het sjabloon** onder **Bewerken** om de oorspronkelijke woorden terug te zetten.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat nodig is, zoals je berichten, meetings en de Graph, en zet het resultaat op de pagina Routines. Elk resultaat heeft de status **Klaargezet**, **Niets nieuws** met een toelichting of **Lukte niet** met een toelichting. Een run die eindigt zonder resultaat telt als mislukt, nooit als voltooid.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen, beantwoorden of plaatsen niets en veranderen niets. Ze openen pagina's die ze vonden in wat ze lazen of in een zoekopdracht, gewone webadressen en bekende sites. Ze openen nooit een adres dat speciaal is gemaakt om gelezen inhoud mee te sturen. Alleen een sjabloon kan mail aanpassen, en alleen wat je bevestigt in de bijbehorende to-do.

Als een routine als laatste stap iets moet plaatsen of versturen, voert die alle stappen tot dat punt uit en toont het concept, bijvoorbeeld **Zou plaatsen op X:**. Na een echte run krijg je het resultaat als to-do om goed te keuren. Bij een testrun wordt het alleen getoond.

De naam geeft aan waar de routine over gaat en waar die iets plaatst. Met **Van je routine** eronder open je de routine. De knop noemt de stap, zoals **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop de pagina waarop je dat zelf kunt doen.

De to-do komt terecht in het gebied van het account waarmee het bericht wordt verstuurd, zoals Werk voor het X-account van je bedrijf. Je hoeft de to-do dus nooit te verplaatsen.

Een run kan gebruikmaken van je ingeschakelde [skills](skills.md), op basis van wat de routine doet. Alleen passende skills worden helemaal gelezen. De gebruikte skills staan bij **Gebruikt:**. Een skill zorgt er nooit voor dat een routine iets verstuurt of verandert.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte voorbeeldweergave. Met **Meer tonen** of door erop te tikken, open je het hele resultaat.

Elke run kent het vorige resultaat en kan daardoor aangeven wat er sindsdien is veranderd.

Na een geslaagde run kan je Machine zelf een recept schrijven voor leeswerk dat elke keer hetzelfde is, zoals welke e-mails of GitHub-wijzigingen moeten worden bekeken. Bij volgende runs wordt dat leeswerk eerst uitgevoerd met eenvoudige code. De AI kiest daarna alleen wat relevant is en schrijft het resultaat. Zo zijn er minder tokens nodig. Een recept leest alleen. Als het niet meer werkt, voert de run het leeswerk zelf uit en wordt het recept aangepast. Het recept staat onder **Geavanceerd: scriptstappen** in het ⋯-menu.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste runs niet opgestapeld. Alleen de nieuwste run wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als er weinig gebruik over is in je AI-abonnement, net als al het werk op de achtergrond. Met **Nu uitvoeren** start je de routine meteen. Het resultaat verschijnt op de kaart zodra het klaar is.

## Wijzigen of stoppen

Deze opties staan in het ⋯-menu van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. De planning en eerdere resultaten blijven behouden. Met **Wanneer wijzigen** stel je in je eigen woorden een nieuw schema in, zoals "elke doordeweekse dag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc of buiten het venster klikken om te annuleren.

Met **Probeer het** onder **Bewerken** voer je de nieuwe tekst één keer uit en zie je daar het resultaat. De routine blijft ongewijzigd totdat je op **Opslaan** tikt.

Met **Pauzeren** stop je de runs totdat je op de kaart op **Hervatten** tikt. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Runs die tijdens de pauze zijn gemist, worden daarna niet alsnog uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Er passen maximaal 20 routines in, inclusief gepauzeerde routines. Stop een routine om er nog een toe te voegen.

Als je bij de to-do van een routine **Wijzigingen vragen** gebruikt of iets in de chat van de routine schrijft, en je opmerking bedoeld is voor elke run, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Die optie staat op de to-do en in de chat onder het antwoord. Je ziet wat er verandert in de tekst van de routine. De routine verandert pas als je op **Aanpassen** tikt. Met **Zo laten** blijft alles hetzelfde. Als je alleen het concept wilt aanpassen, wordt de optie niet aangeboden.

## Geavanceerd: scriptstappen

Je hebt geen script nodig. Beschrijf in je eigen woorden wat een routine moet doen, dan bedenkt je Machine de rest.

Voor gevorderde gebruikers kan een routine ook eigen opdrachten uitvoeren op je Machine. Kies daarvoor in het ⋯-menu **Geavanceerd: scriptstappen**. **Bewerken** toont de scriptstappen alleen als een routine er al heeft. Met **Gegevens ophalen** voer je eerst een opdracht uit in de map van die opdracht, of in je thuismap als er geen map is opgegeven. De opdracht wordt maximaal het ingestelde aantal seconden uitgevoerd. Alles wat de opdracht weergeeft, wordt aan de run doorgegeven. Als er geen tekst is opgegeven, vormt die uitvoer het resultaat.

Met **Controle** wordt het resultaat na de run als invoer gecontroleerd. Als de opdracht met een fout stopt, toont de run **Lukte niet** met de melding van de controle. Als een opdracht voor Gegevens ophalen mislukt, wordt dat op dezelfde manier getoond.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd. Piping en variabelen zijn niet mogelijk. De scriptstappen zijn van jou en zijn alleen ingesteld op je dashboard. Een testrun en **Probeer het** voeren ook Gegevens ophalen uit en vermelden dat. Ze versturen of bewaren nog steeds niets. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Van je OpenClaw-taken

Als je eerder geplande taken hebt gemaakt in OpenClaw, leest je Machine die in. Hij verandert ze nooit en biedt taken die geschikt zijn als routine aan onder **Voorgesteld**. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je Machine bewaart je aanpassingen aan de taak en laat weg wat die heeft verstuurd of geplaatst. Een taak die een script uitvoerde of las wat een scripttaak had verzameld, neemt dat mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er nooit meer naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, wordt op To-do's aangeboden als een terugkerende to-do.

Voordat je een suggestie toevoegt, kun je die in het ⋯-menu aanpassen met **Bewerken** en **Wanneer wijzigen**, net als elke andere routine. Met **Opnieuw uitvoeren** voer je de taak nu opnieuw uit met de huidige tekst, zodat je nieuwere resultaten ziet, bijvoorbeeld na een rustig weekend. De taak leest alleen, wordt één keer per tik uitgevoerd en het nieuwe resultaat vervangt het oude.

Er staan hoogstens drie suggesties tegelijk klaar. Na een week met geslaagde runs vraagt de routine **De oude OpenClaw-taak uitzetten?** De taak wordt pas uitgezet als je op **Uitzetten** tikt. Je kunt die weer aanzetten in OpenClaw. Met **Houden** blijven beide taken actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je regelmatig doet en biedt dat aan als routine onder **Voorgesteld**, ook zonder OpenClaw. Je Machine let op:

- dezelfde opdracht die je drie keer of vaker achter elkaar geeft, zoals "geef elke maandag een overzicht van de openstaande supporttickets";
- een e-mail die je regelmatig verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en update-e-mails die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- e-mails die je één voor één naar dezelfde persoon doorstuurt, zoals e-mails van school en een club naar je partner. Een wekelijks overzicht voor die persoon bespaart je het doorsturen;
- hetzelfde verzoek waarop je regelmatig antwoord geeft, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Bij elke suggestie staat wat de routine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 e-mails in 3 weken doorgestuurd naar Sam". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk bijvoorbeeld aan een samenvatting voor je team, een briefing voor een wekelijkse call, een overzicht van support of ontwikkeling, een blik op je cijfers of een overzicht van de nieuwsbrieven die je ontvangt.

Je Machine doet alleen suggesties die specifiek voor jou zijn en duidelijk nuttig zijn. Een nieuwsoverzicht bevat bijvoorbeeld alleen je eigen nieuwsbrieven, nooit algemene nieuwtjes. Als niets geschikt is, krijg je geen suggestie.

Je Machine controleert dit hoogstens één keer per dag en geeft hoogstens één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw getoond. Doorgestuurde e-mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en Persoonlijk gescheiden blijven. Alles blijft op je Machine. Een to-do die je regelmatig sluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelfstandig uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "huur betalen op de eerste van de maand" en een routine voor "vertel me elke vrijdag welke deals stil zijn komen te liggen".
