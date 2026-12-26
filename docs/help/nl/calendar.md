---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do’s met een deadline, gesnoozede to-do’s en beloftes.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 5e21b7b7c1096954
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda’s die je hebt gekoppeld,
- to-do’s met een deadline op die dag en gesnoozede to-do’s op de dag waarop ze terugkomen,
- check-ins over werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit je boekings- en ticketmails.

Een meeting die in twee agenda’s staat, zie je maar één keer. Een agenda die iemand met je heeft gedeeld, toont de afspraken van die persoon gedimd en met diens voornaam. Die afspraken leveren nooit een to-do op. Afspraken van een hele dag en afspraken die meerdere dagen duren, worden op elke dag waarop ze vallen als afspraken van een hele dag getoond. Een reis staat in Agenda op elke dag als eerste item, en in Week en Maand als één balk over alle reisdagen, bijvoorbeeld ‘Reis naar Lissabon’.

Een plan dat jullie samen hebben gemaakt, is één belofte, met ‘Met’ en de naam van die persoon. Een belofte over een meeting die die dag plaatsvindt, staat bij de meeting als die met dezelfde persoon is.

**Te laat** staat bovenaan. Bij een meeting met een open to-do zie je **Voorbereiding klaar**, **Wordt voorbereid** terwijl The Machine eraan werkt, of **To-do**. Een to-do die al gedaan lijkt, omdat je al hebt geantwoord of omdat de uitvoering aangeeft dat hij klaar is, wordt niet getoond als **Deadline**.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scroll omlaag voor latere dagen of omhoog (of kies **Eerdere dagen tonen**) voor eerdere dagen. Je kunt terug tot een week voordat je je agenda koppelde. Bovenaan staat vanaf welke dag de weergave begint. Zodra je [geschiedenis](history.md) is ingeladen, kun je ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie items per dag. Op een telefoon zie je stippen. Tik op een dag om de items te bekijken.

Met **Vandaag**, ‹ en › bovenaan ga je naar een andere week of maand. De gekozen weergave wordt op dat apparaat onthouden.

In het weekraster staan afspraken die op hetzelfde moment plaatsvinden naast elkaar, zodat ze leesbaar blijven. De rest wordt getoond als **+N**. Tik erop om die dag in de agenda te openen.

## Iets openen

Klik op een regel om de chat van de to-do, de belofte, de reis of het evenement, of de meeting te openen. Bij een meeting die je hier niet kunt wijzigen, zoals een meeting van iemand anders of een meeting met gasten, zie je de details: wanneer, waar en met wie. Mensen die je Graph kent en de organisaties en projecten waaraan de meeting is gekoppeld, zijn links naar hun pagina. Als een uitnodiging geen naam vermeldt, zie je de naam die je Graph voor die persoon heeft, of anders het e-mailadres.

Bij een meeting met een to-do opent de regel de meeting. Het label (**To-do**, **Voorbereiding klaar**) opent de to-do. Open op een telefoon de meeting en tik onder **To-do** op de to-do.

Met **Openen in Google Agenda** (of **Openen in Outlook**) in het menu **⋮** rechtsboven open je de meeting daar. Alleen kijken brengt niets in verandering.

Een vergaderruimte die voor een meeting is geboekt, staat onder de locatie, nooit als persoon of in je Graph.

Een link naar een meeting wordt getoond als de bijbehorende dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden die aan een uitnodiging in Google Calendar zijn toegevoegd, staan onder **Bestanden**. Elk bestand is een link naar de locatie ervan. Je Machine bewaart alleen de titel en de link, nooit het bestand.

## Reizen en evenementen

Wanneer een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, veerboot, huurauto, taxi of luchthavenparking in je mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor één reis komen samen op één reis, uit al je mailboxen: de trein naar de luchthaven, vluchten, auto, verblijf en de terugreis. Boekingen worden samengevoegd als hun datums elkaar overlappen of als de ene aansluit op de andere.

De reis wordt als één balk over alle reisdagen getoond. Open de reis om alle boekingen op volgorde te bekijken, met de tijden, het adres, de boekingscode en de stoel.

Tickets voor een concert, wedstrijd, festival of conferentie maken één evenement per evenement aan, met de locatie, boekingscode, stoel en het aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan hetzelfde evenement toegevoegd. Een evenement dat in je werkmailbox is geboekt, is Werk. Anders is het Persoonlijk. Tickets voor iets dat tijdens een reis plaatsvindt, worden aan de reis toegevoegd.

Voor een reis die nog moet plaatsvinden, laat je Machine zien wat er ontbreekt, bijvoorbeeld **Geen verblijf geboekt voor 2 nachten** of dat er niets is geboekt van de luchthaven naar je hotel. Die regels zijn gedimd en hebben het label **Geen boeking**. Bij een reis zonder verblijf wordt niets over overnachtingen getoond.

- Elke regel vermeldt van wie de boeking komt, bijvoorbeeld **Van Example Tickets**, en opent die mail.
- Als er vanuit de mail een to-do is gemaakt, bijvoorbeeld om de tickets te betalen, zie je die met **De to-do openen**.
- Een gewijzigde boeking werkt de bijbehorende regel bij. Een geannuleerde boeking verdwijnt. Als alle boekingen zijn geannuleerd, verdwijnt ook de reis of het evenement.
- Een boeking voor iemand anders, zoals een vlucht van een collega die naar je is doorgestuurd, komt niet bij je reizen te staan.

In de meeste bevestigingen staan de boekingsgegevens in een vorm die je Machine zonder AI kan lezen. Lukt dat niet, bijvoorbeeld bij een doorgestuurde mail of een kleine boekingssite, dan leest je [model](model.md) de mail op de achtergrond, een paar tegelijk. Als je bijna aan je gebruikslimiet zit, wacht het model even. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond gelezen zodra die geschiedenis is ingeladen.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** is de samenvatting: beslissingen en actiepunten. **Transcript** is woord voor woord wat er is gezegd. Het transcript is eerst ingeklapt en toont hoelang het duurt. Met **Tonen** open je het.

Als de gegevens niet laden, probeert de app dat ongeveer een halve minuut vanzelf opnieuw. Tik daarna op **Opnieuw proberen**.

Notities en transcript hebben allebei een eigen optie **Notities toevoegen** of **Transcript toevoegen**, **Bestand uploaden** voor een Markdown- of tekstbestand, **Bewerken** en **Verwijderen** (tik twee keer). Wat je aan het ene toevoegt, blijft daar staan. Bij een meeting die je kunt wijzigen, open je de notities met **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) of [Notion](notion.md) is gekoppeld, verschijnen de notities daarvan onder Notities en het transcript onder Transcript, met het label **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola**, **Van Fireflies** of **Van Notion**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide er zijn, worden beide getoond.

Notities kunnen ook worden toegevoegd aan de agenda-afspraak van de meeting zelf, nadat die is begonnen, of via een mail van Zoom of Gemini. Na afloop van de meeting maakt The Machine alleen to-do’s van duidelijke vervolgstappen. Als dezelfde notities op twee manieren binnenkomen, wordt er één to-do gemaakt, met de meeting als bron: ‘Bron: notities van’ de meeting.

Beloftes die tijdens een meeting voor jou zijn gemaakt, tellen ook mee als de notities door een teamgenoot zijn doorgestuurd. Twee dingen worden eerst gecontroleerd: iemand met wie je nooit eerder te maken had die zegt dat je akkoord bent gegaan met onbetaald werk, een lagere prijs of een betaling, en een verzoek om iets te sturen naar een adres dat je nooit eerder hebt gebruikt.

Wanneer de notities of het transcript van een meeting binnenkomen, schrijft The Machine vanzelf eigen notities, met het label **The Machine, met context**. Die verschijnen naast jouw notities en die van de app, en vervangen ze nooit.

De notities bevatten een korte samenvatting, beslissingen en actiepunten met de namen van de verantwoordelijken, in de taal van de meeting. Daarnaast bevatten ze een of twee onderdelen die bij het soort meeting passen, zoals bezwaren tijdens een verkoopgesprek. Om namen en rollen goed te krijgen, leest The Machine het transcript (of anders de notities van de app), wie er volgens je Graph was uitgenodigd, eerdere meetings met die personen en open beloftes.

Namen die in het transcript verkeerd zijn verstaan, worden geschreven zoals ze in je Graph staan. Als The Machine ergens niet zeker van is, vermeldt hij dat: ‘Dentrion (waarschijnlijk Deltrian)’. Sprekers zonder naam krijgen alleen een naam als duidelijk is wie ze zijn. Een functie of organisatie die tijdens de meeting wordt genoemd, verschijnt onder **Personen** en wordt aan je Graph toegevoegd.

**Gecontroleerd aan de hand van de presentatie** vermeldt cijfers, namen of feiten die tijdens de meeting zijn genoemd, maar anders in een gedeeld bestand staan. The Machine controleert bestanden die rond de meeting met de gasten zijn gemaild en je eigen relevante documenten uit [Docs](docs.md), [Notion](notion.md) of [Obsidian](obsidian.md). De gecontroleerde bestanden worden vermeld.

Dit gebeurt één keer per meeting, met je goedkopere achtergrondmodel en binnen je gebruikslimieten. Tijdens het schrijven staat bij de meeting **Notities schrijven…**. Als het niet lukt, kun je **Opnieuw proberen**.

Je kunt ze ook aan The Machine toevoegen. Vraag het in een to-do, bijvoorbeeld ‘voeg dit transcript toe aan de vergadering van vandaag’. Een transcript komt onder Transcript, een samenvatting onder Notities. Een meeting met notities of een transcript wordt in Agenda aangeduid met **Notities** of **Transcript**.

The Machine leest beide om de vervolgstappen voor de meeting te bepalen. Ze worden Werk of Persoonlijk, net als de meeting, en komen alleen bij je team terecht als de meeting daar ook bij hoort.

Een meeting wordt met deze details geopend, waar je hem ook vindt: op een tijdlijn, in een zoekresultaat van berichten of als bron van een to-do. Met **Originele uitnodiging** in het menu **⋮** rechtsboven zie je de uitnodiging zoals die is binnengekomen. Op een telefoon wordt die op een eigen scherm geopend. Met **Terug** linksboven of de terugknop van je telefoon ga je terug naar waar je was.

## Een afspraak toevoegen of wijzigen

Je eigen Google-agenda kun je hier wijzigen. Outlook-agenda’s en andere agenda’s zijn alleen zichtbaar. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon staat die onder **+** in de bovenbalk): kies de agenda, een titel en een tijd. Klik op een afspraak zonder gasten in die agenda om hem te wijzigen, of kies **Verwijderen** (tik twee keer).

Bij **Waar** worden locaties voorgesteld terwijl je typt: eerst locaties die je eerder hebt gebruikt en je organisaties, daarna adressen van [OpenStreetMap](https://www.openstreetmap.org), een gratis kaart. Alleen de woorden die je typt, worden verstuurd om ze op te zoeken. Kies een suggestie of houd je eigen tekst aan.

Met een zelf gehoste Machine kun je ook je eigen Photon-adreszoekfunctie kiezen of die uitschakelen: `place_search` in `config.json`.

Met **Uitnodigen** voeg je mensen uit je Graph of e-mailadressen toe. Dit kan alleen in je eigen agenda. Boven de knop zie je wie een uitnodiging krijgt. Op de knop staat om hoeveel personen het gaat: **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen pas wanneer je erop tikt. Zonder gasten krijgt niemand een uitnodiging of update.

Een to-do kan ook een wijziging voorstellen, zoals het toevoegen van een ophaalmoment. Je ziet precies wat er verandert. De wijziging wordt pas uitgevoerd als je **Toevoegen**, **Opslaan** of **Verwijderen** kiest.

Nog geen meetings? Als je geen agenda hebt gekoppeld, opent **Koppel je agenda** de Koppelingen. Koppel [Google Calendar](google-calendar.md), [Outlook Agenda](microsoft.md) of [een andere agenda](other-calendars.md).

## Conflicten met je andere agenda

Als een werkmeeting overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de nieuwste van de twee. The Machine kan een kort bericht opstellen om de meeting te verplaatsen of voorstellen om af te zeggen. Er wordt niets verstuurd voordat je dit goedkeurt.

Als een afspraak overlapt met meerdere andere afspraken, wordt er één to-do voor die afspraak gemaakt. Nieuwe overlappingen worden eraan toegevoegd zolang de to-do openstaat. Zodra de to-do is afgerond of afgewezen, komt die alleen terug als een meeting later wordt aangemaakt of gewijzigd.

Afspraken van een hele dag, afspraken waarbij je als vrij staat en voorlopige afspraken tellen nooit mee. Elk conflict wordt maar één keer gemeld. De werklocatie, focustijd en afwezigheid van Google tellen ook niet mee. Een eigen blok met andere meetings erin, zoals een kantoordag, telt evenmin mee. Alleen de meetings in dat blok kunnen conflicteren. Een blok zonder andere deelnemers en zonder meetings, zoals een vlucht, conflicteert wel met een afspraak waar anderen bij betrokken zijn.

Een Werk-to-do vermeldt alleen dat er een conflict is, zodat je team de persoonlijke afspraak nooit ziet. Alleen jij ziet waarmee die conflicteert: eerst de eerste twee afspraken, daarna het aantal overige. Een to-do waar je niets mee hebt gedaan, wordt vanzelf gesloten als het conflict betrekking heeft op een andere to-do of toch geen conflict blijkt te zijn.

## Klaar voor je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do: **Voorbereiden op** de meeting. Dat is een korte briefing:

- **Wie:** wie ze zijn volgens je Graph, met achtergrondinformatie als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat jullie hebben besproken, gevraagd en aangeboden, en hoe het ervoor staat. Na de meeting zijn die berichten de bronnen van de to-do.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat uit eerdere meetings met dezelfde mensen is gekomen. Elke regel verwijst naar de meeting of het bericht waar die vandaan komt.
- **Open beloftes:** wat jij of zij nog moeten doen, op basis van de beloftes op je Machine.
- **Open vragen:** wat nog geen antwoord heeft.
- **Beslissen of meenemen:** wat je moet afspreken of meenemen, en wat voor hen waarschijnlijk belangrijk is.

Als er later nieuwe berichten over de meeting binnenkomen, staat wat daarin wordt gezegd bovenaan onder **Sindsdien gewijzigd:**. De rest van de briefing blijft staan.

De briefing verschijnt op de ochtend van een werkdag: op de dag van de meeting als die ’s middags plaatsvindt, anders op de vorige werkdag. De briefing is bedoeld om te lezen. Kies **Gedaan** als je hem hebt gelezen. Een belofte of vraag waar je iets mee moet doen, krijgt een eigen to-do.

Stel in de chat van de meeting een vraag of voeg informatie toe die je al weet. The Machine geeft antwoord of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

**Oefen voor deze meeting** is een vroege preview en staat uit. Je kunt hem inschakelen met `meeting_practice` in de [configuratiehandleiding](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Als de functie is ingeschakeld, kun je bij een Werk-briefing met geschiedenis en iets om te bespreken **Oefen voor deze meeting** kiezen. Je kunt een doel toevoegen. Typ je antwoord of gebruik de microfoon, controleer de herkende tekst en tik op **Antwoorden**. Op basis van de briefing en je antwoorden stelt een simulatie maximaal drie vragen. De simulatie weet niet wat iemand denkt. Als er een lokale stem beschikbaar is, kan die de vragen hardop voorlezen nadat je de microfoon hebt gebruikt.

Voor een meeting waarover je net hebt gemaild, is er vaak al een to-do en wordt er dan geen briefing gemaakt. **Oefen voor deze meeting** staat dan op die to-do, totdat de meeting begint, en gebruikt de informatie uit de to-do en de bijbehorende berichten.

Als [Live praten](talk-live.md) is ingesteld, kies je **Oefenen met je stem** om hardop te oefenen. De gesimuleerde gesprekspartner begint en reageert op wat je zegt, maximaal 10 minuten lang. De uitspraken worden aangeduid met **Simulatie**. Als de simulatie stil blijft, laat The Machine dat binnen enkele seconden weten. Kies **Opnieuw proberen**. Wat je zegt, wordt niet bewaard in de chat van de to-do.

Kies na een antwoord **Feedback bekijken** voor één gemiste kans en een beter antwoord, als de briefing daarvoor voldoende informatie bevat. Oefenen gebruikt je model- en instellingen voor spraakinvoer. De functie kan niets goedkeuren of versturen, geen beloftes doen en The Machine niets leren. Kies **Opnieuw oefenen** voor een volgende ronde of sluit de oefening om die te verwijderen. Gebruik de gewone chat voor wijzigingen die je wilt bewaren.

Eerdere meetings tellen mee als er aan beide meetings iemand van buitenaf deelnam, ongeacht de naam van de meeting en het gebruikte e-mailadres. The Machine leest de notities die je Machine heeft: die van jou, van je meeting-app of uit een mail die je hebt gekregen, of anders het transcript of de notities in de agenda-afspraak. De nieuwste informatie weegt het zwaarst. Een punt dat later is afgehandeld, wordt niet als open getoond.

Notities en berichten uit [Geschiedenis](history.md) tellen ook mee, zodat een briefing informatie bevat over meetings van voordat je begon.

Een Werk-briefing leest geen persoonlijke notities en niets van de Machine van iemand anders. Je kunt de briefing op een gedeeld scherm bekijken. Daarom worden mails in je werkmailbox die alleen tot Persoonlijke to-do’s hebben geleid, ook weggelaten, bijvoorbeeld een vraag over feestfoto’s. De tekst blijft bij jou: bij een overdracht gaat die niet mee en je kunt hem niet laten beoordelen. Zonder notities worden die regels niet getoond.

De briefing gebruikt informatie die al op je Machine staat. Voor een eerste meeting met iemand bij een bedrijf leest The Machine ook de startpagina van de website van dat bedrijf.

The Machine zoekt ook kort op het web naar de naam en het bedrijf van die persoon. Daarvoor gebruikt The Machine je eigen ChatGPT- of Claude-login. Dit verbruikt een beetje van je abonnement. Als je een zoekprovider in OpenClaw hebt ingesteld, gebruikt The Machine die. Zonder zoekprovider wordt er niets opgezocht als je een OpenAI API-sleutel of een ander model gebruikt. Als je alleen de zoekfunctie via je login wilt uitschakelen, stel je `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen hun openbare naam, bedrijfsnaam en website worden gebruikt om te zoeken, nooit je berichten. De zoekresultaten bevatten een link en worden 30 dagen hergebruikt. Bij ChatGPT vermeldt het model de link, maar wordt die niet gecontroleerd. Open de link voordat je op de informatie vertrouwt. In de chat van de to-do staat **Zocht op het web**.

Zo kan een eerste meeting waarvoor je toestemming hebt gegeven al een briefing krijgen voordat jullie een woord hebben uitgewisseld: wat hun bedrijf doet, wat dat voor jou betekent en, als dat bekend is, wie ze zijn. Als alleen de voornaam bekend is, gebruikt The Machine zoekresultaten alleen als die naar één persoon verwijzen. Als **Werkcontacten opzoeken** is uitgeschakeld (Instellingen, Beveiliging), wordt er niets opgezocht of doorzocht.

Een terugkerende meeting krijgt alleen een briefing als er sinds de vorige keer iets is gebeurd: een bericht, notities of een belofte. De briefing vermeldt wat nieuw is, niet wat er in de vorige briefing stond. Je krijgt die zodra de vorige meeting is afgelopen, voor maximaal twee terugkerende meetings per dag.

Een meeting met alleen je eigen team krijgt alleen een briefing als eerdere notities uit dezelfde reeks (of met dezelfde titel en een van dezelfde deelnemers) nog iets voor jou openlaten: een eigen open actiepunt, een vraag aan jou, een beslissing die nog genomen moet worden of een belofte die je hebt gedaan. Actiepunten die alleen collega’s moeten uitvoeren, leveren geen briefing op. The Machine zoekt niets op over je collega’s. De briefing verschijnt waar mogelijk op de ochtend van de meeting.

Als er niets nuttigs te melden is, wordt er geen to-do gemaakt. Persoonlijke en afgewezen meetings krijgen geen briefing. Een meeting die wordt verplaatst, behoudt dezelfde to-do op het nieuwe tijdstip. Een afgewezen to-do komt niet terug. De to-do voor een geannuleerde meeting wordt vanzelf gesloten.

Als een update de inhoud van een briefing verandert, worden open briefings voor meetings die nog moeten plaatsvinden één keer opnieuw geschreven met de bijgewerkte informatie. De titel, bronnen en plek in de lijst blijven hetzelfde. Een briefing die je hebt gewijzigd, gesnoozed of gesloten, blijft zoals die is. Dat geldt ook voor een briefing voor een meeting die over een paar minuten begint.

De details van de meeting tonen de bijbehorende to-do onder **To-do**. Je opent die met één tik vanuit de chat.
