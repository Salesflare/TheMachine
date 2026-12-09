---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do's met een deadline, gesnoozede to-do's en beloftes.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: fb0b3b6b5cf171be
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda's die je hebt gekoppeld,
- to-do's met die dag als deadline en gesnoozede to-do's op de dag waarop ze terugkomen,
- check-ins over werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit je boekings- en ticketmails.

Een meeting die in twee agenda's staat, wordt maar één keer getoond. Een agenda die iemand met je heeft gedeeld, toont diens afspraken gedimd en met de voornaam erbij. Deze afspraken maken nooit een to-do. Afspraken die de hele dag of meerdere dagen duren, worden voor elke dag waarop ze vallen als afspraken voor de hele dag getoond. Een reis staat in Agenda als eerste op elk van de reisdagen en in Week en Maand als één balk over die dagen, bijvoorbeeld 'Reis naar Lissabon'.

Een gezamenlijk plan is één belofte, met 'Met' en de naam van die persoon erbij. Een belofte over een meeting met diezelfde persoon staat op de regel van die meeting.

**Te laat** staat bovenaan. Bij een meeting met een open to-do zie je die als **Voorbereiding klaar**, **Wordt voorbereid** of **To-do**. Een to-do die afgerond lijkt, omdat je al hebt geantwoord of omdat de uitvoering heeft uitgewezen dat hij klaar is, wordt niet getoond als **Deadline**.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scrol omlaag voor latere dagen of omhoog (of kies **Eerdere dagen tonen**) voor eerdere dagen. De agenda gaat terug tot een week voordat je je agenda koppelde; bovenaan staat vanaf welke dag. Zodra je [geschiedenis](history.md) is ingeladen, gaat de agenda ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie items per dag. Op een telefoon zie je stippen; tik op een dag om de afspraken te bekijken.

Met **Vandaag**, ‹ en › bovenaan ga je naar een andere week of maand. De weergave die je kiest, wordt op dat apparaat onthouden.

In het weekraster staan afspraken op hetzelfde tijdstip naast elkaar, zodat je ze nog kunt lezen. De rest wordt getoond als **+N**. Tik daarop om die dag in de agenda te openen.

## Iets openen

Klik op een regel om de chat van de to-do, de belofte, de reis of het evenement, of de meeting te openen. Bij een meeting die je hier niet kunt wijzigen, bijvoorbeeld een meeting van iemand anders of een meeting met gasten, zie je de gegevens: wanneer, waar en wie. Iemand die je Graph kent en de organisaties en projecten waar de meeting bij hoort, zijn links naar hun pagina. Als een uitnodiging geen naam vermeldt, zie je de naam die je Graph voor die persoon heeft, of anders diens adres.

Met **Openen in Google Calendar** (of **Openen in Outlook**) in het menu **⋮** rechtsboven open je de afspraak daar. Alleen bekijken brengt niets teweeg.

Een vergaderruimte die bij een meeting is geboekt, staat onder de locatie, nooit als persoon of in je Graph.

Een link naar een meeting wordt getoond met de naam van de dienst, bijvoorbeeld Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden die aan een Google Calendar-uitnodiging zijn toegevoegd, staan onder **Bestanden**. Elk bestand is een link naar de oorspronkelijke locatie. Je Machine bewaart alleen de titel en de link, nooit het bestand zelf.

## Reizen en evenementen

Als er een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, veerboot, huurauto, taxi of luchthavenparking in je mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor één reis komen samen op één reis, uit al je mailboxen: de trein naar de luchthaven, de vluchten, de auto, het verblijf en de terugreis. Boekingen worden samengevoegd als hun dagen elkaar overlappen of als de ene aansluit op de andere.

De reis wordt als één balk over de reisdagen getoond. Open de reis om elke boeking op tijdsvolgorde te bekijken, met de tijden, het adres, de boekingscode en de stoel.

Tickets voor een concert, wedstrijd, festival of conferentie maken één evenement per evenement, met de locatie, boekingscode, stoel en het aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan hetzelfde evenement toegevoegd. Een evenement dat via je werkmailbox is geboekt, is Werk. Anders is het Persoonlijk. Tickets voor iets dat tijdens een reis plaatsvindt, worden aan de reis toegevoegd.

Als een reis nog moet plaatsvinden, vertelt je Machine wat er ontbreekt, bijvoorbeeld **Geen verblijf geboekt voor 2 nachten** of dat er niets is geboekt voor de rit van de luchthaven naar je hotel. Deze regels worden gedimd weergegeven met **Geen boeking** erbij. Als er tijdens een reis helemaal geen overnachtingen zijn, wordt daar niets over vermeld.

- Op elke regel staat van wie de boeking komt, bijvoorbeeld **Van Example Tickets**. Open de regel om de mail te bekijken.
- Als er een to-do uit de mail is gemaakt, bijvoorbeeld om de tickets te betalen, toont **De to-do openen** die to-do.
- Een gewijzigde boeking werkt de regel bij; een geannuleerde boeking wordt verwijderd. Als alle boekingen zijn geannuleerd, wordt ook de reis of het evenement verwijderd.
- Een boeking voor iemand anders, zoals een vlucht van een collega die naar jou is doorgestuurd, wordt niet aan je reizen toegevoegd.

De meeste bevestigingen bevatten hun gegevens in een vorm die je Machine zonder AI kan lezen. Bij een bevestiging die dat niet doet, bijvoorbeeld een doorgestuurde mail of een kleine boekingssite, leest je [model](model.md) de mail op de achtergrond, een paar tegelijk. Het wacht daarmee als je bijna aan je gebruikslimiet zit. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond gelezen zodra die geschiedenis is ingeladen.

## Meetingnotities en transcript

De gegevens van een meeting bestaan uit twee delen. **Notities** is de samenvatting: beslissingen en actiepunten. **Transcript** is wat er woord voor woord is gezegd. Het transcript is aanvankelijk ingeklapt en toont hoe lang het duurt. Met **Tonen** open je het.

Als ze niet laden, probeert de app het ongeveer een halve minuut lang vanzelf opnieuw. Tik daarna op **Opnieuw proberen**.

Je kunt voor elk onderdeel apart **Notities toevoegen** of **Transcript toevoegen**, een Markdown- of tekstbestand **Bestand uploaden**, **Bewerken** of **Verwijderen** (tik twee keer). Wat je aan het ene toevoegt, blijft daar staan. Bij een meeting die je kunt wijzigen, open je de notities via **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) of [Notion](notion.md) is gekoppeld, verschijnen de notities bij Notities en het transcript bij Transcript, met **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola** of **Van Notion** erbij. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide aanwezig zijn, worden ze allebei getoond.

Notities kunnen ook worden toegevoegd aan de agenda-afspraak van de meeting zelf, nadat die is begonnen, of via mail van Zoom of Gemini. Na afloop van de meeting maakt The Machine alleen to-do's van duidelijke vervolgstappen. Als dezelfde notities op twee manieren binnenkomen, ontstaat er één to-do met de meeting als bron: 'Bron: notities van' de meeting.

Bij een meeting met een transcript maar zonder notities kun je **Notities maken** kiezen. The Machine maakt ze op basis van het transcript: een korte samenvatting, beslissingen en actiepunten met de namen van de verantwoordelijken, in de taal van de meeting.

Je ziet **Notities schrijven…**. De app gaat door als je de meeting sluit. Bij een lange meeting duurt het een paar minuten en wordt je eigen model gebruikt. Bij de notities staat **Geschreven door The Machine**. Ze vervangen nooit notities die je zelf hebt toegevoegd.

The Machine kan ook zelf notities toevoegen. Vraag het in een to-do, bijvoorbeeld: 'voeg dit transcript toe aan de bestuursmeeting van vandaag'. Een transcript komt bij Transcript, een samenvatting bij Notities. Bij een meeting met notities of een transcript zie je **Notities** of **Transcript** in Agenda.

The Machine leest beide om de vervolgacties van de meeting te bepalen. Ze zijn Werk of Persoonlijk, net als de meeting, en worden alleen met je team gedeeld als dat ook voor de meeting geldt.

Je kunt de gegevens van een meeting openen waar je die ook tegenkomt: op een tijdlijn, in een zoekresultaat voor berichten of als bron van een to-do. Met **Originele uitnodiging** in het menu **⋮** rechtsboven bekijk je de uitnodiging zoals die is binnengekomen. Op een telefoon opent die in een eigen scherm. Met **Terug** linksboven of de terugknop van je telefoon ga je terug naar waar je was.

## Een afspraak toevoegen of wijzigen

Je eigen Google-agenda kun je hier wijzigen. Outlook en andere agenda's kun je alleen bekijken. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon staat die onder **+** in de bovenbalk): kies de agenda, een titel en het tijdstip. Klik op een afspraak zonder gasten in die agenda om die te wijzigen of **Verwijderen** (tik twee keer) om die te verwijderen.

Bij **Waar** verschijnen suggesties terwijl je typt: eerst plaatsen die je eerder hebt gebruikt en je organisaties, daarna adressen van [OpenStreetMap](https://www.openstreetmap.org), een gratis kaart. Alleen de woorden die je typt, worden verstuurd om adressen op te zoeken. Kies een suggestie of gebruik je eigen tekst.

Met **Uitnodigen** voeg je mensen uit je Graph of een e-mailadres toe. Deze optie is alleen beschikbaar in je eigen agenda. Boven de knop staat wie een uitnodiging krijgt. Op de knop staat om hoeveel mensen het gaat: **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen wanneer je erop tikt, niet eerder. Zonder gasten wordt niemand uitgenodigd of op de hoogte gebracht.

Een to-do kan ook voorstellen om iets te wijzigen, bijvoorbeeld een ophaalafspraak toevoegen. Je ziet precies wat er verandert. Alleen met **Toevoegen**, **Opslaan** of **Verwijderen** voer je de wijziging door.

Nog geen meetings? Als je geen agenda hebt gekoppeld, opent **Koppel je agenda** de Koppelingen. Koppel [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md).

## Conflicten met je andere agenda

Als een werkmeeting overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de nieuwste van de twee afspraken. De to-do kan een kort bericht opstellen om de afspraak te verzetten of voorstellen om de uitnodiging af te wijzen. Er wordt pas iets verstuurd nadat je het hebt goedgekeurd.

Als een afspraak met meerdere andere afspraken overlapt, wordt er één to-do over die afspraak gemaakt. Als er een nieuwe overlap is terwijl de to-do openstaat, wordt die eraan toegevoegd. Zodra de to-do is afgerond of afgewezen, komt die alleen terug als er later een meeting wordt aangemaakt of gewijzigd.

Afspraken voor de hele dag, afspraken waarbij je als vrij staat en voorlopige afspraken tellen nooit mee. Elk conflict wordt één keer gemeld. Ook Google's werklocatie, focustijd en afwezigheidsmelding tellen niet mee. Een eigen blok met andere meetings, zoals een kantoordag, telt ook niet mee. Alleen de meetings in dat blok kunnen conflicteren. Een blok waar verder niemand bij betrokken is en waarin geen meetings staan, zoals een vlucht, conflicteert wel met een afspraak waar anderen bij betrokken zijn.

Een Werk-to-do vermeldt alleen dat er een conflict is, zodat je team de persoonlijke afspraak nooit te zien krijgt. Alleen jij ziet waarmee die conflicteert: de eerste twee afspraken en daarna hoeveel er nog meer zijn. Een to-do waar je niets mee hebt gedaan, wordt vanzelf gesloten als het conflict bij een andere to-do hoort of achteraf geen conflict blijkt te zijn.

## Klaar voor je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do: **Voorbereiden op** de meeting. Die bevat een korte briefing:

- **Wie:** wie de aanwezigen zijn volgens je Graph, met informatie over hun achtergrond als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat jullie hebben besproken, gevraagd en aangeboden, en wat de stand van zaken is. Na de meeting zijn die berichten de bronnen van de to-do.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat er uit eerdere meetings met dezelfde mensen is gekomen. Bij elke regel staat de meeting of het bericht waar die vandaan komt.
- **Openstaande beloftes:** wat jij of zij nog moeten doen, op basis van de beloftes op je Machine.
- **Openstaande vragen:** wat nog geen antwoord heeft.
- **Beslissen of meenemen:** wat je moet bespreken of meenemen en wat voor de anderen waarschijnlijk belangrijk is.

De briefing verschijnt op de ochtend van een werkdag: op de dag van de meeting zelf als die 's middags plaatsvindt, anders op de werkdag ervoor. Je hoeft hem alleen te lezen: kies **Gedaan** als je hem hebt gelezen. Een belofte of vraag waar je iets mee moet doen, krijgt een eigen to-do.

Stel een vraag over de meeting in de chat of voeg informatie toe: The Machine beantwoordt je vraag of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

Eerdere meetings tellen mee als er bij beide een externe persoon aanwezig is, ongeacht de naam van de meeting of het adres dat die persoon heeft gebruikt. The Machine leest de notities die je Machine heeft: die van jou, van je meetingapp of uit een mail die de app je heeft gestuurd. Anders gebruikt The Machine het transcript of de notities in de agenda-afspraak. De nieuwste informatie weegt het zwaarst. Een punt dat later is afgehandeld, wordt niet meer als open getoond.

Notities en berichten uit [Geschiedenis](history.md) tellen ook mee. Zo bevat een briefing ook informatie over meetings van voordat je The Machine bent gaan gebruiken.

Een werkbriefing gebruikt geen persoonlijke notities en niets van de Machine van iemand anders. De tekst blijft alleen voor jou bestemd: bij een overdracht wordt die niet meegestuurd en je kunt de tekst niet laten nakijken. Als er geen notities zijn, verschijnen die regels niet.

De briefing gebruikt wat er al op je Machine staat. Bij een eerste meeting met iemand van een bedrijf wordt ook de startpagina van de website van dat bedrijf gelezen.

The Machine zoekt ook kort op het web naar de naam en het bedrijf van de aanwezigen. De zoekprovider is de provider die je in OpenClaw hebt ingesteld. Anders gebruikt The Machine je eigen ChatGPT- of Claude-login, wat een beetje van het gebruik van dat abonnement kost. Als je een OpenAI API-sleutel of een ander model hebt en geen zoekprovider, wordt er niets opgezocht. Wil je alleen zoeken met je login uitschakelen, stel dan `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen hun openbare naam, bedrijfsnaam en website worden doorgegeven aan de zoekfunctie, nooit je berichten. De zoekresultaten worden met een link getoond en 30 dagen hergebruikt. Bij ChatGPT kiest het model zelf de link. Die wordt niet gecontroleerd, dus open de link voordat je op de informatie vertrouwt. In de chat van de to-do staat **Zocht op het web**.

Zo kan er voor een eerste meeting waarmee je hebt ingestemd al een briefing klaarstaan voordat je ook maar iets hebt uitgewisseld: wat hun bedrijf doet, wat dat voor jou betekent en, als het bekend is, wie ze zijn. Als alleen een voornaam bekend is, gebruikt The Machine de zoekresultaten alleen als die naar één persoon verwijzen. Als **Werkcontacten opzoeken** is uitgeschakeld (Instellingen, Beveiliging), worden er geen namen opgezocht of zoekopdrachten uitgevoerd.

Een terugkerende meeting krijgt alleen een briefing als er sinds de vorige keer iets is veranderd: een bericht, notities of een belofte. De briefing vermeldt wat er nieuw is, niet wat er in de vorige briefing stond. Die verschijnt nadat de vorige meeting is afgelopen, voor maximaal twee terugkerende meetings per dag.

Een meeting met alleen je eigen team krijgt alleen een briefing als eerdere notities uit dezelfde reeks (of met dezelfde titel en ten minste één dezelfde deelnemer) een punt voor jou bevatten: een eigen openstaande taak, een vraag aan jou, een beslissing die nog genomen moet worden of een belofte die je hebt gedaan. Taken die alleen collega's nog moeten uitvoeren, leveren geen briefing op. The Machine zoekt niets op over je collega's. De briefing verschijnt indien mogelijk op de ochtend van de meeting zelf.

Als er niets nuttigs te melden is, wordt er geen to-do gemaakt. Persoonlijke en afgewezen meetings krijgen geen briefing. Als een meeting wordt verplaatst, blijft de bijbehorende to-do bestaan en wordt de nieuwe tijd gebruikt. Een afgewezen to-do komt niet terug. De to-do van een geannuleerde meeting wordt vanzelf gesloten.

Als een update de inhoud van een briefing verandert, worden open briefings voor meetings die nog moeten plaatsvinden één keer opnieuw opgesteld, met de nieuwe informatie. De titel, bronnen en plek in je lijst blijven hetzelfde. Een briefing die je hebt gewijzigd, gesnoozed of gesloten, blijft zoals die is. Dat geldt ook voor een briefing van een meeting die binnen een paar minuten begint.

De to-do van de meeting staat bij **To-do** in de gegevens van de meeting. Tik erop om de chat te openen.
