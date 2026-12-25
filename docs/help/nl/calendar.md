---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do’s met een deadline, gesnoozede to-do’s en beloftes.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 6d364ba0821a501c
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda’s die je hebt gekoppeld,
- to-do’s met een deadline op die dag en gesnoozede to-do’s op de dag dat ze terugkomen,
- check-ins over werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit boekings- en ticketmails.

Een meeting die in twee agenda’s staat, zie je maar één keer. Een agenda die iemand met je heeft gedeeld, toont de afspraken van die persoon gedimd en met diens voornaam. Die leiden nooit tot een to-do. Afspraken die de hele dag of meerdere dagen duren, worden voor elke dag waarop ze vallen als afspraken van de hele dag getoond. In Agenda staat een reis op elke dag als eerste. In Week en Maand staat er één balk over de dagen heen, bijvoorbeeld ‘Reis naar Lissabon’.

Een gezamenlijk gemaakt plan is één belofte, met ‘Met’ en de naam van de ander erbij. Een belofte over een meeting op die dag met diezelfde persoon staat op de rij van die meeting.

**Te laat** staat bovenaan. Bij een meeting met een open to-do zie je de status: **Voorbereiding klaar**, **Wordt voorbereid** terwijl The Machine eraan werkt, of **To-do**. Een to-do die klaar lijkt (je hebt al gereageerd of de uitvoering heeft vastgesteld dat hij klaar is), wordt niet getoond als **Deadline**.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scroll omlaag voor latere dagen of omhoog (of kies **Eerdere dagen tonen**) voor eerdere dagen. Je kunt terug tot een week vóór je je agenda hebt gekoppeld. Bovenaan staat vanaf welke dag de agenda loopt. Zodra je [geschiedenis](history.md) is ingeladen, kun je ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie items per dag. Op een telefoon zie je stippen. Tik op een dag om de lijst te openen.

Met **Vandaag**, ‹ en › bovenaan blader je door de weken of maanden. Je keuze wordt onthouden op dat apparaat.

In het weekraster staan afspraken die tegelijk plaatsvinden naast elkaar, zodat ze leesbaar blijven. De rest wordt weergegeven als **+N**. Tik daarop om die dag in de agenda te openen.

## Iets openen

Klik op een rij om de chat van de to-do, de belofte, de reis of het evenement, of de meeting te openen. Bij een meeting die je hier niet kunt wijzigen, bijvoorbeeld die van iemand anders of een meeting met gasten, zie je de details: wanneer, waar en met wie. Iemand die je Graph kent, en de organisaties en projecten waaraan de meeting is gekoppeld, linken naar hun eigen pagina. Als de uitnodiging geen naam vermeldt, wordt de persoon weergegeven met de naam die je Graph voor diegene heeft, of anders met het e-mailadres.

Bij een meeting met een to-do opent de rij de meeting. Het label (**To-do**, **Voorbereiding klaar**) opent de to-do. Open op een telefoon de meeting en tik op de to-do onder **To-do**.

Met **Openen in Google Calendar** (of **Openen in Outlook**) in het menu **⋮** rechtsboven open je de meeting daar. Alleen kijken brengt niets teweeg.

Een vergaderruimte die bij een meeting is geboekt, staat onder de locatie. De ruimte wordt nooit als persoon of in je Graph weergegeven.

Een meetinglink wordt weergegeven met de naam van de dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden die aan een Google Calendar-uitnodiging zijn toegevoegd, staan onder **Bestanden**. Elk bestand linkt naar de locatie ervan. Je Machine bewaart alleen de titel en de link, nooit het bestand zelf.

## Reizen en evenementen

Als een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, veerboot, huurauto, taxi of parkeerplaats bij een luchthaven in je mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor één reis komen bij elkaar op één reis, uit al je postvakken: de trein naar de luchthaven, de vluchten, de auto, het verblijf en de terugreis. Boekingen worden samengevoegd als hun dagen overlappen of als de ene aansluit op het einde van de andere.

De reis wordt weergegeven als één balk over de dagen heen. Open de reis om de boekingen op tijdsvolgorde te zien, met hun tijden, adres, boekingscode en stoel.

Tickets voor een concert, wedstrijd, festival of conferentie maken een evenement aan, één per evenement, met de locatie, boekingscode, stoel en het aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan hetzelfde evenement toegevoegd. Een evenement dat via je werkmail is geboekt, is Werk. Anders is het Privé. Tickets voor iets dat tijdens een reis plaatsvindt, worden aan de reis toegevoegd.

Bij een reis die nog moet plaatsvinden, laat je Machine zien wat er ontbreekt, bijvoorbeeld **Geen verblijf geboekt voor 2 nachten**, of dat er niets is geboekt van de luchthaven naar je hotel. Die regels zijn gedimd en hebben het label **Geen boeking**. Als er voor een reis helemaal geen verblijf is geboekt, wordt er niets over overnachtingen getoond.

- Op elke regel staat van wie de boeking komt, bijvoorbeeld **Van Example Tickets**. Klik erop om de mail te openen.
- Als er een to-do uit de mail is gekomen, bijvoorbeeld om de tickets te betalen, kun je die openen met **De to-do openen**.
- Een gewijzigde boeking werkt de regel bij. Een geannuleerde boeking verdwijnt. Als alle boekingen zijn geannuleerd, verdwijnt ook de reis of het evenement.
- Een boeking voor iemand anders, zoals de vlucht van een collega die naar jou is doorgestuurd, komt niet bij je reizen te staan.

In de meeste bevestigingen staan de gegevens in een formaat dat je Machine zonder AI kan lezen. Als dat niet zo is, bijvoorbeeld bij een doorgestuurde mail of een kleine boekingssite, leest je [model](model.md) de mail op de achtergrond, een paar tegelijk. Het wacht daarmee als je bijna aan je gebruikslimiet zit. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond gelezen zodra die geschiedenis is ingeladen.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** is de samenvatting, met beslissingen en actiepunten. **Transcript** is een woordelijke weergave van wat er is gezegd. Het transcript is eerst ingeklapt en toont hoelang het duurt. Kies **Tonen** om het te openen.

Als de gegevens niet laden, probeert de app het ongeveer een halve minuut vanzelf opnieuw. Tik daarna op **Opnieuw proberen**.

Voor notities en het transcript heb je aparte opties: **Notities toevoegen** of **Transcript toevoegen**, **Bestand uploaden** voor een Markdown- of tekstbestand, **Bewerken** en **Verwijderen** (tik twee keer). Wat je aan het ene toevoegt, blijft daar staan. Open bij een meeting die je kunt wijzigen de notities via **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) of [Notion](notion.md) is gekoppeld, verschijnen de notities daarvan onder Notities en het transcript onder Transcript. Ze krijgen het label **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola**, **Van Fireflies** of **Van Notion**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide beschikbaar zijn, worden ze allebei getoond.

Notities kunnen ook worden toegevoegd aan de agenda-afspraak van de meeting zelf, nadat die is begonnen, of via een mail van Zoom of Gemini. Na afloop van de meeting maakt The Machine alleen to-do’s van duidelijke vervolgstappen. Als dezelfde notities op twee manieren binnenkomen, wordt er maar één to-do gemaakt, met de meeting als bron: ‘Bron: notities van’ de meeting.

Beloftes die tijdens een meeting aan jou worden gedaan, tellen ook mee als ze in notities staan die een teamgenoot doorstuurt. Twee dingen worden eerst gecontroleerd: iemand met wie je nooit eerder contact had die zegt dat je gratis werk, een lagere prijs of een betaling hebt toegezegd, en een verzoek om iets te sturen naar een adres dat je nooit eerder hebt gebruikt.

Als de notities of het transcript van een meeting binnenkomen, schrijft The Machine zelf notities, met het label **The Machine, met context**. Die staan naast jouw notities en die van de app. Ze vervangen die nooit.

De notities bevatten een korte samenvatting, beslissingen en actiepunten met de naam van degene die ze uitvoert, in de taal van de meeting. Daarnaast staan er een of twee onderdelen in die passen bij het soort meeting, zoals bezwaren tijdens een verkoopgesprek. Om namen en functies goed te krijgen, leest The Machine het transcript (of anders de notities van de app), wie er volgens je Graph was uitgenodigd, eerdere meetings met die personen en open beloftes.

Namen die verkeerd zijn verstaan in het transcript, worden geschreven zoals ze in je Graph staan. Als The Machine twijfelt, zegt hij dat erbij: ‘Dentrion (waarschijnlijk Deltrian)’. Sprekers zonder naam krijgen alleen een naam als duidelijk is wie ze zijn. Een functie of organisatie die tijdens de meeting wordt genoemd, staat onder **Personen** en wordt aan je Graph toegevoegd.

Onder **Gecontroleerd aan de hand van de presentatie** staan cijfers, namen of feiten die tijdens de meeting zijn genoemd, maar afwijken van wat er in een gedeeld bestand staat. The Machine controleert bestanden die rond de meeting met de gasten zijn gemaild en je eigen documenten die erbij passen, uit [Docs](docs.md), [Notion](notion.md) of [Obsidian](obsidian.md). De gecontroleerde bestanden worden vermeld.

Dit gebeurt één keer per meeting, met je goedkopere achtergrondmodel en binnen je gebruikslimieten. Terwijl The Machine schrijft, staat er **Notities schrijven…** bij de meeting. Als het niet is gelukt, kun je **Opnieuw proberen** kiezen.

Je kunt de notities ook door The Machine laten toevoegen. Vraag ernaar in een to-do, bijvoorbeeld: ‘voeg dit transcript toe aan de bestuursmeeting van vandaag’. Een transcript komt onder Transcript te staan en een samenvatting onder Notities. Bij een meeting met notities of een transcript staat in Agenda **Notities** of **Transcript**.

The Machine leest beide om vervolgacties voor de meeting te vinden. Die zijn Werk of Privé, net als de meeting, en worden alleen met je team gedeeld als de meeting dat ook wordt.

Je kunt de meetingdetails overal openen waar je ze tegenkomt: op een tijdlijn, in een berichtzoekopdracht of als bron van een to-do. Met **Originele uitnodiging** in het menu **⋮** rechtsboven bekijk je de uitnodiging zoals die is binnengekomen. Op een telefoon opent die op een apart scherm. Tik linksboven op **Terug** of gebruik de terugknop van je telefoon om terug te gaan naar waar je was.

## Een afspraak toevoegen of wijzigen

Je kunt je eigen Google-agenda hier wijzigen. In Outlook en andere agenda’s kun je alleen kijken. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon vind je deze optie onder **+** in de bovenbalk). Kies de agenda, een titel en een tijd. Klik op een afspraak zonder gasten in die agenda om hem te wijzigen of kies **Verwijderen** (tik twee keer).

Bij **Waar** worden tijdens het typen locaties voorgesteld: eerst locaties die je eerder hebt gebruikt en je organisaties, daarna adressen van [OpenStreetMap](https://www.openstreetmap.org), een gratis kaart. Alleen de tekst die je typt, wordt verstuurd om locaties op te zoeken. Kies een voorstel of gebruik je eigen tekst.

Met een zelfgehoste Machine kun je ook je eigen Photon-adreszoekfunctie kiezen of die uitschakelen: `place_search` in `config.json`.

Met **Uitnodigen** voeg je mensen uit je Graph of een e-mailadres toe. Deze optie is alleen beschikbaar in je eigen agenda. Boven de knop staat wie een uitnodiging krijgt. Op de knop staat om hoeveel mensen het gaat: **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen pas als je erop tikt. Zonder gasten krijgt niemand een uitnodiging of update.

Een to-do kan ook voorstellen om iets te wijzigen, bijvoorbeeld een ophaalafspraak toe te voegen. Je ziet precies wat er verandert. Pas als je **Toevoegen**, **Opslaan** of **Verwijderen** kiest, wordt de wijziging uitgevoerd.

Nog geen meetings? Als je geen agenda hebt, opent **Koppel je agenda** de Koppelingen. Koppel [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md).

## Overlap met je andere agenda

Als een werkmeeting overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de nieuwste van de twee afspraken. The Machine kan een korte conceptmail opstellen om de afspraak te verplaatsen, of voorstellen om de uitnodiging af te wijzen. Er wordt niets verstuurd voordat je het goedkeurt.

Als een afspraak overlapt met meerdere andere afspraken, wordt er één to-do over die afspraak gemaakt. Een nieuwe overlap wordt eraan toegevoegd zolang de to-do open is. Zodra de to-do is afgerond of afgewezen, leidt alleen een meeting die later is gemaakt of gewijzigd opnieuw tot een to-do.

Afspraken die de hele dag duren, als vrij of voorlopig zijn gemarkeerd, tellen nooit mee. Elke overlap komt maar één keer aan bod. Ook de werklocatie, focustijd en afwezigheid in Google tellen niet mee. Een eigen agendablok met andere meetings erin, zoals een kantoordag, telt ook niet mee. Alleen de meetings in dat blok kunnen overlappen. Een blok zonder anderen en zonder meetings, zoals een vlucht, overlapt wel met een afspraak waarbij anderen betrokken zijn.

Een Werk-to-do vermeldt alleen dat er een conflict is, zodat je team de persoonlijke afspraak nooit ziet. Alleen jij ziet waarmee die botst: de eerste twee afspraken en daarna het aantal overige. Een to-do waar je niets mee hebt gedaan, wordt vanzelf gesloten als de overlap al in een andere to-do staat of toch geen overlap blijkt te zijn.

## Klaar voor je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do: **Voorbereiden op** de meeting. Dit is een korte briefing:

- **Wie:** wie de aanwezigen zijn volgens je Graph, aangevuld met informatie over hun achtergrond als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat jullie hebben besproken, gevraagd en aangeboden, en wat de stand van zaken is. Na de meeting zijn die berichten de bronnen van de to-do.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat uit eerdere meetings met dezelfde mensen is gekomen. Bij elke regel staat de meeting of het bericht waar die vandaan komt.
- **Open beloftes:** wat jij of de anderen nog moeten doen, op basis van de beloftes op je Machine.
- **Open vragen:** wat nog geen antwoord heeft.
- **Beslissen of meenemen:** wat je moet bespreken of meenemen, en wat waarschijnlijk belangrijk voor de anderen is.

De briefing verschijnt op een werkdag in de ochtend: op de dag van de meeting zelf als die in de namiddag plaatsvindt, anders op de werkdag ervoor. De briefing is bedoeld om te lezen. Kies **Gedaan** als je hem hebt gelezen. Een belofte of vraag waar actie op nodig is, krijgt een eigen to-do.

Stel vragen over de meeting in de chat of voeg informatie toe die je al weet. The Machine beantwoordt je vraag of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

**Oefen voor deze meeting** is een vroege preview die standaard uitstaat. Je kunt hem inschakelen met `meeting_practice` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Als de functie is ingeschakeld, kun je **Oefen voor deze meeting** kiezen wanneer een Werk-briefing eerdere informatie bevat en er iets te bespreken valt. Voeg eventueel een doel toe. Typ of gebruik de microfoon, controleer de tekst en tik op **Antwoorden**. Een simulatie stelt op basis van de briefing en je antwoorden maximaal drie vragen. De simulatie weet niet wat iemand ervan vindt. Als er een lokale stem beschikbaar is, kan die de vragen voorlezen nadat je de microfoon hebt gebruikt.

Als [Live praten](talk-live.md) is ingesteld, kun je **Oefenen met je stem** kiezen om hardop te oefenen. De gesimuleerde gesprekspartner begint en reageert op wat je zegt, maximaal 10 minuten lang. De uitspraken worden weergegeven als **Simulatie**. Wat je zegt, wordt niet bewaard in de chat van de to-do.

Kies **Feedback bekijken** na een antwoord voor één gemiste kans en een sterker antwoord, als de briefing daar genoeg informatie voor bevat. Oefenen maakt gebruik van je model en instellingen voor spraakinvoer. Je kunt er niets mee goedkeuren, berichten versturen, beloftes doen of The Machine iets leren. Sluit de oefening om hem te verwijderen. Gebruik de gewone chat voor wijzigingen die je wilt bewaren.

Eerdere meetings tellen mee als er bij beide een externe deelnemer aanwezig is, ongeacht de naam van de meeting of het gebruikte e-mailadres. The Machine leest de notities die je Machine heeft: die van jou, van je meetingapp of de notities die je via mail hebt gekregen. Als die er niet zijn, leest hij het transcript of de notities in de agenda-afspraak. De nieuwste notities wegen het zwaarst. Een punt dat later is afgehandeld, wordt niet als open getoond.

Notities en berichten uit [Geschiedenis](history.md) tellen ook mee. Zo bevat een briefing ook informatie over meetings van voordat je van start ging.

Een werkbriefing leest geen persoonlijke notities en niets van de Machine van iemand anders. De tekst blijft van jou. Een overdracht neemt hem niet mee en je kunt hem niet ter controle versturen. Als er geen notities zijn, worden die regels niet getoond.

De briefing gebruikt informatie die al op je Machine staat. Voor een eerste meeting met iemand bij een bedrijf leest The Machine ook de startpagina van de website van dat bedrijf.

The Machine zoekt ook kort op het web naar de naam en het bedrijf van de ander. Hiervoor gebruikt hij je eigen login voor ChatGPT of Claude, wat een klein deel van je abonnement gebruikt. Als je een zoekprovider hebt ingesteld in OpenClaw, gebruikt The Machine die. Zonder zoekprovider wordt er niets opgezocht als je een OpenAI API-sleutel of een ander model gebruikt. Als je alleen de zoekfunctie via je login wilt uitschakelen, stel je `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen de openbare naam, bedrijfsnaam en website van de ander worden naar de zoekfunctie gestuurd, nooit je berichten. De gevonden informatie wordt met een link weergegeven en 30 dagen hergebruikt. Bij ChatGPT noemt het model de link, maar wordt die niet gecontroleerd. Open de link voordat je op de informatie vertrouwt. In de chat van de to-do staat **Zocht op het web**.

Zo kan een eerste meeting waarvoor je akkoord hebt gegeven al een briefing krijgen voordat je ook maar iets hebt uitgewisseld: wat het bedrijf doet, wat dat voor jou betekent en, als dat bekend is, wie de ander is. Als alleen de voornaam bekend is, gebruikt The Machine de gevonden informatie alleen als die naar één persoon verwijst. Als **Werkcontacten opzoeken** uitstaat (Instellingen, Beveiliging), wordt er niets opgezocht of doorzocht.

Een terugkerende meeting krijgt alleen een briefing als er sinds de vorige keer iets is gebeurd: een bericht, notities of een belofte. De briefing beschrijft wat nieuw is, niet wat in de vorige briefing stond. Hij verschijnt zodra de vorige meeting is afgelopen, voor maximaal twee terugkerende meetings per dag.

Een meeting met alleen je eigen team krijgt alleen een briefing als er in eerdere notities uit dezelfde reeks (of met dezelfde titel, als een van de deelnemers ook aanwezig was) nog iets voor jou openstaat: een eigen actiepunt, een vraag aan jou, een beslissing die nog moet worden genomen of een belofte die je hebt gedaan. Actiepunten die alleen collega’s moeten uitvoeren, leiden niet tot een briefing. The Machine zoekt niets op over je collega’s. De briefing verschijnt indien mogelijk op de ochtend van de meeting zelf.

Als er niets nuttigs te melden is, komt er geen to-do. Privémeetings en afgewezen meetings krijgen er geen. Als een meeting wordt verplaatst, blijft de bijbehorende to-do bestaan en wordt de nieuwe tijd gebruikt. Een afgewezen to-do komt niet terug. De to-do van een geannuleerde meeting wordt vanzelf gesloten.

Als een update de inhoud van een briefing verandert, worden open briefings voor meetings die nog moeten plaatsvinden één keer opnieuw opgesteld. De titel, bronnen en plek in je lijst blijven hetzelfde. Een briefing die je hebt gewijzigd, gesnoozed of gesloten blijft zoals die is. Dat geldt ook voor briefings van meetings die binnen enkele minuten beginnen.

De details van de meeting tonen de bijbehorende to-do onder **To-do**. Tik erop om de chat te openen.
