---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do's met een deadline, gesnoozede to-do's en beloftes.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 18e2b2c51bcdccd9
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda's die je hebt gekoppeld,
- to-do's met een deadline op die dag, en gesnoozede to-do's op de dag waarop ze terugkomen,
- check-ins over werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit boekings- en ticketmails.

Een meeting die in twee agenda's staat, wordt maar één keer getoond. Een agenda die iemand met je heeft gedeeld, toont diens afspraken gedimd en met de voornaam erbij. Die leiden nooit tot een to-do. Afspraken die de hele dag duren of meerdere dagen beslaan, worden op elke dag waarop ze vallen als afspraken voor de hele dag getoond. Een reis staat in Agenda op elke reisdag bovenaan. In Week en Maand loopt er één balk over de dagen, bijvoorbeeld ‘Reis naar Lissabon’.

Een plan dat je samen hebt gemaakt, is één belofte, met ‘Met’ en de naam van de ander erbij. Een belofte over een meeting die die dag plaatsvindt met dezelfde persoon, staat op de rij van die meeting.

**Te laat** staat bovenaan. Bij een meeting met een open to-do zie je: **Voorbereiding klaar**, **Wordt voorbereid** terwijl The Machine eraan werkt, of **To-do**. Een to-do die afgerond lijkt, omdat je al hebt geantwoord of omdat de run heeft vastgesteld dat die is afgerond, wordt niet getoond als **Deadline**.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scroll omlaag voor latere dagen of omhoog (of tik op **Eerdere dagen tonen**) voor eerdere dagen. De agenda gaat terug tot een week voordat je je agenda koppelde. Bovenaan staat vanaf welke dag. Zodra je [geschiedenis](history.md) is ingeladen, gaat de agenda ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie items per dag. Op een telefoon zie je stippen. Tik op een dag om de afspraken van die dag te zien.

Met **Vandaag**, ‹ en › bovenaan ga je door de weken of maanden. De weergave die je kiest, wordt onthouden op dat apparaat.

In het weekraster staan afspraken die op hetzelfde moment plaatsvinden naast elkaar, zodat ze leesbaar blijven. De rest wordt weergegeven als **+N**. Tik daarop om die dag in de agenda te openen.

## Iets openen

Klik op een rij om de chat van de to-do, de belofte, de reis of het evenement, of de meeting te openen. Een meeting die je hier niet kunt wijzigen, bijvoorbeeld omdat die van iemand anders is of gasten heeft, toont de details: wanneer, waar en met wie. Iemand die je Graph kent, en de organisaties en projecten waaraan de meeting is gekoppeld, linken naar hun pagina. Iemand van wie de uitnodiging geen naam vermeldt, wordt weergegeven met de naam die je Graph voor die persoon heeft, of anders met het e-mailadres.

Bij een meeting met een to-do opent de rij de meeting. Het label (**To-do**, **Voorbereiding klaar**) opent de to-do. Open op een telefoon de meeting en tik onder **To-do** op de to-do.

Met **Openen in Google Calendar** (of **Openen in Outlook**) in het menu **⋮** rechtsboven open je de afspraak daar. Alleen kijken brengt niets teweeg.

Een vergaderruimte die voor een meeting is geboekt, staat onder de locatie, nooit als persoon of in je Graph.

Een meetinglink wordt getoond met de naam van de dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden die aan een Google Calendar-uitnodiging zijn toegevoegd, staan onder **Bestanden**. Elk bestand linkt naar de locatie ervan. Je Machine bewaart alleen de titel en de link, nooit het bestand zelf.

## Reizen en evenementen

Als een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, veerboot, huurauto, taxi of luchthavenparking in je mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor één reis komen samen op één reis, uit al je mailboxen: de trein naar de luchthaven, vluchten, de auto, het verblijf en de terugreis. Boekingen worden samengevoegd als hun dagen overlappen of de ene eindigt waar de andere begint.

De reis wordt als één balk over de reisdagen getoond. Open de reis om elke boeking op volgorde te zien, met de tijden, het adres, de boekingscode en de stoel.

Tickets voor een concert, wedstrijd, festival of conferentie maken één evenement per gelegenheid, met de locatie, boekingscode, stoel en het aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan hetzelfde evenement toegevoegd. Een evenement dat via je werkmailbox is geboekt, is Werk. Anders is het Persoonlijk. Tickets voor iets dat tijdens een reis plaatsvindt, worden aan de reis toegevoegd.

Voor een reis die nog moet plaatsvinden, geeft je Machine aan wat er ontbreekt, zoals **Geen verblijf geboekt voor 2 nachten**, of dat er niets is geboekt van de luchthaven naar je hotel. Die regels worden gedimd weergegeven met het label **Geen boeking**. Als er voor een reis helemaal geen verblijf is geboekt, zegt je Machine niets over de nachten.

- Elke regel vermeldt van wie de boeking afkomstig is, bijvoorbeeld **Van Example Tickets**, en opent die mail.
- Als er een to-do uit de mail is gemaakt, bijvoorbeeld om de tickets te betalen, toont **De to-do openen** die.
- Een gewijzigde boeking werkt de regel bij. Een geannuleerde boeking verdwijnt. Als alle boekingen zijn geannuleerd, verdwijnt de reis of het evenement ook.
- Een boeking voor iemand anders, zoals een vlucht van een collega die naar jou is doorgestuurd, wordt niet aan je reizen toegevoegd.

De meeste bevestigingen bevatten gegevens in een formaat dat je Machine zonder AI kan lezen. Bij een bevestiging die dat niet doet, zoals een doorgestuurde mail of een boeking van een kleine boekingssite, leest je [model](model.md) de mail op de achtergrond, een paar tegelijk. Het wacht daarmee als je bijna aan je gebruikslimiet zit. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond gelezen zodra die geschiedenis is ingeladen.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** is de samenvatting: beslissingen en actiepunten. **Transcript** is wat er woord voor woord is gezegd. Het transcript staat eerst ingeklapt, met de duur erbij. Met **Tonen** open je het.

Als de gegevens niet laden, probeert de app het ongeveer een halve minuut lang vanzelf opnieuw. Tik daarna op **Opnieuw proberen**.

Voor elk onderdeel zijn er aparte opties: **Notities toevoegen** of **Transcript toevoegen**, **Bestand uploaden** voor een Markdown- of tekstbestand, **Bewerken** en **Verwijderen** (tik twee keer). Wat je aan het ene toevoegt, blijft daar staan. Bij een meeting die je kunt wijzigen, open je de notities met **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) of [Notion](notion.md) is gekoppeld, verschijnen de notities ervan onder Notities en het transcript onder Transcript, met het label **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola**, **Van Fireflies** of **Van Notion**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide aanwezig zijn, worden beide getoond.

Notities kunnen ook worden toegevoegd aan de agenda-afspraak van de meeting zelf, nadat die is begonnen, of via een mail van Zoom of Gemini. Na afloop van de meeting maakt The Machine er alleen to-do's van voor duidelijke vervolgstappen. Als dezelfde notities op twee manieren binnenkomen, wordt er één to-do gemaakt, met de meeting als bron: ‘Bron: notities van’ de meeting.

Beloftes die tijdens een meeting voor jou worden gedaan, tellen ook mee als ze in notities staan die een teamgenoot doorstuurt. Twee zaken worden eerst gecontroleerd: iemand met wie je nog nooit hebt samengewerkt zegt dat je akkoord bent gegaan met onbetaald werk, een lagere prijs of een betaling, of iemand vraagt je iets te sturen naar een adres dat je nooit eerder hebt gebruikt.

Wanneer de notities of het transcript van een meeting binnenkomen, schrijft The Machine zelf notities met context erbij, met het label **The Machine, met context**. Die worden naast je eigen notities en die van de app getoond, en vervangen ze nooit.

Ze bevatten een korte samenvatting, beslissingen en actiepunten met de naam van degene die ze uitvoert, in de taal van de meeting. Daarnaast staan er een of twee onderdelen in die passen bij het soort meeting, zoals bezwaren bij een verkoopgesprek. Om namen en functies goed te krijgen, leest The Machine het transcript (of anders de notities van de app), wie er volgens je Graph was uitgenodigd, eerdere meetings met die personen en open beloftes.

Namen die verkeerd zijn verstaan in het transcript, worden geschreven zoals ze in je Graph staan. Als The Machine het niet zeker weet, zegt hij dat erbij: ‘Dentrion (waarschijnlijk Deltrian)’. Sprekers zonder naam krijgen alleen een naam als duidelijk is wie ze zijn. Een functie of organisatie die tijdens de meeting wordt genoemd, verschijnt onder **Personen** en wordt aan je Graph toegevoegd.

**Gecontroleerd aan de hand van de presentatie** vermeldt cijfers, namen of feiten die tijdens de meeting zijn genoemd, maar waarover een gedeeld bestand iets anders zegt. The Machine controleert bestanden die rond de meeting naar de gasten zijn gemaild en je eigen relevante documenten in [Docs](docs.md), [Notion](notion.md) of [Obsidian](obsidian.md). Hij vermeldt welke bestanden hij heeft gecontroleerd.

Dit gebeurt één keer per meeting, met je voordeligere achtergrondmodel en binnen je gebruikslimieten. Tijdens het schrijven staat er **Notities schrijven…** bij de meeting. Als het niet lukte, kun je **Opnieuw proberen**.

Je kunt ze ook door The Machine laten toevoegen. Vraag het in een to-do, bijvoorbeeld: ‘voeg dit transcript toe aan de teammeeting van vandaag’. Een transcript komt onder Transcript, een samenvatting onder Notities. Bij een meeting met notities staat **Notities** of **Transcript** in Agenda.

The Machine leest beide om de vervolgstappen van de meeting te bepalen. Ze zijn Werk of Persoonlijk, net als de meeting, en worden alleen met je team gedeeld als de meeting dat ook wordt.

Een meeting opent met deze details, waar je hem ook vindt: op een tijdlijn, in een berichtzoekopdracht of als bron van een to-do. **Originele uitnodiging** in het menu **⋮** rechtsboven toont de uitnodiging zoals die is binnengekomen. Op een telefoon opent de uitnodiging op een apart scherm. Tik linksboven op **Terug** of gebruik de terugknop van je telefoon om terug te gaan naar waar je was.

## Een afspraak toevoegen of wijzigen

Je eigen Google-agenda kun je hier wijzigen. Afspraken in Outlook en andere agenda's kun je alleen bekijken. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon vind je dit onder **+** in de bovenbalk): kies de agenda, een titel en een tijdstip. Klik op een afspraak zonder gasten in die agenda om die te wijzigen of **Verwijderen** (tik twee keer).

Bij **Waar** verschijnen suggesties terwijl je typt: eerst locaties die je eerder hebt gebruikt en je organisaties, daarna adressen van [OpenStreetMap](https://www.openstreetmap.org), een gratis kaart. Alleen de woorden die je typt, worden verstuurd om ze op te zoeken. Kies een suggestie of behoud je eigen tekst.

Met een zelf gehoste Machine kun je ook je eigen Photon-adreszoekopdracht kiezen of uitschakelen: `place_search` in `config.json`.

Met **Uitnodigen** voeg je mensen uit je Graph toe, of een e-mailadres. Deze optie is alleen beschikbaar in je eigen agenda. Boven de knop zie je wie een uitnodiging krijgt. De knop toont het aantal: **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen wanneer je erop tikt, niet eerder. Zonder gasten wordt niemand uitgenodigd of op de hoogte gebracht.

Een to-do kan ook voorstellen om iets te wijzigen, bijvoorbeeld een ophaalmoment toe te voegen. Je ziet precies wat er verandert. Pas met **Toevoegen**, **Opslaan** of **Verwijderen** wordt de wijziging doorgevoerd. In je eigen Google-agenda kun je ook [mensen uitnodigen](google-calendar.md#invite-people-from-a-to-do) vanuit een to-do.

Nog geen meetings? Als je geen agenda hebt gekoppeld, opent **Koppel je agenda** de Koppelingen. Koppel [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md).

## Conflicten met je andere agenda

Als een werkmeeting overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de nieuwste van de twee. Hij kan een kort bericht opstellen om de afspraak te verplaatsen, of voorstellen om de uitnodiging af te wijzen. Er wordt pas iets verstuurd nadat je het hebt goedgekeurd.

Eén evenement dat met meerdere afspraken overlapt, levert één to-do over dat evenement op. Een nieuwe overlap wordt eraan toegevoegd zolang de to-do openstaat. Zodra die is afgerond of afgewezen, zorgt alleen een meeting die later is gemaakt of gewijzigd ervoor dat de to-do terugkomt.

Afspraken voor de hele dag, afspraken waarbij je als beschikbaar staat en voorlopige afspraken tellen nooit mee. Elk conflict wordt één keer gemeld. Google's werklocatie, focustijd en afwezigheidsstatus tellen ook niet mee. Hetzelfde geldt voor een blok dat je zelf hebt aangemaakt en waarin andere meetings staan, zoals een kantoordag. Alleen de meetings in dat blok kunnen conflicteren. Een blok zonder anderen en zonder meetings, zoals een vlucht, kan wel conflicteren met een evenement waaraan anderen deelnemen.

Een Werk-to-do vermeldt alleen dat er een conflict is, zodat je team de persoonlijke afspraak nooit te zien krijgt. Alleen jij ziet waarmee die conflicteert: de eerste twee afspraken en daarna hoeveel er nog meer zijn. Een to-do waar je niets mee hebt gedaan, wordt vanzelf gesloten als het conflict bij een andere to-do hoort of toch geen conflict blijkt te zijn.

## Klaar voor je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do: **Voorbereiden op** de meeting. Die bevat een korte briefing:

- **Wie:** wie ze zijn volgens je Graph, met informatie uit hun achtergrond als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat je hebt besproken, gevraagd en aangeboden, en wat de stand van zaken is. Na de meeting zijn die berichten de bronnen van de to-do.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat er uit eerdere meetings met dezelfde mensen is gekomen, met bij elke regel de meeting of het bericht waaruit die komt.
- **Open beloftes:** wat jij of zij nog moeten doen, op basis van de beloftes op je Machine.
- **Open vragen:** wat nog onbeantwoord is.
- **Beslissen of meenemen:** wat je moet regelen of meenemen, en waar zij waarschijnlijk belang aan hechten.

Als er later nieuwe berichten over de meeting binnenkomen, komt de inhoud daarvan bovenaan onder **Sindsdien gewijzigd:** te staan. De rest van de briefing blijft staan.

De briefing verschijnt op de ochtend van een werkdag: op de dag van de meeting zelf als die 's middags plaatsvindt, anders op de vorige werkdag. De briefing is bedoeld om te lezen: als je hem hebt gelezen, markeer je hem als **Gedaan**. Een belofte of vraag waar iets mee moet gebeuren, krijgt een eigen to-do.

Stel in de chat van de meeting een vraag over de meeting of voeg je eigen informatie toe. The Machine beantwoordt je vraag of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

Eerdere meetings tellen mee als er iemand van buitenaf bij beide aanwezig was, ongeacht de titel van de meeting en het gebruikte e-mailadres. The Machine leest de notities die je Machine heeft: die van jou, die van je meeting-app of notities die je via mail hebt gekregen. Anders leest hij het transcript of de notities in de agenda-afspraak. De nieuwste informatie telt het zwaarst. Een punt dat later is afgehandeld, wordt niet meer als open weergegeven.

Notities en berichten uit [Geschiedenis](history.md) tellen ook mee, zodat een briefing weet heeft van meetings van voordat je ermee begon.

Een werkbriefing leest geen persoonlijke notities en niets van de Machine van iemand anders. Misschien lees je de briefing op een gedeeld scherm. Daarom worden ook mails in je werkmailbox die alleen tot Persoonlijke to-do's hebben geleid, weggelaten, zoals een vraag over foto's voor een feest. De tekst blijft bij jou: bij een overdracht wordt die nooit meegenomen en je kunt hem niet ter beoordeling versturen. Zonder notities worden die regels niet getoond.

De briefing gebruikt informatie die al op je Machine staat. Voor een eerste meeting met iemand van een bedrijf leest The Machine ook de startpagina van de website van dat bedrijf.

The Machine zoekt ook kort op het web naar hun naam en bedrijf. Hij gebruikt je eigen login voor ChatGPT of Claude, wat een beetje van je abonnement kan kosten. Als je een zoekprovider hebt ingesteld in OpenClaw, gebruikt hij die. Zonder provider wordt er niets opgezocht als je een OpenAI API-sleutel of een ander model gebruikt. Wil je alleen zoeken via je login uitschakelen, stel dan `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen hun openbare naam, bedrijfsnaam en website worden naar de zoekopdracht gestuurd, nooit je berichten. De gevonden informatie bevat een link en wordt 30 dagen hergebruikt. In ChatGPT vermeldt het model de link, maar wordt de informatie niet gecontroleerd. Open de link voordat je op de inhoud vertrouwt. In de chat van de to-do staat **Zocht op het web**.

Zo kan een eerste meeting waarmee je hebt ingestemd al een briefing krijgen voordat je ook maar één woord hebt uitgewisseld: wat hun bedrijf doet, wat dat voor jou betekent en, als dat bekend is, wie ze zijn. Als je alleen een voornaam hebt, gebruikt The Machine de zoekresultaten alleen als die naar één persoon verwijzen. Als **Werkcontacten opzoeken** is uitgeschakeld (Instellingen, Beveiliging), wordt er niets opgezocht of doorzocht.

Een terugkerende meeting krijgt alleen een briefing als er sinds de vorige keer iets is gebeurd: een bericht, notities of een belofte. De briefing vermeldt wat er nieuw is, niet wat er in de vorige briefing stond. Hij verschijnt zodra de vorige meeting is afgelopen, voor maximaal twee terugkerende meetings per dag.

Een meeting met alleen je eigen team krijgt alleen een briefing als eerdere notities uit dezelfde reeks (of met dezelfde titel, als iemand uit die reeks erbij was) nog iets voor jou bevatten: een open actiepunt van jou, een vraag aan jou, een beslissing die nog moet worden genomen of een belofte die jij hebt gedaan. Actiepunten die alleen collega's nog moeten uitvoeren, leveren geen briefing op. The Machine zoekt niets over je collega's op. Als het kan, verschijnt de briefing op de ochtend van de meeting zelf.

Als er niets nuttigs te melden is, wordt er geen to-do gemaakt. Persoonlijke meetings en meetings die je hebt afgewezen, krijgen geen briefing. Als een meeting wordt verplaatst, blijft de ene bijbehorende to-do bestaan op het nieuwe tijdstip. Een afgewezen to-do komt niet terug. Een to-do voor een geannuleerde meeting wordt vanzelf gesloten.

Als een update de inhoud van een briefing verandert, worden open briefings voor meetings die nog moeten plaatsvinden één keer opnieuw geschreven in de bijgewerkte vorm. De titel, bronnen en plek in je lijst blijven hetzelfde. Een briefing die je hebt gewijzigd, gesnoozed of gesloten, blijft zoals die is. Dat geldt ook voor een briefing voor een meeting die binnen enkele minuten begint.

In de details van de meeting staat de to-do onder **To-do**. Je opent hem met één tik vanuit de chat van de meeting.
