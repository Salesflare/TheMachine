---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do’s met een deadline, gesnoozede to-do’s en beloftes.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, machine/meetings/calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, machine/meetings/bookings.py
order: 1
translated: 1c012dc82573c0b0
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda’s die je hebt gekoppeld,
- to-do’s met een deadline op die dag en gesnoozede to-do’s op de dag dat ze terugkomen,
- check-ins over werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit je boekings- en ticketmails.

Een meeting in twee agenda’s wordt maar één keer weergegeven. Een agenda die iemand met je heeft gedeeld, toont diens afspraken gedimd, met diens voornaam. Die leveren nooit een to-do op. Afspraken die de hele dag of meerdere dagen duren, worden op elke dag waarop ze vallen als dagvullend weergegeven. Een reis staat in Agenda op elke reisdag bovenaan. In Week en Maand loopt er één balk over de reisdagen, bijvoorbeeld ‘Reis naar Lissabon’.

Een gezamenlijk opgesteld plan is één belofte, met ‘Met’ en de naam van de ander erbij. Een belofte over een meeting die die dag plaatsvindt met dezelfde persoon staat op de rij van die meeting.

**Te laat** staat bovenaan. Bij een meeting met een open to-do zie je: **Voorbereiding klaar**, **Wordt voorbereid** terwijl The Machine eraan werkt, of **To-do**. Een to-do die klaar lijkt, bijvoorbeeld omdat je al hebt geantwoord of omdat de uitvoering liet zien dat hij klaar was, wordt niet als **Deadline** weergegeven.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scroll omlaag voor latere dagen of omhoog voor eerdere dagen, of kies **Eerdere dagen tonen**. Je kunt terug tot een week voordat je je agenda koppelde. Bovenaan staat vanaf welke dag je kijkt. Zodra je [geschiedenis](history.md) is ingeladen, kun je ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie items per dag. Op een telefoon zie je stippen. Tik op een dag om de afspraken te bekijken.

Met **Vandaag**, ‹ en › bovenaan blader je door weken of maanden. Je keuze voor de weergave wordt op dat apparaat onthouden.

In het weekraster staan afspraken die tegelijk plaatsvinden naast elkaar, zodat ze leesbaar blijven. De overige afspraken verschijnen als **+N**. Tik erop om die dag in Agenda te openen.

## Iets openen

Klik op een rij om de chat van de to-do, de belofte, de reis of het evenement, of de meeting te openen. Bij een meeting die je hier niet kunt wijzigen, bijvoorbeeld die van iemand anders of een meeting met gasten, zie je de details: wanneer, waar en met wie. Iemand die je Graph kent, en de organisaties en projecten waar de meeting bij hoort, zijn links naar hun pagina. Als de uitnodiging geen naam voor iemand bevat, zie je de naam die je Graph voor die persoon heeft, of anders diens e-mailadres.

Bij een meeting met een to-do opent de rij de meeting. Het label (**To-do**, **Voorbereiding klaar**) opent de to-do. Open op een telefoon de meeting en tik onder **To-do** op de to-do.

Met **Openen in Google Calendar** (of **Openen in Outlook**) in het menu **⋮** rechtsboven open je de afspraak daar. Alleen kijken brengt niets in beweging.

Een vergaderruimte die bij een meeting is geboekt, staat onder de locatie. De ruimte wordt nooit als persoon weergegeven en komt niet in je Graph.

Een meetinglink wordt weergegeven met de naam van de dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden die aan een Google Calendar-uitnodiging zijn toegevoegd, staan onder **Bestanden**. Elk bestand linkt naar de oorspronkelijke locatie. Je Machine bewaart alleen de titel en de link, nooit het bestand zelf.

## Reizen en evenementen

Wanneer een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, veerboot, huurauto, taxi of luchthavenparking in je mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor één reis komen samen op één reis, uit al je mailboxen: de trein naar de luchthaven, de vluchten, de auto, het verblijf en de terugreis. Boekingen worden samengevoegd als de datums elkaar overlappen of de ene aansluit op de andere.

De reis wordt als één balk over de reisdatums weergegeven. Open de reis om alle boekingen op tijdsvolgorde te bekijken, met de tijden, het adres, de boekingscode en de zitplaats.

Tickets voor een concert, wedstrijd, festival of conferentie maken een evenement aan, één per evenement, met de locatie, boekingscode, zitplaats en het aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan hetzelfde evenement toegevoegd. Een evenement dat via je werkmailbox is geboekt, is Werk. Anders is het Persoonlijk. Tickets voor iets dat tijdens een reis plaatsvindt, worden aan de reis toegevoegd.

Als een reis nog moet plaatsvinden, laat je Machine zien wat er ontbreekt, zoals **Geen verblijf geboekt voor 2 nachten**, of dat er niets is geboekt van de luchthaven naar je hotel. Die regels zijn gedimd en hebben het label **Geen boeking**. Bij een reis zonder verblijf staat niets over overnachtingen.

- Bij elke regel staat van wie de boeking komt, bijvoorbeeld **Van Example Tickets**. Klik erop om de mail te openen.
- Als er vanuit de mail een to-do is aangemaakt, bijvoorbeeld om de tickets te betalen, kun je die openen met **De to-do openen**.
- Een gewijzigde boeking werkt de bijbehorende regel bij. Een geannuleerde boeking wordt verwijderd. Als alle boekingen zijn geannuleerd, verdwijnt ook de reis of het evenement.
- Een boeking voor iemand anders, zoals een vlucht van een collega die naar jou is doorgestuurd, komt niet bij je reizen te staan.

In de meeste bevestigingen staan de gegevens in een vorm die je Machine zonder AI kan lezen. Als dat niet zo is, bijvoorbeeld bij een doorgestuurde mail of een kleine boekingssite, leest je [model](model.md) de mail op de achtergrond, een paar tegelijk. Als je bijna aan je gebruikslimiet zit, wacht het model. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond gelezen zodra die geschiedenis is ingeladen.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** is de samenvatting, met besluiten en actiepunten. **Transcript** is een woordelijke weergave van wat er is gezegd. Het transcript is eerst ingeklapt en laat zien hoe lang het duurt. Met **Tonen** open je het.

Als de notities of het transcript niet worden geladen, probeert de app het ongeveer een halve minuut lang automatisch opnieuw. Tik daarna op **Opnieuw proberen**.

Voor notities en transcript zijn er aparte knoppen: **Notities toevoegen** en **Transcript toevoegen**. Je kunt ook een Markdown- of tekstbestand **Bestand uploaden**, **Bewerken** of **Verwijderen** (tik twee keer). Wat je aan het ene toevoegt, blijft daar staan. Bij een meeting die je kunt wijzigen, open je de notities met **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) of [Notion](notion.md) is gekoppeld, staan de notities daarvan onder Notities en het transcript onder Transcript. Ze hebben het label **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola**, **Van Fireflies** of **Van Notion**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide aanwezig zijn, worden ze allebei getoond.

Notities kunnen ook worden toegevoegd aan de agenda-afspraak zelf, nadat de meeting is begonnen, of via een mail van Zoom of Gemini. Na afloop van de meeting maakt The Machine alleen to-do’s van duidelijke vervolgstappen. Als dezelfde notities op twee manieren binnenkomen, ontstaat er maar één to-do, met de meeting als bron: ‘Bron: notities van’ de meeting.

Ook beloftes die tijdens een meeting voor jou worden gedaan, tellen mee. Dat geldt ook voor notities die een teamgenoot doorstuurt. Twee zaken worden eerst gecontroleerd: iemand met wie je nooit eerder contact had die zegt dat je akkoord bent gegaan met onbetaald werk, een lagere prijs of een betaling, en een verzoek om dingen naar een adres te sturen dat je nooit eerder hebt gebruikt.

Wanneer de notities of het transcript van een meeting binnenkomen, schrijft The Machine zelf notities, met het label **The Machine, met context**. Die staan naast jouw notities en die van de app. Ze vervangen die nooit.

De notities bevatten een korte samenvatting, besluiten en actiepunten met erbij wie ze uitvoert, in de taal van de meeting. Ook kunnen er een of twee onderdelen bij staan die passen bij het soort meeting, zoals bezwaren tijdens een verkoopgesprek. Om namen en functies goed te krijgen, leest The Machine het transcript, of anders de notities van de app, wie er volgens je Graph is uitgenodigd, eerdere meetings met die personen en open beloftes.

Namen die verkeerd zijn verstaan in het transcript, worden geschreven zoals ze in je Graph staan. Als The Machine het niet zeker weet, zegt hij dat erbij: ‘Dentrion (waarschijnlijk Deltrian)’. Een spreker zonder naam krijgt alleen een naam als duidelijk is wie het is. Een functie of organisatie die tijdens de meeting wordt genoemd, verschijnt onder **People** en wordt aan je Graph toegevoegd.

Bij **Gecontroleerd aan de hand van de presentatie** staan cijfers, namen of feiten die tijdens de meeting zijn genoemd, maar anders in een gedeeld bestand staan. The Machine controleert bestanden die rond de meeting naar de gasten zijn gemaild en je eigen relevante documenten uit [Docs](docs.md), [Notion](notion.md) of [Obsidian](obsidian.md). De namen van de gecontroleerde bestanden worden vermeld.

Dit gebeurt één keer per meeting, met je goedkopere achtergrondmodel en binnen je gebruikslimieten. Terwijl The Machine de notities schrijft, staat er **Notities schrijven…**. Als dat niet lukt, kun je **Opnieuw proberen**.

Je kunt de notities ook door The Machine laten toevoegen. Vraag ernaar in een to-do, bijvoorbeeld: ‘voeg dit transcript toe aan de meeting van vandaag met het team’. Een transcript komt onder Transcript, een samenvatting onder Notities. Bij een meeting met notities of transcript staat **Notities** of **Transcript** in Agenda.

The Machine leest beide om de vervolgstappen van de meeting te vinden. Ze zijn Werk of Persoonlijk, net als de meeting, en gaan alleen naar je team als de meeting dat ook doet.

De details van een meeting zijn beschikbaar waar je die ook opent: op een tijdlijn, in een berichtzoekopdracht of als bron van een to-do. Met **Originele uitnodiging** in het menu **⋮** rechtsboven bekijk je de uitnodiging zoals die is binnengekomen. Op een telefoon wordt de uitnodiging op een apart scherm geopend. Met **Terug** linksboven of de terugknop van je telefoon ga je terug naar waar je was.

## Een afspraak toevoegen of wijzigen

Je kunt je eigen Google-agenda hier wijzigen. Outlook en andere agenda’s zijn alleen-lezen. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon staat die onder **+** in de bovenbalk): kies de agenda, een titel en een tijdstip. Klik op een afspraak zonder gasten in die agenda om hem te wijzigen of **Verwijderen** (tik twee keer).

**Waar** stelt tijdens het typen locaties voor: eerst locaties die je eerder hebt gebruikt en je organisaties, daarna adressen van [OpenStreetMap](https://www.openstreetmap.org), een gratis kaartendienst. Alleen de woorden die je typt, worden verstuurd om de locatie op te zoeken. Kies een suggestie of laat je eigen tekst staan.

Met een zelf gehoste Machine kun je ook je eigen Photon-adreszoekfunctie kiezen of die uitschakelen: `place_search` in `config.json`.

Met **Uitnodigen** voeg je mensen uit je Graph of een willekeurig e-mailadres toe. Deze optie is alleen beschikbaar voor je eigen agenda. Boven de knop zie je wie een uitnodiging krijgt. Op de knop staat hoeveel mensen je uitnodigt: **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen pas wanneer je erop tikt. Zonder gasten wordt niemand uitgenodigd of op de hoogte gebracht.

Een to-do kan ook een wijziging voorstellen, zoals een ophaalafspraak toevoegen. Je ziet precies wat er verandert. Pas met **Toevoegen**, **Opslaan** of **Verwijderen** voer je de wijziging uit.

Nog geen meetings? Als je geen agenda hebt, opent **Koppel je agenda** Koppelingen. Koppel [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md).

## Overlap met je andere agenda

Als een werkmeeting overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de nieuwste van de twee. The Machine kan een kort bericht opstellen om de meeting te verplaatsen of voorstellen om die af te zeggen. Er wordt niets verstuurd voordat je het goedkeurt.

Als een afspraak overlapt met meerdere afspraken, is er één to-do over die afspraak. Een nieuwe overlap wordt eraan toegevoegd zolang de to-do openstaat. Als de to-do is afgerond of afgewezen, komt die alleen terug als er later een meeting wordt aangemaakt of gewijzigd.

Afspraken die de hele dag duren, als vrij zijn gemarkeerd of voorlopig zijn, tellen niet mee. Elke overlap wordt maar één keer gemeld. De werklocatie, focustijd en afwezigheid in Google tellen ook niet mee. Dat geldt ook voor een eigen blok met andere meetings erin, zoals een kantoordag. Alleen de meetings in dat blok kunnen overlappen. Een blok zonder anderen en zonder meetings, zoals een vlucht, kan wel overlappen met een afspraak waar anderen bij betrokken zijn.

Een Werk-to-do vermeldt alleen dat er een conflict is, zodat je team de persoonlijke afspraak nooit ziet. Alleen jij ziet waarmee die overlapt: eerst de eerste twee afspraken, daarna het aantal overige. Een to-do waar je niets mee hebt gedaan, wordt automatisch gesloten als de overlap bij een andere to-do hoort of toch geen overlap blijkt te zijn.

## Goed voorbereid naar je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do aan: **Voorbereiden op** de meeting. Dat is een korte briefing met:

- **Wie:** wie de deelnemers zijn volgens je Graph, met informatie over hun achtergrond als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat jullie hebben besproken, gevraagd en aangeboden, en wat de stand van zaken is. Na de meeting worden die berichten de bronnen van de to-do.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat er uit eerdere meetings met dezelfde mensen is gekomen. Bij elke regel staat de meeting of het bericht waar de informatie vandaan komt.
- **Open beloftes:** wat jij of de ander nog moet doen, op basis van de beloftes op je Machine.
- **Open vragen:** wat nog geen antwoord heeft.
- **Beslissen of meenemen:** wat je moet beslissen of meenemen, en wat voor de anderen waarschijnlijk belangrijk is.

De briefing komt op de ochtend van een werkdag: op de dag van de meeting zelf als die ’s middags plaatsvindt, anders op de werkdag ervoor. De briefing is bedoeld om te lezen. Als je hem hebt gelezen, markeer je hem als **Gedaan**. Een belofte of vraag uit de briefing waarvoor actie nodig is, krijgt een eigen to-do.

Stel vragen over de meeting in de chat of voeg informatie toe die je al weet. The Machine antwoordt of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

**Oefen voor deze meeting** is een vroege preview die standaard uitstaat. Je kunt die inschakelen met `meeting_practice` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Als de functie is ingeschakeld en een Werk-briefing geschiedenis bevat en iets om over te beslissen, kies je **Oefen voor deze meeting**. Voeg desgewenst een doel toe. Typ of gebruik de microfoon, controleer de tekst en tik daarna op **Antwoorden**. Een simulatie stelt maximaal drie vragen op basis van de briefing en je antwoorden. De simulatie weet niet wat iemand denkt. Als er een lokale stem beschikbaar is, kan die de vragen voorlezen nadat je de microfoon hebt gebruikt.

Als [Live praten](talk-live.md) is ingesteld, kies je **Oefenen met je stem** om hardop te oefenen. De gesimuleerde gesprekspartner spreekt eerst en reageert op wat je zegt, maximaal 10 minuten lang. De uitspraken worden weergegeven als **Simulatie**. Er wordt niets bewaard in de chat van de to-do.

Kies na een antwoord **Feedback bekijken** voor één gemiste kans en een sterker antwoord, als de briefing daar genoeg informatie voor bevat. Oefenen gebruikt je model- en spraakinvoerinstellingen. De functie kan niets goedkeuren, berichten versturen, beloftes doen of The Machine iets leren. Sluit de oefening om hem weg te gooien. Gebruik de gewone chat voor wijzigingen die je wilt bewaren.

Eerdere meetings tellen mee als er bij beide een externe deelnemer aanwezig was, ongeacht de titel van de meeting en het e-mailadres dat die persoon heeft gebruikt. The Machine leest de notities die je Machine heeft: jouw notities, die van je meeting-app of notities die naar je zijn gemaild. Als die er niet zijn, leest hij het transcript of de notities in de agenda-afspraak. De nieuwste informatie weegt het zwaarst. Een punt dat later is afgehandeld, wordt niet meer als open weergegeven.

Ook notities en berichten uit [Geschiedenis](history.md) tellen mee. Zo weet een briefing ook van meetings van voordat je begon.

Een Werk-briefing leest geen persoonlijke notities en niets van de Machine van iemand anders. De tekst blijft bij jou: bij een overdracht gaat die nooit mee en je kunt hem niet ter controle versturen. Zonder notities worden die regels niet weergegeven.

De briefing gebruikt informatie die al op je Machine staat. Bij een eerste meeting met iemand van een bedrijf leest The Machine ook de homepage van de bedrijfswebsite.

The Machine zoekt ook kort op het web naar de naam en het bedrijf van de deelnemers. Hiervoor gebruikt hij de zoekprovider die je in OpenClaw hebt ingesteld, of anders je eigen ChatGPT- of Claude-login. Dat kost een klein deel van je abonnement. Als je een OpenAI API-sleutel of een ander model hebt ingesteld maar geen zoekprovider, wordt er niets opgezocht. Wil je alleen zoeken met je login uitschakelen, stel dan `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen de openbare naam, bedrijfsnaam en website van de deelnemers worden naar de zoekfunctie gestuurd, nooit je berichten. De gevonden informatie bevat een link en wordt 30 dagen hergebruikt. Bij ChatGPT kiest het model de link en wordt de informatie niet gecontroleerd. Open de link voordat je op de informatie vertrouwt. In de chat van de to-do staat **Zocht op het web**.

Zo kan een briefing al klaarstaan voordat je ook maar iets hebt uitgewisseld met iemand met wie je voor het eerst hebt afgesproken. Je ziet wat het bedrijf doet, wat dat voor jou betekent en, als dat bekend is, wie de persoon is. Als je alleen een voornaam hebt, bewaart The Machine alleen informatie uit de zoekresultaten als die naar één persoon verwijst. Als **Werkcontacten opzoeken** is uitgeschakeld (Instellingen, Beveiliging), wordt er niets opgezocht of doorzocht.

Een terugkerende meeting krijgt alleen een briefing als er sinds de vorige keer iets is gebeurd, zoals een bericht, notities of een belofte. De briefing vermeldt wat er nieuw is, niet wat er in de vorige briefing stond. Je krijgt de briefing zodra de vorige meeting is afgelopen, voor maximaal twee terugkerende meetings per dag.

Een meeting met alleen je eigen team krijgt alleen een briefing als er in eerdere notities uit dezelfde reeks (of met dezelfde titel, als iemand aan een van de meetings heeft deelgenomen) nog iets voor jou openstaat: een eigen open actiepunt, een vraag aan jou, een besluit dat nog genomen moet worden of een belofte die je hebt gedaan. Open actiepunten van collega’s leveren geen briefing op. The Machine zoekt je collega’s niet op. Als het lukt, krijg je de briefing op de ochtend van de meeting zelf.

Als er niets nuttigs te melden is, wordt er geen to-do aangemaakt. Persoonlijke en afgewezen meetings krijgen geen briefing. Als een meeting wordt verplaatst, blijft de to-do bestaan op het nieuwe tijdstip. Een afgewezen to-do komt niet terug. De to-do van een geannuleerde meeting wordt automatisch gesloten.

Als een update de inhoud van een briefing verandert, worden briefings van meetings die nog moeten plaatsvinden één keer opnieuw geschreven met de nieuwe informatie. De titel, bronnen en plek in je lijst blijven hetzelfde. Een briefing die je hebt gewijzigd, gesnoozed of gesloten blijft zoals die is. Dat geldt ook voor een briefing van een meeting die binnen enkele minuten begint.

De details van een meeting tonen de bijbehorende to-do onder **To-do**, één tik verwijderd van de chat.
