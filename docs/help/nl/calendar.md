---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do’s met een deadline, gesnoozede to-do’s en beloftes.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: a3896a015dc23327
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda’s die je hebt gekoppeld,
- to-do’s met een deadline op die dag en gesnoozede to-do’s op de dag dat ze terugkomen,
- updates over werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit je boekings- en ticketmails.

Een meeting die in twee agenda’s staat, zie je maar één keer. Een agenda die iemand met je heeft gedeeld, toont diens afspraken gedimd en met diens voornaam. Die leiden nooit tot een to-do. Afspraken die de hele dag duren of meerdere dagen beslaan, worden op elke dag als dagvullend getoond. In Agenda staat een reis bovenaan op elk van de reisdagen. In Week en Maand loopt er één balk over de reisdagen, bijvoorbeeld ‘Reis naar Lissabon’.

Een gezamenlijk gemaakt plan geldt als één belofte, met ‘Met’ en de naam van die persoon erbij. Een belofte over een meeting die die dag plaatsvindt met diezelfde persoon staat op de rij van die meeting.

**Te laat** staat bovenaan. Bij een meeting met een open to-do zie je **Voorbereiding klaar**, **Wordt voorbereid** of **To-do**. Een to-do die klaar lijkt, omdat je al hebt geantwoord of omdat de uitvoering heeft vastgesteld dat hij klaar is, wordt niet getoond als **Deadline**.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scrol omlaag voor latere dagen of omhoog, of kies **Eerdere dagen tonen**, voor eerdere dagen. De agenda gaat terug tot een week voordat je je agenda koppelde. Bovenaan staat vanaf welke dag. Zodra je [geschiedenis](history.md) is ingeladen, gaat de agenda ongeveer een jaar terug.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer zie je maximaal drie items per dag. Op een telefoon zie je stippen. Tik op een dag om de items te bekijken.

Met **Vandaag**, ‹ en › bovenaan ga je door de weken of maanden. De gekozen weergave wordt onthouden op dat apparaat.

In het weekraster staan afspraken die tegelijk plaatsvinden naast elkaar, zodat ze leesbaar blijven. De rest staat achter **+N**. Tik daarop om die dag in de agenda te openen.

## Iets openen

Klik op een rij om de chat van de to-do, de belofte, de reis of het evenement, of de meeting te openen. Een meeting die je hier niet kunt wijzigen, bijvoorbeeld een meeting van iemand anders of een meeting met gasten, toont de details: wanneer, waar en met wie. Iemand die je Graph kent, en de organisaties en projecten die bij de meeting horen, zijn links naar hun pagina. Als er in de uitnodiging geen naam staat, wordt de naam gebruikt die je Graph voor die persoon heeft. Anders wordt het e-mailadres getoond.

Met **Openen in Google Calendar** (of **Openen in Outlook**) in het menu **⋮** rechtsboven open je de meeting daar. Alleen kijken verandert niets.

Een vergaderruimte die voor een meeting is geboekt, staat bij de locatie. De ruimte verschijnt nooit als persoon of in je Graph.

Een meetinglink wordt getoond met de naam van de dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden die aan een Google Calendar-uitnodiging zijn toegevoegd, staan onder **Bestanden**. Elk bestand linkt naar de locatie ervan. Je Machine bewaart alleen de titel en de link, nooit het bestand zelf.

## Reizen en evenementen

Wanneer een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, veerboot, huurauto, taxi of luchthavenparking in je mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor dezelfde reis komen op één reis te staan, uit al je mailboxen: de trein naar de luchthaven, de vluchten, de auto, het verblijf en de terugreis. Boekingen worden samengevoegd als hun datums overlappen of als de ene aansluit op de andere.

De reis wordt als één balk over de reisdagen getoond. Open de reis om de boekingen op tijdsvolgorde te zien, met de tijden, het adres, de boekingscode en de stoel.

Tickets voor een concert, wedstrijd, festival of conferentie maken een evenement aan, één per evenement, met de locatie, boekingscode, stoel en het aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan hetzelfde evenement toegevoegd. Een evenement dat je via je werkmail hebt geboekt, is Werk. Anders is het Privé. Tickets voor iets dat tijdens een reis plaatsvindt, komen bij de reis te staan.

Voor een reis die nog moet plaatsvinden, laat je Machine zien wat er ontbreekt, bijvoorbeeld **Geen verblijf geboekt voor 2 nachten**, of dat er niets is geboekt van de luchthaven naar je hotel. Die regels zijn gedimd en hebben het label **Geen boeking**. Bij een reis zonder overnachtingen wordt niets over nachten vermeld.

- Bij elke regel staat van wie de boeking komt, bijvoorbeeld **Van Example Tickets**. Klik erop om de mail te openen.
- Als er vanuit de mail een to-do is gemaakt, bijvoorbeeld om de tickets te betalen, toont **De to-do openen** die to-do.
- Een gewijzigde boeking werkt de regel bij. Een geannuleerde boeking verdwijnt. Als alle boekingen zijn geannuleerd, verdwijnt ook de reis of het evenement.
- Een boeking voor iemand anders, zoals een vlucht van een collega die naar jou is doorgestuurd, komt niet bij je reizen te staan.

De meeste bevestigingen bevatten gegevens in een formaat dat je Machine zonder AI kan lezen. Als dat niet zo is, bijvoorbeeld bij een doorgestuurde mail of een kleine boekingssite, leest je [model](model.md) de mail op de achtergrond. Dat gebeurt met een paar mails tegelijk en pauzeert als je bijna aan je gebruikslimiet zit. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond gelezen zodra die geschiedenis is ingeladen.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** is de samenvatting: beslissingen en actiepunten. **Transcript** is wat er woord voor woord is gezegd. Het transcript is eerst ingeklapt en toont de duur. Met **Tonen** open je het.

Als de notities of het transcript niet laden, probeert de app het ongeveer een halve minuut lang vanzelf opnieuw. Tik daarna op **Opnieuw proberen**.

Voor elk deel heb je aparte opties: **Notities toevoegen** of **Transcript toevoegen**, **Bestand uploaden** voor een Markdown- of tekstbestand, **Bewerken** en **Verwijderen** (tik twee keer). Wat je aan het ene deel toevoegt, blijft daar staan. Bij een meeting die je kunt wijzigen, open je de notities via **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) of [Notion](notion.md) is gekoppeld, staan de notities daaruit onder Notities en het transcript onder Transcript. Ze zijn gemarkeerd als **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola**, **Van Fireflies** of **Van Notion**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide aanwezig zijn, worden ze allebei getoond.

Notities kunnen ook in de eigen agenda-afspraak van de meeting staan, nadat de meeting is begonnen zijn toegevoegd, of per mail van Zoom of Gemini binnenkomen. Na afloop van de meeting maakt The Machine er alleen to-do’s van als er duidelijke vervolgstappen zijn. Als dezelfde notities op twee manieren binnenkomen, wordt er één to-do gemaakt, met de meeting als bron: ‘Bron: notities van’ de meeting.

Beloftes die tijdens een meeting voor jou zijn gedaan, tellen ook mee als ze in notities staan die een teamgenoot doorstuurt. Twee dingen worden eerst gecontroleerd: als iemand met wie je nooit eerder contact had zegt dat je akkoord bent gegaan met gratis werk, een lagere prijs of een betaling, en als iemand vraagt om dingen naar een adres te sturen dat je nooit eerder hebt gebruikt.

Wanneer de notities of het transcript van een meeting binnenkomen, schrijft The Machine zelf notities, gemarkeerd als **The Machine, met context**. Ze staan naast jouw notities en die van de app, en vervangen die nooit.

De notities bevatten een korte samenvatting, beslissingen en actiepunten met de verantwoordelijke persoon, in de taal van de meeting. Ook staat er een of twee onderdelen in die passen bij het soort meeting, zoals bezwaren tijdens een verkoopgesprek. Om namen en rollen goed te krijgen, leest The Machine het transcript (of anders de notities van de app), wie er is uitgenodigd volgens je Graph, eerdere meetings met die personen en open beloftes.

Namen die verkeerd zijn verstaan in het transcript, worden geschreven zoals ze in je Graph staan. Als The Machine ergens niet zeker van is, zegt hij dat erbij: ‘Dentrion (waarschijnlijk Deltrian)’. Een spreker zonder naam krijgt alleen een naam als duidelijk is wie het is. Een functie of organisatie die tijdens de meeting wordt genoemd, staat onder **Personen** en wordt aan je Graph toegevoegd.

**Gecontroleerd aan de hand van de presentatie** toont cijfers, namen of feiten die tijdens de meeting zijn genoemd, maar anders staan in een gedeeld bestand. De controle gebeurt aan de hand van bestanden die rond de meeting met gasten zijn gemaild en je eigen relevante documenten uit [Docs](docs.md), [Notion](notion.md) of [Obsidian](obsidian.md). De gecontroleerde bestanden worden vermeld.

Dit gebeurt één keer per meeting, met je goedkopere achtergrondmodel en binnen je gebruikslimieten. Terwijl de notities worden geschreven, staat er **Notities schrijven…**. Als dat niet lukt, kun je op **Opnieuw proberen** tikken.

Je kunt de notities ook door The Machine laten toevoegen. Vraag het in een to-do, bijvoorbeeld: ‘voeg dit transcript toe aan de meeting van vandaag over de roadmap’. Een transcript komt onder Transcript te staan en een samenvatting onder Notities. Bij een meeting met notities of een transcript staat **Notities** of **Transcript** in de Agenda.

The Machine leest beide om vervolgstappen voor de meeting te vinden. Ze zijn Werk of Privé, net als de meeting, en worden alleen met je team gedeeld als de meeting dat ook wordt.

Je kunt de details van een meeting overal openen waar je die tegenkomt: op een tijdlijn, in zoekresultaten van berichten of als bron van een to-do. Met **Originele uitnodiging** in het menu **⋮** rechtsboven bekijk je de uitnodiging zoals die is binnengekomen. Op een telefoon wordt die op een eigen scherm geopend. Met **Terug** linksboven of de terugknop van je telefoon ga je terug naar waar je was.

## Een afspraak toevoegen of wijzigen

Je kunt je eigen Google-agenda hier wijzigen. Outlook en andere agenda’s zijn alleen te bekijken. Met **Nieuwe afspraak** voeg je een afspraak toe (op een telefoon staat deze optie onder **+** in de bovenbalk). Kies de agenda, een titel en een tijd. Klik op een afspraak zonder gasten in die agenda om die te wijzigen of te **Verwijderen** (tik twee keer).

Bij **Waar** worden locaties voorgesteld terwijl je typt: eerst locaties die je eerder hebt gebruikt en je organisaties, daarna adressen van [OpenStreetMap](https://www.openstreetmap.org), een gratis kaart. Alleen de woorden die je typt, worden verstuurd om ze op te zoeken. Kies een locatie of laat je eigen tekst staan.

Met **Uitnodigen** voeg je mensen uit je Graph of een e-mailadres toe. Deze optie is alleen beschikbaar in je eigen agenda. Boven de knop staat wie een uitnodiging krijgt. Op de knop staat het aantal: **Toevoegen en 2 uitnodigen**. Google verstuurt de uitnodigingen pas als je erop tikt. Zonder gasten krijgt niemand een uitnodiging of update.

Een to-do kan ook een wijziging voorstellen, zoals een ophaalmoment toevoegen. Je ziet precies wat er verandert. Pas met **Toevoegen**, **Opslaan** of **Verwijderen** voer je de wijziging door.

Nog geen meetings? Als je geen agenda hebt, opent **Koppel je agenda** de Koppelingen. Koppel [Google Agenda](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md).

## Botsingen met je andere agenda

Als een meeting op je werk overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de nieuwste van de twee. The Machine kan een kort bericht opstellen om de afspraak te verplaatsen, of voorstellen om die af te wijzen. Er wordt niets verstuurd totdat je het goedkeurt.

Eén evenement dat met meerdere afspraken overlapt, levert één to-do op over dat evenement. Een nieuwe overlap wordt aan die to-do toegevoegd zolang die openstaat. Zodra de to-do is afgerond of afgewezen, komt die alleen terug als er later een meeting wordt aangemaakt of gewijzigd.

Afspraken die de hele dag duren, als vrij zijn gemarkeerd of voorlopig zijn, tellen nooit mee. Elke botsing wordt één keer gemeld. De werklocatie, focustijd en afwezigheidsstatus van Google tellen ook niet mee. Een eigen blok met andere meetings, zoals een kantoordag, telt evenmin mee. Alleen de meetings in dat blok kunnen botsen. Een blok zonder andere deelnemers en zonder meetings, zoals een vlucht, kan wel botsen met een evenement waar anderen aan deelnemen.

Een Werk-to-do vermeldt alleen dat er een conflict is, zodat je team het persoonlijke evenement nooit ziet. Alleen jij ziet waarmee het botst: de eerste twee afspraken en daarna het aantal overige. Een to-do waar je niets mee hebt gedaan, wordt vanzelf gesloten als de botsing met een andere to-do is of toch geen botsing blijkt te zijn.

## Klaar voor je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do: **Voorbereiden op** de meeting. Dat is een korte briefing:

- **Wie:** wie ze zijn volgens je Graph, met achtergrondinformatie als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat relevant is voor de meeting.
- **Tot nu toe:** wat je hebt besproken, gevraagd en aangeboden, en wat de stand van zaken is. Na de meeting zijn die berichten de bronnen van de to-do.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat er uit eerdere meetings met dezelfde mensen is gekomen, met bij elke regel de meeting of het bericht waar die vandaan komt.
- **Open beloftes:** wat jij of zij nog moeten doen, op basis van de beloftes op je Machine.
- **Open vragen:** wat nog niet is beantwoord.
- **Beslissen of meenemen:** wat je moet bespreken of meenemen en wat voor hen waarschijnlijk belangrijk is.

De briefing verschijnt op de ochtend van een werkdag: op de dag van de meeting als die ’s middags plaatsvindt, anders op de werkdag ervoor. De briefing is bedoeld om te lezen: zodra je die hebt gelezen, staat er **Gedaan**. Een belofte of vraag waar je iets mee moet doen, krijgt een eigen to-do.

Stel vragen over de meeting in de chat, of voeg toe wat je weet. The Machine beantwoordt je vraag of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

Eerdere meetings tellen mee als er bij beide iemand van buiten aanwezig is, ongeacht de naam van de meeting of het e-mailadres dat die persoon heeft gebruikt. The Machine leest de notities die je Machine heeft: die van jou, die van je meetingapp of de notities die per mail zijn verstuurd. Als die er niet zijn, leest hij het transcript of de notities in de agenda-afspraak. De nieuwste notities wegen het zwaarst. Een punt dat later is afgehandeld, wordt niet als open getoond.

Notities en berichten uit [Geschiedenis](history.md) tellen ook mee, zodat de briefing informatie bevat over meetings van voordat je begon.

Een werkbriefing leest geen persoonlijke notities en niets van de Machine van iemand anders. De tekst blijft bij jou: een overdracht neemt die nooit mee en de briefing kan niet ter controle worden verstuurd. Zonder notities ontbreken die regels.

De briefing gebruikt wat al op je Machine staat. Voor een eerste meeting met iemand van een bedrijf leest The Machine ook de startpagina van de website van dat bedrijf.

The Machine zoekt ook kort op het web naar de naam en het bedrijf. Hij gebruikt de zoekprovider die je in OpenClaw hebt ingesteld. Als die er niet is, gebruikt hij je eigen ChatGPT- of Claude-login, wat een klein deel van dat abonnement verbruikt. Zonder OpenAI API-sleutel of andere modelprovider wordt er niets opgezocht. Wil je alleen zoeken met je login uitschakelen, stel dan `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen hun openbare naam, bedrijfsnaam en website worden gebruikt voor de zoekopdracht, nooit je berichten. De zoekresultaten bevatten een link en worden 30 dagen hergebruikt. In ChatGPT kiest het model de link en wordt niets gecontroleerd. Open de link voordat je vertrouwt op wat er staat. In de chat van de to-do staat **Zocht op het web**.

Zo kan er al een briefing klaarstaan voor een eerste meeting waarvoor je akkoord bent gegaan, voordat je ook maar één woord hebt uitgewisseld. De briefing vertelt wat hun bedrijf doet, wat dat voor jou betekent en, als dat bekend is, wie ze zijn. Als je alleen een voornaam hebt, gebruikt The Machine de zoekresultaten alleen als die naar één persoon verwijzen. Als **Werkcontacten opzoeken** uitstaat (Instellingen, Beveiliging), worden er geen contacten opgezocht en wordt er niets gezocht.

Een terugkerende meeting krijgt alleen een briefing als er sinds de vorige keer iets is gebeurd: een bericht, notities of een belofte. De briefing vermeldt wat er nieuw is, niet wat er in de vorige briefing stond. Je krijgt de briefing zodra de vorige meeting voorbij is, voor maximaal twee terugkerende meetings per dag.

Een meeting met alleen je eigen team krijgt alleen een briefing als eerdere notities van dezelfde reeks (of met dezelfde titel en een van dezelfde deelnemers) nog een punt voor jou bevatten: een open actiepunt van jou, een vraag aan jou, een beslissing die nog genomen moet worden of een belofte die je hebt gedaan. Actiepunten die alleen collega’s nog moeten doen, leveren geen briefing op. The Machine zoekt je collega’s niet op. Als het kan, verschijnt de briefing op de ochtend van de meeting zelf.

Als er niets nuttigs te melden is, komt er geen to-do. Persoonlijke meetings en meetings die je hebt afgewezen krijgen geen briefing. Als een meeting wordt verplaatst, blijft de to-do staan op de nieuwe tijd. Een afgewezen meeting komt niet terug. De to-do van een geannuleerde meeting wordt vanzelf gesloten.

Als een update de inhoud van een briefing verandert, worden open briefings voor meetings die nog moeten plaatsvinden één keer opnieuw geschreven. De titel, bronnen en plek in je lijst blijven hetzelfde. Een briefing die je hebt gewijzigd, gesnoozed of gesloten blijft zoals die is. Dat geldt ook voor een briefing van een meeting die over enkele minuten begint.

De details van een meeting tonen de to-do onder **To-do**. Je opent die met één tik vanuit de chat van de meeting.
