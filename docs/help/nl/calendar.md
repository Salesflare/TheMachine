---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do’s met een deadline, gesnoozede to-do’s en beloftes.
covers: tab:calendar
code: dashboard.html, dashboard/todos-trips.js, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 7f64182a89928d0b
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda’s die je hebt gekoppeld,
- to-do’s met een deadline op die dag en gesnoozede to-do’s op de dag dat ze terugkomen,
- check-ins over werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit boekings- en ticketmails.

Een meeting in twee agenda’s wordt één keer getoond. Een agenda die iemand met je heeft gedeeld, toont diens afspraken gedimd en met de voornaam erbij. Die leiden nooit tot een to-do. Afspraken die de hele dag of meerdere dagen duren, worden op elke dag waarop ze vallen als dagvullend getoond. In Agenda staat een reis bovenaan elke dag. In Week en Maand loopt er één balk over de dagen, bijvoorbeeld ‘Reis naar Lissabon’.

Een gezamenlijk plan is één belofte, met ‘Met’ en de naam van die persoon erbij. Een belofte over een meeting die die dag plaatsvindt met dezelfde persoon staat op de rij van die meeting.

**Te laat** staat bovenaan. Bij een meeting met een open to-do staat **Voorbereiding klaar**, **Wordt voorbereid** terwijl The Machine eraan werkt, of **To-do**. Een to-do die afgerond lijkt (je hebt al gereageerd of de uitvoering heeft vastgesteld dat hij klaar is) wordt niet getoond als **Deadline**.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scrol omlaag voor latere dagen of omhoog (of tik op **Eerdere dagen tonen**) voor eerdere dagen. Je kunt terug tot een week voordat je je agenda hebt gekoppeld. Bovenaan staat vanaf welke dag. Zodra je [geschiedenis](history.md) is ingeladen, kun je ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie items per dag. Op een telefoon zie je stippen. Tik erop om de afspraken van die dag te bekijken.

Met **Vandaag**, ‹ en › bovenaan blader je door weken of maanden. De weergave die je kiest, wordt onthouden op dat apparaat.

In het weekraster staan afspraken op hetzelfde tijdstip naast elkaar, zodat ze leesbaar blijven. De rest wordt weergegeven als **+N**. Tik daarop om die dag in Agenda te openen.

## Iets openen

Klik op een rij om de chat van de to-do, de belofte, de reis of het evenement, of de meeting te openen. Bij een meeting die je hier niet kunt wijzigen, zoals die van iemand anders of een meeting met genodigden, zie je de details: wanneer, waar en met wie. Iemand die je Graph kent, en de organisaties en projecten waaraan de meeting is gekoppeld, linken naar hun pagina. Als de uitnodiging geen naam vermeldt, wordt de persoon weergegeven met de naam die je Graph voor die persoon heeft, of anders met diens e-mailadres.

Bij een meeting met een to-do opent de rij de meeting. Het label (**To-do**, **Voorbereiding klaar**) opent de to-do. Op een telefoon open je de meeting en tik je onder **To-do** op de to-do.

Met **Openen in Google Calendar** (of **Openen in Outlook**) in het menu **⋮** rechtsboven open je de afspraak daar. Alleen bekijken brengt niets in beweging.

Een vergaderruimte die bij een meeting is geboekt, staat onder ‘waar’ en wordt nooit als persoon of in je Graph weergegeven.

Een meetinglink wordt weergegeven met de naam van de dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden die aan een Google Calendar-uitnodiging zijn toegevoegd, staan onder **Bestanden**. Elk bestand linkt naar de plek waar het staat. Je Machine bewaart alleen de titel en de link, nooit het bestand.

## Reizen en evenementen

Wanneer er een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, ferry, huurauto, taxi of luchthavenparking in je e-mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor één reis komen samen op één reis, uit al je mailboxen: de trein naar de luchthaven, de vluchten, de auto, het verblijf en de terugreis. Boekingen worden samengevoegd als hun datums overlappen of als de ene eindigt waar de andere begint.

De reis wordt als één balk over de dagen weergegeven. Open de reis om elke boeking op tijdsvolgorde te zien, met de tijden, het adres, de boekingscode en de zitplaats.

Tickets voor een concert, wedstrijd, festival of conferentie vormen één evenement per gebeurtenis, met de locatie, boekingscode, zitplaats en het aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan hetzelfde evenement toegevoegd. Een evenement dat via je werkmailbox is geboekt, is Werk. Anders is het Persoonlijk. Tickets voor iets dat tijdens een reis plaatsvindt, worden aan de reis toegevoegd.

Voor een reis die nog moet plaatsvinden, laat je Machine zien wat er ontbreekt, zoals **Geen verblijf geboekt voor 2 nachten**, of dat er niets is geboekt van de luchthaven naar je hotel. Die regels zijn gedimd en hebben het label **Geen boeking**. Bij een reis zonder verblijf staat op de pagina alleen **Geen verblijf gevonden in je e-mail**. Misschien verblijf je bij vrienden.

- Bij elke regel staat van wie de boeking komt, bijvoorbeeld **Van Example Tickets**. Klik erop om die e-mail te openen.
- Als er een to-do uit de e-mail is gemaakt, bijvoorbeeld om de tickets te betalen, zie je die via **De to-do openen**.
- Een gewijzigde boeking werkt de bijbehorende regel bij. Een geannuleerde boeking verdwijnt. Als alle boekingen zijn geannuleerd, verdwijnt ook de reis of het evenement.
- Een terugbetaling die op zich laat wachten, krijgt een eigen to-do. Als daarin de boekingscode staat van iets op de reis, staat **De to-do openen** bij die regel.
- Een boeking voor iemand anders, zoals een vlucht van een collega die naar jou is doorgestuurd, komt niet bij je reizen te staan.

### Je volgende reis boven je to-do’s

Vanaf een week voor een reis tot die is afgelopen, staat er één regel boven je to-do’s. Daarop staan de datums en vervolgens de vlucht, trein, bus of ferry van morgen of vandaag, met de tijd en zitplaats. Als een e-mail een tijd wijzigt, toont de regel twee dagen lang de nieuwe en de oude tijd.

Als je voor sommige nachten wel en voor andere geen verblijf hebt, verschijnt de regel twee weken van tevoren en wordt dat vermeld, bijvoorbeeld **1 nacht zonder verblijf**. De balk in Agenda toont dat aantal ook.

Tik op de regel om de reis te openen. **×** verbergt de reis op al je apparaten. Het is geen to-do en er wordt nooit een melding verstuurd. Op een Machine die je zelf host, schakel je dit in met `trip_line` in `config.json`.

### Hoe boekingen worden gelezen

De meeste bevestigingen bevatten hun gegevens in een formaat dat je Machine zonder AI kan lezen. Bij een bevestiging die dat niet heeft, zoals een doorgestuurde e-mail of een kleine boekingssite, leest je [model](model.md) de e-mail op de achtergrond, een paar tegelijk. Als je bijna aan je gebruikslimiet zit, wacht het daarmee. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond gelezen zodra die geschiedenis is ingeladen.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** is de samenvatting: beslissingen en actiepunten. **Transcript** is woord voor woord wat er is gezegd. Het transcript is in eerste instantie ingeklapt en toont de duur. Tik op **Tonen** om het te openen.

Als de notities of het transcript niet laden, probeert de app dat ongeveer een halve minuut lang automatisch opnieuw. Tik daarna op **Opnieuw proberen**.

Voor beide zijn er aparte opties: **Notities toevoegen** of **Transcript toevoegen**, **Bestand uploaden** voor een Markdown- of tekstbestand, **Bewerken** en **Verwijderen** (tik twee keer). Wat je aan het ene toevoegt, blijft daar staan. Bij een meeting die je kunt wijzigen, open je ze via **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) of [Notion](notion.md) is gekoppeld, verschijnen de notities daarvan onder Notities en het transcript onder Transcript, met het label **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola**, **Van Fireflies** of **Van Notion**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide aanwezig zijn, worden ze allebei getoond.

Notities kunnen ook worden toegevoegd aan de agenda-afspraak van de meeting zelf, nadat die is begonnen, of via e-mail van Zoom of Gemini. Na afloop van de meeting maakt The Machine daar alleen to-do’s van voor duidelijke vervolgstappen. Als dezelfde notities op twee manieren binnenkomen, ontstaat er één to-do, met de meeting als bron: ‘Bron: notities van’ de meeting.

Beloftes die tijdens een meeting aan jou worden gedaan, tellen ook mee als ze in notities staan die een collega doorstuurt. Twee dingen worden eerst gecontroleerd: iemand met wie je nooit eerder te maken had die zegt dat je akkoord bent gegaan met onbetaald werk, een lagere prijs of een betaling, en een verzoek om dingen naar een adres te sturen dat je nooit hebt gebruikt.

Wanneer de notities of het transcript van een meeting binnenkomen, schrijft The Machine zelf notities met context, met het label **The Machine, met context**. Die staan naast je eigen notities en die van de app, en vervangen ze nooit.

Ze bevatten een korte samenvatting, beslissingen en actiepunten met de verantwoordelijke persoon, in de taal van de meeting, plus een of twee onderdelen die passen bij het soort meeting, zoals bezwaren tijdens een salesgesprek. Om namen en functies goed weer te geven, leest The Machine het transcript (of anders de notities van de app), wie er is uitgenodigd zoals je Graph die personen kent, eerdere meetings met hen en open beloftes.

Namen die in het transcript verkeerd zijn verstaan, worden geschreven zoals ze in je Graph staan. Als The Machine twijfelt, zegt hij dat erbij: ‘Dentrion (waarschijnlijk Deltrian)’. Sprekers zonder naam krijgen alleen een naam als duidelijk is wie ze zijn. Een functie of organisatie die tijdens de meeting wordt genoemd, staat onder **Personen** en wordt aan je Graph toegevoegd.

**Gecontroleerd aan de hand van de presentatie** vermeldt getallen, namen of feiten die tijdens de meeting zijn genoemd, maar die niet overeenkomen met een gedeeld bestand. The Machine controleert bestanden die rond de meeting met de genodigden zijn gemaild en je eigen documenten die erbij passen, uit [Docs](docs.md), [Notion](notion.md) of [Obsidian](obsidian.md). De gecontroleerde bestanden worden vermeld.

Dit gebeurt één keer per meeting, met je goedkopere achtergrondmodel en binnen je gebruikslimieten. Terwijl de notities worden geschreven, staat er **Notities schrijven…** bij de meeting. Als dat niet lukt, kun je op **Opnieuw proberen** tikken.

Je kunt The Machine ook vragen om ze toe te voegen. Vraag het in een to-do, bijvoorbeeld: ‘voeg dit transcript toe aan de meeting van vandaag over het team’. Een transcript komt onder Transcript, een samenvatting onder Notities. Bij een meeting met notities staat in Agenda **Notities** of **Transcript**.

The Machine leest beide om vervolgacties voor de meeting te vinden. Die worden Werk of Persoonlijk, net als de meeting, en komen alleen bij je team terecht als de meeting dat ook doet.

De meeting opent met deze details, waar je hem ook vindt: op een tijdlijn, in een berichtzoekopdracht of als bron van een to-do. Met **Originele uitnodiging** in het menu **⋮** rechtsboven zie je de uitnodiging zoals die is binnengekomen. Op een telefoon opent die als een apart scherm. Met **Terug** linksboven, of de terugknop van je telefoon, ga je terug naar waar je was.

## Een afspraak toevoegen of wijzigen

Je eigen Google-agenda kun je hier wijzigen. Outlook en andere agenda’s kun je alleen bekijken. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon vind je dit onder **+** in de bovenbalk): kies de agenda, een titel en een tijdstip. Klik op een afspraak zonder genodigden in die agenda om hem te wijzigen, of tik twee keer op **Verwijderen**.

Bij **Waar** worden tijdens het typen locaties voorgesteld: eerst locaties die je eerder hebt gebruikt en je organisaties, daarna adressen van [OpenStreetMap](https://www.openstreetmap.org), een gratis kaart. Alleen de woorden die je typt, worden verstuurd om locaties op te zoeken. Kies een suggestie of houd je eigen tekst.

Met een zelfgehoste Machine kun je ook je eigen Photon-adreszoeker kiezen of die uitschakelen: `place_search` in `config.json`.

Met **Uitnodigen** voeg je mensen uit je Graph of een e-mailadres toe. Dit kan alleen in je eigen agenda. Boven de knop staan de personen die een uitnodiging krijgen. Op de knop staat hoeveel het er zijn: **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen pas als je erop tikt. Zonder genodigden krijgt niemand een uitnodiging of update.

Een to-do kan ook voorstellen om iets te wijzigen, bijvoorbeeld om een ophaalmoment toe te voegen. Je ziet precies wat er verandert. Pas als je op **Toevoegen**, **Opslaan** of **Verwijderen** tikt, wordt de wijziging doorgevoerd. In je eigen Google-agenda kun je ook [mensen uitnodigen](google-calendar.md#invite-people-from-a-to-do) via een to-do.

Nog geen meetings? Als je geen agenda hebt gekoppeld, opent **Koppel je agenda** de Koppelingen. Koppel [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md).

## Conflicten met je andere agenda

Als een werkmeeting overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de nieuwste van de twee. The Machine kan een kort bericht opstellen om de meeting te verzetten of voorstellen om af te zeggen. Er wordt niets verstuurd voordat je het goedkeurt.

Eén afspraak die met meerdere andere afspraken overlapt, leidt tot één to-do over die afspraak. Een nieuwe overlap wordt eraan toegevoegd zolang de to-do openstaat. Zodra die is afgerond of afgewezen, leidt alleen een meeting die later wordt gemaakt of gewijzigd tot een nieuwe to-do.

Afspraken die de hele dag duren, vrije afspraken en afspraken onder voorbehoud tellen nooit mee. Elk conflict wordt één keer gemeld. Ook de werklocatie, focustijd en afwezigheidsmelding van Google tellen niet mee. Een eigen blok met andere meetings, zoals een kantoordag, telt ook niet mee. Alleen de meetings in dat blok kunnen conflicteren. Een blok zonder anderen en zonder meetings, zoals een vlucht, conflicteert wel met een afspraak waar anderen bij zijn.

Een Werk-to-do vermeldt alleen dat er een conflict is, zodat je team de persoonlijke afspraak nooit te zien krijgt. Alleen jij ziet waarmee die conflicteert: de eerste twee afspraken en daarna hoeveel er nog meer zijn. Een to-do waar je niets mee hebt gedaan, wordt automatisch gesloten als het conflict bij een andere to-do hoort of toch geen conflict blijkt te zijn.

## Klaar voor je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do: **Voorbereiden op** de meeting. Dat is een korte briefing:

- **Wie:** wie ze zijn volgens je Graph, met informatie over hun achtergrond als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat jullie hebben besproken, gevraagd en aangeboden, en wat de stand van zaken is. Na de meeting staan die berichten als bron bij de to-do.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat uit eerdere meetings met dezelfde mensen is gekomen. Bij elke regel staat de meeting of het bericht waar die vandaan komt.
- **Open beloftes:** wat jij of zij nog moeten doen, op basis van de beloftes op je Machine.
- **Open vragen:** wat nog geen antwoord heeft.
- **Beslissen of meenemen:** wat je moet afspreken of meenemen, en wat voor hen waarschijnlijk belangrijk is.

Als er later nieuwe berichten over de meeting binnenkomen, staat de inhoud daarvan bovenaan onder **Sindsdien gewijzigd:**. De rest van de briefing blijft staan.

De briefing komt op de ochtend van een werkdag: op de dag van de meeting zelf als die ’s middags plaatsvindt, anders op de werkdag ervoor. De briefing is bedoeld om te lezen. Tik op **Gedaan** als je hem hebt gelezen. Een belofte of vraag waarvoor actie nodig is, krijgt een eigen to-do.

Stel vragen over de meeting in de chat, of voeg toe wat je weet. The Machine geeft antwoord of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

Eerdere meetings tellen mee als er iemand van buitenaf bij beide aanwezig is, ongeacht de titel van de meeting of het gebruikte e-mailadres. The Machine leest de notities die je Machine heeft: die van jou, van je meetingapp of van een e-mail met notities die je hebt ontvangen. Anders leest hij het transcript of de notities in de agenda-afspraak. De nieuwste notities wegen het zwaarst. Een punt dat later is afgehandeld, wordt niet als openstaand getoond.

Notities en berichten uit [Geschiedenis](history.md) tellen ook mee. Zo bevat een briefing informatie over meetings van vóór je begon.

Een werkbriefing leest geen persoonlijke notities en niets van de Machine van iemand anders. Misschien lees je de briefing op een gedeeld scherm. Daarom blijft ook een e-mail in je werkmailbox buiten beschouwing als die alleen tot Persoonlijke to-do’s heeft geleid, zoals een vraag over foto’s voor een feest. De tekst blijft bij jou: bij een overdracht gaat die niet mee en je kunt hem niet laten beoordelen. Zonder notities worden die regels niet getoond.

De briefing gebruikt informatie die al op je Machine staat. Voor een eerste meeting met iemand bij een bedrijf leest The Machine ook de startpagina van de bedrijfswebsite.

The Machine zoekt ook kort op het web naar hun naam en bedrijf. Daarvoor gebruikt hij je eigen login voor ChatGPT of Claude, wat een klein deel van dat abonnement gebruikt. Als je een zoekprovider hebt ingesteld in OpenClaw, gebruikt The Machine die. Zonder provider wordt er niets opgezocht als je een OpenAI API-sleutel of een ander model gebruikt. Als je alleen zoeken met je login wilt uitschakelen, stel je `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen hun openbare naam, bedrijfsnaam en website worden opgezocht, nooit je berichten. De zoekresultaten bevatten een link en worden 30 dagen hergebruikt. Bij ChatGPT vermeldt het model de link, maar wordt die niet gecontroleerd. Open de link voordat je op de informatie vertrouwt. In de chat van de to-do staat **Zocht op het web**.

Zo kan een eerste meeting waarmee je hebt ingestemd al een briefing krijgen voordat jullie contact hebben gehad: wat hun bedrijf doet, wat dat voor jou betekent en, als dat bekend is, wie ze zijn. Als alleen de voornaam bekend is, gebruikt The Machine de zoekresultaten alleen als die naar één persoon verwijzen. Als **Werkcontacten opzoeken** is uitgeschakeld (Instellingen, Beveiliging), wordt er niets opgezocht of doorzocht.

Een terugkerende meeting krijgt alleen een briefing als er iets is veranderd sinds de vorige keer: een bericht, notities of een belofte. De briefing vermeldt wat nieuw is, niet wat de vorige briefing zei. Die komt pas nadat de vorige meeting is afgelopen, voor maximaal twee terugkerende meetings per dag.

Een meeting met alleen je eigen team krijgt alleen een briefing als eerdere notities uit dezelfde reeks (of met dezelfde titel en ten minste één dezelfde deelnemer) nog een punt voor jou bevatten: een open actiepunt van jou, een vraag aan jou, een beslissing die nog genomen moet worden of een belofte die je hebt gedaan. Actiepunten die alleen collega’s nog moeten uitvoeren, leiden niet tot een briefing. The Machine zoekt niets op over je collega’s. Als het kan, komt de briefing op de ochtend van de meeting zelf.

Als er niets nuttigs te melden is, komt er geen to-do. Persoonlijke meetings en meetings die je hebt afgewezen, krijgen geen to-do. Als een meeting wordt verplaatst, blijft de to-do bestaan en wordt het tijdstip bijgewerkt. Een afgewezen to-do komt niet terug. De to-do van een geannuleerde meeting wordt automatisch gesloten.

Als een update de inhoud van een briefing verandert, worden open briefings voor meetings die nog moeten plaatsvinden één keer opnieuw geschreven. De titel, bronnen en plek in je lijst blijven hetzelfde. Een briefing die je hebt gewijzigd, gesnoozed of gesloten, blijft zoals die is. Dat geldt ook voor een briefing van een meeting die binnen enkele minuten begint.

De details van de meeting tonen de to-do onder **To-do**, één tik vanuit de chat.
