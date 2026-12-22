---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do’s met een deadline, gesnoozede to-do’s en beloftes.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, machine/meetings/calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, machine/meetings/bookings.py
order: 1
translated: f652112c343adb18
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda’s die je hebt gekoppeld,
- to-do’s met die dag als deadline en gesnoozede to-do’s op de dag waarop ze terugkomen,
- opvolging van werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit je boekings- en ticketmails.

Een meeting die in twee agenda’s staat, zie je maar één keer. Een agenda die iemand met je heeft gedeeld, toont de afspraken van die persoon gedimd en met diens voornaam. Die afspraken leiden nooit tot een to-do. Afspraken die de hele dag duren of meerdere dagen beslaan, worden op elke dag waarop ze vallen als afspraken voor de hele dag getoond. Een reis staat in Agenda als eerste op elke reisdag. In Week en Maand loopt er één balk over de dagen, bijvoorbeeld ‘Reis naar Lissabon’.

Een plan dat jullie samen hebben gemaakt, is één belofte, met ‘Met’ en de naam van de ander erbij. Gaat een belofte over een meeting die die dag plaatsvindt met dezelfde persoon, dan staat die bij die meeting.

**Te laat** staat bovenaan. Bij een meeting met een open to-do zie je **Voorbereiding klaar**, **Wordt voorbereid** terwijl The Machine eraan werkt, of **To-do**. Een to-do die afgerond lijkt, omdat je al hebt geantwoord of omdat de uitvoering heeft uitgewezen dat die klaar is, wordt niet als **Deadline** getoond.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scrol omlaag voor latere dagen of omhoog (of kies **Eerdere dagen tonen**) voor eerdere dagen. Je kunt terug tot een week vóór je je agenda hebt gekoppeld. Bovenaan staat vanaf welke dag de agenda loopt. Zodra de [geschiedenis](history.md) is ingeladen, kun je ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie afspraken per dag. Op een telefoon zie je stippen; tik erop om de afspraken van die dag te bekijken.

Met **Vandaag**, ‹ en › bovenaan blader je door weken of maanden. Je keuze wordt onthouden op dat apparaat.

In het weekraster staan afspraken die tegelijk plaatsvinden naast elkaar, zodat ze leesbaar blijven. De rest verschijnt als **+N**. Tik daarop om die dag in de agenda te openen.

## Iets openen

Klik op een regel om de chat van de to-do, de belofte, de reis of het evenement, of de meeting te openen. Bij een meeting die je hier niet kunt aanpassen, zoals die van iemand anders of een meeting met gasten, zie je de details: wanneer, waar en wie. Mensen die The Machine in je Graph kent, en organisaties en projecten die bij de meeting horen, linken naar hun pagina. Als de uitnodiging geen naam vermeldt, zie je de naam die The Machine in je Graph voor die persoon heeft, of anders het e-mailadres.

Bij een meeting met een to-do opent de regel de meeting. Het label (**To-do**, **Voorbereiding klaar**) opent de to-do. Open op een telefoon de meeting en tik onder **To-do** op de to-do.

Met **Openen in Google Calendar** (of **Openen in Outlook**) in het menu **⋮** rechtsboven open je de meeting daar. Alleen kijken brengt niets in beweging.

Een vergaderruimte die bij een meeting is geboekt, staat onder ‘Waar’, nooit als persoon of in je Graph.

Een link naar een meeting wordt getoond met de naam van de dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden bij een uitnodiging in Google Calendar staan onder **Bestanden**. Elk bestand linkt naar de plek waar het staat. Je Machine bewaart alleen de titel en de link, nooit het bestand zelf.

## Reizen en evenementen

Wanneer een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, veerboot, huurauto, taxi of luchthavenparking in je mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor één reis komen samen op één reis, uit al je mailboxen: de trein naar de luchthaven, de vluchten, de auto, het verblijf en de terugreis. Boekingen worden samengevoegd als hun dagen overlappen of als de ene eindigt waar de andere begint.

De reis verschijnt als één balk over de dagen. Open de reis om elke boeking in chronologische volgorde te zien, met de tijden, het adres, de boekingscode en de zitplaats.

Tickets voor een concert, wedstrijd, festival of conferentie vormen een evenement. Elk evenement krijgt één eigen item, met de locatie, boekingscode, zitplaats en het aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan hetzelfde item toegevoegd. Een evenement dat via je werkmail is geboekt, is Werk. Anders is het Privé. Tickets voor iets tijdens een reis worden aan de reis toegevoegd.

Voor een reis die nog moet plaatsvinden, geeft je Machine aan wat er ontbreekt, bijvoorbeeld **Geen verblijf geboekt voor 2 nachten** of dat er niets is geboekt van de luchthaven naar je hotel. Die regels zijn gedimd en hebben het label **Geen boeking**. Bij een reis zonder verblijf staat niets over nachten.

- Op elke regel staat van wie de boeking komt, bijvoorbeeld **Van Example Tickets**. Tik erop om de mail te openen.
- Heeft de mail een to-do opgeleverd, bijvoorbeeld om de tickets te betalen, dan toont **De to-do openen** die to-do.
- Een gewijzigde boeking werkt de regel bij. Een geannuleerde boeking verdwijnt. Als alle boekingen zijn geannuleerd, verdwijnt ook de reis of het evenement.
- Een boeking voor iemand anders, zoals een vlucht van een collega die naar je is doorgestuurd, komt niet bij je reizen te staan.

De meeste bevestigingen bevatten details in een formaat dat je Machine zonder AI kan lezen. Bij een bevestiging die dat niet doet, bijvoorbeeld een doorgestuurde mail of een kleine boekingssite, leest je [model](model.md) de mail op de achtergrond, een paar tegelijk. Als je bijna aan je gebruikslimiet zit, wacht het model even. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond gelezen zodra die geschiedenis is ingeladen.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** is de samenvatting: beslissingen en actiepunten. **Transcript** is wat er woord voor woord is gezegd. Het transcript is eerst ingeklapt en toont hoelang het duurt. Met **Tonen** open je het.

Als de notities of het transcript niet laden, probeert de app het ongeveer een halve minuut lang zelf opnieuw. Tik daarna op **Opnieuw proberen**.

Voor elk deel zijn er **Notities toevoegen** of **Transcript toevoegen**, **Bestand uploaden** voor een Markdown- of tekstbestand, **Bewerken** en **Verwijderen** (tik twee keer). Wat je aan het ene deel toevoegt, blijft daar staan. Bij een meeting die je kunt aanpassen, open je ze via **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) of [Notion](notion.md) is gekoppeld, verschijnen de notities daarvan bij Notities en het transcript bij Transcript, met het label **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola**, **Van Fireflies** of **Van Notion**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide beschikbaar zijn, zie je ze allebei.

Notities kunnen ook worden toegevoegd aan de eigen agenda-afspraak van de meeting, nadat die is begonnen, of via mail van Zoom of Gemini. Na afloop van de meeting maakt The Machine alleen to-do’s van duidelijke vervolgstappen. Als dezelfde notities op twee manieren binnenkomen, ontstaat er één to-do, met de meeting als bron: ‘Bron: notities van’ de meeting.

Beloftes die tijdens een meeting voor jou worden gemaakt, tellen ook mee als een teamgenoot de notities naar je doorstuurt. Twee dingen worden eerst gecontroleerd: iemand met wie je nooit eerder contact had die zegt dat je akkoord bent gegaan met gratis werk, een lagere prijs of een betaling, en een verzoek om iets naar een adres te sturen dat je nooit eerder hebt gebruikt.

Wanneer de notities of het transcript van een meeting binnenkomen, schrijft The Machine zelf notities, met het label **The Machine, met context**. Ze staan naast je eigen notities en die van de app, en vervangen die nooit.

Ze bevatten een korte samenvatting, beslissingen en actiepunten met de naam van degene die ze uitvoert, in de taal van de meeting. Daarnaast kunnen er een of twee onderdelen staan die passen bij het soort meeting, zoals bezwaren tijdens een verkoopgesprek. Om namen en rollen goed te krijgen, leest The Machine het transcript (of anders de notities van de app), wie er was uitgenodigd zoals je Graph die personen kent, eerdere meetings met hen en open beloftes.

Namen die verkeerd zijn verstaan in het transcript, worden geschreven zoals ze in je Graph staan. Als The Machine twijfelt, zegt hij dat erbij: ‘Dentrion (waarschijnlijk Deltrian)’. Een spreker zonder naam krijgt alleen een naam als duidelijk is om wie het gaat. Een functie of organisatie die tijdens de meeting wordt genoemd, verschijnt onder **Mensen** en wordt toegevoegd aan je Graph.

**Gecontroleerd aan de hand van de presentatie** vermeldt cijfers, namen of feiten die tijdens de meeting zijn genoemd, maar anders in een gedeeld bestand staan. The Machine controleert bestanden die rond de meeting met de gasten zijn gemaild en je eigen relevante documenten uit [Documenten](docs.md), [Notion](notion.md) of [Obsidian](obsidian.md). De gecontroleerde bestanden worden vermeld.

Dit gebeurt één keer per meeting, met je voordeligere achtergrondmodel en binnen je gebruikslimieten. Tijdens het schrijven staat er **Notities schrijven…** bij de meeting. Als het niet is gelukt, kun je **Opnieuw proberen** kiezen.

The Machine kan notities ook toevoegen. Vraag het in een to-do, bijvoorbeeld ‘voeg dit transcript toe aan de teammeeting van vandaag’. Een transcript komt bij Transcript en een samenvatting bij Notities. Bij een meeting met notities staat **Notities** of **Transcript** in de Agenda.

The Machine leest beide voor de opvolging van de meeting. Die krijgt dezelfde Werk- of Privé-status als de meeting en komt alleen bij je team terecht als de meeting dat ook doet.

Je kunt de details van een meeting overal openen waar je die tegenkomt: op een tijdlijn, in een berichtzoekopdracht of als bron van een to-do. Met **Originele uitnodiging** in het menu **⋮** rechtsboven zie je de uitnodiging zoals die is binnengekomen. Op een telefoon opent die op een eigen scherm. Met **Terug** linksboven of de terugknop van je telefoon ga je terug naar waar je was.

## Een afspraak toevoegen of wijzigen

Je eigen Google-agenda kun je hier aanpassen. Outlook-agenda’s en andere agenda’s zijn alleen zichtbaar. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon staat die onder **+** in de bovenbalk): kies de agenda, een titel en een tijdstip. Klik op een afspraak zonder gasten in die agenda om die te wijzigen of **Verwijderen** (tik twee keer) om die te verwijderen.

Bij **Waar** verschijnen suggesties terwijl je typt: eerst plekken die je eerder hebt gebruikt en je organisaties, daarna adressen van [OpenStreetMap](https://www.openstreetmap.org), een gratis kaart. Alleen de woorden die je typt worden verstuurd om ze op te zoeken. Kies een suggestie of laat je eigen tekst staan.

Met **Uitnodigen** voeg je mensen uit je Graph of een e-mailadres toe. Deze optie is alleen beschikbaar in je eigen agenda. Boven de knop staat wie een uitnodiging krijgt. Op de knop staat het aantal: **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen pas wanneer je erop tikt. Zonder gasten wordt niemand uitgenodigd of op de hoogte gebracht.

Een to-do kan ook een wijziging voorstellen, bijvoorbeeld om een ophaalmoment toe te voegen. Je ziet precies wat er verandert. Alleen als je **Toevoegen**, **Opslaan** of **Verwijderen** kiest, wordt de wijziging doorgevoerd.

Nog geen meetings? Als je geen agenda hebt, opent **Koppel je agenda** de Koppelingen. Koppel [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md).

## Conflicten met je andere agenda

Als een werkmeeting overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de meest recente van de twee afspraken. The Machine kan een kort bericht opstellen om de afspraak te verplaatsen, of voorstellen om die af te zeggen. Er wordt niets verstuurd totdat je het goedkeurt.

Eén afspraak die met meerdere andere afspraken overlapt, leidt tot één to-do over die afspraak. Als er een nieuwe overlap bijkomt terwijl de to-do nog open is, wordt die eraan toegevoegd. Zodra de to-do is afgerond of afgewezen, leidt alleen een meeting die later is aangemaakt of gewijzigd opnieuw tot een to-do.

Afspraken die de hele dag duren, als vrij zijn gemarkeerd of voorlopig zijn, tellen nooit mee. Elk conflict wordt één keer gemeld. Ook de werkplek, focustijd en afwezigheidsmelding van Google tellen niet mee. Dat geldt ook voor een blok dat je zelf hebt aangemaakt en waarin andere meetings staan, zoals een kantoordag. Alleen de meetings in dat blok kunnen een conflict opleveren. Een blok zonder anderen en zonder meetings, zoals een vlucht, kan wel conflicteren met een afspraak waar anderen bij betrokken zijn.

Een Werk-to-do vermeldt alleen dat er een conflict is, zodat je team de persoonlijke afspraak nooit ziet. Alleen jij ziet waarmee die conflicteert: de eerste twee afspraken en daarna hoeveel er nog meer zijn. Een to-do waar je niets mee hebt gedaan, wordt vanzelf gesloten als de afspraak conflicteert met een andere to-do of toch geen conflict blijkt te zijn.

## Goed voorbereid naar je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do: **Voorbereiden op** de meeting. Het is een korte briefing:

- **Wie:** wie ze zijn volgens je Graph, met informatie over hun achtergrond als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat jullie hebben besproken, gevraagd en aangeboden, en hoe het ervoor staat. Na de meeting worden die berichten de bronnen van de to-do.
- **Eerder afgesproken:**, **Sindsdien veranderd:** en **Nog open:** wat uit eerdere meetings met dezelfde mensen is voortgekomen. Bij elke regel staat de meeting of het bericht waar die vandaan komt.
- **Open beloftes:** wat jij of zij nog moet doen, op basis van de beloftes op je Machine.
- **Open vragen:** wat nog geen antwoord heeft.
- **Beslissen of meenemen:** wat je moet afronden of meenemen, en wat voor hen waarschijnlijk belangrijk is.

De briefing komt op de ochtend van een werkdag: op de dag van de meeting zelf als die in de middag plaatsvindt, anders op de werkdag ervoor. Je hoeft er alleen maar naar te kijken: kies **Gedaan** zodra je die hebt gelezen. Een belofte of vraag die om actie vraagt, krijgt een eigen to-do.

Stel vragen over de meeting in de chat ervan of voeg zelf informatie toe. The Machine antwoordt of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

**Oefen voor deze meeting** is een vroege preview en staat standaard uit. Met `meeting_practice` in de [configuratiegids](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) kun je die inschakelen.

Als de functie is ingeschakeld en een Werk-briefing geschiedenis en iets om te bespreken bevat, kies je **Oefen voor deze meeting**. Je kunt een doel toevoegen. Typ of gebruik de microfoon, controleer de herkende woorden en tik daarna op **Antwoorden**. Een simulatie stelt maximaal drie vragen op basis van de briefing en je antwoorden. De simulatie weet niet wat iemand denkt. Als er een lokale stem beschikbaar is, kan die de vragen hardop voorlezen nadat je de microfoon hebt gebruikt.

Als [Live praten](talk-live.md) is ingesteld, kies je **Oefenen met je stem** om hardop te oefenen. De andere kant van de simulatie begint met praten en reageert op wat je zegt, maximaal 10 minuten lang. De uitspraken verschijnen onder **Simulatie**. Niets wat je zegt, wordt bewaard in de chat van de to-do.

Kies na een antwoord **Feedback bekijken** voor één gemiste kans en een sterker antwoord, als de briefing daarvoor genoeg informatie bevat. Voor het oefenen worden de instellingen voor je model en spraakinvoer gebruikt. Je kunt er niets mee goedkeuren of versturen, geen beloftes mee doen en The Machine er niets mee leren. Sluit de oefening om die te verwijderen. Gebruik de gewone chat voor wijzigingen die je wilt bewaren.

Eerdere meetings tellen mee als er iemand van buiten bij beide meetings aanwezig was, ongeacht hoe de meeting heette of welk adres die persoon gebruikte. The Machine leest de notities die je Machine heeft: je eigen notities, die van je meetingapp of notities die naar je zijn gemaild. Als die er niet zijn, leest The Machine het transcript of de notities in de agenda-afspraak. De nieuwste informatie weegt het zwaarst. Een punt dat later is afgehandeld, wordt niet meer als open getoond.

Ook notities en berichten uit [Geschiedenis](history.md) tellen mee. Zo bevat een briefing ook informatie over meetings van vóór je begon.

Een werkbriefing leest geen persoonlijke notities en niets van de Machine van iemand anders. De tekst blijft van jou: bij een overdracht gaat die niet mee en je kunt die niet laten beoordelen. Zonder notities worden die onderdelen niet getoond.

De briefing gebruikt informatie die al op je Machine staat. Voor een eerste meeting met iemand van een bedrijf bekijkt The Machine ook de startpagina van de website van dat bedrijf.

The Machine zoekt ook kort op het web naar de naam en het bedrijf. Daarvoor gebruikt hij de zoekprovider die je in OpenClaw hebt ingesteld. Als die ontbreekt, gebruikt hij je eigen login voor ChatGPT of Claude. Dat kost een beetje van je abonnement. Heb je een OpenAI API-sleutel of een ander model, maar geen zoekprovider, dan wordt er niets opgezocht. Wil je alleen zoeken via je login uitschakelen, stel dan `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen hun openbare naam, bedrijfsnaam en website worden naar de zoekfunctie gestuurd, nooit je berichten. De resultaten bevatten een link en worden 30 dagen hergebruikt. Bij ChatGPT geeft het model de link op, maar wordt die niet gecontroleerd. Open de link voordat je op de informatie vertrouwt. In de chat van de to-do staat **Zocht op het web**.

Zo kan een eerste meeting waarvoor je akkoord hebt gegeven al een briefing krijgen voordat je een woord hebt uitgewisseld: wat hun bedrijf doet, wat dat voor jou betekent en, als dat bekend is, wie ze zijn. Als alleen de voornaam bekend is, gebruikt The Machine de zoekresultaten alleen als die naar één persoon wijzen. Als **Werkcontacten opzoeken** is uitgeschakeld (Instellingen, Beveiliging), wordt er niets opgezocht of doorzocht.

Een terugkerende meeting krijgt alleen een briefing als er sinds de vorige keer iets is gebeurd: een bericht, notities of een belofte. De briefing vermeldt wat er nieuw is, niet wat er in de vorige briefing stond. Die komt nadat de vorige meeting is afgelopen, voor maximaal twee terugkerende meetings per dag.

Een meeting met alleen je eigen team krijgt alleen een briefing als eerdere notities uit dezelfde reeks (of met dezelfde titel en iemand die bij een eerdere meeting aanwezig was) nog een punt voor je bevatten: een eigen open actiepunt, een vraag aan jou, een beslissing die nog genomen moet worden of een belofte die je hebt gedaan. Actiepunten die alleen collega’s nog moeten uitvoeren, leiden niet tot een briefing. The Machine zoekt niets over je collega’s op. De briefing komt waar mogelijk op de ochtend van de meeting zelf.

Als er niets nuttigs te melden is, komt er geen to-do. Voor persoonlijke en geweigerde meetings komt er geen briefing. Als een meeting wordt verplaatst, blijft dezelfde to-do eraan gekoppeld, op het nieuwe tijdstip. Een afgewezen briefing komt niet terug. De to-do van een geannuleerde meeting wordt vanzelf gesloten.

Als een update de inhoud van een briefing verandert, worden open briefings voor toekomstige meetings één keer opnieuw geschreven. De titel, bronnen en plek in je lijst blijven hetzelfde. Een briefing die je zelf hebt gewijzigd, gesnoozed of gesloten blijft zoals die is. Dat geldt ook voor een briefing van een meeting die over een paar minuten begint.

De details van de meeting tonen de to-do onder **To-do**, één tik verwijderd van de chat.
