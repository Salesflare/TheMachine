---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do’s met een deadline, gesnoozede to-do’s en beloftes.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: a4eab43b6e90404d
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda’s die je hebt gekoppeld,
- to-do’s met die dag als deadline en gesnoozede to-do’s op de dag waarop ze terugkomen,
- check-ins over werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit boekings- en ticketmails.

Een meeting in twee agenda’s wordt maar één keer getoond. Een agenda die iemand met je heeft gedeeld, toont diens afspraken gedimd en met diens voornaam. Die afspraken leiden nooit tot een to-do. Afspraken die de hele dag of meerdere dagen duren, worden op elke dag waarop ze vallen als afspraken voor de hele dag getoond. Een reis staat in Agenda op elke dag als eerste. In Week en Maand loopt er één balk over de dagen, bijvoorbeeld ‘Reis naar Lissabon’.

Een gezamenlijk opgesteld plan is één belofte, met ‘Met’ en de naam van de ander erbij. Een belofte over een meeting die dag met dezelfde persoon staat bij die meeting.

**Te laat** staat bovenaan. Bij een meeting met een open to-do zie je die to-do: **Voorbereiding klaar**, **Wordt voorbereid** of **To-do**. Een to-do die afgerond lijkt, omdat je al hebt geantwoord of omdat de uitvoering hem als afgerond heeft gevonden, wordt niet getoond als **Deadline**.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scrol omlaag voor latere dagen of omhoog (of tik op **Eerdere dagen tonen**) voor eerdere dagen. Je kunt terug tot een week voordat je je agenda koppelde. Bovenaan staat vanaf welke dag. Zodra je [geschiedenis](history.md) is ingelezen, kun je ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie items per dag. Op een telefoon zie je stippen. Tik op een dag om de items te bekijken.

Met **Vandaag**, ‹ en › bovenaan blader je door weken of maanden. De weergave die je kiest, wordt op dat apparaat onthouden.

In het weekraster staan afspraken op hetzelfde tijdstip naast elkaar, zodat ze leesbaar blijven. De rest wordt weergegeven als **+N**. Tik daarop om die dag in de agenda te openen.

## Iets openen

Klik op een rij om de chat van de to-do, de belofte, de reis of het evenement, of de meeting te openen. Bij een meeting die je hier niet kunt wijzigen, bijvoorbeeld die van iemand anders of een meeting met gasten, zie je de details: wanneer, waar en wie. Iemand die je Graph kent, en de organisaties en projecten waaraan de meeting is gekoppeld, zijn links naar hun pagina. Met **Openen in Google Calendar** (of **Openen in Outlook**) eronder open je de meeting daar. Alleen kijken verandert niets.

Een vergaderruimte die bij een meeting is geboekt, staat onder de locatie, nooit als persoon of in je Graph.

Een link naar een meeting wordt weergegeven met de naam van de dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden die aan een Google Calendar-uitnodiging zijn toegevoegd, staan onder **Bestanden**. Elk bestand linkt naar de locatie ervan. Je Machine bewaart alleen de titel en de link, nooit het bestand zelf.

## Reizen en evenementen

Wanneer een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, veerboot, huurauto, taxi of luchthavenparking in je mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor één reis komen samen op één reis, uit al je mailboxen: de trein naar het vliegveld, de vluchten, de auto, het verblijf en de terugreis. Boekingen worden samengevoegd als de dagen elkaar overlappen of als de ene aansluit op het einde van de andere.

De reis wordt als één balk over de dagen weergegeven. Open de reis om alle boekingen op tijdsvolgorde te bekijken, met de tijden, het adres, de boekingscode en de zitplaats.

Tickets voor een concert, wedstrijd, festival of conferentie maken één evenement per gebeurtenis aan, met de locatie, boekingscode, zitplaats en het aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan hetzelfde evenement toegevoegd. Een evenement dat via je werkmailbox is geboekt, is Werk. Anders is het Privé. Tickets voor iets tijdens een reis worden aan de reis toegevoegd.

Bij een reis die nog moet plaatsvinden, laat je Machine zien wat er ontbreekt, bijvoorbeeld **Geen verblijf geboekt voor 2 nachten**, of dat er niets is geboekt van het vliegveld naar je hotel. Deze regels zijn gedimd en hebben het label **Geen boeking**. Als er helemaal geen verblijf is geboekt, zegt de reis niets over overnachtingen.

- Elke regel vermeldt van wie de boeking komt, bijvoorbeeld **Van Example Tickets**, en opent die mail.
- Als er een to-do uit de mail is gemaakt, bijvoorbeeld om de tickets te betalen, zie je die met **De to-do openen**.
- Een gewijzigde boeking werkt de bijbehorende regel bij. Een geannuleerde boeking wordt verwijderd. Als alle boekingen zijn geannuleerd, wordt ook de reis of het evenement verwijderd.
- Een boeking voor iemand anders, zoals een vlucht van een collega die naar jou is doorgestuurd, wordt niet aan je reizen toegevoegd.

De meeste bevestigingen bevatten details in een formaat dat je Machine zonder AI kan lezen. Voor bevestigingen die dat niet doen, zoals een doorgestuurde mail of een kleine boekingssite, leest je [model](model.md) de mail op de achtergrond, een paar tegelijk. Als je bijna aan je gebruikslimiet zit, wacht het model. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond gelezen zodra die geschiedenis is ingelezen.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** zijn de samenvatting: beslissingen en actiepunten. **Transcript** is wat er woord voor woord is gezegd. Het transcript is eerst ingeklapt en toont hoe lang het duurt. Met **Tonen** open je het.

Als de gegevens niet laden, probeert de app het ongeveer een halve minuut lang vanzelf opnieuw. Tik daarna op **Opnieuw proberen**.

Je kunt voor elk onderdeel apart **Notities toevoegen** of **Transcript toevoegen**, een Markdown- of tekstbestand **Bestand uploaden**, **Bewerken** of **Verwijderen** (tik twee keer). Wat je bij het ene onderdeel toevoegt, blijft daar staan. Bij een meeting die je kunt wijzigen, open je de notities met **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) of [Notion](notion.md) is gekoppeld, verschijnen de notities daarvan bij Notities en het transcript bij Transcript. Ze hebben het label **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola** of **Van Notion**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide aanwezig zijn, worden ze allebei getoond.

Notities kunnen ook worden toegevoegd aan de agenda-afspraak van de meeting zelf, nadat die is gestart, of per mail van Zoom of Gemini binnenkomen. Na afloop van de meeting maakt The Machine alleen to-do’s van duidelijke vervolgstappen. Als dezelfde notities op twee manieren binnenkomen, maken ze samen één to-do. De meeting is dan de bron: ‘Bron: notities van’ de meeting.

Bij een meeting met een transcript maar zonder notities staat **Notities maken**. The Machine maakt notities op basis van het transcript: een korte samenvatting, beslissingen en actiepunten, met erbij wie ze uitvoert, in de taal van de meeting.

De melding **Notities schrijven…** verschijnt. The Machine gaat verder als je de meeting sluit. Bij een lange meeting duurt dit een paar minuten en wordt je eigen model gebruikt. De notities vermelden **Geschreven door The Machine** en vervangen nooit notities die je zelf hebt toegevoegd.

Je kunt The Machine ook vragen om ze toe te voegen. Vraag het in een to-do, bijvoorbeeld: ‘voeg dit transcript toe aan de teammeeting van vandaag’. Een transcript komt bij Transcript, een samenvatting bij Notities. Bij een meeting met notities of een transcript staat **Notities** of **Transcript** in de Agenda.

The Machine leest beide om de vervolgacties van de meeting te bepalen. Die zijn Werk of Privé, net als de meeting, en worden alleen met je team gedeeld als de meeting dat ook wordt.

Je kunt de meetingdetails overal openen waar je de meeting tegenkomt: op een tijdlijn, in een berichtzoekopdracht of als bron van een to-do. Met **Originele uitnodiging** onderaan bekijk je de uitnodiging zoals die is binnengekomen.

## Een afspraak toevoegen of wijzigen

Je kunt je eigen Google-agenda hier wijzigen. Outlook en andere agenda’s zijn alleen-lezen. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon staat die optie onder **+** in de bovenbalk): kies de agenda, een titel en een tijd. Klik op een afspraak zonder gasten in die agenda om hem te wijzigen of **Verwijderen** (tik twee keer).

**Waar** stelt locaties voor terwijl je typt: eerst locaties die je eerder hebt gebruikt en je organisaties, daarna adressen van [OpenStreetMap](https://www.openstreetmap.org), een gratis kaart. Alleen de woorden die je typt, worden verstuurd om ze op te zoeken. Kies een suggestie of houd je eigen tekst.

Met **Uitnodigen** voeg je mensen uit je Graph toe, of een e-mailadres. Deze optie staat alleen in je eigen agenda. Boven de knop zie je wie een uitnodiging krijgt. Op de knop staat ook hoeveel mensen dat zijn: **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen pas wanneer je erop tikt. Zonder gasten wordt niemand uitgenodigd en krijgt niemand een update.

Een to-do kan ook een wijziging voorstellen, zoals een ophaalmoment dat je kunt toevoegen. Je ziet precies wat er verandert. Alleen met **Toevoegen**, **Opslaan** of **Verwijderen** voer je de wijziging door.

Nog geen meetings? Als je geen agenda hebt, opent **Koppel je agenda** Koppelingen. Daar kun je [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md) koppelen.

## Conflicten met je andere agenda

Als een werkmeeting overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de nieuwste van de twee. The Machine kan een kort bericht opstellen om de meeting te verplaatsen of voorstellen om die af te wijzen. Er wordt niets verstuurd voordat je het goedkeurt.

Als een afspraak met meerdere andere afspraken overlapt, komt er één to-do over die afspraak. Een nieuwe overlap wordt eraan toegevoegd zolang de to-do openstaat. Zodra de to-do is afgerond of afgewezen, komt die alleen terug als er later een meeting wordt aangemaakt of gewijzigd.

Afspraken voor de hele dag, afspraken waarbij je als vrij staat en voorlopige afspraken tellen niet mee. Elk conflict wordt één keer gemeld. De werklocatie, focustijd en afwezigheidsmelding van Google tellen ook niet mee. Hetzelfde geldt voor een blok dat je zelf hebt aangemaakt en waarin andere meetings staan, zoals een kantoordag. Alleen de meetings in dat blok kunnen conflicteren. Een blok zonder andere deelnemers en zonder meetings, zoals een vlucht, conflicteert wel met een afspraak waarbij anderen betrokken zijn.

Een Werk-to-do vermeldt alleen dat er een conflict is. Je team ziet de persoonlijke afspraak dus nooit. Alleen jij ziet waarmee die conflicteert: de eerste twee afspraken en daarna hoeveel er nog meer zijn. Een to-do waar je niets mee hebt gedaan, wordt vanzelf gesloten als het conflict op een andere to-do staat of toch geen conflict blijkt te zijn.

## Klaar voor je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do aan: **Voorbereiden op** de meeting. Dat is een korte briefing:

- **Wie:** wie ze zijn volgens je Graph, met informatie over hun achtergrond als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat je hebt besproken, gevraagd en aangeboden, en wat de stand van zaken is. Na de meeting zijn die berichten de bronnen van de to-do.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat er uit eerdere meetings met dezelfde mensen is gekomen, met bij elke regel de meeting of het bericht waar die vandaan komt.
- **Openstaande beloftes:** wat jij of de ander nog moet doen, op basis van de beloftes op je Machine.
- **Open vragen:** wat nog niet is beantwoord.
- **Beslissen of meenemen:** wat je moet bespreken of meenemen, en wat voor de ander waarschijnlijk belangrijk is.

De briefing verschijnt op een werkdag in de ochtend: op de dag van de meeting zelf als die in de namiddag plaatsvindt, anders op de werkdag ervoor. De briefing is bedoeld om te lezen. Zodra je die hebt gelezen, staat er **Gedaan**. Een belofte of vraag waar actie op nodig is, krijgt een eigen to-do.

Stel vragen over de meeting in de chat of voeg zelf informatie toe. The Machine antwoordt of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

Eerdere meetings tellen mee als er bij beide iemand van buiten je bedrijf aanwezig was, ongeacht de naam van de meeting en het e-mailadres dat die persoon gebruikte. The Machine leest de notities die je Machine heeft: jouw notities, die van je meetingapp of notities die per mail zijn verstuurd. Als die er niet zijn, leest The Machine het transcript of de notities in de agenda-afspraak. De nieuwste informatie weegt het zwaarst. Een punt dat later is afgehandeld, wordt niet als openstaand getoond.

Ook notities en berichten uit [Geschiedenis](history.md) tellen mee. Zo bevat een briefing ook informatie over meetings van voordat je begon.

Een briefing over werk leest geen persoonlijke notities en niets van de Machine van iemand anders. De tekst blijft bij jou. Bij een overdracht gaat die nooit mee en je kunt de briefing niet laten controleren. Zonder notities worden die regels niet getoond.

De briefing gebruikt informatie die al op je Machine staat. Voor een eerste meeting met iemand bij een bedrijf leest The Machine ook de startpagina van de website van dat bedrijf.

The Machine zoekt ook kort op het web naar de naam en het bedrijf van de persoon. The Machine gebruikt de zoekprovider die je in OpenClaw hebt ingesteld. Anders gebruikt The Machine je eigen ChatGPT- of Claude-login, wat een klein deel van je abonnement verbruikt. Zonder provider en zonder OpenAI API-sleutel of een ander model wordt er niets opgezocht. Als je alleen zoeken met je login wilt uitschakelen, stel je `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen de openbare naam, bedrijfsnaam en website van de persoon worden naar de zoekfunctie gestuurd, nooit je berichten. De gevonden informatie bevat een link en wordt 30 dagen hergebruikt. In ChatGPT kiest het model de link en wordt die niet gecontroleerd. Open de link voordat je vertrouwt op de informatie. In de chat van de to-do staat **Zocht op het web**.

Zo kan een briefing al klaarstaan voor een eerste meeting waarvoor je hebt toegezegd, nog voordat je een woord hebt uitgewisseld. Je ziet wat het bedrijf doet, wat dat voor jou betekent en, als het bekend is, wie de persoon is. Als alleen de voornaam bekend is, gebruikt The Machine de zoekresultaten alleen als die naar één persoon verwijzen. Als **Werkcontacten opzoeken** is uitgeschakeld (Instellingen, Beveiliging), wordt er niets opgezocht of doorzocht.

Een terugkerende meeting krijgt alleen een briefing als er sinds de vorige meeting iets is gebeurd, zoals een bericht, notities of een belofte. De briefing vermeldt wat er nieuw is, niet wat er in de vorige briefing stond. Die verschijnt zodra de vorige meeting is afgelopen, en voor maximaal twee terugkerende meetings per dag.

Een meeting met alleen je eigen team krijgt alleen een briefing als er in eerdere notities uit dezelfde reeks (of met dezelfde titel en minstens één dezelfde deelnemer) iets voor jou openstaat: een actiepunt voor jou, een vraag aan jou, een beslissing die nog moet worden genomen of een belofte die jij hebt gedaan. Actiepunten die alleen collega’s moeten uitvoeren, leiden niet tot een briefing. The Machine zoekt niets over je collega’s op. Als het kan, verschijnt de briefing op de ochtend van de meeting zelf.

Als er niets nuttigs te melden is, wordt er geen to-do aangemaakt. Voor persoonlijke en afgewezen meetings verschijnt er geen briefing. Als een meeting wordt verplaatst, blijft de to-do bestaan en wordt de tijd aangepast. Een afgewezen to-do komt niet terug. De to-do van een geannuleerde meeting wordt vanzelf gesloten.

Als een update de inhoud van een briefing verandert, worden open briefings voor meetings die nog moeten plaatsvinden één keer opnieuw opgesteld. De nieuwe briefing behoudt dezelfde titel en bronnen en blijft op dezelfde plek in je lijst staan. Een briefing die je hebt gewijzigd, gesnoozed of gesloten, blijft ongewijzigd. Dat geldt ook voor een briefing van een meeting die binnen een paar minuten begint.

De details van de meeting tonen de bijbehorende to-do onder **To-do**, zodat je die met één tik vanuit de chat kunt openen.
