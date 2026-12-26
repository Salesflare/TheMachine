---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do's met een deadline, gesnoozede to-do's en beloftes.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 7157c7ccb8e64e7f
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda's die je hebt gekoppeld,
- to-do's met een deadline op die dag en gesnoozede to-do's op de dag waarop ze terugkomen,
- check-ins over werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit je boekings- en ticketmails.

Een meeting in twee agenda's wordt één keer getoond. Een agenda die iemand met je heeft gedeeld, toont diens afspraken gedimd, met diens voornaam. Die leveren nooit een to-do op. Gebeurtenissen die de hele dag of meerdere dagen duren, worden voor elke dag waarop ze vallen als hele dag getoond. Een reis staat in Agenda op elk van de dagen bovenaan. In Week en Maand staat er één balk over die dagen, zoals 'Reis naar Lissabon'.

Een gezamenlijk gemaakt plan is één belofte, met 'Met' en de naam van de ander. Een belofte over een meeting op die dag met dezelfde persoon staat op de regel van die meeting.

**Te laat** staat bovenaan. Bij een meeting met een open to-do zie je die to-do: **Voorbereiding klaar**, **Wordt voorbereid** terwijl The Machine eraan werkt, of **To-do**. Een to-do die klaar lijkt (je hebt al gereageerd of uit de uitvoering bleek dat hij klaar was) wordt niet getoond als **Deadline**.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scroll omlaag voor latere dagen of omhoog (of kies **Eerdere dagen tonen**) voor eerdere dagen. Je kunt terug tot een week vóór je je agenda hebt gekoppeld. Bovenaan staat vanaf welke dag de agenda begint. Zodra je [geschiedenis](history.md) is ingeladen, kun je ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie items per dag. Op een telefoon zie je stippen. Tik op een dag om de afspraken te bekijken.

Met **Vandaag**, ‹ en › bovenaan blader je door weken of maanden. De weergave die je kiest, wordt onthouden op dat apparaat.

In het weekraster staan gebeurtenissen op hetzelfde tijdstip naast elkaar, zodat ze leesbaar blijven. De rest verschijnt als **+N**. Tik daarop om die dag in Agenda te openen.

## Iets openen

Klik op een regel om de chat van de to-do, de belofte, de reis of het evenement, of de meeting te openen. Bij een meeting die je hier niet kunt wijzigen, bijvoorbeeld die van iemand anders of een meeting met gasten, zie je de details: wanneer, waar en met wie. Iemand die je Graph kent, en de organisaties en projecten waar de meeting bij hoort, zijn links naar hun pagina. Als er in de uitnodiging geen naam staat, wordt de naam getoond die je Graph voor die persoon heeft, anders het e-mailadres.

Bij een meeting met een to-do opent de regel de meeting. Het label (**To-do**, **Voorbereiding klaar**) opent de to-do. Open op een telefoon de meeting en tik op de to-do onder **To-do**.

Met **Openen in Google Calendar** (of **Openen in Outlook**) in het menu **⋮** rechtsboven open je de meeting daar. Alleen kijken brengt niets in beweging.

Een vergaderruimte die voor een meeting is geboekt, staat onder de locatie, nooit als persoon of in je Graph.

Een meetinglink wordt getoond met de naam van de dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden die aan een Google Calendar-uitnodiging zijn toegevoegd, staan onder **Bestanden**. Elk bestand linkt naar de locatie ervan. Je Machine bewaart alleen de titel en de link, nooit het bestand.

## Reizen en evenementen

Wanneer een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, veerboot, huurauto, taxi of luchthavenparking in je mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor één reis komen samen op één reis, uit al je mailboxen: de trein naar de luchthaven, de vluchten, de auto, het verblijf en de terugreis. Boekingen worden samengevoegd als hun dagen elkaar overlappen of de ene aansluit op de andere.

De reis wordt als één balk over de dagen getoond. Open de reis om alle boekingen op tijdsvolgorde te zien, met de tijden, het adres, de boekingscode en de stoel.

Tickets voor een concert, wedstrijd, festival of conferentie maken een evenement aan, één per evenement, met de locatie, boekingscode, stoel en het aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan hetzelfde evenement toegevoegd. Een evenement dat via je werkmailbox is geboekt, is Werk. Anders is het Privé. Tickets voor iets tijdens een reis worden aan de reis toegevoegd.

Voor een reis die nog moet plaatsvinden, laat je Machine zien wat er ontbreekt, zoals **Geen verblijf geboekt voor 2 nachten**, of dat er niets is geboekt van de luchthaven naar je hotel. Die regels zijn gedimd en hebben het label **Geen boeking**. Bij een reis zonder verblijf staat niets over overnachtingen.

- Op elke regel staat van wie de boeking komt, zoals **Van Example Tickets**. Klik erop om de mail te openen.
- Als er een to-do uit de mail is gemaakt, bijvoorbeeld om de tickets te betalen, laat **De to-do openen** die zien.
- Een gewijzigde boeking werkt de regel bij. Een geannuleerde boeking verdwijnt. Als alle boekingen zijn geannuleerd, verdwijnt ook de reis of het evenement.
- Een boeking voor iemand anders, zoals een vlucht van een collega die naar je is doorgestuurd, komt niet bij je reizen te staan.

De meeste bevestigingen bevatten details in een indeling die je Machine zonder AI kan lezen. Bij een bevestiging die dat niet doet, bijvoorbeeld een doorgestuurde mail of een kleine boekingssite, leest je [model](model.md) de mail op de achtergrond, een paar tegelijk. Het wacht daarmee als je dicht bij je gebruikslimiet zit. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond gelezen zodra die geschiedenis is ingeladen.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** is de samenvatting: beslissingen en actiepunten. **Transcript** is woord voor woord wat er is gezegd. Het transcript is in eerste instantie ingeklapt en toont hoelang het duurt. Met **Tonen** open je het.

Als de gegevens niet laden, probeert de app het ongeveer een halve minuut automatisch opnieuw. Tik daarna op **Opnieuw proberen**.

Elk onderdeel heeft eigen knoppen voor **Notities toevoegen** of **Transcript toevoegen**, **Bestand uploaden** voor een Markdown- of tekstbestand, **Bewerken** en **Verwijderen** (tik twee keer). Wat je aan het ene onderdeel toevoegt, blijft daar staan. Bij een meeting die je kunt wijzigen, open je de notities via **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) of [Notion](notion.md) is gekoppeld, verschijnen de notities daarvan onder Notities en het transcript onder Transcript, met het label **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola**, **Van Fireflies** of **Van Notion**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide beschikbaar zijn, worden ze allebei getoond.

Notities kunnen ook worden toegevoegd aan de agenda-afspraak zelf, nadat de meeting is begonnen, of per mail van Zoom of Gemini binnenkomen. Na afloop van de meeting maakt The Machine er alleen to-do's van als het om duidelijke vervolgstappen gaat. Als dezelfde notities op twee manieren binnenkomen, wordt er één to-do gemaakt met de meeting als bron: 'Bron: notities van' de meeting.

Ook beloftes die tijdens een meeting aan jou worden gedaan, tellen mee. Dat geldt ook voor notities die een teamgenoot doorstuurt. Twee dingen worden eerst gecontroleerd: iemand met wie je nooit eerder te maken had, zegt dat je hebt ingestemd met gratis werk, een lagere prijs of een betaling; of iemand vraagt om dingen te sturen naar een adres dat je nooit hebt gebruikt.

Wanneer de notities of het transcript van een meeting binnenkomen, schrijft The Machine zelf notities, met het label **The Machine, met context**. Die verschijnen naast jouw notities en die van de app. Ze vervangen die nooit.

De notities bevatten een korte samenvatting, beslissingen en actiepunten met de verantwoordelijke persoon, in de taal van de meeting. Daarnaast staan er een of twee onderdelen in die bij het soort meeting passen, zoals bezwaren tijdens een verkoopgesprek. Om namen en rollen goed te krijgen, leest The Machine het transcript (of anders de notities van de app), wie er volgens je Graph is uitgenodigd, eerdere meetings met die personen en open beloftes.

Namen die in het transcript verkeerd zijn verstaan, worden geschreven zoals ze in je Graph staan. Als The Machine twijfelt, zegt hij dat erbij: 'Dentrion (waarschijnlijk Deltrian)'. Sprekers zonder naam krijgen alleen een naam als duidelijk is wie ze zijn. Een beroep of organisatie die tijdens de meeting wordt genoemd, staat onder **Personen** en wordt aan je Graph toegevoegd.

**Gecontroleerd aan de hand van de presentatie** bevat cijfers, namen of feiten die tijdens de meeting zijn genoemd, maar waarvoor een gedeeld bestand iets anders vermeldt. De controle omvat bestanden die rond de meeting met de gasten zijn gemaild en je eigen documenten die erbij passen, uit [Docs](docs.md), [Notion](notion.md) of [Obsidian](obsidian.md). De gecontroleerde bestanden worden vermeld.

Dit gebeurt één keer per meeting, met je goedkopere achtergrondmodel en binnen je gebruikslimieten. Tijdens het schrijven staat er **Notities schrijven…**. Als het niet lukt, verschijnt **Opnieuw proberen**.

Je kunt ze ook door The Machine laten toevoegen. Vraag het in een to-do, bijvoorbeeld: 'voeg dit transcript toe aan de meeting van vandaag over het bord'. Een transcript komt onder Transcript, een samenvatting onder Notities. Bij een meeting met notities of een transcript staat in Calendar **Notities** of **Transcript**.

The Machine leest beide om vervolgacties voor de meeting te bepalen. Die zijn Werk of Privé, net als de meeting, en worden alleen met je team gedeeld als de meeting dat ook wordt.

Een meeting opent met deze details, waar je hem ook vindt: op een tijdlijn, in een berichtzoekopdracht of als bron van een to-do. Met **Originele uitnodiging** in het menu **⋮** rechtsboven zie je de uitnodiging zoals die is binnengekomen. Op een telefoon wordt de uitnodiging op een eigen scherm geopend. Met **Terug** linksboven of de terugknop van je telefoon ga je terug naar waar je was.

## Een afspraak toevoegen of wijzigen

Je eigen Google-agenda kun je hier wijzigen. Outlook en andere agenda's zijn alleen zichtbaar. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon staat die onder **+** in de bovenbalk): kies de agenda, een titel en het tijdstip. Klik op een afspraak zonder gasten in die agenda om hem te wijzigen, of kies **Verwijderen** (tik twee keer).

Bij **Waar** verschijnen tijdens het typen suggesties: eerst plaatsen die je eerder hebt gebruikt en je organisaties, daarna adressen uit [OpenStreetMap](https://www.openstreetmap.org), een gratis kaart. Alleen de woorden die je typt, worden verstuurd om ze op te zoeken. Kies een suggestie of laat je eigen tekst staan.

Met een zelfgehoste Machine kun je ook je eigen Photon-adreszoekfunctie kiezen of die uitschakelen: `place_search` in `config.json`.

Met **Uitnodigen** voeg je mensen uit je Graph of een e-mailadres toe. Deze optie is alleen beschikbaar in je eigen agenda. Boven de knop staat wie een uitnodiging krijgt. Op de knop staat om hoeveel mensen het gaat: **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen pas wanneer je erop tikt. Zonder gasten wordt niemand uitgenodigd of bijgewerkt.

Een to-do kan ook een wijziging voorstellen, bijvoorbeeld om een ophaalafspraak toe te voegen. Je ziet precies wat er verandert. Pas als je **Toevoegen**, **Opslaan** of **Verwijderen** kiest, wordt de wijziging doorgevoerd.

Nog geen meetings? Als je geen agenda hebt, opent **Koppel je agenda** de Koppelingen. Koppel [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md).

## Conflicten met je andere agenda

Wanneer een werkmeeting overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de meeting of afspraak die het laatst is toegevoegd. Hij kan een kort bericht opstellen om die te verplaatsen, of voorstellen om af te zeggen. Er wordt niets verstuurd voordat je het goedkeurt.

Als een gebeurtenis met meerdere andere gebeurtenissen overlapt, wordt er één to-do over die gebeurtenis gemaakt. Een nieuwe overlap wordt eraan toegevoegd zolang de to-do openstaat. Zodra die is afgerond of afgewezen, komt hij alleen terug als er later een meeting wordt gemaakt of gewijzigd.

Gebeurtenissen die de hele dag duren, vrije momenten en voorlopige afspraken tellen nooit mee. Elk conflict wordt één keer gemeld. Ook Google's werklocatie, focustijd en afwezigheid tellen niet mee. Een blok dat je zelf hebt gemaakt en waarin andere meetings staan, zoals een kantoordag, telt ook niet mee. Alleen de meetings in dat blok kunnen een conflict opleveren. Een blok zonder andere personen of meetings, zoals een vlucht, kan wel conflicteren met een afspraak waar anderen bij betrokken zijn.

Een Werk-to-do vermeldt alleen dat er een conflict is, zodat je team de persoonlijke afspraak nooit ziet. Alleen jij ziet waarmee die botst: de eerste twee afspraken en daarna het aantal overige. Een to-do waar je niets mee hebt gedaan, wordt automatisch gesloten als de afspraak botst met een andere to-do of uiteindelijk geen conflict blijkt te zijn.

## Klaar voor je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do: **Voorbereiden op** de meeting. Dat is een korte briefing:

- **Wie:** wie ze zijn volgens je Graph, met informatie uit hun achtergrond als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat jullie hebben besproken, gevraagd en aangeboden, en wat de stand van zaken is. Na de meeting zijn die berichten de bronnen van de to-do.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat er uit eerdere meetings met dezelfde mensen is gekomen. Bij elke regel staat de meeting of het bericht waar die vandaan komt.
- **Open beloftes:** wat jij of de anderen nog moeten doen, volgens de beloftes op je Machine.
- **Open vragen:** wat nog niet is beantwoord.
- **Beslissen of meenemen:** wat je moet beslissen of meenemen en waar de anderen waarschijnlijk om geven.

De briefing verschijnt op de ochtend van een werkdag: op de dag van de meeting als die 's middags plaatsvindt, anders op de werkdag ervoor. De briefing is bedoeld om te lezen: kies **Gedaan** als je hem hebt gelezen. Een belofte of vraag erin waar je iets mee moet doen, krijgt een eigen to-do.

Stel in de chat van de meeting een vraag of voeg toe wat je weet. The Machine antwoordt of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

**Oefen voor deze meeting** is een vroege preview. Deze optie staat uit, tenzij `meeting_practice` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) hem inschakelt.

Als de optie is ingeschakeld en een Werk-briefing geschiedenis en iets om te bespreken bevat, kies je **Oefen voor deze meeting**. Je kunt een doel toevoegen. Typ of gebruik de microfoon, controleer de herkende tekst en tik op **Antwoord**. Een simulatie stelt op basis van de briefing en je antwoorden maximaal drie vragen. De simulatie weet niet wat iemand denkt. Als er een lokale stem beschikbaar is, kan die de vragen voorlezen nadat je de microfoon hebt gebruikt.

Een meeting waarover je net hebt gemaild, heeft vaak al een to-do en krijgt dan geen briefing. **Oefen voor deze meeting** staat dan op die to-do tot de meeting begint. De oefening gebruikt wat er in de to-do en de bijbehorende berichten staat.

Als [Live praten](talk-live.md) is ingesteld, kies je **Oefenen met je stem** om hardop te oefenen. De gesimuleerde gesprekspartner begint en reageert op wat je zegt, maximaal 10 minuten lang. De uitspraken worden getoond als **Simulatie**. Er wordt niets van wat je zegt bewaard in de chat van de to-do.

Kies na een antwoord **Feedback bekijken** voor één gemiste kans en een sterker antwoord, als de briefing daar genoeg informatie voor bevat. De oefening gebruikt je model en instellingen voor spraakinvoer. Hij kan niets goedkeuren, berichten versturen, beloftes doen of The Machine iets leren. Sluit de oefening om hem te verwijderen. Gebruik de gewone chat voor wijzigingen die je wilt bewaren.

Eerdere meetings tellen mee als er bij beide iemand van buiten je bedrijf aanwezig is, ongeacht de naam van de meeting en het adres dat die persoon gebruikte. The Machine leest de notities die op je Machine staan: die van jou, die van je meetingapp of notities die je per mail hebt gekregen. Als die er niet zijn, leest hij het transcript of de notities in de agenda-afspraak. De nieuwste notities tellen het zwaarst. Een punt dat later is afgehandeld, wordt niet als open getoond.

Notities en berichten uit [Geschiedenis](history.md) tellen ook mee, zodat een briefing weet van meetings van voordat je begon.

Een werkbriefing leest geen persoonlijke notities en niets van de Machine van iemand anders. De tekst blijft bij jou: bij een overdracht gaat hij niet mee en hij kan niet ter beoordeling worden verstuurd. Zonder notities ontbreken die regels.

De briefing gebruikt wat al op je Machine staat. Voor een eerste meeting met iemand van een bedrijf leest The Machine ook de homepage van de website van dat bedrijf.

The Machine zoekt ook kort op het web naar de naam en het bedrijf van die persoon. Daarvoor gebruikt hij je eigen login bij ChatGPT of Claude. Dat kost een beetje van je gebruik binnen dat abonnement. Als je een zoekprovider hebt ingesteld in OpenClaw, gebruikt The Machine die. Zonder provider wordt er niets opgezocht als je een OpenAI API-sleutel of een ander model gebruikt. Wil je alleen zoeken via de login uitschakelen, stel dan `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen de openbare naam, bedrijfsnaam en website van die persoon worden naar de zoekfunctie gestuurd, nooit je berichten. Wat de zoekfunctie vindt, wordt met een link getoond en 30 dagen hergebruikt. In ChatGPT vermeldt het model de link, maar wordt die niet gecontroleerd. Open de link voordat je op de informatie vertrouwt. In de chat van de to-do staat **Zocht op het web**.

Zo kan een eerste meeting waarmee je hebt ingestemd al een briefing krijgen voordat je iets hebt uitgewisseld: wat het bedrijf doet, wat dat voor jou betekent en, als het bekend is, wie de persoon is. Als alleen de voornaam bekend is, gebruikt The Machine de zoekresultaten alleen als die naar één persoon verwijzen. Als **Werkcontacten opzoeken** is uitgeschakeld (Instellingen, Beveiliging), wordt er niets opgezocht of gezocht.

Een terugkerende meeting krijgt alleen een briefing als er sinds de vorige keer iets is gebeurd: een bericht, notities of een belofte. De briefing vermeldt wat nieuw is, niet wat er in de vorige briefing stond. Hij verschijnt zodra de vorige meeting is afgelopen, voor maximaal twee terugkerende meetings per dag.

Een meeting met alleen je eigen team krijgt alleen een briefing als eerdere notities van dezelfde reeks (of van dezelfde titel, als er een teamlid bij was) nog een punt voor jou bevatten: een eigen open actie, een vraag aan jou, een beslissing die nog genomen moet worden of een belofte die je hebt gedaan. Open acties die alleen collega's nog moeten uitvoeren, leveren geen briefing op. The Machine zoekt je collega's niet op. De briefing verschijnt waar mogelijk op de ochtend van de meeting zelf.

Als er niets nuttigs te melden is, komt er geen to-do. Persoonlijke en afgewezen meetings krijgen geen briefing. Als een meeting wordt verplaatst, blijft de to-do behouden op het nieuwe tijdstip. Een afgewezen meeting komt niet terug. De to-do van een geannuleerde meeting wordt automatisch gesloten.

Als een update de inhoud van een briefing verandert, worden open briefings voor meetings die nog moeten plaatsvinden één keer opnieuw opgesteld in de nieuwe vorm. De titel, bronnen en plek in je lijst blijven hetzelfde. Een briefing die je hebt gewijzigd, gesnoozed of gesloten, blijft zoals die is. Dat geldt ook voor een briefing van een meeting die binnen enkele minuten begint.

De details van de meeting tonen de bijbehorende to-do onder **To-do**. Je opent die met één tik vanuit de chat.
