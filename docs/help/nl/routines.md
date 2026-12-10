---
title: Routines
area: cards
summary: Werk dat je Machine zelf en op vaste momenten uitvoert, zoals een overzicht van je openstaande deals op maandag. Hij leest alleen.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: daa701b14e5e2599
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur, vat mijn openstaande deals samen" of "elke ochtend op werkdagen, zet de mails op een rij waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Zonder tijdstip wordt de routine om 8.00 uur uitgevoerd. De tijd is gebaseerd op de klok van je Machine. De eerste keer krijgt de routine een korte naam.

Met **Toevoegen** wordt eerst een testrun uitgevoerd, zodat je ziet wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Daarna zorgt **Toevoegen** ervoor dat de routine volgens schema wordt uitgevoerd. Met **Wijzigen** probeer je andere woorden of een nieuwe naam, en met **Annuleren** verwijder je de routine.

## Sjablonen

Onder **Sjablonen** onderaan Routines zet **Toevoegen** een kant-en-klare routine aan. Hij wordt meteen één keer uitgevoerd en daarna elke ochtend om 7.30 uur (Spam opruimen elk uur, Tweedehandsvondsten elke 3 uur, Abonnementen en proefperiodes één keer per maand). Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** wijzig je de woorden of de naam.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer in een week, van minstens 5 afzenders), staat er boven je to-do's hoeveel er zijn binnengekomen en wat de routine ermee zou doen. Je ziet de opties **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier voorgesteld als er in een week 5 of meer mails handmatig naar spam zijn verplaatst. **Aanzetten** voegt de routine toe, net als **Toevoegen** hier. Als je **Nee, bedankt** kiest, wordt de routine niet meer voorgesteld. Een sjabloon dat je eerder hebt gehad, wordt sowieso niet opnieuw voorgesteld.

Met **Nieuwsbrieven opruimen** wordt er één to-do per gebied gemaakt (werk en persoonlijk) met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je **Houden** of **Afmelden** kiezen. Afmelden gebruikt de eenkliklink van de mailinglijst, of stuurt vanaf jouw adres een afmeldmail als verzenden is ingeschakeld. Anders meldt The Machine je af op de pagina van de mailinglijst in zijn eigen browser. Een login, captcha of keuzes op die pagina zijn aan jou. Bij de betreffende regel staat waarom, met de optie **Afmeldpagina openen**.

Wil je geen to-do's van een mailinglijst, maar wel de mails blijven ontvangen? Zeg dan in de chat van een mail uit die lijst: "Voor deze lijst hoef ik nooit een to-do".

Ontvangstbewijzen, bestellingen en betalingsmeldingen worden overgeslagen. Mails die via een groepsadres binnenkomen, zoals een Google Group, staan onder de naam van de afzender. Je wordt nooit afgemeld voor de groep zelf. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er bij de regel **Zelf afmelden**.

Met **Spam opruimen** wordt er één to-do per gebied gemaakt met mails van onbekende afzenders die op spam lijken. Bij elke mail kun je **Spam** of **Geen spam** kiezen. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert de mail als spam. De routine controleert elk uur, dus spam staat er meestal al voordat je eraan toekomt. Nieuwe spam wordt toegevoegd aan dezelfde to-do zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de mail niet naar spam worden verplaatst. In dat geval opent **Spam** een link om de mail in Gmail te markeren. The Machine onthoudt de afzender dan als spam. Als er geen mailaccount is gekoppeld, staat er **Mail koppelen** in het sjabloon in plaats van **Toevoegen**.

Een afzender is onbekend als je diegene nooit hebt gemaild. Een "Re:" telt alleen als gesprek in een thread waarin jij hebt geschreven. Mails die via een groepsadres binnenkomen, zoals een Google Group, tellen mee onder de naam van de afzender, nooit onder die van de groep.

Over een afzender waarvoor je **Geen spam** hebt gekozen, wordt je niet opnieuw gevraagd in die mailbox. Komt een afzender die je als spam hebt gemarkeerd, in de to-do of in je mailbox, toch weer in die mailbox terecht? Dan verschijnt die mail in de volgende to-do met **Eerder als spam gemarkeerd**. **Spam** is dan al geselecteerd. Eén tik bevestigt je keuze.

**Spam** verplaatst alleen die mail, nooit de rest van het gesprek. Mails via een groep of mailinglijst worden elke keer opnieuw beoordeeld. Mails die je zelf naar spam hebt verplaatst, helpen de routine ook om vergelijkbare mails te herkennen.

Er verandert niets totdat je je keuze in de to-do bevestigt of ja zegt in [Talk](talk-live.md). Tik op een afzender om eerst de mail te lezen. Hij blijft ongelezen en er verandert niets. Bij Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat de mail is geopend. Over afzenders waarvoor je al een keuze hebt gemaakt, wordt je niet opnieuw gevraagd. Op een dag zonder nieuwsbrieven of spam wordt er geen to-do gemaakt. Deze to-do's sturen nooit een melding.

Als je voor alle afzenders een keuze hebt gemaakt, staat er dat de to-do is afgerond en verschijnt **Als gedaan markeren**.

Met **Dagelijks overzicht** worden één keer per dag de paar nieuwsbriefartikelen geselecteerd die je tijd waard zijn. Ze staan samen in één to-do. Bij elk artikel staat in één regel waarom het voor jou relevant is. Tik erop om de mail te lezen of kies **Openen in je mail**. Alleen nieuwsbrieven komen in aanmerking, nooit mails van mensen, ontvangstbewijzen of afzenders waarvan je je hebt afgemeld. Ook mails die je al hebt gelezen worden overgeslagen. Als niets eruit springt, wordt er geen to-do gemaakt.

De routine leert wat je interessant vindt op basis van wat je opent, met een ster markeert of ongelezen archiveert, en van je keuzes voor **Meer zoals dit** en **Minder zoals dit** bij elk artikel. De onderwerpen waarop de routine let, staan op de kaart onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg er zelf een toe. Onderwerpen met een stippellijn zijn zelf aangeleerd. Een nieuw overzicht vervangt het openstaande overzicht. Er wordt nooit een melding verstuurd.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI er één korte vraag over, met een dagelijkse limiet om de kosten laag te houden. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden wijzigt, wordt de routine uitgevoerd zoals elke andere routine, op basis van jouw woorden.

Met **Verjaardagen** wordt er een to-do gemaakt voor elk belangrijk contact dat vandaag jarig is: mensen met wie je zelf contact hebt, zoals vrienden, familie en vaste contacten. Bij elke verjaardag staat een korte felicitatie, opgesteld op de plek waar je meestal met diegene praat, zoals hun WhatsApp-chat of je e-mailthread, en in hun taal. De felicitatie wordt alleen verstuurd als jij dat doet. Op een dag zonder verjaardagen wordt er geen to-do gemaakt.

Verjaardagen komen uit je agenda's (de verjaardagsevenementen en verjaardagsagenda van Google, die elke ochtend worden gelezen, ook als ze niet zijn gesynchroniseerd, en de verjaardagsagenda van Outlook), je Google-contacten op een zelfgehoste Machine en een datumveld met de naam Birthday bij iemand in de Graph. Als er nog geen verjaardag in een van die bronnen staat, meldt het resultaat **Nog geen verjaardagsgegevens** en zie je hoe je die kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen is ingeschakeld, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de namen en verjaardagen van je vrienden. Je ziet hoeveel verjaardagen zijn gevonden en wie er op basis van voor- en achternaam overeenkomt met iemand in je Graph. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard, op de pagina van elke persoon: de verjaardag en de profielfoto van Facebook als iemand nog geen foto heeft. Een verjaardag of foto die je daar instelt, blijft staan. Een bestaande foto wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de pagina niet vanzelf opnieuw. Dat doe je met **Opnieuw importeren** op de to-do. De browser moet zijn ingelogd bij Facebook. Is dat niet zo, tik dan op **Inloggen bij Facebook** op de to-do en log daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niemand in je Graph heeft, worden meegeteld en er worden een paar namen getoond. Met **Voeg … toe als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Ze krijgen elk hun naam en verjaardag en worden nooit gedeeld met een Werk-Fleet. Namen die iemand in je Graph al heeft, of die iemand had die je permanent hebt verwijderd, worden overgeslagen. Je krijgt nog steeds alleen verjaardagsherinneringen voor mensen met wie je contact hebt.

Met **Ongedaan maken** op de to-do verwijder je precies die mensen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

Met **Abonnementen en proefperiodes** worden je ontvangstbewijzen, facturen en verlengingsberichten één keer per maand gelezen. Je abonnementen komen samen in één to-do, met de kosten, de volgende afschrijvingsdatum en een melding als een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies **Houden** of **Opzeggen** voor elk abonnement. Naar een abonnement dat je houdt, wordt niet opnieuw gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzegpagina of een concept waarin je vraagt om opzegging. Dat wordt alleen verstuurd als jij dat doet. Tussen de maandelijkse runs door controleert de routine elke dag of een proefperiode of verlenging binnen 7 dagen afloopt. In dat geval wordt er een to-do gemaakt.

Wil je dat de routine iets op de website doet, zoals overstappen naar een gratis abonnement? Vraag dat dan in de chat van de to-do. Dat geldt als jouw toestemming. The Machine doet het in zijn browser. Alles wat verder gaat dan wat je hebt gevraagd, wacht op jouw bevestiging. Zie [Doe het](do-it.md).

Met **Contact houden** krijg je af en toe een seintje om contact op te nemen met iemand die je na aan het hart ligt, maar alleen als daar een goede reden voor is. Kies op de kaart uit een korte lijst met mensen met wie je zelf al maandenlang heen en weer schrijft. Verwijder iemand met ×.

Je krijgt alleen een seintje als je veel langer dan normaal geen contact hebt gehad én er iets concreets is om te bespreken: nieuws dat diegene heeft gedeeld, ook uit het overzicht op hun pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt net na die datum opnieuw bekeken, samen met hun recentste berichten. Er wordt één to-do gemaakt met de reden en een kort bericht dat is opgesteld op de plek waar je meestal met diegene praat, in hun taal. Het wordt alleen verstuurd als jij dat doet. Als er niets te zeggen is, wordt er geen to-do gemaakt.

De routine stuurt maximaal twee herinneringen per week, één per persoon per maand en geen herinneringen voor mensen met wie je onlangs hebt gepraat. Met **Niet nodig** bij een herinnering wacht de routine langer voordat hij je opnieuw aan die persoon herinnert. Elke keer wordt die wachttijd langer.

De routine verstuurt nooit meldingen en blijft persoonlijk: hij wordt nooit gedeeld met een Werk-Fleet, is nooit gebaseerd op werk (wat er in je werkaccounts is binnengekomen of een belofte of feit over werk) en stelt een bericht op in een gesprek buiten het werk als je zo'n gesprek hebt.

Met **Tweedehandsvondsten** houd je een zoekopdracht op een tweedehandssite in de gaten, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Voeg desgewenst filters in je eigen woorden toe, zoals "onder 300, binnen 30 km, geen ‘voor onderdelen’". Elke zoekopdracht is een aparte routine. Voeg de routine dus opnieuw toe voor een volgende zoekopdracht.

Elke 3 uur opent The Machine de zoekopdracht in zijn eigen browser en zoekt hij naar advertenties die hij nog niet heeft gezien. Prijs, afstand en uitgesloten woorden worden eerst gecontroleerd met eenvoudige code.

Elke nieuwe advertentie die aan de filters voldoet, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving, en de verkoper aan de hand van recensies, beoordeling en accountleeftijd. De beste advertenties komen samen in één to-do, elk met een foto, titel, prijs en oordeel in één regel. Tik op een advertentie om die in de browser van The Machine te openen.

Zolang de to-do openstaat, worden nieuwe vondsten eraan toegevoegd. Het aantal loopt op en je krijgt opnieuw een melding, want goede deals zijn snel weg. Markeer de to-do als gedaan en de volgende vondst komt in een nieuwe to-do. Een run zonder goede vondsten verandert niets.

De routine blijft beleefd en goedkoop: één keer per run wordt de zoekopdracht gelezen, er worden maximaal 6 advertenties per run geopend met een pauze ertussen en er worden maximaal 40 advertenties per dag gecontroleerd voor al je zoekopdrachten samen. Elke controle bestaat uit één korte vraag aan je AI met één foto. Tijdens de eerste run worden de nieuwste paar advertenties gecontroleerd en worden de rest als gezien gemarkeerd. Latere runs tonen dus alleen nieuwe advertenties.

Als de site je vraagt om in te loggen, een robotcontrole toont of het lezen tegenhoudt, meldt een to-do dat met **Openen** om de site in de browser van The Machine te bekijken. Log daar zelf in of voer zelf de controle uit. Tijdens de volgende run wordt de site opnieuw gelezen. The Machine logt nooit voor je in en lost nooit een controle voor je op. Hij neemt nooit contact op met verkopers, biedt niet en koopt niets.

Met **Zoekopdracht wijzigen** op de kaart van de routine wijzig je het adres of de filters. Met **Wanneer wijzigen** stel je een ander schema in, zoals "elke 6 uur".

Met **Nabestellingen** worden de bestelbevestigingen van webwinkels in je mail gelezen. Zo merkt de routine welke producten je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Wanneer je waarschijnlijk bijna toe bent aan een nieuwe bestelling, wordt er een to-do gemaakt met het product, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** opent [de betaalpagina van de winkel](shop.md) met hetzelfde product en dezelfde hoeveelheid, als The Machine een overeenkomst kan bevestigen. Lukt dat niet, dan wordt de productpagina geopend. Controleer de bestelling en betaal op de pagina van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde product met een regelmatig interval nodig. Een eenmalige aankoop of een ongebruikelijk lange pauze levert dus geen to-do op. Voorlopig leest de routine bestellingen bij webwinkels die Shopify gebruiken. Je AI leest alleen nieuwe bestelberichten van die winkels, met één korte vraag per run. Deze to-do's sturen nooit een melding. Als je het product opnieuw bestelt, wordt de openstaande to-do gesloten.

Zolang de routine van een sjabloon de woorden van dat sjabloon behoudt, wordt hij uitgevoerd met eigen code, zonder gebruik van je AI-abonnement. (Spam opruimen zet nieuwe mail van onbekende afzenders eerst met code op een rij en stelt je AI alleen één korte vraag als er iets is. Contact houden vraagt alleen naar de een of twee mensen die hij heeft geselecteerd.) Zodra je de woorden wijzigt, wordt de routine uitgevoerd zoals elke andere routine, op basis van jouw woorden.

Nieuwsbrieven opruimen en Spam opruimen leveren nog steeds dezelfde to-do op, met een keuze per mail. Een aangepaste versie van Verjaardagen toont het resultaat en maximaal één concept, geen aparte to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** zet je de oorspronkelijke woorden terug.

## Wat een routine doet

Op het geplande tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Elk resultaat heeft de status **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een run die eindigt zonder resultaat telt als mislukt, nooit als afgerond.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen, beantwoorden of plaatsen niets en veranderen niets. Ze openen pagina's die ze tegenkomen in wat ze lezen of in een zoekopdracht, gewone pagina-adressen en bekende sites. Ze openen nooit een adres dat is samengesteld om door hen gelezen informatie mee te sturen. Alleen een sjabloon kan mail wijzigen, en alleen wat je in de bijbehorende to-do bevestigt.

Als een routine normaal gesproken iets plaatst of een bericht verstuurt, doet hij alles tot die stap en toont hij het concept, bijvoorbeeld **Zou plaatsen op X:**. Na een echte run krijg je het als to-do ter goedkeuring. Bij een testrun wordt het alleen getoond.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop geeft de stap aan, zoals **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waarop je dat zelf kunt doen.

De to-do komt in het gebied van de account van waaruit het bericht wordt verstuurd, bijvoorbeeld Werk voor het X-account van je bedrijf. Je hoeft dus nooit te vragen om de to-do te verplaatsen.

Een run kan gebruikmaken van ingeschakelde [skills](skills.md), geselecteerd op basis van wat de routine doet. Alleen passende skills worden volledig gelezen. Het resultaat vermeldt ze onder **Gebruikt:**. Een skill zorgt er nooit voor dat een routine iets verstuurt of wijzigt.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte voorvertoning. Met **Meer tonen** of door erop te tikken, open je het hele resultaat.

Bij elke run is het vorige resultaat beschikbaar, zodat de routine kan vertellen wat er sindsdien is veranderd.

Na een geslaagde run kan je Machine zelf een recept opstellen voor leeswerk dat elke keer hetzelfde is, zoals welke mails of wijzigingen in GitHub moeten worden bekeken. Bij volgende runs wordt dat eerst met eenvoudige code gelezen. Daarna selecteert de AI alleen wat relevant is en schrijft hij het resultaat, met minder tokens. Een recept leest alleen. Als het niet meer werkt, voert de run zichzelf uit en lost hij het probleem op. Het recept staat onder **Geavanceerd: scriptstappen** in het menu ⋯.

## Gemiste dagen

Als je Machine uitgeschakeld of bezig was, worden gemiste runs niet opgestapeld. Alleen de nieuwste run wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als er weinig gebruiksruimte over is in je AI-abonnement, net als ander achtergrondwerk. Met **Nu uitvoeren** start je de routine meteen. Het resultaat staat op de kaart zodra het klaar is.

## Wijzigen of stoppen

Deze opties staan in het menu ⋯ van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Het schema en de resultaten tot nu toe blijven hetzelfde. Met **Wanneer wijzigen** stel je in je eigen woorden een nieuw schema in, zoals "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

In **Bewerken** voert **Probeer het** de nieuwe woorden één keer uit en toont het resultaat. De routine blijft ongewijzigd totdat je op **Opslaan** tikt.

Met **Pauzeren** stop je de runs totdat je op de kaart **Hervatten** kiest. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Runs die tijdens de pauze zijn gemist, worden later niet alsnog uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om een nieuwe toe te voegen.

Als je **Wijzigingen vragen** gebruikt bij de to-do van een routine of iets in de bijbehorende chat schrijft, en je opmerking voor elke run bedoeld is, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Die optie staat op de to-do en in de chat onder het antwoord. Je ziet wat er in de woorden van de routine verandert. De routine wordt alleen aangepast als je op **Aanpassen** tikt. Met **Zo laten** blijft alles zoals het is. Een wijziging die alleen voor dat concept bedoeld is, levert geen optie op.

## Geavanceerd: scriptstappen

Je hebt geen script nodig. Beschrijf in je eigen woorden wat een routine moet doen en je Machine bedenkt de rest.

Voor gevorderde gebruikers kan een routine ook eigen opdrachten op je Machine uitvoeren. Kies **Geavanceerd: scriptstappen** in het menu ⋯. **Bewerken** toont de scriptstappen pas als een routine er een heeft. Met **Gegevens ophalen** wordt eerst een opdracht uitgevoerd in de bijbehorende map (je thuismap als die leeg is), maximaal het opgegeven aantal seconden. Wat de opdracht uitvoert, wordt gebruikt tijdens de run. Zonder extra instructies is de uitvoer het resultaat.

Met **Controle** wordt het resultaat na de run als invoer gebruikt. Als de opdracht met een fout eindigt, toont de run **Lukte niet** met de melding van de controle. Als een opdracht bij Gegevens ophalen mislukt, wordt dat op dezelfde manier getoond.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: pipes en variabelen werken niet. Scriptstappen zijn van jou en worden alleen op je dashboard ingesteld. Een testrun en een run met **Probeer het** voeren ook Gegevens ophalen uit en geven dat aan. Ze versturen of bewaren nog steeds niets. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Vanuit je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine ze (hij verandert ze nooit) en stelt hij passende taken voor als routines onder **Voorgesteld**. Elke taak is één keer uitgevoerd, zodat je een echt resultaat ziet.

Je Machine behoudt je aanpassingen aan de taak en laat weg wat die heeft verstuurd of geplaatst. Een taak die een script uitvoerde of gegevens las die door een scripttaak waren verzameld, neemt dat mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt niet opnieuw naar die taak gevraagd. Een taak die je ergens aan herinnerde, wordt in plaats daarvan aangeboden als terugkerende to-do onder To-do's.

Voordat je een suggestie toevoegt, kun je die aanpassen zoals elke andere routine met **Bewerken** en **Wanneer wijzigen** in het menu ⋯. Met **Opnieuw uitvoeren** voer je de taak meteen uit met de huidige woorden, zodat je nieuwere resultaten ziet, bijvoorbeeld na een rustig weekend. De taak leest alleen, wordt per tik één keer uitgevoerd en het nieuwe resultaat vervangt het oude.

Er kunnen maximaal drie suggesties tegelijk klaarstaan. Na een week met geslaagde runs vraagt de routine **De oude OpenClaw-taak uitzetten?**. De oude taak wordt alleen uitgeschakeld als je op **Uitzetten** tikt. Je kunt hem in OpenClaw weer aanzetten. Met **Houden** blijven beide actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je regelmatig doet en stelt het als routine voor onder **Voorgesteld**, ook als je OpenClaw niet gebruikt. Hij kijkt naar:

- dezelfde vraag die je minstens drie keer achter elkaar stelt, zoals "vat de openstaande supporttickets samen" op elke maandag;
- een mail die je regelmatig verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en updateberichten die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je één voor één naar dezelfde persoon doorstuurt, zoals mails van school en een vereniging naar je partner. Een wekelijks overzicht bespaart je het doorsturen;
- dezelfde aanvraag die je regelmatig beantwoordt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Bij elke suggestie staat wat de routine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 mails naar Sam doorgestuurd in 3 weken". De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk bijvoorbeeld aan een samenvatting voor je team, een korte voorbereiding op een wekelijks gesprek, een overzicht van support of ontwikkeling, een update van je cijfers of een overzicht van nieuwsbrieven die je ontvangt.

Er worden alleen suggesties gedaan die specifiek voor jou en duidelijk nuttig zijn: een nieuwsoverzicht alleen over je eigen nieuwsbrieven, nooit een algemeen overzicht. Als niets past, is er geen suggestie.

De routine kijkt maximaal één keer per dag en voegt maximaal één nieuwe suggestie per week toe, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw getoond. Doorgestuurde mails en antwoorden blijven bij de account waarmee ze zijn verstuurd. Werk en persoonlijk blijven dus gescheiden. Alles blijft op je Machine. Een to-do die je regelmatig sluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelf uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor "de huur betalen op de eerste van de maand" en een routine voor "vertel me elke vrijdag welke deals zijn stilgevallen".
