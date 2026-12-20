---
title: Routines
area: cards
summary: Werk dat je Machine zelf op vaste momenten uitvoert, zoals elke maandag een overzicht van je open deals. De routine leest alleen.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 6a600b66594e1c12
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: ‘elke maandag om 9 uur, geef een overzicht van mijn open deals’ of ‘elke ochtend op werkdagen, geef een lijst van de e-mails waarop ik nog moet antwoorden’. Klik daarna op **Toevoegen**.

Zonder tijdstip wordt de routine om 8.00 uur uitgevoerd. De tijd is gebaseerd op de klok van je Machine. De eerste uitvoering krijgt een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd. Zo zie je wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** laat je hem daarna volgens het schema uitvoeren, met **Wijzigen** probeer je andere woorden of een nieuwe naam en met **Annuleren** verwijder je hem.

## Wanneer er iets gebeurt

Een routine kan ook worden uitgevoerd wanneer er een bericht binnenkomt. Begin met ‘telkens wanneer’, beschrijf dan wat er gebeurt, zet er een komma achter en vertel wat de routine moet doen: ‘telkens wanneer een klant een bug meldt, kijk op GitHub of die al is gemeld en bereid een opvolgbericht voor’. Voeg een voorwaarde toe met ‘alleen als’: ‘telkens wanneer er een factuur binnenkomt, alleen als die hoger is dan 1.000, voeg hem toe aan mijn spreadsheet’.

De test is **Testen op basis van geschiedenis**: je ziet welke berichten van de afgelopen 14 dagen de routine zouden hebben gestart. Er wordt niets uitgevoerd. In een drukke inbox controleert de routine de nieuwste paar honderd berichten en geeft hij aan hoever hij terug kon kijken. Als je berichten pas later beginnen, bijvoorbeeld omdat je een mailbox net hebt gekoppeld, geeft hij aan waar ze beginnen. Met **Testen op basis van geschiedenis** op de kaart voer je de test opnieuw uit. Op de kaart staat **Wanneer** en wat er gebeurt, in plaats van een schema.

Met **Probeer het met het nieuwste bericht** wordt de routine echt uitgevoerd voor het nieuwste bericht dat hij heeft gevonden. Je ziet het resultaat, wat de routine heeft gelezen en wat hij heeft weggelaten. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** wordt een ander bericht gebruikt.

Als je op deze manier een skill wilt uitvoeren, kies je **Uitvoeren wanneer…** bij de skill onder Leren > Skills. Op de kaart staat de naam van de skill.

De routine kijkt naar e-mails en chats, tenzij je woorden een dienst noemen (‘op Slack’, ‘via e-mail’) of meetings (‘een uitnodiging voor een meeting’). Noem een adres of domein (‘iedereen bij acme.com’) om alleen die berichten te volgen. Noem een bedrijf, Werk of Persoonlijk om de routine binnen dat gebied te houden.

De routine kijkt alleen naar berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, wat een nieuw gekoppeld account in eerste instantie binnenhaalt, je eigen berichten of iets wat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft binnen het gebied van de berichten die de routine hebben gestart: hij leest alleen berichten uit dat gebied en gebruikt alleen wat The Machine daar heeft geleerd. Concepten verschijnen als to-do, zoals bij elke routine.

Eerst worden eenvoudige voorwaarden gecontroleerd: het soort bericht, wie het heeft verstuurd en het gebied. Alleen wanneer je woorden beoordeling nodig hebben, zoals ‘meldt een bug’, leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een dagelijkse limiet, zodat het goedkoop blijft.

Berichten in één gesprek starten één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start 12 uur lang geen nieuwe. Een direct bericht op Slack telt als één gesprek; bij een kanaal kijkt de routine naar de threads. Een nieuw antwoord van een klant in een gesprek op Intercom telt als een nieuw bericht en het kleine model leest dat antwoord. Berichten die binnenkomen terwijl een uitvoering nog wacht, worden daarin meegenomen.

Op de kaart staat hoeveel uitvoeringen de routine per dag start: maximaal 50, tenzij je een ander aantal kiest. Bij **Wanneer wijzigen** kun je kiezen uit Runs per dag: 20, 50, 100 of Geen limiet. Als de daglimiet is bereikt, staat er Gepauzeerd voor vandaag op de kaart en zie je hoeveel berichten zijn overgeslagen. Als je de limiet verhoogt, gaat de routine meteen weer verder.

Ook met Geen limiet gelden de dagelijkse limiet voor berichten die het kleine model controleert en je gebruiksbudget. Daarnaast geldt het eigen dagelijkse gebruiksbudget van elke routine. Als dat op is, wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** wissel je tussen een schema en woorden als ‘telkens wanneer …’. Met **Pauzeren** stopt de routine met kijken. Na **Hervatten** gaat hij verder met wat daarna binnenkomt.

## Sjablonen

Met **Toevoegen** onderaan **Sjablonen** in Routines schakel je een kant-en-klare routine in. Hij wordt meteen één keer uitgevoerd en daarna elke ochtend om 7.30 uur. Spam opruimen gebeurt elk uur, Tweedehandsvondsten elke 3 uur, Verbanden leggen, Wat is er veranderd? en Ontdekkingen één keer per week, en Abonnementen en proefperiodes één keer per maand. Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** wijzig je de woorden of de naam.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen is uitgeschakeld (25 of meer per week, van minstens 5 afzenders), staat er boven je to-do's een regel met het aantal nieuwsbrieven en wat de routine zou doen. Je kunt kiezen voor **Aanzetten** of **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als er in een week minstens 5 e-mails handmatig naar spam zijn verplaatst. Met **Aanzetten** voeg je het toe, net als met **Toevoegen** hier. Met **Nee, bedankt** wordt de routine niet opnieuw aangeboden. Een sjabloon dat je eerder hebt gehad, wordt nooit opnieuw aangeboden.

**Nieuwsbrieven opruimen** maakt één to-do per gebied (werk en persoonlijk) met de nieuwsbrieven van de afgelopen dag. Bij elke nieuwsbrief kun je kiezen voor **Houden** of **Afmelden**. Afmelden gebruikt de link waarmee je je met één klik kunt afmelden, of verstuurt een e-mail om je af te melden vanaf jouw adres als versturen is ingeschakeld. Anders meldt The Machine je af op de pagina van de mailinglijst, in zijn eigen browser. Een login, captcha of keuzes op die pagina zijn aan jou. In de rij staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do's van een lijst, maar wel de e-mails blijven ontvangen? Zeg dan in de chat bij een bericht uit die lijst: ‘Van deze lijst hoeft niets een to-do te worden’.

Bonnen, bestellingen en betalingsmeldingen worden overgeslagen. E-mail die via een groepsadres binnenkwam, zoals een Google Group, wordt vermeld bij de afzender en meldt je nooit af van de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er **Zelf afmelden** in de rij.

**Spam opruimen** maakt per gebied één to-do met e-mail van onbekende afzenders die op spam lijkt. Bij elke e-mail kun je kiezen voor **Spam** of **Geen spam**. Outlook verplaatst spam naar Ongewenste e-mail en Gmail markeert die als spam. De routine controleert elk uur, dus spam staat er meestal al voordat je erbij komt. Nieuwe spam wordt aan dezelfde to-do toegevoegd zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de routine e-mail niet naar spam verplaatsen. Daar geeft **Spam** een link om de e-mail in Gmail te markeren, en onthoudt The Machine de afzender als spam. Als er geen e-mailaccount is gekoppeld, staat **Mail koppelen** in het sjabloon in plaats van **Toevoegen**.

Onbekend betekent dat je die afzender nooit zelf hebt geschreven. ‘Re:’ telt alleen als gesprek in een thread waarin jij hebt geschreven. E-mail die via een groepsadres binnenkwam, zoals een Google Group, wordt gekoppeld aan de afzender, nooit aan de groep.

Er wordt niet opnieuw gevraagd naar een afzender waarvoor je **Geen spam** hebt gekozen in die mailbox. Als een afzender die je op de to-do of in je mailbox als spam hebt gemarkeerd opnieuw in die mailbox terechtkomt, staat die op de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** al geselecteerd. Eén tik bevestigt dit.

Met **Spam** verplaats je alleen die e-mail, nooit de rest van het gesprek. E-mail via een groep of mailinglijst wordt elke keer opnieuw beoordeeld. E-mail die je zelf naar spam hebt verplaatst, helpt de routine ook vergelijkbare e-mail te herkennen.

Er verandert niets totdat je dit bevestigt op de to-do of ja zegt in [Talk](talk-live.md). Tik op een afzender om de e-mail eerst te lezen. Hij blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen laden. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat je de e-mail hebt geopend.

Afzenders waarover je een keuze hebt gemaakt, worden niet opnieuw voorgelegd. Op een dag zonder nieuwsbrieven of spam wordt er geen to-do gemaakt. Deze to-do's sturen nooit een melding.

Zodra je voor alle afzenders een keuze hebt gemaakt, staat er op de to-do dat hij klaar is. Je ziet dan **Als gedaan markeren**.

**Dagelijks overzicht** selecteert één keer per dag de paar onderdelen uit nieuwsbrieven die je tijd waard zijn en zet ze in één to-do. Bij elk onderdeel staat in één regel waarom het relevant voor je is. Tik erop om de e-mail te lezen of gebruik **Openen in je mail**. Alleen nieuwsbrieven worden meegenomen, nooit e-mail van mensen, ontvangstbewijzen of afzenders waarvan je je hebt afgemeld. Ook wat je al hebt gelezen wordt overgeslagen. Als niets opvalt, wordt er geen to-do gemaakt.

De routine leert waar je om geeft op basis van wat je opent, met een ster markeert of ongelezen archiveert, en op basis van **Meer zoals dit** en **Minder zoals dit** bij elk onderdeel. De onderwerpen waarop de routine let, staan op de routinekaart onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg zelf een onderwerp toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht en er wordt nooit een melding verstuurd.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Hij stelt je AI daarover één korte vraag, met een dagelijkse limiet, zodat het goedkoop blijft. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden wijzigt, wordt de routine net als elke andere routine uitgevoerd op basis van jouw woorden.

**Verjaardagen** maakt een to-do voor elk goed contact dat vandaag jarig is: mensen aan wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elk contact staat een korte felicitatie klaar, opgesteld in de plek waar je meestal met die persoon praat, zoals de WhatsApp-chat of e-mailthread, en in diens taal. De felicitatie wordt alleen verstuurd als je hem zelf verstuurt. Op een dag zonder verjaardagen wordt er geen to-do gemaakt.

Verjaardagen komen uit je agenda's (de verjaardagsafspraken van Google en de agenda Verjaardagen, die elke ochtend worden gelezen, ook als ze niet zijn gesynchroniseerd, en de agenda Verjaardagen van Outlook), je Google-contacten op een zelfgehoste Machine en een datumveld met de naam Birthday bij een persoon in de Graph. Als er nergens een verjaardag staat, geeft het resultaat **Nog geen verjaardagsinfo** en zie je hoe je die kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen is ingeschakeld, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de naam en verjaardag van elke vriend. Je ziet hoeveel verjaardagen zijn gevonden en wie overeenkomt met mensen in je Graph op basis van hun voor- en achternaam. Namen die meerdere mensen hebben, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard op de pagina van elke persoon: de verjaardag en de profielfoto van Facebook, als die persoon nog geen foto heeft. Een verjaardag of foto die je daar instelt, blijft staan. Een foto die iemand al heeft, wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine leest de pagina niet vanzelf opnieuw. Dat doe je met **Opnieuw importeren** op de to-do. In de browser moet je zijn ingelogd bij Facebook. Zo niet, tik dan op **Inloggen bij Facebook** op de to-do en log daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niemand in je Graph heeft, worden meegeteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook na Opslaan. Elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Een naam die iemand in je Graph al heeft of die iemand die je permanent hebt verwijderd had, wordt overgeslagen. Je krijgt alleen verjaardagsherinneringen voor mensen aan wie je schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die personen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

**Abonnementen en proefperiodes** leest één keer per maand je ontvangstbewijzen, facturen en verlengingsmeldingen. De routine zet je abonnementen in één to-do met de kosten, de volgende afschrijfdatum en een melding als een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies voor elk abonnement **Houden** of **Opzeggen**. Over een abonnement dat je houdt, wordt niets meer gevraagd, tenzij de prijs verandert. Met **Opzeggen** krijg je de pagina waarop je kunt opzeggen of een concept met het verzoek om op te zeggen. Dat wordt pas verstuurd als je het zelf verstuurt. Tussen controles door wordt dagelijks gekeken. Als een proefperiode of verlenging binnen 7 dagen afloopt, wordt er een to-do gemaakt.

Wil je dat The Machine dit op de website voor je regelt, bijvoorbeeld door over te stappen naar een gratis abonnement? Vraag het dan in de chat van de to-do. Daarmee geef je toestemming: The Machine regelt het in zijn browser. Voor alles wat verder gaat dan je vroeg, wacht hij op je bevestiging. Zie [Doe het](do-it.md).

**Contact houden** herinnert je af en toe eraan contact op te nemen met iemand die belangrijk voor je is, maar alleen als daar echt een reden voor is. Kies op de kaart uit een korte lijst met mensen met wie je zelf heen en weer schrijft, verspreid over meerdere maanden. Tik op **Iemand anders** om op naam of adres iemand anders in je Graph te zoeken. Met Enter voeg je het bovenste resultaat toe. Met Esc sluit je het venster. Werkcontacten en collega's staan er niet bij. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je iemand veel langer dan normaal niet hebt gesproken en er iets concreets is om te zeggen: nieuws dat die persoon heeft gedeeld, ook uit het overzicht op diens pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt vlak na die datum opnieuw bekeken, samen met de nieuwste berichten. Er wordt één to-do gemaakt met de reden en een kort bericht in de taal van de ander, opgesteld op de plek waar jullie meestal praten. Het wordt alleen verstuurd als je het zelf verstuurt. Als er niets te zeggen is, wordt er geen to-do gemaakt.

Er worden maximaal twee herinneringen per week verstuurd, één per persoon per maand en geen aan iemand met wie je onlangs hebt gesproken. Met **Niet nodig** bij een herinnering wacht de routine langer voordat hij die persoon opnieuw voorstelt. Die wachttijd wordt elke keer langer.

De routine verstuurt nooit een melding en blijft Persoonlijk. Hij wordt nooit gedeeld met een Werk-Fleet, gebruikt nooit werk als basis (wat in je Werk-accounts is binnengekomen, of een belofte of feit over werk) en stelt een bericht buiten het werk op als je daar een gesprek hebt.

**Tweedehandsvondsten** volgt een zoekopdracht op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek daar met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Voeg eventueel filters in je eigen woorden toe, zoals ‘onder 300, binnen 30 km, geen “voor onderdelen”’. Elke zoekopdracht is een aparte routine. Voeg de routine dus opnieuw toe voor een volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet heeft gezien. Prijs, afstand en woorden die je hebt uitgesloten, worden eerst met gewone code gecontroleerd.

Elke nieuwe advertentie die aan de voorwaarden voldoet, wordt geopend. Je AI beoordeelt de staat op basis van de foto en beschrijving, en de verkoper op basis van diens reviews, beoordeling en accountleeftijd. De goede vondsten komen in één to-do, elk met een foto, titel, prijs en een oordeel van één regel. Tik op een vondst om de advertentie in de browser van The Machine te openen.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding, omdat goede deals snel weg zijn. Markeer de to-do als gedaan om de volgende vondst in een nieuwe to-do te zetten. Als een uitvoering niets goeds oplevert, verandert er niets.

De routine blijft bescheiden en goedkoop: één keer per uitvoering wordt de zoekopdracht gelezen, maximaal 6 advertenties worden per uitvoering geopend met een pauze ertussen en er worden maximaal 40 advertenties per dag gecontroleerd voor al je zoekopdrachten samen. Voor elke controle stelt je AI één korte vraag met één foto. Bij de eerste uitvoering worden de nieuwste paar advertenties gecontroleerd en wordt de rest als gezien beschouwd. Latere uitvoeringen brengen dus alleen nieuwe resultaten mee.

Als de site je vraagt in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat op een to-do, met **Openen** om de site in de browser van The Machine te bekijken. Log daar zelf in of voltooi zelf de controle. Bij de volgende uitvoering wordt de site opnieuw gelezen. The Machine logt nooit voor je in, lost nooit een controle voor je op en neemt nooit contact op met een verkoper, biedt nooit ergens op en koopt nooit iets.

Met **Zoekopdracht wijzigen** op de routinekaart voeg je een nieuw adres of nieuwe filters toe. Met **Wanneer wijzigen** kies je een ander schema, zoals ‘elke 6 uur’.

**Nabestellingen** leest orderbevestigingen van webwinkels in je e-mail en merkt op wat je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je waarschijnlijk weer toe bent aan een product, maakt de routine een to-do met het product, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** open je [de checkout van de winkel](shop.md) met hetzelfde product en dezelfde hoeveelheid, als The Machine een overeenkomst kan vaststellen. Lukt dat niet, dan opent hij de productpagina van de winkel. Controleer je bestelling en betaal op de pagina van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde product met regelmatige tussenpozen nodig. Daarom wordt er geen to-do gemaakt voor een eenmalige bestelling of een ongebruikelijk lange tussenpoos. Voorlopig leest de routine webwinkels die Shopify gebruiken. Je AI leest per uitvoering alleen nieuwe bestelberichten van die winkels, met één korte vraag. Deze to-do's versturen nooit een melding. Als je het product opnieuw bestelt, wordt de openstaande to-do gesloten.

**Verbanden leggen** leest één keer per week recente threads naast elkaar, op zoek naar werk dat alleen opvalt als je aparte threads combineert. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een boeking.

De routine maakt maximaal vier to-do's per week. Elke to-do bevat de berichten die met elkaar in verband zijn gebracht en een concept of plan dat klaarstaat. Werk en Persoonlijk worden nooit gecombineerd. Als het verband zwak is, de datum al voorbij is of een to-do het al behandelt, wordt er geen to-do gemaakt. Threads die al eens zijn gecombineerd, worden niet opnieuw gecombineerd. Als er in een week niets duidelijks is, staat er **Niets nieuws**.

Elke thread wordt één keer gelezen en daarna alleen opnieuw als er een nieuw bericht binnenkomt. Zo kost een week je AI een paar korte vragen. Met **Nu uitvoeren** wordt de routine meteen uitgevoerd. Met **Probeer het** in **Bewerken** zie je wat de routine zou maken, zonder dat er to-do's worden gemaakt.

**Wat is er veranderd?** vergelijkt elke week nieuwe berichten met oudere berichten in je e-mail en chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom en meer), ook onderling. Een WhatsApp-bericht kan dus veranderen hoe een e-mail van maanden geleden wordt gelezen. Werk en Persoonlijk worden nooit met elkaar vergeleken. De routine is nog niet voor iedereen beschikbaar. Hij staat alleen onder Sjablonen op Machines waarop hij is ingeschakeld.

Een functie die je hebt uitgebracht, kan een bezwaar van een koper wegnemen. Een aanbeveling kan aansluiten op een nieuwe behoefte. Of een besluit dat je hebt uitgelegd, kan berusten op een aanname die niet meer klopt.

In een to-do staat duidelijk wat er is veranderd en waarmee het wordt vergeleken, zoals ‘Acme zegt nu dat exporteren werkt; in hun e-mail van maart stond dat het niet werkte’ of ‘je WhatsApp-bericht van maart’. De twee berichten en een concept of vergelijking staan erbij.

Er wordt nooit automatisch iets verstuurd. Incheckberichten, jubilea, nieuwsbrieven en nieuws zonder verandering leveren geen to-do op. Met **Niet nodig** sluit je die eerdere thread uit, ook als er een nieuwe update binnenkomt. De routine controleert een steekproef en maakt maximaal vier to-do's per week, dus hij kan een overeenkomst missen. Met **Stoppen** stop je de controles.

**Ontdekkingen** zoekt één keer per week op het web naar dingen die kunnen veranderen wat je doet: een subsidie of deadline die bij je werk past, een regel die invloed heeft op een project of een betere tool voor een probleem in je to-do's. De routine gebruikt je projecten, to-do's die dagenlang openstaan, wat hij over je heeft geleerd en je interesses voor het overzicht. Vaak wordt er niets gevonden. Dan wordt er geen to-do gemaakt.

Werk en Persoonlijk worden apart bekeken. Elke vondst wordt daar een rustige to-do met een korte uitleg en links naar de bronnen. De routine zoekt nooit twee keer in één week naar hetzelfde en laat je nooit twee keer dezelfde pagina zien. Met **Niet nodig** en een reden stuur je de routine bij. Twee vondsten over hetzelfde onderwerp stoppen hem. Met **Doe het** bij een vondst worden alleen dingen gelezen en concepten opgesteld. Aanmelden of versturen wacht op je toestemming.

Een zoekopdracht bevat alleen gewone Engelse woorden, woorden uit de onderwerpen van je overzicht en dit jaar of volgend jaar, zoals ‘subsidie voor innovatie bij klein softwarebedrijf’. Alle andere woorden worden weggelaten: namen van personen, bedrijven, projecten en plaatsen, e-maildomeinen, getallen en adressen. Gewijzigde woorden sturen waar de routine naar zoekt, maar hij blijft zijn eigen code uitvoeren. Die woorden veranderen nooit wat een zoekopdracht mag versturen.

Zoekopdrachten lopen via de webzoekfunctie die je Machine al gebruikt. Elke uitvoering heeft een limiet voor zoekopdrachten en AI-gebruik en stopt zodra die is bereikt.

Zolang de routine van een sjabloon de woorden van het sjabloon gebruikt, voert hij zijn eigen code uit zonder je AI-abonnement te gebruiken. Spam opruimen zet nieuwe e-mail van onbekende afzenders eerst met code op een lijst en stelt je AI alleen één korte vraag als er e-mail is. Contact houden stelt alleen vragen over de een of twee personen die de routine heeft uitgekozen. Zodra je de woorden wijzigt, wordt de routine net als elke andere routine uitgevoerd op basis van jouw woorden.

Nieuwsbrieven opruimen en Spam opruimen blijven dezelfde to-do gebruiken, met een keuze per e-mail. Een aangepaste Verjaardagen-routine geeft het resultaat en maximaal één concept, niet één to-do per persoon. Met **Terug naar het sjabloon** in **Bewerken** herstel je de oorspronkelijke woorden.

## Wat een routine doet

Op het ingestelde tijdstip leest je Machine wat nodig is, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Bij elk resultaat staat **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die eindigt zonder resultaat telt als mislukt, nooit als voltooid.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen, beantwoorden of plaatsen niets en veranderen niets. Ze openen pagina's die ze hebben gevonden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende sites, nooit een adres dat is verzonnen om mee te sturen wat ze hebben gelezen. Alleen een sjabloon verandert e-mail, en alleen wat je bevestigt op de bijbehorende to-do.

Als een routine normaal gesproken een bericht of post zou versturen, voert hij alles uit tot die stap en toont hij het concept, bijvoorbeeld **Zou op X plaatsen:**. Na een echte uitvoering krijg je het als to-do om goed te keuren. Bij een test wordt het alleen getoond.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop geeft aan wat de volgende stap is, zoals **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, maar niet geplaatst. Je plaatst het vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waarop je dat kunt doen.

De to-do begint in het gebied van het account van waaruit het bericht wordt verstuurd, bijvoorbeeld Werk voor het X-account van je bedrijf. Je hoeft de to-do dus nooit naar een ander gebied te verplaatsen.

Een uitvoering kan gebruikmaken van je ingeschakelde [skills](skills.md), geselecteerd op basis van wat de routine doet. Alleen skills die relevant zijn, worden volledig gelezen. In het resultaat staan ze onder **Gebruikt:**. Een skill zorgt er nooit voor dat een routine iets verstuurt of verandert.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte voorvertoning. Met **Meer tonen** of door erop te tikken, open je het volledige resultaat.

Elke uitvoering kent het vorige resultaat en kan daardoor aangeven wat er sindsdien is veranderd.

Na een geslaagde uitvoering kan je Machine zelf een stappenplan schrijven voor leeswerk dat telkens hetzelfde is, zoals welke e-mails of wijzigingen op GitHub moeten worden bekeken. Bij volgende uitvoeringen worden die eerst met gewone code gelezen. De AI kiest alleen wat belangrijk is en schrijft het op, met minder tokens. Een stappenplan leest alleen. Als het niet meer werkt, leest de routine de informatie zelf en herstelt hij het stappenplan. Je vindt het onder **Geavanceerd: scriptstappen** in het menu ⋯.

## Gemiste dagen

Als je Machine uit stond of bezig was, wordt een gemiste uitvoering niet ingehaald. Alleen de nieuwste wordt één keer uitgevoerd. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als er weinig gebruiksruimte over is in je AI-abonnement, net als al het achtergrondwerk. Met **Nu uitvoeren** wordt de routine meteen uitgevoerd, vóór geplande uitvoeringen. Het resultaat staat op de kaart zodra het klaar is. Als een uitvoering vastloopt of die dag niet kan starten, staat er dat het niet is gelukt. De volgende uitvoering probeert het opnieuw.

## Wijzigen of stoppen

Je vindt deze opties in het menu ⋯ van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. Het schema en de eerdere resultaten blijven hetzelfde. Met **Wanneer wijzigen** stel je in je eigen woorden een nieuw schema in, zoals ‘elke werkdag om 8 uur’. Bij beide opties kun je **Opslaan** of **Annuleren** kiezen. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** in **Bewerken** voer je de nieuwe woorden één keer uit en zie je het resultaat daar. De routine blijft zoals hij was totdat je op **Opslaan** tikt.

Met **Pauzeren** stop je de uitvoeringen totdat je op de kaart **Hervatten** kiest. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Wat er tijdens het pauzeren is gemist, wordt daarna niet uitgevoerd. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, ook als sommige gepauzeerd zijn. Stop een routine om er een toe te voegen.

Als je **Wijzigingen vragen** gebruikt bij de to-do van een routine of iets schrijft in de chat ervan, en je opmerking bedoeld is voor elke uitvoering, zoals ‘gebruik nooit emoji's’, biedt de to-do **Ook de routine aanpassen** aan. Die optie staat op de to-do en in de chat onder het antwoord. Je ziet welke woorden van de routine veranderen. De routine verandert pas als je op **Aanpassen** tikt. Met **Zo laten** blijft alles hetzelfde. Voor een aanpassing van alleen dat concept wordt deze optie niet aangeboden.

## Geavanceerd: scriptstappen

Je hoeft geen script te schrijven. Beschrijf in je eigen woorden wat een routine moet doen en je Machine regelt de rest.

Voor ervaren gebruikers kan een routine ook eigen opdrachten uitvoeren op je Machine. Kies daarvoor **Geavanceerd: scriptstappen** in het menu ⋯. **Bewerken** toont de stappen alleen als een routine er al heeft. Met **Gegevens ophalen** voer je eerst een opdracht uit, in de map ervan (of in je persoonlijke map als er geen map is ingesteld), gedurende maximaal het ingestelde aantal seconden. Wat de opdracht weergeeft, wordt meegegeven aan de uitvoering. Als er geen woorden zijn ingesteld, wordt die uitvoer het resultaat.

Als twee uitvoeringen op dezelfde manier mislukken, controleert je Machine of een skill uitstaat, een opdracht of map ontbreekt of niet toegankelijk is, of een zoekpagina niet bestaat. Als dat zo is, krijg je één melding en wacht de routine. Open de routine om het probleem op te lossen. Automatische uitvoeringen gaan weer verder zodra de instellingen werken. Een routine die je zelf hebt gepauzeerd, blijft gepauzeerd.

Tijdelijke storingen, gebruikslimieten, time-outs van de browser en **Niets nieuws** zetten een routine niet stil. **Probeer het** telt niet mee voor de twee mislukte uitvoeringen.

Met **Controle** gebruik je het resultaat als invoer na de uitvoering. Als de opdracht met een fout eindigt, toont de uitvoering **Lukte niet** met wat de controle aangaf. Een opdracht voor Gegevens ophalen die mislukt, wordt op dezelfde manier weergegeven.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd: geen pipes of variabelen. Scriptstappen zijn van jou en worden alleen ingesteld op je dashboard. Een test en **Probeer het** voeren Gegevens ophalen ook uit en geven dat aan. Er wordt nog steeds niets verstuurd of bewaard. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Vanuit je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine die (hij verandert ze nooit) en stelt hij de taken die geschikt zijn voor als routines onder **Voorgesteld**. Elke taak is één keer uitgevoerd, dus je ziet een echt resultaat.

Je Machine behoudt je aanpassingen aan de taak en laat weg wat de taak heeft verstuurd of geplaatst. Een taak die een script uitvoerde of las wat een scripttaak had verzameld, neemt dat mee als Gegevens ophalen. Met **Toevoegen** maak je er een routine van. Met **Nee, bedankt** wordt er nooit meer naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, verschijnt op To-do's als voorstel voor een terugkerende to-do.

Voordat je een suggestie toevoegt, kun je die wijzigen zoals elke routine met **Bewerken** en **Wanneer wijzigen** in het menu ⋯. Met **Opnieuw uitvoeren** voer je de taak meteen uit met de huidige woorden, zodat je nieuwere resultaten ziet, bijvoorbeeld na een rustig weekend. De routine leest alleen en wordt per tik één keer uitgevoerd. Het nieuwe resultaat vervangt het oude.

Er kunnen maximaal drie suggesties tegelijk klaarstaan. Na een week met geslaagde uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?** Hij wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem weer aanzetten in OpenClaw. Met **Houden** blijven beide taken actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je regelmatig doet en stelt dit voor als routine onder **Voorgesteld**, ook zonder OpenClaw. Hij zoekt naar:

- dezelfde vraag, drie keer of vaker achter elkaar, zoals elke maandag ‘geef een overzicht van de openstaande supporttickets’;
- een e-mail die je regelmatig verstuurt, zoals een wekelijks rapport aan je team;
- nieuwsbrieven en updateberichten die elke week terugkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- e-mail die je één voor één doorstuurt naar dezelfde persoon, zoals school- en clubmails naar je partner. Een wekelijks overzicht voor die persoon bespaart je het doorsturen;
- hetzelfde verzoek waarop je regelmatig antwoord geeft, zoals elke maand dezelfde persoon toestemming geven.

Elke suggestie vertelt wat de routine heeft gezien, zoals ‘4 keer achter elkaar gevraagd’ of ‘6 e-mails doorgestuurd naar Sam in 3 weken’. De routine is één keer uitgevoerd, zodat je een echt resultaat ziet. Denk aan een overzicht voor je team, een korte voorbereiding op een wekelijkse call, een samenvatting van support of ontwikkeling, een update over je cijfers of een overzicht van de nieuwsbrieven die je ontvangt.

De routine stelt alleen iets voor dat specifiek voor jou is en duidelijk nuttig is: een nieuwsoverzicht haalt alleen nieuws uit je eigen nieuwsbrieven en is nooit algemeen. Als niets geschikt is, wordt er geen suggestie gedaan.

De routine kijkt maximaal één keer per dag en geeft maximaal één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw aangeboden. Doorgestuurde berichten en antwoorden blijven bij het account van waaruit ze zijn verstuurd, zodat Werk en Persoonlijk niet worden gecombineerd. Alles blijft op je Machine. Een to-do die je regelmatig afsluit, wordt in plaats daarvan aangeboden als terugkerende to-do.

## Routines en terugkerende to-do's

Een [terugkerende to-do](recurring.md) herinnert je eraan iets te doen. Een routine is werk dat je Machine zelf uitvoert en aan je laat zien. Gebruik een terugkerende to-do voor ‘de huur betalen op de eerste dag van de maand’ en een routine voor ‘vertel me elke vrijdag welke deals stil zijn gevallen’.
