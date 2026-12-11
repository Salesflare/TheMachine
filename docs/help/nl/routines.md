---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig op vaste momenten doet, zoals elke maandag een overzicht van je open deals. Je Machine leest alleen.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: 0b6363b7a7bc21a5
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur mijn open deals samenvatten" of "elke werkdag ’s ochtends een lijst maken van de mails waarop ik nog moet antwoorden". Kies daarna **Toevoegen**.

Zonder tijdstip wordt de routine om 8:00 uitgevoerd. De tijd op je Machine bepaalt het tijdstip. Na de eerste keer krijgt de routine een korte naam.

Met **Toevoegen** wordt eerst een testrun uitgevoerd, zodat je ziet wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Daarna laat **Toevoegen** de routine volgens het schema draaien, probeert **Wijzigen** andere bewoordingen of een nieuwe naam en verwijdert **Annuleren** de routine.

## Sjablonen

Onder **Sjablonen** onderaan bij Routines zet **Toevoegen** een kant-en-klare routine aan. Hij wordt meteen één keer uitgevoerd en daarna elke ochtend om 7:30. Spam opruimen wordt elk uur uitgevoerd, Tweedehandsvondsten elke 3 uur en Abonnementen en proefperiodes één keer per maand. Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** pas je de woorden of de naam aan.

Als je veel nieuwsbrieven ontvangt en Nieuwsbrieven opruimen uitstaat (25 of meer per week van minstens 5 afzenders), verschijnt er boven je to-do's een regel met het aantal nieuwsbrieven en wat de routine ermee zou doen. Je kunt kiezen voor **Aanzetten** of **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als er in een week 5 of meer mails handmatig naar spam zijn verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen** hier. Als je **Nee, bedankt** kiest, wordt de routine niet opnieuw aangeboden. Een sjabloon dat je eerder had, wordt nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** wordt er per gebied, werk en privé, één to-do gemaakt met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je kiezen voor **Houden** of **Afmelden**. Bij afmelden gebruikt de routine de eenklikslink van de mailinglijst of, als versturen is ingeschakeld, stuurt hij vanaf jouw adres een afmeldmail. Anders meldt The Machine je af op de pagina van de mailinglijst, in zijn eigen browser. Als je daar moet inloggen, een captcha moet invullen of keuzes moet maken, moet je dat zelf doen. Bij de regel staat waarom, met de optie **Afmeldpagina openen**.

Wil je alleen geen to-do's meer ontvangen van een mailinglijst, maar wel de mails blijven krijgen? Typ dan "Van deze lijst hoeft niets een to-do te worden" in de chat van een van die mails.

Ontvangstbewijzen, bestellingen en betalingsmeldingen worden overgeslagen. Mail via een groepsadres, zoals een Google Group, staat onder de naam van de afzender. Je wordt nooit afgemeld voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat bij de regel **Zelf afmelden**.

Met **Spam opruimen** wordt er per gebied één to-do gemaakt met mails van onbekende afzenders die op spam lijken. Bij elke mail kun je kiezen voor **Spam** of **Geen spam**. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert de mail als spam. De routine controleert elk uur, dus spam staat er meestal al voordat je eraan toekomt. Nieuwe spam wordt toegevoegd aan dezelfde to-do zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de routine geen mail naar spam verplaatsen. In dat geval geeft **Spam** een link waarmee je de mail in Gmail als spam kunt markeren. The Machine onthoudt de afzender als spam. Als er geen mailaccount is gekoppeld, staat **Mail koppelen** in het sjabloon in plaats van **Toevoegen**.

Onbekend betekent dat je die persoon nooit hebt gemaild. Een onderwerp met “Re:” telt alleen als gesprek als je zelf in de thread hebt geschreven. Mail via een groepsadres, zoals een Google Group, telt mee onder de naam van de afzender, nooit onder die van de groep.

Voor een afzender waarvoor je **Geen spam** hebt gekozen, wordt het niet nog eens gevraagd in die mailbox. Als een afzender die je als spam hebt gemarkeerd, op de to-do of in je mailbox, opnieuw in die mailbox terechtkomt, staat de mail in de volgende to-do met de melding **Eerder als spam gemarkeerd**. **Spam** is dan al geselecteerd. Met één tik bevestig je de keuze.

**Spam** verplaatst alleen die mail, nooit de rest van het gesprek. Mail via een groep of mailinglijst wordt elke keer opnieuw beoordeeld. Mails die je zelf naar spam hebt verplaatst, helpen de routine ook vergelijkbare mails te herkennen.

Er verandert niets totdat je je keuze op de to-do bevestigt of ja zegt in [Praten](talk-live.md). Tik op een afzender om de mail eerst te lezen. De mail blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen laden. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat je de mail hebt geopend.

Er wordt niet opnieuw gevraagd naar afzenders waarover je al hebt beslist. Op een dag zonder nieuwsbrieven of spam wordt geen to-do gemaakt. Deze to-do's sturen nooit een melding.

Zodra je voor alle afzenders een keuze hebt gemaakt, staat er op de to-do dat hij klaar is en verschijnt **Als gedaan markeren**.

Met **Dagelijks overzicht** selecteert de routine één keer per dag de paar onderdelen uit nieuwsbrieven die je tijd waard zijn, in één to-do. Bij elk onderdeel staat in één regel waarom het relevant voor je is. Tik erop om de mail te lezen of kies **Openen in je mail**. Alleen nieuwsbrieven: nooit mails van mensen, ontvangstbewijzen of afzenders waarvoor je je hebt afgemeld, en nooit iets wat je al hebt gelezen. Als niets eruit springt, wordt er geen to-do gemaakt.

De routine leert waar je om geeft aan de hand van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk geselecteerd onderdeel. De onderwerpen waarop de routine let, staan op de kaart onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg er zelf een toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht. Er wordt nooit een melding verstuurd.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI één korte vraag over die nieuwsbrieven, met een dagelijks maximum om de kosten laag te houden. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden aanpast, wordt de routine uitgevoerd zoals elke andere routine, op basis van jouw woorden.

Met **Verjaardagen** wordt er voor elk contact met wie je veel contact hebt en die vandaag jarig is een to-do gemaakt. Het gaat om mensen aan wie je zelf schrijft, zoals vrienden, familie en mensen met wie je regelmatig contact hebt. Bij elke to-do staat een korte felicitatie, opgesteld in de plek waar je meestal met die persoon praat, zoals hun WhatsApp-chat of je e-mailthread, en in hun taal. De felicitatie wordt pas verstuurd als jij dat doet. Op een dag zonder verjaardagen wordt er geen to-do gemaakt.

Verjaardagen komen uit je agenda's: verjaardagsafspraken en de agenda Verjaardagen van Google, die elke ochtend wordt gelezen, ook als die niet is gesynchroniseerd, en de agenda Verjaardagen van Outlook. Ze komen ook uit je Google-contacten op een zelfgehoste Machine en uit een datumveld met de naam Birthday op een persoon in de Graph. Als er nog nergens verjaardagen zijn, staat in het resultaat **Nog geen verjaardagsgegevens** met uitleg over hoe je ze toevoegt.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen aanstaat, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt totdat alle maanden zijn geladen en leest de namen en verjaardagen van je vrienden. Je ziet hoeveel verjaardagen zijn gevonden en wie er op basis van voor- en achternaam overeenkomt met mensen in je Graph. Namen die bij meerdere mensen horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard op de pagina van elke persoon: de verjaardag en, voor iemand die nog geen foto heeft, de profielfoto van Facebook. Een verjaardag of foto die je daar zelf hebt ingesteld, blijft staan. Een bestaande foto wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

The Machine leest de pagina nooit vanzelf opnieuw. Daarvoor gebruik je **Opnieuw importeren** op de to-do. In de browser moet je zijn ingelogd bij Facebook. Zo niet, tik dan op de to-do op **Inloggen bij Facebook** en log daar in. Zodra je bent ingelogd, leest The Machine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niemand in je Graph heeft, worden geteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Namen die al bij iemand in je Graph horen, of die ooit bij iemand hoorden die je definitief hebt verwijderd, worden overgeslagen. Je krijgt alleen verjaardagsherinneringen voor mensen aan wie je schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die mensen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

**Abonnementen en proefperiodes** leest één keer per maand je ontvangstbewijzen, facturen en verlengingsmeldingen en zet je abonnementen bij elkaar in één to-do. Bij elk abonnement staat hoeveel het kost, wanneer de volgende afschrijving is en of een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden getoond. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies **Houden** of **Opzeggen** voor elk abonnement. Er wordt niet opnieuw gevraagd naar een abonnement dat je behoudt, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzegpagina of een concept waarin je om opzegging vraagt. Dat wordt pas verstuurd als jij dat doet. Tussen de maandelijkse controles door controleert de routine elke dag of een proefperiode of verlenging binnen 7 dagen wordt afgeschreven. Als dat zo is, maakt hij een to-do.

Wil je dat The Machine iets op de website doet, zoals overstappen naar een gratis abonnement? Vraag dat in de chat van de to-do. Je vraag geldt als toestemming: The Machine doet het in zijn browser. Alles wat verder gaat dan wat je hebt gevraagd, wacht op jouw bevestiging. Zie [Doe het](do-it.md).

Met **Contact houden** krijg je af en toe een herinnering om contact op te nemen met iemand die je na aan het hart ligt, maar alleen als daar een goede reden voor is. Kies op de kaart wie erbij hoort, uit een korte lijst van mensen met wie je zelf, over een langere periode en in beide richtingen, contact hebt. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je veel langer dan gewoonlijk geen contact hebt gehad en er iets specifieks is om over te praten: nieuws dat die persoon heeft gedeeld, ook uit de samenvatting op hun pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt vlak na die datum opnieuw bekeken, samen met de nieuwste berichten van die persoon. Er wordt één to-do gemaakt met de reden en een kort bericht, opgesteld in de plek waar je meestal met die persoon praat en in diens taal. Het bericht wordt pas verstuurd als jij dat doet. Als er niets te zeggen is, wordt er geen to-do gemaakt.

De routine verstuurt maximaal twee herinneringen per week en één per persoon per maand. Je krijgt geen herinnering voor iemand met wie je onlangs contact hebt gehad. Met **Niet nodig** wordt het langer uitgesteld voor die persoon, en elke keer daarna nog langer.

De routine verstuurt nooit een melding en blijft persoonlijk: hij wordt nooit gedeeld met een Werk-Fleet, is nooit gebaseerd op werk (wat je werkaccounts hebben ontvangen, of een belofte of feit over werk) en wordt opgesteld in een gesprek buiten het werk als je dat hebt.

**Tweedehandsvondsten** volgt een zoekopdracht op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek op de site met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt zelf filters in gewone woorden toevoegen, zoals “onder 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een aparte routine, dus voeg de routine opnieuw toe voor een volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. De prijs, afstand en woorden die je hebt uitgesloten, worden eerst gecontroleerd met gewone code.

Elke nieuwe advertentie die aan de criteria voldoet, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving, en de verkoper aan de hand van diens reviews, beoordeling en accountleeftijd. De interessante vondsten komen in één to-do. Bij elke vondst staan de foto, titel, prijs en een oordeel van één regel. Tik op een vondst om de advertentie in de browser van The Machine te openen.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding, omdat goede deals snel weg zijn. Markeer de to-do als gedaan en de volgende vondst krijgt een nieuwe to-do. Een controle zonder goede vondsten verandert niets.

De routine blijft terughoudend en goedkoop: één keer per uitvoering wordt de zoekpagina gelezen, per uitvoering worden maximaal 6 advertenties geopend met een pauze ertussen en over al je zoekopdrachten heen worden maximaal 40 advertenties per dag gecontroleerd. Elke controle is één korte vraag aan je AI met één foto. Bij de eerste uitvoering worden de nieuwste advertenties gecontroleerd en de rest als gezien geregistreerd. Latere uitvoeringen leveren dus alleen nieuwe advertenties op.

Als de site je vraagt in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat op een to-do met **Openen** om de pagina in de browser van The Machine te bekijken. Log daar zelf in of voer zelf de controle uit. Bij de volgende uitvoering wordt de pagina opnieuw gelezen. The Machine logt nooit voor je in en lost nooit een controle voor je op. Hij neemt nooit contact op met een verkoper, doet geen biedingen en koopt niets.

Met **Zoekopdracht wijzigen** op de routinekaart stel je een nieuw adres of nieuwe filters in. Met **Wanneer wijzigen** kies je een ander schema, zoals “elke 6 uur”.

**Nabestellingen** leest orderbevestigingen van webwinkels in je mail en merkt op welke artikelen je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je een artikel waarschijnlijk weer nodig hebt, maakt de routine een to-do met het artikel, de winkel, de laatst betaalde prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** wordt [de checkout van de winkel](shop.md) geopend met hetzelfde artikel en dezelfde hoeveelheid, als The Machine de overeenkomst kan controleren. Anders wordt de pagina van het artikel geopend. Controleer de bestelling en betaal op de website van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde artikel met een regelmatig patroon nodig. Een eenmalige bestelling of een ongebruikelijk lange tussenpoos levert dus geen to-do op. Op dit moment leest de routine webwinkels die op Shopify draaien. Je AI leest alleen nieuwe bestelmail van die winkels, met één korte vraag per uitvoering. Deze to-do's versturen nooit een melding. Als je het artikel opnieuw bestelt, wordt de openstaande to-do gesloten.

Zolang de routine van een sjabloon de woorden van het sjabloon gebruikt, draait hij op zijn eigen code, zonder je AI-abonnement. Spam opruimen toont bijvoorbeeld eerst nieuwe mail van onbekende afzenders in code en stelt je AI alleen één korte vraag als er mails zijn. Contact houden vraagt alleen naar de een of twee mensen die de routine heeft geselecteerd. Een nieuwe naam verandert dat niet. Zodra je de woorden aanpast, wordt de routine uitgevoerd zoals elke andere routine, op basis van jouw woorden.

Nieuwsbrieven opruimen en Spam opruimen blijven dezelfde to-do gebruiken, met een keuze voor elke mail. Een aangepaste versie van Verjaardagen toont het resultaat en maximaal één concept, niet één to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** herstel je de oorspronkelijke woorden.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Bij elk resultaat staat **Klaargezet**, **Niets nieuws** met de reden of **Lukte niet** met de reden. Een uitvoering die eindigt zonder resultaat telt als mislukt, nooit als voltooid.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen, beantwoorden of plaatsen niets en veranderen niets. Ze openen pagina's die ze vinden in wat ze lezen of in een zoekopdracht, gewone pagina-adressen en bekende sites. Ze openen nooit een adres dat is verzonnen om de gelezen inhoud mee te sturen. Alleen een sjabloon verandert mail, en alleen wat je op de to-do bevestigt.

Als een routine uiteindelijk een bericht of post zou versturen, voert hij alles uit tot die stap en toont hij het concept, bijvoorbeeld **Zou plaatsen op X:**. Na een echte uitvoering krijg je het als to-do om goed te keuren. Bij een testrun wordt het alleen getoond.

De naam zegt waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop vermeldt de stap, bijvoorbeeld **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waarop je dat zelf kunt doen.

De to-do komt terecht in het gebied van het account waarmee het bericht wordt verstuurd. Een bericht voor het X-account van je bedrijf komt bijvoorbeeld onder Werk. De to-do vraagt dus nooit of je hem wilt verplaatsen.

Een uitvoering kan gebruikmaken van je ingeschakelde [skills](skills.md), afhankelijk van wat de routine doet. Alleen skills die van toepassing zijn, worden volledig gelezen. De gebruikte skills staan onder **Gebruikt:**. Een skill zorgt er nooit voor dat een routine iets verstuurt of verandert.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte voorvertoning. Met **Meer tonen** of door erop te tikken, open je het volledige resultaat.

Elke uitvoering onthoudt het vorige resultaat, zodat de routine kan aangeven wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een recept maken voor leeswerk dat elke keer hetzelfde is, zoals welke mails of GitHub-wijzigingen moeten worden bekeken. Bij volgende uitvoeringen worden die eerst met gewone code gelezen. De AI kiest alleen wat belangrijk is en schrijft het resultaat, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de routine zelfstandig en repareert hij het. Het recept staat onder **Geavanceerd: scriptstappen** in het menu ⋯.

## Gemiste dagen

Als je Machine uitstaat of het druk heeft, worden gemiste uitvoeringen niet opgespaard. Alleen de nieuwste uitvoering wordt één keer gedaan. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als er weinig gebruik over is van je AI-abonnement, net als al het andere achtergrondwerk. Met **Nu uitvoeren** start je de routine meteen. Zodra het resultaat klaar is, verschijnt het op de kaart.

## Wijzigen of stoppen

Deze opties staan in het menu ⋯ van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Het schema en de resultaten tot nu toe blijven behouden. Met **Wanneer wijzigen** stel je in je eigen woorden een nieuw schema in, zoals "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** voer je de nieuwe woorden één keer uit en zie je het resultaat daar. De routine blijft hetzelfde totdat je **Opslaan** kiest.

Met **Pauzeren** worden uitvoeringen gestopt totdat je op de kaart **Hervatten** kiest. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Gemiste uitvoeringen tijdens de pauze worden daarna niet alsnog uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om een andere toe te voegen.

Als je op de to-do van een routine **Wijzigingen vragen** gebruikt of iets in de chat van de routine schrijft dat voor elke uitvoering geldt, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Die optie staat op de to-do en in de chat onder het antwoord. Je ziet wat er in de woorden van de routine verandert. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** behoud je de huidige versie. Als een wijziging alleen voor dat concept geldt, wordt deze optie niet aangeboden.

## Geavanceerd: scriptstappen

Een script is niet nodig: beschrijf in je eigen woorden wat een routine moet doen en je Machine bedenkt de rest.

Voor gevorderde gebruikers kan een routine ook zelfgekozen opdrachten op je Machine uitvoeren. Kies in het menu ⋯ **Geavanceerd: scriptstappen**. **Bewerken** wordt pas getoond als een routine al stappen bevat. Met **Gegevens ophalen** wordt eerst een opdracht uitgevoerd, in de map van die opdracht, of in je thuismap als er geen map is ingesteld, en maximaal gedurende het ingestelde aantal seconden. De uitvoer wordt aan de routine doorgegeven. Zonder verdere instructies wordt die uitvoer het resultaat.

Met **Controle** wordt de uitvoer na de uitvoering als invoer verwerkt. Als de opdracht wordt afgesloten met een fout, toont de uitvoering **Lukte niet** met de melding van de controle. Een opdracht voor Gegevens ophalen die mislukt, wordt op dezelfde manier getoond.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: pipes en variabelen zijn niet toegestaan. Scriptstappen zijn van jou en worden alleen op je dashboard ingesteld. Een testrun en **Probeer het** voeren ook Gegevens ophalen uit en melden dat. Ze versturen of bewaren nog steeds niets. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Vanuit je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine die. Hij verandert ze nooit, maar biedt taken die geschikt zijn aan als routines onder **Voorgesteld**. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je Machine behoudt je correcties aan de taak en laat weg wat de taak heeft verstuurd of geplaatst. Een taak die een script uitvoerde of las wat een scripttaak had verzameld, neemt dat mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt die taak niet opnieuw aangeboden. Een taak die je eraan herinnerde iets te doen, wordt op To-do's aangeboden als terugkerende to-do.

Voordat je een suggestie toevoegt, kun je die net als elke routine aanpassen met **Bewerken** en **Wanneer wijzigen** in het menu ⋯. Met **Opnieuw uitvoeren** voer je de taak nu uit met de huidige woorden, zodat je nieuwere resultaten kunt bekijken, bijvoorbeeld na een rustig weekend. De routine leest alleen, wordt één keer per tik uitgevoerd en het nieuwe resultaat vervangt het oude.

Er kunnen maximaal drie suggesties tegelijk klaarstaan. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem in OpenClaw weer aanzetten. Met **Houden** blijven beide taken actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je regelmatig doet en biedt het aan als routine onder **Voorgesteld**, ook zonder OpenClaw. Hij let op:

- dezelfde vraag die drie keer of vaker achter elkaar wordt gesteld, zoals "vat elke maandag de open supporttickets samen";
- een mail die je regelmatig verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en update-mails die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je één voor één naar dezelfde persoon doorstuurt, zoals mails van school en clubs naar je partner. Een wekelijks overzicht voor die persoon scheelt het doorsturen;
- hetzelfde verzoek dat je regelmatig beantwoordt, zoals elke maand een goedkeuring voor dezelfde persoon.

Bij elke suggestie staat wat de routine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 mails in 3 weken naar Sam doorgestuurd". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk aan een samenvatting voor je team, een briefing voor een wekelijks gesprek, een overzicht van support of ontwikkeling, een stand van je cijfers of een overzicht van de nieuwsbrieven die je krijgt.

Je Machine stelt alleen dingen voor die specifiek voor jou zijn en duidelijk nuttig zijn. Een nieuwsoverzicht gaat bijvoorbeeld alleen over je eigen nieuwsbrieven, nooit over algemeen nieuws. Als niets geschikt is, wordt er geen suggestie gedaan.

Je Machine controleert dit maximaal één keer per dag en doet maximaal één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw aangeboden. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en Privé niet door elkaar lopen. Alles blijft op je Machine. Een to-do die je regelmatig sluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelfstandig uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "huur betalen op de eerste van de maand" en een routine voor "vertel me elke vrijdag welke deals zijn stilgevallen".
