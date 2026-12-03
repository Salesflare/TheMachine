---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en op vaste momenten doet, zoals elke maandag een overzicht van je open deals. Hij leest alleen.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: 15a344985cbd3f80
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat hij moet doen en wanneer: "elke maandag om 9 uur, geef een overzicht van mijn open deals" of "elke werkdag in de ochtend, geef een lijst van de mails waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Zonder tijdstip wordt de routine om 8.00 uur uitgevoerd. De tijd is gebaseerd op de klok van je Machine. De eerste keer krijgt het resultaat een korte naam.

Met **Toevoegen** wordt eerst een testrun uitgevoerd, zodat je ziet wat het resultaat is voordat je de routine bewaart. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** laat je de routine daarna op vaste momenten uitvoeren, met **Wijzigen** probeer je andere woorden of een nieuwe naam en met **Annuleren** verwijder je de routine.

## Sjablonen

Onder **Sjablonen** onderaan Routines kun je met **Toevoegen** een kant-en-klare routine inschakelen. Hij wordt meteen één keer uitgevoerd en daarna elke ochtend om 7.30 uur (Spam opruimen elk uur, Tweedehandsvondsten elke 3 uur, Abonnementen en proefperiodes één keer per maand). Op de kaart staan de woorden van de routine, net als bij andere routines. Met **Bewerken** kun je de tekst of de naam aanpassen.

Als je veel nieuwsbrieven ontvangt en Nieuwsbrieven opruimen uitstaat (25 of meer in een week, van minstens 5 afzenders), verschijnt er boven je to-do's een regel met het aantal nieuwsbrieven en wat de routine ermee zou doen. Je ziet ook **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als je in een week 5 of meer mails zelf naar spam hebt verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen**. Als je **Nee, bedankt** kiest, wordt de routine niet opnieuw aangeboden. Dat geldt ook voor een sjabloon dat je eerder hebt gehad.

Met **Nieuwsbrieven opruimen** maakt de routine één to-do per gebied (werk en privé) met de nieuwsbrieven van de afgelopen dag. Je kunt voor elke nieuwsbrief **Houden** of **Afmelden** kiezen. Afmelden gebeurt via de link voor afmelden met één klik, of via een afmeldmail vanaf jouw adres als versturen is ingeschakeld. Anders meldt The Machine je af op de pagina van de mailinglijst, in zijn eigen browser. Als je daar moet inloggen, een captcha moet invullen of keuzes moet maken, staat de reden bij de regel, met **Afmeldpagina openen**.

Wil je geen to-do's ontvangen voor een lijst, maar wel de mails blijven krijgen? Zeg dan in de chat van een van die mails: "Voor deze lijst hoeft niets in een to-do te komen".

Ontvangstbewijzen, bestellingen en betalingsmeldingen worden overgeslagen. Mails die via een groepsadres zijn binnengekomen, zoals een Google Group, worden weergegeven onder de naam van de schrijver. Je wordt nooit afgemeld voor de groep. Als de afzender zelf geen afmeldmogelijkheid heeft, staat er **Zelf afmelden** bij de regel.

Met **Spam opruimen** maakt de routine één to-do per gebied met mails van onbekende afzenders die op spam lijken. Voor elke mail kun je **Spam** of **Geen spam** kiezen. Outlook verplaatst spam naar Ongewenst en Gmail markeert de mail als spam. De routine controleert elk uur, dus spam staat meestal al klaar voordat je erbij bent. Nieuwe spam wordt aan dezelfde to-do toegevoegd zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de routine geen mail naar spam verplaatsen. In dat geval opent **Spam** een link om de mail in Gmail te markeren, en onthoudt The Machine de afzender als spam. Als er geen mailaccount is gekoppeld, staat **Mail koppelen** in het sjabloon in plaats van **Toevoegen**.

Onbekend betekent dat je nooit naar die afzender hebt geschreven. Een "Re:" telt alleen als gesprek in een thread waarin jij hebt geschreven. Mails die via een groepsadres zijn binnengekomen, zoals een Google Group, tellen mee onder de naam van de schrijver, nooit onder de groep.

Een afzender waarvoor je **Geen spam** hebt gekozen, wordt in die mailbox niet opnieuw aan je voorgelegd. Als een afzender die je op de to-do of in je mailbox als spam hebt gemarkeerd opnieuw in die mailbox terechtkomt, staat hij op de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** alvast geselecteerd. Met één tik bevestig je dat.

**Spam** verplaatst alleen die ene mail, nooit de rest van het gesprek. Mails via een groep of mailinglijst worden elke keer opnieuw beoordeeld. Mails die je zelf naar spam hebt verplaatst, helpen de routine ook vergelijkbare mails te herkennen.

Er verandert niets totdat je je keuze op de to-do bevestigt. Tik op een afzender om de mail eerst te lezen. De mail blijft ongelezen en er verandert niets. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat de mail is geopend. Je krijgt geen nieuwe vraag over afzenders waarover je al een keuze hebt gemaakt. Op een dag zonder nieuwsbrieven of spam wordt geen to-do gemaakt. Deze to-do's sturen nooit een melding.

Zodra je voor alle afzenders een keuze hebt gemaakt, staat er op de to-do dat die is afgerond en verschijnt **Als gedaan markeren**.

Met **Dagelijks overzicht** kiest de routine één keer per dag de nieuwsbriefartikelen die je tijd waard zijn, in één to-do. Bij elk artikel staat in één regel waarom het voor jou relevant is. Tik erop om de mail te lezen of gebruik **Openen in je mail**. Alleen nieuwsbrieven komen in aanmerking: nooit mails van mensen, ontvangstbewijzen of afzenders waarvoor je je hebt afgemeld, en nooit iets wat je al hebt gelezen. Als niets eruit springt, wordt er geen to-do gemaakt.

De routine leert waar je in geïnteresseerd bent op basis van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elk artikel. De onderwerpen waarop hij zoekt, staan op de routinekaart onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg zelf een onderwerp toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht. Er wordt nooit een melding verstuurd.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI daarover één korte vraag, met een daglimiet om de kosten laag te houden. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de tekst aanpast, wordt de routine uitgevoerd zoals elke andere routine, op basis van jouw tekst.

Met **Verjaardagen** wordt er een to-do gemaakt voor elke goede bekende die vandaag jarig is: mensen aan wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elke persoon staat een korte felicitatie als concept op de plek waar je meestal met diegene praat, zoals in de WhatsApp-chat of de mailthread, en in diens taal. De felicitatie wordt alleen verstuurd als jij dat doet. Op een dag zonder verjaardagen wordt er geen to-do gemaakt.

Verjaardagen komen uit je agenda's (de verjaardagsevenementen en verjaardagsagenda van Google, die elke ochtend worden gelezen, ook als ze niet zijn gesynchroniseerd, en de verjaardagsagenda van Outlook), je Google-contacten op een zelfgehoste Machine en een datumveld met de naam Birthday bij een persoon in de Graph. Als geen van die bronnen een verjaardag bevat, staat er bij het resultaat **Nog geen verjaardagsgegevens** en hoe je die kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen is ingeschakeld, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de namen en verjaardagen van je vrienden. Je ziet hoeveel verjaardagen hij heeft gevonden en welke vrienden overeenkomen met mensen in je Graph op basis van voor- en achternaam. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard, op de pagina van elke persoon: de verjaardag en de Facebook-profielfoto van iemand die nog geen foto heeft. Een verjaardag of foto die je daar instelt, blijft staan. Een foto die iemand al heeft, wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de pagina niet vanzelf opnieuw. Dat doe je met **Opnieuw importeren** op de to-do. Je moet in de browser zijn ingelogd bij Facebook. Als dat niet zo is, tik je op de to-do op **Inloggen bij Facebook** en log je daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niet in je Graph staan, worden geteld en er worden enkele namen getoond. Met **Toevoegen … als privécontacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Elke persoon krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Iemand met een naam die al voorkomt in je Graph, of die je eerder definitief hebt verwijderd, wordt overgeslagen. Je krijgt nog steeds alleen verjaardagsherinneringen voor mensen aan wie je schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die personen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

Met **Abonnementen en proefperiodes** leest de routine één keer per maand je ontvangstbewijzen, facturen en verlengingsberichten. Hij zet je abonnementen in één to-do met de kosten, de volgende afschrijfdatum en een melding als een proefperiode afloopt of de prijs omhooggaat. Alleen abonnementen waarover de routine zeker is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies voor elk abonnement **Houden** of **Opzeggen**. Over een abonnement dat je houdt, krijg je geen nieuwe vraag, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzegpagina of een concept waarin je om opzegging vraagt. Dat wordt alleen verstuurd als jij dat doet. Tussen de maandelijkse runs controleert de routine elke dag of een proefperiode of verlenging binnen 7 dagen wordt afgeschreven. Als dat zo is, maakt hij een to-do.

Wil je dat het abonnement op de website wordt aangepast, bijvoorbeeld naar een gratis abonnement? Vraag dat dan in de chat van de to-do. Daarmee geef je toestemming: The Machine voert het uit in zijn browser. Voor alles wat verder gaat dan je verzoek, moet je eerst bevestigen. Zie [Doe het](do-it.md).

Met **Contact houden** herinnert de routine je af en toe eraan om contact op te nemen met iemand die je goed kent, maar alleen als daar een echte reden voor is. Kies op de kaart wie erbij hoort uit een korte lijst met mensen met wie je zelf over en weer schrijft, al maandenlang. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je veel langer dan normaal geen contact hebt gehad en er iets specifieks is om over te praten: nieuws dat diegene heeft gedeeld, ook in het overzicht op diens pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Bij nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, kijkt de routine er vlak na die datum opnieuw naar, samen met de nieuwste berichten. Er wordt één to-do gemaakt met de reden en een kort bericht als concept op de plek waar je meestal met diegene praat, in diens taal. Het bericht wordt alleen verstuurd als jij dat doet. Als er niets te zeggen is, wordt er geen to-do gemaakt.

De routine stuurt hoogstens twee herinneringen per week en één per persoon per maand. Je krijgt er geen voor iemand met wie je kort geleden contact had. Met **Niet nodig** bij een herinnering wacht de routine langer voordat hij je opnieuw aan die persoon herinnert. Elke keer wacht hij nog langer.

De routine stuurt nooit een melding en blijft privé: hij wordt nooit gedeeld met een Werk-Fleet, is nooit gebaseerd op werk (wat je werkaccounts hebben ontvangen, of een belofte of feit over werk) en maakt een concept in een gesprek buiten het werk als dat er is.

Met **Tweedehandsvondsten** volgt de routine zoekopdrachten op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt ook filters in je eigen woorden toevoegen, zoals “onder 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een eigen routine, dus voeg voor de volgende zoekopdracht nog een routine toe.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. Prijs, afstand en woorden die je hebt uitgesloten, worden eerst gecontroleerd met gewone code.

Elke nieuwe advertentie die door de filters komt, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving, en de verkoper op basis van beoordelingen, score en hoe lang het account bestaat. De goede advertenties komen in één to-do te staan, elk met een foto, titel, prijs en oordeel van één regel. Tik op een advertentie om die te openen in de browser van The Machine.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding, omdat goede deals snel weg zijn. Markeer de to-do als gedaan en de volgende vondst komt in een nieuwe to-do. Een run zonder goede vondsten verandert niets.

De routine blijft beleefd en goedkoop: per run wordt de zoekopdracht één keer gelezen, er worden hoogstens 6 advertenties per run geopend met een pauze ertussen en er worden hoogstens 40 advertenties per dag gecontroleerd, verdeeld over al je zoekopdrachten. Elke controle bestaat uit één korte vraag aan je AI met één foto. De eerste run controleert de nieuwste paar advertenties en markeert de rest als gezien. Latere runs tonen daardoor alleen nieuwe advertenties.

Als de site je vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat op een to-do. Met **Openen** bekijk je de pagina in de browser van The Machine. Log daar zelf in of doorloop de controle. De volgende run leest de pagina opnieuw. The Machine logt nooit voor je in en lost nooit een controle voor je op. Hij neemt nooit contact op met een verkoper, biedt nooit en koopt nooit iets.

Met **Zoekopdracht wijzigen** op de routinekaart pas je het adres of de filters aan. Met **Wanneer wijzigen** stel je een ander ritme in, zoals “elke 6 uur”.

**Nabestellingen** leest de bestelbevestigingen van webwinkels in je mail en merkt op wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je waarschijnlijk weer iets nodig hebt, maakt de routine een to-do met het product, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht. Met **Openen in de winkel** ga je naar de productpagina om het zelf te kopen. Er wordt niets voor je gekocht.

De routine heeft minstens drie bestellingen van hetzelfde product met een regelmatig interval nodig. Een eenmalige bestelling of een ongebruikelijk lange onderbreking levert dus geen to-do op. Voorlopig leest de routine bestellingen bij webwinkels die Shopify gebruiken. Je AI leest alleen nieuwe bestelberichten van die winkels, in één korte vraag per run. Deze to-do's sturen nooit een melding. Als je het product opnieuw bestelt, wordt de openstaande to-do gesloten.

Zolang een routinesjabloon de woorden van het sjabloon gebruikt, wordt het uitgevoerd met eigen code, zonder je AI-abonnement. (Spam opruimen toont eerst met code nieuwe mails van onbekende afzenders en stelt je AI alleen één korte vraag als dat nodig is. Contact houden vraagt alleen naar de een of twee mensen die de routine heeft geselecteerd.) Een nieuwe naam verandert dat niet. Zodra je de woorden aanpast, wordt de routine uitgevoerd zoals elke andere routine, op basis van jouw tekst.

Nieuwsbrieven opruimen en Spam opruimen leveren nog steeds dezelfde to-do op, met een keuze voor elke mail. Een aangepaste routine voor Verjaardagen geeft het resultaat en hoogstens één concept, geen aparte to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** zet je de oorspronkelijke tekst terug.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en de Graph, en zet het resultaat op de pagina Routines. Elk resultaat heeft de status **Klaargezet**, **Niets nieuws** (met de reden) of **Lukte niet** (met de reden). Een run die eindigt zonder resultaat, telt als mislukt en nooit als afgerond.

Routines lezen alleen: je berichten, webpagina's, GitHub en websites zoals X in de browser. Ze versturen niets, antwoorden niet, plaatsen niets en veranderen niets. Ze openen pagina's die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende sites. Ze openen nooit een adres dat is bedacht om de gelezen inhoud mee te sturen. Alleen een sjabloon kan mails aanpassen, en alleen wat je bevestigt op de bijbehorende to-do.

Als een routine eindigt met het plaatsen van een bericht of het versturen van een mail, doet hij alles tot die stap en toont hij het concept, zoals **Zou plaatsen op X:**. Na een echte run krijg je het als to-do om goed te keuren. Bij een testrun wordt het alleen getoond.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop beschrijft de stap, zoals **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waar je dat zelf kunt doen.

De to-do komt eerst in het gebied van het account vanwaaruit het bericht wordt verstuurd, zoals Werk voor het X-account van je bedrijf. Je hoeft dus nooit te vragen om de to-do te verplaatsen.

Een run kan je ingeschakelde [skills](skills.md) volgen. De skills worden geselecteerd op basis van wat de routine doet, en alleen passende skills worden volledig gelezen. Het resultaat vermeldt ze onder **Gebruikt:**. Een skill zorgt er nooit voor dat een routine iets verstuurt of verandert.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte preview. Met **Meer tonen** of door erop te tikken, open je het resultaat.

Elke run kent het vorige resultaat, zodat de routine kan aangeven wat er sindsdien is veranderd.

Na een geslaagde run kan je Machine zelf een stappenplan maken voor het leeswerk dat elke keer hetzelfde is, zoals welke mails of wijzigingen in GitHub hij moet bekijken. De volgende runs lezen die eerst met gewone code. Daarna kiest de AI alleen wat relevant is en schrijft hij het resultaat op, met minder tokens. Een stappenplan leest alleen. Als het niet meer werkt, leest de run zelfstandig en past hij het aan. Je vindt het stappenplan onder **Geavanceerd: scriptstappen** in het menu ⋯.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste runs niet opgestapeld. Alleen de nieuwste run wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als er weinig gebruik over is van je AI-abonnement, net als al het werk op de achtergrond. Met **Nu uitvoeren** start je de routine meteen. Het resultaat verschijnt op de kaart zodra het klaar is.

## Aanpassen of stoppen

Deze opties staan in het menu ⋯ van de routine. Met **Bewerken** verander je de naam en wat de routine doet. Het tijdstip en de eerdere resultaten blijven hetzelfde. Met **Wanneer wijzigen** stel je een nieuw ritme in, in je eigen woorden, zoals "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

In **Bewerken** voert **Probeer het** de nieuwe tekst één keer uit en toont het resultaat daar. De routine blijft ongewijzigd totdat je op **Opslaan** tikt.

Met **Pauzeren** stop je de runs totdat je op de kaart **Hervatten** kiest. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Gemiste runs worden niet alsnog uitgevoerd wanneer je de routine hervat. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om er een toe te voegen.

Als je op de to-do van een routine **Wijzigingen vragen** gebruikt of iets in de chat schrijft dat voor elke run geldt, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Die optie staat op de to-do en in de chat onder het antwoord. Je ziet wat er verandert in de tekst van de routine. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** blijft alles hetzelfde. Als je alleen het concept wilt aanpassen, wordt deze optie niet aangeboden.

## Geavanceerd: scriptstappen

Je hebt geen script nodig. Beschrijf in je eigen woorden wat een routine moet doen en je Machine regelt de rest.

Geavanceerde gebruikers kunnen hun eigen opdrachten op hun Machine uitvoeren met een routine. Kies daarvoor **Geavanceerd: scriptstappen** in het menu ⋯. **Bewerken** toont de scriptstappen pas als er een routine met scriptstappen is. Met **Gegevens ophalen** voer je eerst een opdracht uit in de bijbehorende map (je thuismap als je geen map opgeeft), gedurende maximaal het ingestelde aantal seconden. De uitvoer wordt aan de run doorgegeven. Als je geen tekst opgeeft, is de uitvoer het resultaat.

Met **Controle** wordt de uitvoer na de run als invoer gebruikt. Als de opdracht met een fout eindigt, toont de run **Lukte niet** met de melding van de controle. Een opdracht voor Gegevens ophalen die mislukt, wordt op dezelfde manier getoond.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: je kunt geen pipes of variabelen gebruiken. Scriptstappen zijn van jou en worden alleen op je dashboard ingesteld. Een testrun en **Probeer het** voeren ook Gegevens ophalen uit en geven dat aan. Ze versturen en bewaren nog steeds niets. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Vanuit je OpenClaw-taken

Als je eerder geplande taken hebt gemaakt in OpenClaw, leest je Machine ze (hij verandert ze nooit) en biedt hij de taken die geschikt zijn aan als routines onder **Voorgesteld**. Elke taak is één keer uitgevoerd, dus je ziet een echt resultaat.

De routine neemt je aanpassingen aan de taak over en laat weg wat de taak heeft verstuurd of geplaatst. Een taak die een script uitvoerde, of las wat een scripttaak had verzameld, neemt dat mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er niet opnieuw naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, verschijnt in plaats daarvan op To-do's als een terugkerende to-do.

Voordat je een suggestie toevoegt, kun je die met **Bewerken** en **Wanneer wijzigen** in het menu ⋯ aanpassen, net als elke andere routine. Met **Opnieuw uitvoeren** voer je de routine meteen uit met de huidige tekst, zodat je nieuwere resultaten kunt zien, bijvoorbeeld na een rustig weekend. De routine leest alleen en wordt per tik één keer uitgevoerd. Het nieuwe resultaat vervangt het oude.

Er staan maximaal drie suggesties tegelijk klaar. Na een week met geslaagde runs vraagt de routine **De oude OpenClaw-taak uitzetten?** De taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem weer aanzetten in OpenClaw. Met **Houden** blijven beide actief.

## Op basis van wat je doet

Je Machine merkt ook terugkerend werk op en biedt dat aan als routine onder **Voorgesteld**, ook zonder OpenClaw. Hij let op:

- dezelfde vraag die je drie keer of vaker achter elkaar stelt, zoals "geef elke maandag een overzicht van de openstaande supporttickets";
- een mail die je regelmatig verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en updateberichten die elke week terugkomen;
- een druk Slack-kanaal waarin anderen elke week berichten plaatsen;
- mails die je één voor één naar dezelfde persoon doorstuurt, zoals mails van school en verenigingen naar je partner. Een wekelijks overzicht voorkomt dat je ze steeds moet doorsturen;
- hetzelfde verzoek waarop je regelmatig antwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Elke suggestie vertelt wat de routine heeft opgemerkt, zoals "4 keer achter elkaar gevraagd" of "6 mails naar Sam doorgestuurd in 3 weken". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk bijvoorbeeld aan een overzicht voor je team, een briefing voor een wekelijkse call, een samenvatting van support of development, een update over je cijfers of een overzicht van de nieuwsbrieven die je ontvangt.

De routine stelt alleen dingen voor die specifiek voor jou zijn en duidelijk nuttig zijn: een nieuwsoverzicht bevat alleen jouw nieuwsbrieven, nooit een algemeen overzicht. Als niets geschikt is, verschijnt er geen suggestie.

De routine kijkt hoogstens één keer per dag en doet hoogstens één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw getoond. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en Privé niet door elkaar lopen. Alles blijft op je Machine. Een to-do die je regelmatig sluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan om iets te doen. Een routine is werk dat je Machine zelfstandig uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "betaal de huur op de eerste dag van de maand" en een routine voor "vertel me elke vrijdag welke deals stil zijn gevallen".
