---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do's met deadline, gesnoozede to-do's en beloftes.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 0b2ec3feb5d3bd0e
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda's die je hebt gekoppeld,
- to-do's met een deadline die dag, en gesnoozede to-do's op de dag waarop ze terugkomen,
- check-ins over werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit bevestigingen en ticketmails.

Een meeting in twee agenda's wordt maar één keer getoond. In een agenda die iemand met je heeft gedeeld, worden diens afspraken gedempt getoond, met diens voornaam; daaruit ontstaan nooit to-do's. Afspraken die de hele dag of meerdere dagen duren, worden op elke dag waarop ze vallen als afspraken voor de hele dag getoond. Een reis staat in Agenda op elke dag als eerste, en wordt in Week en Maand als één balk over de reisduur getoond, bijvoorbeeld ‘Reis naar Lissabon’.

Een gezamenlijk gemaakt plan is één belofte, met ‘Met’ en de naam van de ander erbij. Een belofte over een meeting die die dag plaatsvindt met dezelfde persoon staat op de rij van die meeting.

**Te laat** staat bovenaan. Bij een meeting met een open to-do staat **Voorbereiding klaar**, **Wordt voorbereid** zolang The Machine eraan werkt, of **To-do**. Een to-do die afgerond lijkt, omdat je al hebt geantwoord of omdat de uitvoering heeft uitgewezen dat hij is afgerond, wordt niet getoond als **Deadline**.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scrol omlaag voor latere dagen, of omhoog (of tik op **Eerdere dagen tonen**) voor eerdere dagen. Je kunt teruggaan tot een week vóór je je agenda hebt gekoppeld. Bovenaan staat vanaf welke dag de agenda begint. Zodra de [geschiedenis](history.md) is ingeladen, kun je ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie items per dag. Op een telefoon zie je stippen. Tik op een dag om de items te zien.

Met **Vandaag**, ‹ en › bovenaan blader je door weken of maanden. De weergave die je kiest, wordt onthouden op dat apparaat.

In het weekraster staan afspraken op hetzelfde tijdstip naast elkaar, zodat ze allemaal leesbaar blijven. De overige afspraken worden getoond als **+N**. Tik daarop om die dag in Agenda te openen.

## Iets openen

Klik op een rij om de chat van de to-do, de belofte, de reis of het evenement, of de meeting te openen. Bij een meeting die je hier niet kunt wijzigen, bijvoorbeeld die van iemand anders of een meeting met gasten, zie je de details: wanneer, waar en met wie. Iemand die je Graph kent, en de organisaties en projecten waaraan de meeting is gekoppeld, zijn links naar hun pagina. Als de uitnodiging geen naam vermeldt, wordt de persoon getoond met de naam die je Graph voor die persoon heeft, of anders met diens e-mailadres.

Bij een meeting met een to-do opent de rij de meeting. Tik op het label (**To-do**, **Voorbereiding klaar**) om de to-do te openen. Open op een telefoon de meeting en tik op de to-do onder **To-do**.

Met **Openen in Google Calendar** (of **Openen in Outlook**) in het menu **⋮** rechtsboven open je de afspraak daar. Alleen kijken brengt niets in de agenda aan.

Een vergaderruimte die voor een meeting is geboekt, wordt getoond onder de locatie, nooit als persoon of in je Graph.

Een meetinglink wordt getoond als de bijbehorende dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden die aan een Google Calendar-uitnodiging zijn toegevoegd, staan onder **Bestanden**. Elk bestand is een link naar de locatie ervan. Je Machine bewaart alleen de titel en de link, nooit het bestand.

## Reizen en evenementen

Wanneer een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, veerboot, huurauto, taxi of luchthavenparking in je mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor één reis komen samen op één reis, uit al je mailboxen: de trein naar de luchthaven, de vluchten, de auto, het verblijf en de terugreis. Boekingen worden gecombineerd als hun datums overlappen of als de ene eindigt wanneer de andere begint.

De reis wordt als één balk over de reisduur getoond. Open de reis om de boekingen op tijdsvolgorde te zien, met de tijden, het adres, de boekingscode en de stoel.

Tickets voor een concert, wedstrijd, festival of conferentie maken één evenement per gebeurtenis, met de locatie, boekingscode, stoel en aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan hetzelfde evenement toegevoegd. Een evenement dat je via je werkmail hebt geboekt, is Werk. Anders is het Persoonlijk. Tickets voor iets dat tijdens een reis plaatsvindt, worden aan de reis toegevoegd.

Voor een reis die nog moet plaatsvinden, laat je Machine zien wat er ontbreekt, zoals **Geen verblijf geboekt voor 2 nachten**, of dat er niets is geboekt van de luchthaven naar je hotel. Die regels zijn gedempt en hebben het label **Geen boeking**. Als er voor een reis helemaal geen verblijf is geboekt, wordt er niets over overnachtingen vermeld.

- Op elke regel staat van wie de boeking afkomstig is, zoals **Van Example Tickets**. Open de regel om de mail te bekijken.
- Als er een to-do uit de mail is gemaakt, bijvoorbeeld om voor de tickets te betalen, kun je die met **De to-do openen** bekijken.
- Een gewijzigde boeking werkt de bijbehorende regel bij. Een geannuleerde boeking verdwijnt. Als alle boekingen zijn geannuleerd, verdwijnt ook de reis of het evenement.
- Een boeking voor iemand anders, zoals een vlucht van een collega die naar je is doorgestuurd, komt niet bij je reizen te staan.

De meeste bevestigingen bevatten gegevens in een formaat dat je Machine zonder AI kan lezen. Als dat niet zo is, bijvoorbeeld bij een doorgestuurde mail of een kleine boekingssite, leest je [model](model.md) de mail op de achtergrond, een paar tegelijk. Het wacht hiermee als je dicht bij je gebruikslimiet zit. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond gelezen zodra die geschiedenis is ingeladen.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** is de samenvatting: besluiten en actiepunten. **Transcript** is wat er woord voor woord is gezegd. Het is standaard ingeklapt en toont de duur. Tik op **Tonen** om het te openen.

Als ze niet laden, probeert de app het ongeveer een halve minuut automatisch opnieuw. Tik daarna op **Opnieuw proberen**.

Je kunt elk onderdeel apart **Notities toevoegen** of **Transcript toevoegen**, een Markdown- of tekstbestand **Bestand uploaden**, **Bewerken** en **Verwijderen** (tik twee keer). Wat je aan het ene toevoegt, blijft daarin staan. Bij een meeting die je kunt wijzigen, open je de notities via **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) of [Notion](notion.md) is gekoppeld, verschijnen de notities daarvan onder Notities en het transcript onder Transcript. Ze hebben het label **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola**, **Van Fireflies** of **Van Notion**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide aanwezig zijn, worden ze allebei getoond.

Notities kunnen ook worden toegevoegd aan de eigen agenda-afspraak van de meeting, nadat die is begonnen, of via een mail van Zoom of Gemini. Na afloop van de meeting maakt The Machine alleen to-do's van duidelijke vervolgstappen. Als dezelfde notities op twee manieren binnenkomen, wordt er één to-do gemaakt, met de meeting als bron: ‘Bron: notities van’ de meeting.

Beloftes die tijdens een meeting aan jou worden gedaan, tellen ook mee in notities die een teamgenoot doorstuurt. Twee dingen worden eerst gecontroleerd: iemand met wie je nooit eerder te maken had die zegt dat je gratis werk, een lagere prijs of een betaling hebt toegezegd, en een verzoek om iets te sturen naar een adres dat je nooit eerder hebt gebruikt.

Wanneer de notities of het transcript van een meeting binnenkomen, schrijft The Machine zelf notities, met het label **The Machine, met context**. Die staan naast jouw notities en die van de app en vervangen ze nooit.

Ze bevatten een korte samenvatting, besluiten en actiepunten met de verantwoordelijke, in de taal van de meeting. Ook kunnen ze een of twee onderdelen bevatten die passen bij het soort meeting, zoals bezwaren tijdens een verkoopgesprek. Om namen en functies goed weer te geven, leest The Machine het transcript (of anders de notities van de app), wie er volgens je Graph was uitgenodigd, eerdere meetings met die personen en open beloftes.

Namen die verkeerd zijn verstaan in het transcript, worden geschreven zoals ze in je Graph staan. Als The Machine twijfelt, geeft hij dat aan: ‘Dentrion (waarschijnlijk Deltrian)’. Een spreker zonder naam krijgt alleen een naam als duidelijk is wie het is. Een functie of organisatie die tijdens de meeting wordt genoemd, verschijnt onder **Personen** en wordt toegevoegd aan je Graph.

**Gecontroleerd aan de hand van de presentatie** toont nummers, namen of feiten die tijdens de meeting zijn genoemd, maar waarover een gedeeld bestand iets anders zegt. The Machine controleert bestanden die rond de meeting met de gasten zijn gemaild en je eigen documenten die bij de meeting passen, uit [Docs](docs.md), [Notion](notion.md) of [Obsidian](obsidian.md). De gecontroleerde bestanden worden vermeld.

Dit gebeurt één keer per meeting, met je voordeligere achtergrondmodel en binnen je gebruikslimieten. Tijdens het schrijven staat bij de meeting **Notities schrijven…**. Als het niet lukt, kun je op **Opnieuw proberen** tikken.

Je kunt The Machine ook vragen om notities toe te voegen. Vraag dat in een to-do, bijvoorbeeld: ‘voeg dit transcript toe aan de meeting van vandaag met het bord’. Een transcript komt onder Transcript, een samenvatting onder Notities. Bij een meeting met notities staat in Agenda **Notities** of **Transcript**.

The Machine leest beide om vervolgstappen voor de meeting te vinden. Ze zijn Werk of Persoonlijk, net als de meeting, en worden alleen met je team gedeeld als de meeting dat ook wordt.

Je kunt de details van een meeting openen waar je die ook tegenkomt: op een tijdlijn, in een berichtzoekopdracht of als bron van een to-do. Met **Originele uitnodiging** in het menu **⋮** rechtsboven zie je de uitnodiging zoals die is binnengekomen. Op een telefoon wordt die op een eigen scherm geopend. Met **Terug** linksboven of de terugknop van je telefoon ga je terug naar waar je was.

## Een afspraak toevoegen of wijzigen

Je kunt je eigen Google-agenda hier wijzigen. Outlook en andere agenda's zijn alleen zichtbaar. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon vind je dit onder **+** in de bovenbalk): kies de agenda, een titel en het tijdstip. Klik op een afspraak zonder gasten in die agenda om hem te wijzigen, of **Verwijderen** (tik twee keer).

Bij **Waar** verschijnen suggesties terwijl je typt: eerst plaatsen die je eerder hebt gebruikt en je organisaties, daarna adressen van [OpenStreetMap](https://www.openstreetmap.org), een gratis kaart. Alleen de woorden die je typt, worden verstuurd om ze op te zoeken. Kies een suggestie of laat je eigen tekst staan.

Met een zelfgehoste Machine kun je ook je eigen Photon-adreszoekfunctie kiezen, of deze uitschakelen: `place_search` in `config.json`.

Met **Uitnodigen** voeg je mensen uit je Graph of een e-mailadres toe. Dit kan alleen in je eigen agenda. Boven de knop zie je wie een uitnodiging krijgt. Op de knop staat hoeveel mensen dat zijn: **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen pas wanneer je erop tikt. Zonder gasten krijgt niemand een uitnodiging of update.

Een to-do kan ook voorstellen om iets te wijzigen, bijvoorbeeld een ophaalmoment toe te voegen. Je ziet precies wat er verandert. Alleen als je op **Toevoegen**, **Opslaan** of **Verwijderen** tikt, wordt de wijziging doorgevoerd.

Nog geen meetings? Als je geen agenda hebt, opent **Koppel je agenda** de Koppelingen. Koppel [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md).

## Conflicten met je andere agenda

Als een werkmeeting overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de nieuwste van de twee. Hij kan een kort bericht opstellen om de afspraak te verzetten, of voorstellen om af te zeggen. Er wordt niets verstuurd voordat je het goedkeurt.

Als een afspraak met meerdere andere afspraken overlapt, wordt er één to-do over die afspraak gemaakt. Een nieuwe overlap wordt eraan toegevoegd zolang de to-do openstaat. Zodra de to-do is afgerond of afgewezen, zorgt alleen een later gemaakte of gewijzigde meeting ervoor dat hij terugkomt.

Afspraken voor de hele dag, als vrij gemarkeerde afspraken en voorlopige afspraken tellen nooit mee. Elk conflict wordt één keer gemeld. De werklocatie, focustijd en afwezigheid in Google tellen ook niet mee. Een eigen blok met andere meetings erin, zoals een kantoordag, telt evenmin mee. Alleen de meetings in dat blok kunnen conflicteren. Een blok zonder anderen en zonder meetings, zoals een vlucht, conflicteert wel met een afspraak waar anderen bij betrokken zijn.

Een Werk-to-do vermeldt alleen dat er een conflict is, zodat je team de persoonlijke afspraak nooit ziet. Alleen jij ziet waarmee die conflicteert: de eerste twee afspraken en daarna hoeveel er nog meer zijn. Een to-do waar je niets mee hebt gedaan, wordt automatisch gesloten als het conflict bij een andere to-do hoort of toch geen conflict blijkt te zijn.

## Voorbereid naar je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do: **Voorbereiden op** de meeting. Daarin staat een korte briefing:

- **Wie:** wie de mensen zijn volgens je Graph, met informatie over hun achtergrond als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat jullie hebben besproken, gevraagd en aangeboden, en wat de stand van zaken is. Na de meeting worden die berichten de bronnen van de to-do.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat uit eerdere meetings met dezelfde mensen kwam, met bij elke regel de meeting of het bericht waaruit die komt.
- **Open beloftes:** wat jij of de ander nog moet doen, op basis van de beloftes op je Machine.
- **Open vragen:** wat nog geen antwoord heeft.
- **Beslissen of meenemen:** wat je moet afspreken of meenemen, en waar de anderen waarschijnlijk belang aan hechten.

Als er later nieuwe berichten over de meeting binnenkomen, komt wat daarin staat bovenaan onder **Sindsdien gewijzigd:**. De rest van de briefing blijft staan.

De briefing verschijnt op de ochtend van een werkdag: op de dag van de meeting als die 's middags plaatsvindt, anders op de werkdag ervoor. De briefing is bedoeld om te lezen: tik op **Gedaan** als je hem hebt gelezen. Een belofte of vraag waar je iets mee moet doen, krijgt een eigen to-do.

Stel vragen over de meeting in de chat of voeg toe wat je weet. The Machine antwoordt of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

**Oefen voor deze meeting** is een vroege preview en staat uit totdat `meeting_practice` dit inschakelt in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Als je dit inschakelt en een Werk-briefing geschiedenis bevat en er iets te bespreken valt, kies je **Oefen voor deze meeting**. Je kunt een doel toevoegen. Typ of gebruik de microfoon, controleer de woorden en tik op **Antwoorden**. Een simulatie stelt maximaal drie vragen op basis van de briefing en je antwoorden. De simulatie weet niet wat iemand denkt. Als er een lokale stem beschikbaar is, kan die de vragen hardop voorlezen nadat je de microfoon hebt gebruikt.

Als je net over een meeting hebt gemaild, is er vaak al een to-do en krijgt de meeting geen briefing. In dat geval staat **Oefen voor deze meeting** op de to-do, totdat de meeting begint. De oefening gebruikt wat er in de to-do en de bijbehorende berichten staat.

Als [Live praten](talk-live.md) is ingesteld, kies je **Oefenen met je stem** om hardop te oefenen. De gesimuleerde gesprekspartner begint en reageert op wat je zegt, maximaal 10 minuten lang. Diens uitspraken worden getoond als **Simulatie**. Er wordt niets van het gesprek bewaard in de chat van de to-do.

Kies na een antwoord **Feedback bekijken** voor één gemiste kans en een sterker antwoord, als de briefing daar genoeg informatie voor bevat. Bij het oefenen worden je model en instellingen voor spraakinvoer gebruikt. Je kunt er niets mee goedkeuren, berichten versturen, beloftes doen of The Machine iets leren. Sluit de oefening om hem te verwijderen. Gebruik de gewone chat voor wijzigingen die je wilt bewaren.

Eerdere meetings tellen mee als er bij beide iemand van buiten aanwezig is, ongeacht de naam van de meeting en het gebruikte e-mailadres. The Machine leest de notities die je Machine heeft: die van jou, van je meetingapp of uit een mail die de app je heeft gestuurd. Als die er niet zijn, leest hij het transcript of de notities in de agenda-afspraak. De nieuwste notities tellen het zwaarst. Een punt dat later is afgehandeld, wordt niet meer als open getoond.

Notities en berichten uit [Geschiedenis](history.md) tellen ook mee. Zo weet de briefing van meetings van voordat je begon.

Een Werk-briefing leest geen persoonlijke notities of informatie van de Machine van iemand anders. De tekst blijft bij jou: bij een overdracht gaat die niet mee en je kunt hem niet ter controle versturen. Zonder notities verschijnen die regels niet.

De briefing gebruikt wat al op je Machine staat. Voor een eerste meeting met iemand van een bedrijf leest The Machine ook de homepage van de bedrijfswebsite.

The Machine zoekt ook kort op het web naar de naam en het bedrijf. Hiervoor gebruikt hij je eigen login voor ChatGPT of Claude, wat een beetje van je abonnement verbruikt. Als je in OpenClaw een zoekprovider hebt ingesteld, gebruikt The Machine die. Als je een OpenAI API-sleutel of een ander model hebt ingesteld maar geen zoekprovider, wordt er niets opgezocht. Als je alleen zoeken via de login wilt uitschakelen, stel je `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen de openbare naam, bedrijfsnaam en website gaan naar de zoekopdracht, nooit je berichten. Wat The Machine vindt, wordt met een link weergegeven en 30 dagen opnieuw gebruikt. Bij ChatGPT kiest het model zelf de link en wordt die niet gecontroleerd. Open de link voordat je op de informatie vertrouwt. In de chat van de to-do staat **Zocht op het web**.

Zo kan een eerste meeting waarmee je hebt ingestemd al een briefing krijgen voordat je ook maar iets hebt uitgewisseld: wat het bedrijf doet, wat dat voor jou betekent en, als dat bekend is, wie de persoon is. Als alleen een voornaam bekend is, gebruikt The Machine de zoekresultaten alleen als die naar één persoon verwijzen. Als **Werkcontacten opzoeken** is uitgeschakeld (Instellingen, Beveiliging), wordt er niets opgezocht of doorzocht.

Een terugkerende meeting krijgt alleen een briefing als er sinds de vorige keer iets is gebeurd: een bericht, notities of een belofte. De briefing vermeldt wat nieuw is, niet wat in de vorige briefing stond. Hij verschijnt zodra de vorige meeting is afgelopen, voor maximaal twee terugkerende meetings per dag.

Een meeting met alleen je eigen team krijgt alleen een briefing als eerdere notities uit dezelfde reeks (of met dezelfde titel, als iemand uit die reeks erbij was) een punt voor jou bevatten: een open actie van jezelf, een vraag aan jou, een besluit dat nog moet worden genomen of een belofte die je hebt gedaan. Acties die alleen collega's nog moeten uitvoeren, zijn niet genoeg. The Machine zoekt je collega's niet op. De briefing verschijnt waar mogelijk op de ochtend van de meeting zelf.

Als er niets nuttigs te melden is, wordt er geen to-do gemaakt. Voor persoonlijke en geweigerde meetings wordt er geen to-do gemaakt. Als een meeting wordt verzet, blijft de bestaande to-do behouden en wordt het tijdstip aangepast. Een afgewezen to-do komt niet terug. De to-do van een geannuleerde meeting wordt automatisch gesloten.

Als een update de inhoud van een briefing verandert, worden open briefings voor meetings die nog moeten plaatsvinden één keer opnieuw geschreven, met de nieuwe informatie. De titel, bronnen en plek in je lijst blijven hetzelfde. Een briefing die je hebt gewijzigd, gesnoozed of gesloten, blijft zoals die is. Dat geldt ook voor een briefing van een meeting die binnen een paar minuten begint.

De details van een meeting tonen de bijbehorende to-do onder **To-do**. Tik erop om de chat te openen.
