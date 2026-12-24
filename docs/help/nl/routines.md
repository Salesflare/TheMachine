---
title: Routines
area: cards
summary: Werk dat je Machine zelfstandig en op vaste momenten doet, zoals elke maandag een overzicht van je openstaande deals. Hij leest alleen.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 3c49c6f11a61f16a
---
## Een routine maken

Open **Routines** in de zijbalk en beschrijf in één regel wat de routine moet doen en wanneer: "elke maandag om 9 uur, geef een overzicht van mijn openstaande deals" of "elke werkdag ’s ochtends, noem de mails waarop ik nog moet antwoorden". Klik daarna op **Toevoegen**.

Zonder tijdstip wordt de routine om 8.00 uur uitgevoerd. De tijd is die van je Machine. De eerste keer krijgt de routine een korte naam.

Met **Toevoegen** wordt eerst een test uitgevoerd. Zo zie je wat de routine oplevert voordat je hem bewaart. Er wordt niets verstuurd of opgeslagen. Met **Toevoegen** laat je de routine daarna volgens schema draaien, met **Wijzigen** probeer je andere woorden of een nieuwe naam en met **Annuleren** verwijder je hem.

## Een routine aanvragen in een chat

Vraag er gewoon om in de chat van een to-do, in je chat met The Machine of in [Talk](talk-live.md): "kunnen we dit elke week herhalen?", "houd dit in de gaten", "doe dit elke eerste maandag tot 15 juni". De routine wordt meteen aangezet, zonder test. In de chat zie je de naam, het schema en het volgende tijdstip, met **Openen** en **Wijzigen**.

Een routine die je bij een to-do aanvraagt, bouwt daarop voort. Bij elke uitvoering leest hij wat die to-do heeft opgeleverd en naar wie je al hebt geschreven, zodat niemand twee keer hetzelfde bericht krijgt. Op de to-do staat "Wordt elke woensdag herhaald", ook als die is afgerond. Tik erop om de routine te openen.

Als er berichten moeten worden geschreven, verschijnen er maximaal drie in één to-do, klaar om te lezen en **Versturen**. Er wordt nooit automatisch iets verstuurd. Een resultaat zonder bericht krijg je als melding. Als de routine niets nieuws vindt, blijft hij stil.

Je kunt er op dezelfde manier naar vragen: "wat doe je elke week voor me?", "zet dat op 9 uur", "pauzeer hem", "voer hem nu uit", "stop met herhalen". Als een antwoord zegt dat iets is ingepland, dan is dat ook zo. The Machine controleert het antwoord aan de hand van je routines voordat je het ziet.

## Wanneer er iets gebeurt

Een routine kan ook worden uitgevoerd wanneer er een bericht binnenkomt. Begin met "telkens wanneer", beschrijf wat er gebeurt, zet er een komma achter en beschrijf wat de routine moet doen: "telkens wanneer een klant een bug meldt, controleer GitHub op bestaande meldingen en bereid een vervolgbericht voor". Voeg een voorwaarde toe met "alleen als": "telkens wanneer er een factuur binnenkomt, maar alleen als die hoger is dan 1.000, voeg hem toe aan mijn spreadsheet".

De test is een **Testen op basis van geschiedenis**: je ziet welke berichten van de afgelopen 14 dagen de routine zouden hebben gestart. Er wordt niets uitgevoerd. In een drukke inbox controleert de routine de nieuwste paar honderd berichten en geeft hij aan hoe ver terug dat was. Als je berichten pas later beginnen, bijvoorbeeld bij een nieuw gekoppeld postvak, zie je waar ze beginnen. Met **Testen op basis van geschiedenis** op de kaart kun je de test opnieuw uitvoeren. Op de kaart staat **Wanneer** en wat er gebeurt, in plaats van een schema.

Met **Probeer het met het nieuwste bericht** wordt de routine echt uitgevoerd voor het nieuwste gevonden bericht. Je ziet het resultaat, wat hij heeft gelezen en wat hij heeft overgeslagen. Er wordt niets verstuurd of opgeslagen. Met **Probeer het bij de volgende** wordt een ander bericht gebruikt.

Wil je op deze manier een skill uitvoeren? Kies dan **Uitvoeren wanneer…** bij de skill onder Leren > Skills. Op de kaart staat de naam van de skill.

De routine bekijkt mails en chats, tenzij je een dienst noemt ("op Slack", "via e-mail") of een meeting ("een uitnodiging voor een meeting"). Noem een adres of domein ("iedereen bij acme.com") om alleen die berichten te volgen. Noem een bedrijf, Werk of Persoonlijk om het bij dat gebied te houden.

De routine bekijkt alleen berichten die binnenkomen nadat je hem hebt toegevoegd of hervat. Hij wordt nooit uitgevoerd voor geïmporteerde geschiedenis, de eerste berichten die een nieuw gekoppeld account binnenhaalt, je eigen berichten of iets dat The Machine heeft gemaakt, zoals een concept van een routine.

Elke uitvoering blijft in het gebied van de berichten die hem hebben gestart. De routine leest alleen berichten uit dat gebied en gebruikt alleen inzichten die The Machine daar heeft opgedaan. Concepten verschijnen, net als bij elke routine, op een to-do voor jou.

Eerst worden eenvoudige voorwaarden gecontroleerd: het soort bericht, de afzender en het gebied. Alleen als je woorden om interpretatie vragen, zoals "meldt een bug", leest een klein AI-model de nieuwe berichten. Dat gebeurt in batches en met een dagelijkse limiet, zodat het betaalbaar blijft.

Berichten in één gesprek starten één uitvoering. Een gesprek dat al een uitvoering heeft gestart, start 12 uur lang geen nieuwe. Een rechtstreeks Slack-bericht telt als één gesprek; bij een kanaal wordt gekeken naar de threads. Een nieuw antwoord van een klant in een Intercom-gesprek telt als een nieuw bericht en wordt door het kleine model gelezen. Als een uitvoering nog bezig is, worden de nieuwe berichten daarin meegenomen.

Op de kaart staat hoeveel uitvoeringen de routine per dag start: maximaal 50, tenzij je een ander aantal kiest. Bij **Wanneer wijzigen** kun je Runs per dag instellen op 20, 50, 100 of Onbeperkt. Als de dagelijkse uitvoeringen op zijn, staat er op de kaart Gepauzeerd voor vandaag en zie je hoeveel berichten zijn overgeslagen. Verhoog de limiet om de routine meteen weer te starten.

Ook met Onbeperkt gelden de dagelijkse limiet voor berichten die het kleine model controleert en je gebruiksbudget. Daarnaast geldt het dagelijkse gebruiksbudget van de routine zelf. Als dat op is, wordt de routine tot morgen gepauzeerd.

Met **Wanneer wijzigen** wissel je tussen een schema en woorden als "telkens wanneer ...". Met **Pauzeren** stopt de routine met kijken. Na **Hervatten** gaat hij verder met wat daarna binnenkomt.

## Sjablonen

Onderaan Routines kun je onder **Sjablonen** met **Toevoegen** een kant-en-klare routine aanzetten. Die wordt meteen één keer uitgevoerd en daarna elke ochtend om 7.30 uur. Spam opruimen wordt elk uur uitgevoerd, Tweedehandsvondsten elke 3 uur, Verbanden leggen, Wat is er veranderd? en Ontdekkingen één keer per week, en Abonnementen en proefperiodes één keer per maand. Op de kaart staan de woorden van de routine, net als bij elke andere routine. Met **Bewerken** kun je de woorden of de naam aanpassen.

Als er veel nieuwsbrieven binnenkomen en Nieuwsbrieven opruimen uitstaat (25 of meer per week, van minstens 5 afzenders), verschijnt er boven je to-do's een regel met het aantal nieuwsbrieven en wat de routine zou doen. Je kunt kiezen uit **Aanzetten** en **Nee, bedankt**.

Spam opruimen wordt op dezelfde manier aangeboden als er in één week minstens 5 mails handmatig naar spam zijn verplaatst. Met **Aanzetten** voeg je de routine toe, net als met **Toevoegen**. Als je **Nee, bedankt** kiest, wordt de routine niet opnieuw aangeboden. Een sjabloon dat je eerder had, wordt nooit opnieuw aangeboden.

Met **Nieuwsbrieven opruimen** wordt per gebied (werk en persoonlijk) één to-do gemaakt met de nieuwsbrieven van de afgelopen dag. Bij elke mail kun je kiezen voor **Houden** of **Afmelden**. Met Afmelden gebruikt de routine de eenkliklink van de mailinglijst, of stuurt hij vanaf jouw adres een afmeldmail als versturen is ingeschakeld. Anders meldt The Machine je af via de pagina van de mailinglijst in zijn eigen browser. Een login, captcha of keuze op die pagina moet je zelf afhandelen. Bij die mail staat waarom, met **Afmeldpagina openen**.

Wil je geen to-do's meer van een mailinglijst, maar wel de mails blijven ontvangen? Zeg dan in de chat van een van die mails: "Voor deze lijst hoeft niets op mijn to-do".

Ontvangstbewijzen, bestellingen en betalingsmeldingen worden overgeslagen. Mails die via een groepsadres binnenkomen, zoals een Google Group, staan onder de naam van de afzender. De routine meldt je nooit af voor de groep. Als de afzender geen eigen afmeldmogelijkheid heeft, staat er bij de mail **Zelf afmelden**.

Met **Spam opruimen** wordt per gebied één to-do gemaakt met mails van onbekende afzenders die op spam lijken. Bij elke mail kun je kiezen voor **Spam** of **Geen spam**. Outlook verplaatst spam naar Ongewenst en Gmail markeert die als spam. De routine controleert elk uur, dus spam staat er meestal al voordat je erbij komt. Nieuwe spam wordt toegevoegd aan dezelfde to-do zolang die openstaat.

Als Gmail alleen-lezen is gekoppeld, zoals op een gehoste Machine, kan de routine geen mail naar spam verplaatsen. In dat geval bevat **Spam** een link waarmee je de mail in Gmail als spam kunt markeren. The Machine onthoudt de afzender dan als spam. Als er geen mailaccount is gekoppeld, staat er **Mail koppelen** in plaats van **Toevoegen**.

Onbekend betekent dat je die persoon nooit hebt geschreven. Een "Re:" telt alleen als gesprek in een thread waarin je zelf hebt geschreven. Mails die via een groepsadres binnenkomen, zoals een Google Group, tellen mee onder de naam van de afzender, nooit onder de groep.

Een afzender waarvoor je **Geen spam** hebt gekozen, wordt in dat postvak niet opnieuw aan je voorgelegd. Als een afzender die je als spam hebt gemarkeerd, op de to-do of in je postvak, opnieuw in dat postvak terechtkomt, verschijnt die in de volgende to-do als **Eerder als spam gemarkeerd**, met **Spam** al geselecteerd. Met één tik bevestig je dat.

Met **Spam** wordt alleen die e-mail verplaatst, nooit de rest van het gesprek. Mails via een groep of mailinglijst worden elke keer opnieuw beoordeeld. Mails die je zelf naar spam hebt verplaatst, helpen de routine ook om vergelijkbare mails te herkennen.

Er verandert niets totdat je dit bevestigt op de to-do of ja zegt in [Talk](talk-live.md). Tik op een afzender om eerst de e-mail te lezen. De mail blijft ongelezen en er verandert niets. Je kunt een nieuwsbrief lezen terwijl de afbeeldingen laden. Vanuit Spam opruimen worden afbeeldingen van het web niet geladen, zodat de afzender niet kan zien dat de mail is geopend.

Afzenders waarover je een keuze hebt gemaakt, worden niet opnieuw aan je voorgelegd. Op een dag zonder nieuwsbrieven of spam wordt geen to-do gemaakt. Deze to-do's versturen nooit een melding.

Zodra je voor elke afzender een keuze hebt gemaakt, geeft de to-do aan dat hij klaar is en staat **Als gedaan markeren** erop.

Met **Dagelijks overzicht** krijg je één keer per dag één to-do met de paar nieuwsbrieven die je aandacht waard zijn. Bij elke nieuwsbrief staat kort waarom die voor jou relevant is. Tik erop om de e-mail te lezen of kies **Openen in je mail**. Het gaat alleen om nieuwsbrieven, nooit om mails van mensen, ontvangstbewijzen of afzenders waarvoor je je hebt afgemeld. Ook mails die je al hebt gelezen worden overgeslagen. Als er niets uitspringt, wordt er geen to-do gemaakt.

De routine leert waar je interesse in hebt op basis van wat je opent, met een ster markeert of ongelezen archiveert, en van **Meer zoals dit** en **Minder zoals dit** bij elke suggestie. De onderwerpen waarop hij let, staan op de kaart van de routine onder **Meer over** en **Minder over**. Verwijder een onderwerp met × of voeg zelf onderwerpen toe. Onderwerpen met een stippellijn heeft de routine zelf geleerd. Een nieuw overzicht vervangt het openstaande overzicht. Er wordt nooit een melding verstuurd.

De routine leest alleen de afzender, het onderwerp en het begin van elke nieuwe nieuwsbrief. Daarna stelt hij je AI één korte vraag over de nieuwsbrief, met een dagelijkse limiet zodat het betaalbaar blijft. Met **Wanneer wijzigen** stel je het tijdstip in. Zodra je de woorden aanpast, werkt de routine op basis van jouw woorden, net als elke andere routine.

Met **Verjaardagen** wordt voor elk hecht contact met een verjaardag vandaag een to-do gemaakt. Het gaat om mensen aan wie je zelf schrijft, zoals vrienden, familie en vaste contacten. Bij elk contact staat een korte begroeting, opgesteld in de taal waarin je meestal met diegene praat, bijvoorbeeld in de WhatsApp-chat of e-mailthread. De begroeting wordt alleen verstuurd als jij dat doet. Op een dag zonder verjaardagen wordt geen to-do gemaakt.

Verjaardagen komen uit je agenda's (verjaardagsevenementen van Google en de verjaardagsagenda, die elke ochtend wordt gelezen, ook als die niet is gesynchroniseerd, en de verjaardagsagenda van Outlook), je Google-contacten op een zelfgehoste Machine en een datumveld met de naam Birthday bij iemand in de Graph. Als er nergens een verjaardag staat, geeft het resultaat **Nog geen verjaardagsgegevens** weer, samen met uitleg over hoe je die kunt toevoegen.

**Verjaardagen importeren uit Facebook**: zodra Verjaardagen is ingeschakeld, biedt een to-do aan om de verjaardagenpagina van Facebook te lezen. Tik op **Importeren**. The Machine opent de pagina in zijn browser, scrolt tot alle maanden zijn geladen en leest de naam en verjaardag van elke vriend. Je ziet hoeveel verjaardagen hij heeft gevonden en wie overeenkomt met mensen in je Graph op basis van voor- en achternaam. Namen die bij meer dan één persoon horen, worden overgeslagen en vermeld.

Alleen met **Opslaan** worden de gegevens bewaard op de pagina van elke persoon: de verjaardag en de Facebook-profielfoto van iemand die nog geen foto heeft. Een verjaardag of foto die je daar instelt, blijft staan. Een bestaande foto wordt nooit vervangen. Er wordt niets naar Facebook geschreven.

De routine importeert niet automatisch opnieuw. Daarvoor gebruik je **Opnieuw importeren** op de to-do. Je moet in de browser bij Facebook zijn ingelogd. Zo niet, tik dan op **Inloggen bij Facebook** op de to-do en log daar in. Zodra je bent ingelogd, leest de routine de pagina vanzelf. The Machine logt nooit voor je in.

Vrienden die niet in je Graph staan, worden geteld en er worden een paar namen getoond. Met **… toevoegen als persoonlijke contacten** voeg je ze allemaal tegelijk toe, ook nadat je op Opslaan hebt getikt. Elk contact krijgt een naam en verjaardag en wordt nooit gedeeld met een Werk-Fleet. Een naam die al voorkomt in je Graph, of van iemand die je permanent hebt verwijderd, wordt overgeslagen. Je krijgt alleen verjaardagsherinneringen voor mensen aan wie je schrijft.

Met **Ongedaan maken** op de to-do verwijder je precies die mensen weer, ook nadat je **Opnieuw importeren** hebt gebruikt.

**Abonnementen en proefperiodes** leest één keer per maand je ontvangstbewijzen, facturen en verlengingsmeldingen en zet je abonnementen in één to-do. Je ziet de kosten, de volgende afschrijving en een melding als een proefperiode afloopt of de prijs stijgt. Alleen abonnementen waar de routine zeker van is, worden vermeld. Als er niets wordt gevonden, wordt er geen to-do gemaakt.

Kies per abonnement **Houden** of **Opzeggen**. Een abonnement dat je houdt, wordt niet opnieuw voorgelegd, tenzij de prijs verandert. Met **Opzeggen** krijg je de opzegpagina of een concept waarin je vraagt om het abonnement op te zeggen. Dat wordt pas verstuurd als jij dat doet. Tussen uitvoeringen door controleert de routine elke dag of er binnen 7 dagen een proefperiode afloopt of een verlenging wordt afgeschreven. Als dat zo is, wordt er een to-do gemaakt.

Wil je dat het abonnement op de website wordt opgezegd, bijvoorbeeld door over te stappen op een gratis abonnement? Vraag dat dan in de chat van de to-do. Je vraag geldt als toestemming. The Machine handelt dit af in zijn browser. Alles wat buiten je verzoek valt, wacht op jouw bevestiging (zie [Doe het](do-it.md)).

**Contact houden** herinnert je af en toe eraan om contact op te nemen met iemand die je na aan het hart ligt, maar alleen als daar een goede reden voor is. Kies op de kaart uit een korte lijst met mensen met wie je zelf over en weer schrijft, al maanden lang. Tik op **Iemand anders** om op naam of adres iemand anders in je Graph te zoeken. Met Enter voeg je de bovenste overeenkomst toe en met Esc sluit je het venster. Werkcontacten en collega's staan niet in de lijst. Verwijder iemand met ×.

Je krijgt alleen een herinnering als je iemand veel langer dan normaal niet hebt gesproken en er iets concreets is om te zeggen: nieuws dat diegene heeft gedeeld, ook uit het overzicht op diens pagina, een belofte die nog openstaat of een bericht waarop je nooit hebt geantwoord.

Nieuws met een datum in de toekomst, zoals een verhuizing volgende maand, wordt vlak na die datum opnieuw bekeken, samen met de nieuwste berichten. Er wordt één to-do gemaakt met de reden en een kort bericht, opgesteld in de taal waarin je meestal met diegene praat. Het bericht wordt alleen verstuurd als jij dat doet. Als er niets te zeggen is, wordt er geen to-do gemaakt.

De routine stuurt hooguit twee herinneringen per week en één per persoon per maand. Je krijgt er geen voor iemand met wie je onlangs hebt gesproken. Met **Niet nodig** wordt er voor die persoon langer gewacht. Elke keer wordt die wachttijd langer.

De routine verstuurt nooit een melding en blijft Persoonlijk. Hij wordt nooit gedeeld met een Werk-Fleet, gebruikt nooit werk als basis (wat je werkaccounts hebben ontvangen, of een belofte of feit over werk) en stelt een bericht op in een gesprek buiten het werk als je dat hebt.

**Tweedehandsvondsten** volgt een zoekopdracht op een tweedehandssite, zoals Marktplaats, Vinted, eBay of Facebook Marketplace. Zoek op de site met de gewenste filters, kopieer het adres van de resultaten en plak het na **Toevoegen**. Je kunt desgewenst filters in je eigen woorden toevoegen, zoals “onder 300, binnen 30 km, geen ‘voor onderdelen’”. Elke zoekopdracht is een aparte routine. Voeg de routine dus opnieuw toe voor een volgende zoekopdracht.

Elke 3 uur opent de routine de zoekopdracht in de eigen browser van The Machine en zoekt hij naar advertenties die hij nog niet eerder heeft gezien. Prijs, afstand en woorden die je wilt uitsluiten, worden eerst gecontroleerd met gewone code.

Elke nieuwe advertentie die aan de voorwaarden voldoet, wordt geopend. Je AI beoordeelt de staat aan de hand van de foto en beschrijving, en de verkoper aan de hand van beoordelingen, score en accountleeftijd. De goede vondsten komen in één to-do, met foto, titel, prijs en een oordeel van één regel. Tik op een vondst om de advertentie in de browser van The Machine te openen.

Zolang de to-do openstaat, worden nieuwe vondsten bovenaan toegevoegd, loopt het aantal op en krijg je opnieuw een melding, want goede deals zijn snel weg. Markeer de to-do als gedaan om nieuwe vondsten in een nieuwe to-do te laten verschijnen. Als een uitvoering niets goeds vindt, verandert er niets.

De routine blijft zuinig en beleefd: hij leest de zoekopdracht één keer per uitvoering, opent maximaal 6 advertenties per uitvoering met een pauze ertussen en controleert maximaal 40 advertenties per dag voor al je zoekopdrachten samen. Elke controle is één korte vraag aan je AI met één foto. De eerste uitvoering controleert de nieuwste advertenties en markeert de rest als gezien. Latere uitvoeringen tonen dus alleen nieuwe advertenties.

Als de site je vraagt om in te loggen, een robotcontrole toont of het lezen blokkeert, staat dat op een to-do, met **Openen** om de site in de browser van The Machine te bekijken. Log zelf in of voer daar zelf de controle uit. Bij de volgende uitvoering leest de routine de site opnieuw. The Machine logt nooit voor je in, lost nooit een controle voor je op en neemt nooit contact op met een verkoper, biedt nooit en koopt nooit iets.

Met **Zoekopdracht wijzigen** op de kaart van de routine kun je een nieuw adres of nieuwe filters instellen. Met **Wanneer wijzigen** kies je een ander schema, zoals "elke 6 uur".

**Nabestellingen** leest bestelbevestigingen van webwinkels in je mail en houdt bij welke producten je steeds opnieuw koopt, zoals koffie, dierenvoer of vitamines. Als je iets waarschijnlijk opnieuw nodig hebt, maakt de routine een to-do met het product, de winkel, de laatste prijs en wanneer je het voor het laatst hebt gekocht.

Met **Afrekenen in de winkel** opent de routine [de betaalpagina van de winkel](shop.md) met hetzelfde product en dezelfde hoeveelheid, als The Machine de overeenkomst kan controleren. Zo niet, dan opent hij de productpagina. Controleer je bestelling en betaal op de website van de winkel. The Machine koopt nooit iets voor je.

De routine heeft minstens drie bestellingen van hetzelfde product met een regelmatig interval nodig. Een eenmalige aankoop of een afwijkend interval leidt dus niet tot een to-do. Voorlopig leest de routine winkels die op Shopify draaien. Je AI leest alleen nieuwe bestelmail van die winkels, met één korte vraag per uitvoering. Deze to-do's versturen nooit een melding. Als je het product opnieuw bestelt, wordt de openstaande to-do gesloten.

**Verbanden leggen** leest één keer per week je recente threads naast elkaar en zoekt naar werk dat je alleen opmerkt als je losse threads combineert. Drie klanten melden bijvoorbeeld dezelfde bug en in een andere thread staat de oplossing, of een familiedatum valt samen met een reservering.

De routine maakt maximaal vier to-do's per week. Bij elke to-do staan de berichten waarop het verband is gebaseerd en een concept of plan. Werk en Persoonlijk worden nooit gecombineerd. Een zwak verband, een datum die al voorbij is of iets dat al op een to-do staat, leidt niet tot een nieuwe to-do. Threads die al eens zijn gecombineerd, worden niet opnieuw gecombineerd. Als er een week lang niets duidelijks is, staat er **Niets nieuws**.

De routine leest elke thread één keer en leest hem pas opnieuw als er een nieuw bericht binnenkomt. Een week kost je AI daardoor maar een paar korte vragen. Met **Nu uitvoeren** start je de routine meteen. Met **Probeer het** onder **Bewerken** zie je wat de routine zou maken, zonder dat er to-do's worden gemaakt.

**Wat is er veranderd?** vergelijkt elke week nieuwe berichten met oudere berichten in je e-mail en chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom en meer), ook met elkaar. Een WhatsApp-bericht kan bijvoorbeeld iets veranderen aan wat er maanden geleden in een e-mail stond. Werk en Persoonlijk worden nooit met elkaar vergeleken. Deze routine is nog niet voor iedereen beschikbaar. Hij staat alleen onder Sjablonen op Machines waarop hij is ingeschakeld.

Een functie die je hebt uitgebracht kan een bezwaar van een koper wegnemen, een aanbeveling kan aansluiten bij een nieuwe behoefte of een beslissing die je hebt uitgelegd kan berusten op een aanname die niet meer klopt.

In een to-do staat duidelijk wat er is veranderd en waarmee je dat vergelijkt, zoals "Acme zegt nu dat de export beschikbaar is; in hun e-mail van maart stond dat die ontbrak" of "je WhatsApp-bericht van maart". De to-do bevat beide berichten en een concept of vergelijking.

Er wordt niets automatisch verstuurd. Check-ins, jubilea, nieuwsbrieven en nieuws zonder verandering leiden niet tot een to-do. Met **Niet nodig** sluit je die eerdere thread uit, ook als er een nieuwe update binnenkomt. De routine controleert een steekproef en maakt maximaal vier to-do's per week, dus hij kan een verband missen. Met **Stoppen** beëindig je de controles.

**Ontdekkingen** zoekt elke week op het web naar dingen die van invloed kunnen zijn op je werk: een subsidie of deadline die bij je werk past, een regel die gevolgen heeft voor een project of een beter hulpmiddel voor een probleem op je to-do's. De routine gebruikt je projecten, to-do's die al dagen openstaan, wat hij over je heeft geleerd en je interesses voor het overzicht. Het is heel normaal dat er niets wordt gevonden. In dat geval wordt er geen to-do gemaakt.

Werk en Persoonlijk worden apart bekeken. Elke vondst wordt daar een stille to-do met een korte uitleg en links naar bronnen. De routine zoekt niet twee keer per week naar hetzelfde en toont je een pagina nooit twee keer. Met **Niet nodig** en een reden kun je de routine bijsturen. Twee vondsten over hetzelfde onderwerp zijn genoeg om te stoppen met zoeken. Met **Doe het** bij een vondst worden alleen gegevens gelezen en concepten opgesteld. Aanmelden of iets versturen gebeurt pas na jouw toestemming.

Een zoekopdracht bevat alleen gewone Engelse woorden, woorden uit je onderwerpen voor het overzicht en dit jaar of volgend jaar, zoals “small software firm innovation grant”. Alle andere woorden worden weggelaten: namen van mensen, bedrijven, projecten en plaatsen, e-maildomeinen, nummers en adressen. Aangepaste woorden sturen waar de routine naar zoekt, maar hij blijft op zijn eigen code draaien. Ze veranderen nooit wat een zoekopdracht mag versturen.

Zoekopdrachten verlopen via de webzoekfunctie die je Machine al gebruikt. Elke uitvoering heeft een limiet voor zoekopdrachten en AI-gebruik en stopt zodra die is bereikt.

Zolang de routine van een sjabloon de woorden van het sjabloon gebruikt, draait hij op eigen code, zonder je AI-abonnement. Bij Spam opruimen worden nieuwe mails van onbekende afzenders eerst met code op een lijst gezet. De routine stelt je AI alleen één korte vraag als er zulke mails zijn. Bij Contact houden stelt de routine alleen vragen over de een of twee mensen die hij heeft geselecteerd. Een nieuwe naam verandert daar niets aan. Zodra je de woorden aanpast, werkt de routine op basis van jouw woorden, net als elke andere routine.

Nieuwsbrieven opruimen en Spam opruimen leveren nog steeds dezelfde to-do op, met een keuze per mail. Een aangepaste versie van Verjaardagen toont het resultaat en maximaal één concept, niet een to-do per persoon. Met **Terug naar het sjabloon** onder **Bewerken** herstel je de oorspronkelijke woorden.

## Wat een routine doet

Op het geplande tijdstip leest je Machine wat hij nodig heeft, zoals je berichten, meetings en de Graph, en zet hij het resultaat op de pagina Routines. Elk resultaat heeft de status **Klaargezet**, **Niets nieuws** (met uitleg) of **Lukte niet** (met uitleg). Een uitvoering die eindigt zonder resultaat telt als mislukt, nooit als afgerond.

Routines lezen alleen: je berichten, webpagina's, GitHub en sites zoals X in de browser. Ze versturen niets, antwoorden niet, plaatsen niets en veranderen niets. Ze openen pagina's die ze vinden in wat ze lezen of in een zoekopdracht, gewone webadressen en bekende sites. Ze openen nooit een adres dat is verzonnen om gelezen informatie mee te sturen. Alleen een sjabloon verandert e-mail, en alleen wat je op de bijbehorende to-do bevestigt.

Als een routine eindigt met het plaatsen van een bericht of het versturen van een mail, doet hij alles tot die stap en toont hij het concept, bijvoorbeeld **Zou plaatsen op X:**. Na een echte uitvoering krijg je het als to-do om goed te keuren. Bij een test wordt het alleen getoond.

De naam geeft aan waar de routine over gaat en waar het resultaat terechtkomt. Met **Van je routine** eronder open je de routine. De knop geeft aan wat de volgende stap is, bijvoorbeeld **Bericht voorbereiden**. Daarmee wordt het bericht klaargezet, niet geplaatst. Je plaatst het zelf vanuit het resultaat. Als The Machine het niet voor je kan plaatsen, opent de knop daar de pagina waarop je dat kunt doen.

De to-do komt in het gebied van het account van waaruit het bericht wordt verstuurd, bijvoorbeeld Werk voor het X-account van je bedrijf. Je hoeft hem dus nooit te verplaatsen.

Een uitvoering kan rekening houden met je [skills](skills.md) die aanstaan. Op basis van de taak van de routine worden alleen passende skills helemaal gelezen. Je ziet welke skills zijn gebruikt onder **Gebruikt:**. Een skill verstuurt nooit iets en verandert nooit iets namens een routine.

Je routines staan onder **Je routines**, onder eventuele suggesties. Een lang resultaat wordt ingeklapt tot een korte preview. Met **Meer tonen** of door erop te tikken open je het hele resultaat.

Elke uitvoering kent het vorige resultaat en kan daardoor aangeven wat er sindsdien is veranderd.

Na een goede uitvoering kan je Machine zelf een recept schrijven voor terugkerende leesacties, zoals welke mails of GitHub-wijzigingen hij moet bekijken. Bij volgende uitvoeringen leest hij die eerst met gewone code. De AI kiest alleen wat belangrijk is en schrijft het resultaat, met minder tokens. Een recept leest alleen. Als het niet meer werkt, leest de routine zelfstandig verder en herstelt hij het recept. Je vindt het onder **Geavanceerd: scriptstappen** in het ⋯-menu.

## Gemiste dagen

Als je Machine uitstaat of bezig is, worden gemiste uitvoeringen niet opgestapeld. Alleen de nieuwste uitvoering wordt één keer gestart. Elke datum wordt één keer uitgevoerd, ook na een herstart.

Routines worden één voor één uitgevoerd en wachten als je AI-abonnement weinig gebruiksruimte heeft, net als al het werk op de achtergrond. Met **Nu uitvoeren** start je de routine meteen, vóór ingeplande uitvoeringen. Zodra het resultaat klaar is, verschijnt het op de kaart. Als een uitvoering vastloopt of die dag niet kan starten, wordt aangegeven dat het niet is gelukt. De volgende uitvoering probeert het opnieuw.

Als een uitvoering wordt onderbroken door een herstart, verbindingsverlies of een AI-dienst die het te druk heeft, probeert je Machine het diezelfde dag opnieuw: na 1, 10, 30 en 120 minuten, en zodra er binnen de limiet van je AI-abonnement weer ruimte is. Op de kaart staat wanneer dat gebeurt. Het blijft de enige uitvoering voor die datum, dus je krijgt nooit twee resultaten. Wil je niet wachten? Klik op **Nu uitvoeren**.

Als het daarna nog steeds niet lukt of de dag voorbij is, staat op de kaart waarom. Met **Nu uitvoeren** start je de routine opnieuw. Bij een routine die wordt uitgevoerd wanneer er iets gebeurt, heet die knop **Opnieuw uitvoeren**.

## Wijzigen of stoppen

Je vindt deze opties in het ⋯-menu van de routine. Met **Bewerken** wijzig je de naam en wat de routine doet. De uitvoeringstijden en eerdere resultaten blijven hetzelfde. Met **Wanneer wijzigen** stel je een nieuw schema in je eigen woorden in, zoals "elke werkdag om 8 uur". Beide opties hebben **Opslaan** en **Annuleren**. Op een computer kun je ook op Esc drukken of buiten het venster klikken om te annuleren.

Met **Probeer het** onder **Bewerken** voer je de nieuwe woorden één keer uit en zie je het resultaat daar. De routine blijft hetzelfde totdat je op **Opslaan** tikt.

Met **Pauzeren** stop je de uitvoeringen totdat je op de kaart **Hervatten** kiest. Gepauzeerde routines staan onder **Gepauzeerd**, onder je routines. Gemiste uitvoeringen tijdens de pauze worden achteraf niet gestart. Met **Stoppen** beëindig je een routine definitief.

Je kunt maximaal 20 routines hebben, inclusief gepauzeerde routines. Stop een routine om een nieuwe toe te voegen.

Als je **Wijzigingen vragen** gebruikt op de to-do van een routine of iets in de chat ervan schrijft, en je opmerking voor elke uitvoering bedoeld is, zoals "gebruik nooit emoji's", biedt de to-do **Ook de routine aanpassen** aan. Je vindt die optie op de to-do en in de chat onder het antwoord. Je ziet welke woorden in de routine veranderen. De routine wordt pas aangepast als je op **Aanpassen** tikt. Met **Zo laten** blijft de routine ongewijzigd. Als je alleen het concept wilt aanpassen, wordt de optie niet getoond.

## Geavanceerd: scriptstappen

Je hebt geen script nodig. Beschrijf in je eigen woorden wat de routine moet doen en je Machine zoekt uit hoe.

Voor gevorderde gebruikers kan een routine ook eigen opdrachten op je Machine uitvoeren. Kies daarvoor **Geavanceerd: scriptstappen** in het ⋯-menu. Met **Bewerken** worden de stappen alleen getoond als er al een routine is. Met **Gegevens ophalen** voer je eerst een opdracht uit, in de map van die opdracht (of in je thuismap als die map leeg is) en maximaal het ingestelde aantal seconden. De uitvoer wordt aan de routine doorgegeven. Zonder verdere instructies is de uitvoer het resultaat.

Als twee uitvoeringen op dezelfde manier mislukken, controleert je Machine of een skill uitstaat, een opdracht of map ontbreekt of niet toegankelijk is, of een zoekpagina ontbreekt. Als dat zo is, krijg je één melding en wacht de routine. Open hem om het probleem op te lossen. Automatische uitvoeringen worden hervat zodra de instellingen weer kloppen. Een gepauzeerde routine blijft gepauzeerd.

Tijdelijke storingen, gebruikslimieten, time-outs van de browser en **Niets nieuws** zetten een routine niet stil. **Probeer het** telt niet mee voor de twee mislukte uitvoeringen.

Met **Controle** wordt het resultaat na de uitvoering gecontroleerd. Als de controle eindigt met een fout, toont de uitvoering **Lukte niet** met de melding van de controle. Een opdracht voor Gegevens ophalen die mislukt, wordt op dezelfde manier weergegeven.

Een opdracht bestaat uit één regel en wordt zonder shell uitgevoerd. Pijpen en variabelen zijn dus niet mogelijk. Scriptstappen zijn van jou en worden alleen ingesteld op je dashboard. Bij een test en **Probeer het** wordt Gegevens ophalen ook uitgevoerd. Je krijgt daar een melding van, maar er wordt niets verstuurd of opgeslagen. Een routine verstuurt nooit iets, dus een scriptstap mag alleen lezen.

## Vanuit je OpenClaw-taken

Als je eerder geplande taken in OpenClaw hebt gemaakt, leest je Machine ze, maar verandert hij ze nooit. Hij stelt taken die geschikt zijn voor als routines onder **Voorgesteld**. Elke taak is één keer uitgevoerd, dus je ziet een echt resultaat.

Je Machine bewaart je aanpassingen aan de taak en laat weg wat de taak heeft verstuurd of geplaatst. Een taak die een script uitvoerde of gegevens uit een scripttaak las, neemt die mee als Gegevens ophalen. Met **Toevoegen** wordt er een routine van gemaakt. Met **Nee, bedankt** wordt er nooit meer naar die taak gevraagd. Een taak die je eraan herinnerde iets te doen, wordt als terugkerende to-do aangeboden op de pagina To-do's.

Voordat je een suggestie toevoegt, kun je die aanpassen zoals elke routine. Gebruik daarvoor **Bewerken** en **Wanneer wijzigen** in het ⋯-menu. Met **Opnieuw uitvoeren** voer je de taak meteen uit met de huidige woorden, bijvoorbeeld om na een rustig weekend nieuwere resultaten te zien. De routine leest alleen en wordt één keer uitgevoerd per tik. Het nieuwe resultaat vervangt het vorige.

Als de chat van een to-do eerder zo'n taak voor je heeft gemaakt, wordt die ook onder **Voorgesteld** aangeboden, met een link naar de to-do. Met **Toevoegen** wordt de oude taak meteen uitgezet, zodat er niets dubbel wordt uitgevoerd.

Er staan maximaal drie andere suggesties tegelijk klaar. Na een week met goede uitvoeringen vraagt de routine **De oude OpenClaw-taak uitzetten?**. De oude taak wordt alleen uitgezet als je op **Uitzetten** tikt. Je kunt hem weer aanzetten in OpenClaw. Met **Houden** blijven beide routines actief.

## Op basis van wat je doet

Je Machine merkt ook werk op dat je volgens een vast patroon doet en stelt daar een routine voor voor onder **Voorgesteld**, ook als je OpenClaw niet gebruikt. Hij kijkt naar:

- dezelfde vraag die je drie keer of vaker achter elkaar stelt, zoals "geef elke maandag een overzicht van de openstaande supporttickets";
- een mail die je regelmatig verstuurt, zoals een wekelijks verslag aan je team;
- nieuwsbrieven en updates die elke week blijven binnenkomen;
- een druk Slack-kanaal waarin anderen elke week schrijven;
- mails die je één voor één doorstuurt naar dezelfde persoon, zoals mails van school of een club naar je partner. Een wekelijks overzicht bespaart je het doorsturen;
- hetzelfde verzoek dat je regelmatig afhandelt, zoals een maandelijkse goedkeuring voor dezelfde persoon.

Bij elke suggestie staat wat je Machine heeft gezien, zoals "4 keer achter elkaar gevraagd" of "6 mails doorgestuurd naar Sam in 3 weken". De taak is één keer uitgevoerd, dus je ziet een echt resultaat. Denk bijvoorbeeld aan een overzicht voor je team, een briefing voor een wekelijkse call, een support- of ontwikkelaarsrapport, een overzicht van je cijfers of een overzicht van de nieuwsbrieven die je ontvangt.

Je Machine stelt alleen iets voor dat specifiek voor jou is en duidelijk nuttig lijkt. Een nieuwsoverzicht gaat bijvoorbeeld alleen over je eigen nieuwsbrieven, nooit over nieuws in het algemeen. Als niets geschikt is, krijg je geen suggestie.

Je Machine kijkt maximaal één keer per dag en doet maximaal één nieuwe suggestie per week, zonder melding. Met **Nee, bedankt** wordt die suggestie niet opnieuw getoond. Doorgestuurde mails en antwoorden blijven bij het account waarmee ze zijn verstuurd, zodat Werk en Persoonlijk niet worden gecombineerd. Alles blijft op je Machine. Een to-do die je volgens een vast patroon afsluit, wordt als terugkerende to-do aangeboden.

## Routines en terugkerende to-do's

Het hangt ervan af wie het werk elke keer doet. Doe jij het zelf? Dan komt een [terugkerende to-do](recurring.md) steeds terug. Doet je Machine het? Dan is het een routine, ook als jij het concept nog moet goedkeuren. Als je er in een chat om vraagt, kiest de routine de juiste optie. Gebruik een terugkerende to-do voor "betaal de huur op de eerste" en een routine voor "vertel me elke vrijdag welke deals stil zijn gevallen".
