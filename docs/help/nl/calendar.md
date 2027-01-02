---
title: Agenda
area: calendar
summary: De komende week op één plek: meetings, to-do’s met een deadline, gesnoozede to-do’s en beloftes.
covers: tab:calendar
code: dashboard.html, dashboard/todos-trips.js, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py, machine/app/plan_todos.py, machine/app/plan_later.py, dashboard/todos-cal-edit.js, dashboard/calendar-conversations.js, machine/meetings/conversations.py
order: 1
translated: e84b8d21f2bf83d6
---
## Wat je ziet

Je dagen vanaf vandaag, met:

- meetings uit de agenda’s die je hebt gekoppeld,
- to-do’s met een deadline op die dag en gesnoozede to-do’s op de dag waarop ze terugkomen,
- check-ins over werk dat je hebt overgedragen,
- beloftes met een datum,
- [reizen en evenementen](calendar.md#trips-and-events) uit boekingen en ticketmails.

Een meeting die in twee agenda’s staat, wordt één keer getoond. Een agenda die iemand met je heeft gedeeld, toont diens afspraken gedimd en met diens voornaam. Daaruit ontstaan nooit to-do’s. Afspraken die de hele dag duren of meerdere dagen beslaan, worden op elke dag waarop ze vallen als afspraken voor de hele dag getoond. Een reis staat in Agenda bovenaan op elke dag van de reis. In Week en Maand wordt de reis weergegeven als één balk over die dagen, bijvoorbeeld ‘Reis naar Lissabon’.

Een gezamenlijk gemaakt plan is één belofte, met ‘Met’ en de naam van de ander erbij. Een belofte over een meeting die die dag plaatsvindt met dezelfde persoon, staat op de regel van die meeting.

**Te laat** staat bovenaan. Bij een meeting met een open to-do staat **Voorbereiding klaar**, **Wordt voorbereid** terwijl The Machine eraan werkt, of **To-do**. Een to-do die als afgerond lijkt, bijvoorbeeld omdat je al hebt geantwoord of omdat de uitvoering ervan aangeeft dat hij klaar is, wordt niet getoond als **Deadline**.

## Agenda, week of maand

- **Agenda** toont elke dag apart. Scroll omlaag voor latere dagen, of omhoog (of **Eerdere dagen tonen**) voor eerdere dagen. De weergave gaat terug tot een week vóór je je agenda koppelde. Bovenaan staat vanaf welke dag. Zodra de [geschiedenis](history.md) is ingeladen, gaat de weergave ongeveer een jaar terug. Je agenda wordt 30 dagen vooruit ingelezen. Dagen daarna worden in elke weergave ingelezen zodra je ze opent. Als een agenda dan niet kan worden ingelezen, staat de naam ervan met **Opnieuw proberen**.
- **Week** toont een raster van maandag tot en met zondag. Op een telefoon zie je drie dagen.
- **Maand** toont de hele maand. Op een computer worden maximaal drie items per dag getoond. Op een telefoon zie je stippen; tik erop om de afspraken van die dag te bekijken.

Met **Vandaag**, ‹ en › bovenaan blader je door de weken of maanden. De weergave die je kiest, wordt onthouden op dat apparaat.

In het weekraster staan afspraken die tegelijk plaatsvinden naast elkaar, zodat ze leesbaar blijven. De overige afspraken worden weergegeven als **+N**. Tik daarop om die dag in de agenda te openen.

## Iets openen

Klik op een regel om de chat van de bijbehorende to-do, de belofte, de reis of het evenement, of de meeting te openen. Bij een meeting die je hier niet kunt wijzigen, zoals die van iemand anders of een meeting met gasten, zie je de details: wanneer, waar en met wie. Iemand die je Graph kent, en organisaties en projecten die bij de meeting horen, zijn links naar hun pagina. Iemand van wie de uitnodiging geen naam bevat, wordt weergegeven met de naam die je Graph voor die persoon heeft, of anders met diens e-mailadres.

Bij een meeting met een to-do opent de regel de meeting. Het label ervan (**To-do**, **Voorbereiding klaar**) opent de to-do. Open op een telefoon de meeting en tik op de to-do onder **To-do**.

Met **Openen in Google Calendar** (of **Openen in Outlook**) in het menu **⋮** rechtsboven open je de afspraak daar. Alleen bekijken brengt niets aan de afspraak teweeg.

Een vergaderruimte die bij een meeting is geboekt, staat onder de locatie en wordt nooit als persoon of in je Graph weergegeven.

Een meetinglink wordt weergegeven met de naam van de dienst, zoals Zoom, Google Meet of Teams, of als **Videogesprek**. Open de meeting om deel te nemen.

Bestanden die aan een Google Calendar-uitnodiging zijn toegevoegd, staan onder **Bestanden**. Elk bestand is een link naar de locatie ervan. Je Machine bewaart alleen de titel en de link, nooit het bestand zelf.

## Reizen en evenementen

Zodra een boeking voor een vlucht, hotel, vakantiehuis, trein, bus, veerboot, huurauto, taxi of luchthavenparking in je e-mail binnenkomt, voegt je Machine die toe aan een reis. Boekingen voor één reis komen samen op één reis, uit al je mailboxen: de trein naar de luchthaven, de vluchten, de auto, het verblijf en de terugreis. Boekingen worden samengevoegd als hun dagen elkaar overlappen of als de ene eindigt op de dag waarop de andere begint.

De reis wordt als één balk over de reisdagen getoond. Open de reis om elke boeking op tijdsvolgorde te bekijken, met de tijden, het adres, de boekingscode en de stoel.

Tickets voor een concert, wedstrijd, festival of conferentie vormen een evenement, één per evenement, met de locatie, de boekingscode, de stoel en het aantal tickets. Een tweede bestelling voor hetzelfde evenement wordt aan hetzelfde evenement toegevoegd. Een evenement dat via je werkmailbox is geboekt, valt onder Werk. Anders valt het onder Persoonlijk. Tickets voor iets tijdens een reis worden aan de reis toegevoegd.

Voor een reis die nog moet plaatsvinden, laat je Machine zien wat er ontbreekt, zoals **Geen verblijf geboekt voor 2 nachten**, of dat er niets is geboekt van de luchthaven naar je hotel. Deze regels zijn gedimd en hebben het label **Geen boeking**. Als er voor een reis helemaal geen verblijf is gevonden, staat op de pagina alleen **Geen verblijf gevonden in je e-mail**. Misschien verblijf je bij vrienden.

- Op elke regel staat van wie de boeking komt, bijvoorbeeld **Van Example Tickets**. Open de regel om de e-mail te bekijken.
- Als er een to-do uit de e-mail is ontstaan, bijvoorbeeld om voor de tickets te betalen, kun je die openen met **De to-do openen**.
- Een gewijzigde boeking werkt de bijbehorende regel bij. Een geannuleerde boeking wordt verwijderd. Als alle boekingen zijn geannuleerd, wordt ook de reis of het evenement verwijderd.
- Een boeking voor iemand anders, zoals een doorgestuurde vlucht van een collega, komt niet op je reizen te staan.

### Je volgende reis boven je to-do’s

Dit wordt nog getest en staat uit. Op een Machine die je zelf beheert, schakel je het in met `trip_line` in `config.json`.

Vanaf een week voor een reis tot het einde ervan staat er boven je to-do’s één regel met de reisdatums en vervolgens de vlucht, trein, bus of veerboot van morgen of vandaag, met de tijd en stoel. Als een e-mail een tijd wijzigt, toont de regel twee dagen lang de nieuwe en de oude tijd.

Als je voor sommige nachten wel een verblijf hebt en voor andere niet, verschijnt de regel twee weken van tevoren en wordt het aantal nachten vermeld, bijvoorbeeld **1 nacht zonder verblijf**. Die telling staat ook op de balk in Agenda.

Als deze regel aanstaat, worden geannuleerde boekingen ook bijgehouden op de pagina van een reis:

- Een geannuleerde boeking blijft gedimd op de pagina staan als **Geannuleerd: …**, terwijl de rest van de reis doorgaat.
- Een [terugbetaling](promises.md#refunds) die voor een boeking is beloofd, staat op de regel van die boeking. Je ziet wanneer die wordt verwacht, of die te laat is of is ontvangen. Voor een te late terugbetaling komt één to-do, met de reis als onderwerp. Met **De to-do openen** open je die.

Tik op de regel om de reis te openen. Met **×** verberg je de reis op al je apparaten. Dit is geen to-do en er wordt nooit een melding verstuurd.

### Hoe boekingen worden verwerkt

De details van de meeste bevestigingen staan in een indeling die je Machine zonder AI kan lezen. Als dat niet lukt, bijvoorbeeld bij een doorgestuurde e-mail of een kleine boekingssite, leest je [model](model.md) de e-mail op de achtergrond, een paar tegelijk. Het wacht daarmee als je dicht bij je gebruikslimiet zit. Boekingsmails uit het jaar aan [geschiedenis](history.md) dat je Machine bewaart, worden op de achtergrond gelezen zodra die geschiedenis is ingeladen.

## Meetingnotities en transcript

De details van een meeting bestaan uit twee delen. **Notities** is de samenvatting met beslissingen en actiepunten. **Transcript** is een woordelijke weergave van wat er is gezegd. Het transcript is aanvankelijk ingeklapt en toont hoe lang het duurt. Met **Tonen** open je het.

Als ze niet laden, probeert de app het ongeveer een halve minuut automatisch opnieuw. Tik daarna op **Opnieuw proberen**.

Je kunt notities en het transcript afzonderlijk **Notities toevoegen** of **Transcript toevoegen**, een Markdown- of tekstbestand **Bestand uploaden**, **Bewerken** en **Verwijderen** (tik twee keer). Wat je aan het ene toevoegt, blijft daar staan. Bij een meeting die je kunt wijzigen, open je de notities met **Notities** onder het formulier.

Als [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) of [Notion](notion.md) is gekoppeld, verschijnen de notities ervan onder Notities en het transcript onder Transcript, met het label **Van Zoom**, **Van Google Meet**, **Van Teams**, **Van Granola**, **Van Fireflies** of **Van Notion**. Ze vervangen nooit wat je zelf hebt toegevoegd. Als beide aanwezig zijn, worden ze allebei getoond.

Notities kunnen ook staan in de agenda-afspraak van de meeting zelf, nadat die is begonnen zijn toegevoegd, of per e-mail van Zoom of Gemini binnenkomen. Na afloop van de meeting maakt The Machine er alleen to-do’s van als er duidelijke vervolgstappen zijn. Als dezelfde notities op twee manieren binnenkomen, ontstaat er één to-do, met de meeting als bron: ‘Bron: notities van’ de meeting.

Beloftes die tijdens een meeting voor jou zijn gedaan, tellen ook mee als ze staan in notities die een teamgenoot doorstuurt. Twee dingen worden eerst gecontroleerd: iemand met wie je nooit eerder contact had die zegt dat je hebt ingestemd met gratis werk, een lagere prijs of een betaling, en een verzoek om iets naar een adres te sturen dat je nooit hebt gebruikt.

Als de notities of het transcript van een meeting binnenkomen, schrijft The Machine zelf notities, met het label **The Machine, met context**. Die staan naast je eigen notities en die van de app en vervangen die nooit.

De notities bevatten een korte samenvatting, beslissingen en actiepunten met de persoon die ze uitvoert, in de taal van de meeting. Daarnaast bevatten ze een of twee onderdelen die passen bij het soort meeting, zoals bezwaren tijdens een salesmeeting. Om namen en functies goed weer te geven, leest The Machine het transcript (of anders de notities van de app), wie er is uitgenodigd volgens je Graph, eerdere meetings met die personen en open beloftes.

Namen die in het transcript verkeerd zijn verstaan, worden geschreven zoals ze in je Graph staan. Als de app het niet zeker weet, vermeldt die dat: ‘Dentrion (waarschijnlijk Deltrian)’. Sprekers zonder naam krijgen alleen een naam als duidelijk is wie ze zijn. Een functie of organisatie van iemand die tijdens de meeting wordt genoemd, verschijnt onder **Personen** en wordt aan je Graph toegevoegd.

**Gecontroleerd aan de hand van de presentatie** vermeldt cijfers, namen of feiten die tijdens de meeting zijn genoemd, maar volgens een gedeeld bestand niet kloppen. The Machine controleert bestanden die rond de meeting naar de gasten zijn gemaild en je eigen documenten die erbij passen, uit [Docs](docs.md), [Notion](notion.md) of [Obsidian](obsidian.md). De gecontroleerde bestanden worden vermeld.

Dit gebeurt één keer per meeting, met je goedkopere achtergrondmodel en binnen je gebruikslimieten. Terwijl de notities worden geschreven, staat er bij de meeting **Notities schrijven…**. Als dat niet is gelukt, kun je op **Opnieuw proberen** tikken.

Je kunt ze ook door The Machine laten toevoegen. Vraag het in een to-do, bijvoorbeeld ‘voeg dit transcript toe aan de teammeeting van vandaag’. Een transcript komt onder Transcript te staan, een samenvatting onder Notities. In Agenda staat bij een meeting met notities **Notities** of **Transcript**.

The Machine leest beide om de vervolgstappen van de meeting te bepalen. Die vallen onder Werk of Persoonlijk, net als de meeting, en komen alleen bij je team terecht als de meeting daar ook onder valt.

Je kunt de details van een meeting overal openen waar je die tegenkomt: op een tijdlijn, in een berichtzoekopdracht of als bron van een to-do. Met **Originele uitnodiging** in het menu **⋮** rechtsboven bekijk je de uitnodiging zoals die is binnengekomen. Op een telefoon wordt de uitnodiging op een eigen scherm geopend. Tik linksboven op **Terug** of gebruik de terugknop van je telefoon om terug te gaan naar waar je was.

### Gesprekken buiten een meeting

Een opname van je horloge, telefoon of computer die niet bij een meeting hoort, staat op de dag en tijd waarop die begon als één dunne, gedimde regel met de titel. De opname neemt nooit ruimte in op de agenda, zet je nooit op bezet en telt niet mee voor het aantal afspraken van die dag. In de maandweergave staat er niets in het raster. Alleen jij ziet deze opnames, ook als je een agenda deelt.

Bij meer dan drie opnames op één dag worden ze samengevoegd tot één regel, zoals **12 gesprekken**. Tik erop om ze allemaal te bekijken.

Tik op een gesprek om de notities te openen, met **Transcript** ingeklapt eronder. Met **Verwijderen** in het menu **⋮** verwijder je zowel de notities als het transcript, en alles waarin ernaar wordt verwezen. Je wordt één keer om bevestiging gevraagd. Als je een opname via Zoeken vindt, opent die op dezelfde manier.

## Een afspraak toevoegen of wijzigen

Je eigen Google-agenda kun je hier alleen wijzigen als je login schrijfrechten heeft. Agenda’s die The Machine voor je instelt, zijn alleen-lezen. Wijzig afspraken dan in Google Calendar zelf. [Welke schrijfrechten een login heeft](google-calendar.md#what-it-can-do). Outlook en andere agenda’s zijn alleen-lezen.

Met een login met schrijfrechten voeg je met **Nieuwe afspraak** een afspraak toe. Op een telefoon vind je deze optie onder **+** in de bovenbalk. Kies de agenda, een titel en een tijd. Klik op een afspraak zonder gasten in die agenda om deze te wijzigen of **Verwijderen**. Tik twee keer om te verwijderen.

Bij **Waar** verschijnen suggesties terwijl je typt: eerst plaatsen die je eerder hebt gebruikt en je organisaties, daarna adressen van [OpenStreetMap](https://www.openstreetmap.org), een gratis kaartendienst. Alleen de woorden die je typt, worden verstuurd om adressen op te zoeken. Kies een suggestie of gebruik je eigen tekst.

Met een zelf gehoste Machine kun je ook je eigen Photon-adreszoekfunctie kiezen of deze uitschakelen: `place_search` in `config.json`.

**Uitnodigen** voegt mensen uit je Graph of een willekeurig e-mailadres toe. De uitnodiging geldt alleen voor je eigen agenda. Boven de knop zie je wie een uitnodiging krijgt. Op de knop staat om wie of hoeveel mensen het gaat: **Kim toevoegen en uitnodigen** of **2 personen toevoegen en uitnodigen**. Google verstuurt de uitnodigingen pas als je op de knop tikt. Zonder gasten krijgt niemand een uitnodiging of update.

Een to-do kan ook een wijziging voorstellen, zoals een ophaalmoment dat je kunt toevoegen. Je ziet precies wat er verandert. Pas als je op **Toevoegen**, **Opslaan** of **Verwijderen** tikt, wordt de wijziging doorgevoerd. In je eigen Google Calendar kun je vanuit een to-do ook [mensen uitnodigen](google-calendar.md#invite-people-from-a-to-do).

Met **Bewerken** pas je eerst de titel, dag, tijd, locatie of notities aan. Bij een nieuwe afspraak kies je ook op welke agenda die komt. Wat je ziet wanneer je erop tikt, wordt overgenomen. Een afspraak zonder eindtijd duurt een uur. Sluit je het venster zonder de afspraak toe te voegen, dan staat er bij de to-do **Bewerkt, niet toegevoegd**. Open de to-do opnieuw om je wijzigingen terug te zien.

Met **Uitnodigen** in hetzelfde formulier voeg je mensen toe, net als op de Agenda-pagina. Dat kan bij een nieuwe afspraak en bij een afspraak die je organiseert en nog geen gasten heeft. Tik op × om iemand te verwijderen. Als een agenda geen uitnodigingen kan versturen, staat dat erbij en worden de gasten niet toegevoegd.

Bij een Privé-afspraak stelt de app maximaal twee mensen voor die je er vaak bij hebt, zoals **Kim uitnodigen**: je partner, als je je Machine hebt verteld wie dat is, en de persoon die je het afgelopen jaar het vaakst hebt uitgenodigd. Er wordt niets verstuurd voordat je op **Kim toevoegen en uitnodigen** tikt.

Nog geen meetings? Als je geen agenda hebt, opent **Koppel je agenda** de Koppelingen. Koppel [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) of [een andere agenda](other-calendars.md).

## Schooldagen

Als een e-mail van school, de kinderopvang, een club of een kamp meldt dat er geen school is, dat de school eerder sluit of dat je kind op uitstap, naar een wedstrijd of naar een optreden gaat, kan je Machine die dag noteren. Je Machine leest zulke e-mails ook als je partner ze doorstuurt. De dag staat hier in je Agenda, bijvoorbeeld als ‘School gesloten’ of ‘Uitstap naar Willow Farm’. Je ochtendoverzicht toont de dagen van vandaag en morgen.

Er komt één to-do als een vrije dag op een van je werkdagen valt, of als er die dag iets geregeld moet worden: je kind eerder ophalen, iets meenemen, iets ondertekenen of betalen. De to-do komt twee weken van tevoren en nooit twee keer. Er komt geen to-do als er al een andere to-do uit die e-mail is ontstaan.

Dezelfde dag die in meerdere e-mails staat, wordt maar één keer getoond. Als een latere e-mail de dag verplaatst of afzegt, wordt je Agenda bijgewerkt. Een to-do waar je niets mee hebt gedaan, wordt vanzelf gesloten. Als je Machine weet in welke klas je kind zit, op basis van wat je hebt verteld, laat hij informatie over andere klassen weg. Weet hij dat niet, dan vermeldt de dag de klas die in de e-mail staat. Je Machine raadt nooit om welk kind het gaat.

Klik op een dag om de bijbehorende e-mail te lezen. Deze dagen vallen altijd onder Privé en worden nooit met je team gedeeld. Ze worden nooit automatisch toegevoegd aan je Google- of Outlook-agenda.

Dit wordt nog getest en staat uit. Op een Machine die je zelf beheert, schakel je het in met `school_days` in `config.json`. Er worden maximaal vijf e-mails per dag gelezen, met het [model](model.md) dat je voor je werk gebruikt of, met Inbegrepen AI, het grotere model daarvan, totdat 80% van je maandelijkse gebruik is verbruikt. Dit werkt niet met een klein model.

## Plannen uit je chats

Dit wordt nog getest en staat uit. Op een Machine die je zelf beheert, schakel je het in met `chat_plans` in `config.json`.

Als je in een chat met iemand afspreekt om op een bepaalde dag iets te doen, zoals ‘Zaterdag om 14.00 uur bij ons’ en ‘ja!’, kan je Machine een to-do maken met de optie om de afspraak aan je Google Calendar toe te voegen. Naast het bericht waarop de afspraak is gebaseerd, staat de dag voluit, zoals ‘dinsdag 12 januari’. Met **Toevoegen aan agenda** voeg je de afspraak toe. Dat gebeurt pas als je erop tikt. Niemand krijgt een uitnodiging, tenzij je die persoon toevoegt onder **Uitnodigen**.

Hiervoor moet de één ja zeggen en de ander iets voorstellen, en een van hen moet jij zijn. Een misschien, een grapje of een afspraak tussen anderen in een groep levert niets op. Twee afspraken in één chat leveren twee to-do’s op. Elke afspraak komt één keer tevoorschijn, en helemaal niet als die al in een agenda staat. Als de afspraak wordt afgezegd of verplaatst, of als je die zelf toevoegt, wordt de to-do gesloten. Een afspraak die je al hebt toegevoegd, blijft in je agenda staan. Wijzig die daar.

Als een later bericht de tijd of locatie doorgeeft of wijzigt, wordt de open to-do bijgewerkt. Er staat bij wat de bron is, bijvoorbeeld: ‘Sam: 13.00 uur zou goed zijn’. Als het alleen een voorstel was en je nog niet hebt geantwoord, staat erbij dat het is voorgesteld. Bij een afwijzing wordt het voorstel weer verwijderd.

Als je de afspraak zelf hebt bewerkt, blijft jouw versie staan en biedt één knop de andere versie aan, bijvoorbeeld **Wijzigen naar 13.00 uur**. Als je de afspraak al hebt toegevoegd, biedt een nieuwe to-do aan om diezelfde afspraak te wijzigen.

Sommige woorden kunnen naar twee verschillende dagen verwijzen: ‘over 8 dagen’ betekent in het Duits, Frans en Nederlands een week vanaf vandaag. De to-do vraagt dan op welke dag jullie hebben afgesproken. Kies een dag, dan verschijnt **Toevoegen aan agenda** bij de to-do.

Als niemand heeft gezegd hoelang het duurt, duurt de afspraak een uur. Zonder tijd geldt die de hele dag. Een keuze waarover niemand een beslissing heeft genomen, zoals ‘het park of het zwembad?’, wordt niet ingevuld. Zolang GPT-6.2 Sol je berichten leest, staat in de to-do dat die vraag nog openstaat. Een emoji bij een bericht kan betekenen dat iemand ermee instemt, maar bepaalt nooit welke van twee opties het wordt.

Dit werkt terwijl GPT-6.2 Sol je berichten leest, of met [Inbegrepen AI](model.md): de [modellen](model.md) die goed genoeg scoorden in onze tests. Met Inbegrepen AI wordt een chat die mogelijk een afspraak bevat nog een keer gelezen. Dat telt mee voor je maandelijkse gebruik en stopt zodra 80% daarvan is verbruikt.

## Botsingen met je andere agenda

Als een werkmeeting overlapt met iets in je persoonlijke agenda, of andersom, maakt The Machine één to-do over de nieuwste van de twee. The Machine kan een kort bericht opstellen om de afspraak te verzetten of voorstellen om deze af te wijzen. Er wordt niets verstuurd voordat je het goedkeurt.

Een afspraak die met meerdere andere afspraken overlapt, leidt tot één to-do over die afspraak. Zolang de to-do openstaat, worden nieuwe overlappingen eraan toegevoegd. Als de to-do is afgerond of afgewezen, ontstaat er pas weer een to-do als een meeting later wordt aangemaakt of gewijzigd.

Afspraken die de hele dag duren, als vrij of voorlopig zijn gemarkeerd, tellen nooit mee. Elke botsing verschijnt één keer, tenzij die verdwijnt en later terugkomt.

De werkplek, focustijd en afwezigheid die je in Google hebt ingesteld, tellen ook niet mee. Een eigen blok met andere meetings, zoals een kantoordag, telt evenmin mee. Alleen de meetings in dat blok kunnen botsen. Een blok zonder anderen en zonder meetings, zoals een vlucht, botst wel met een afspraak waar anderen bij zijn.

Een Werk-to-do vermeldt alleen dat er een botsing is, zodat je team de persoonlijke afspraak nooit ziet. Alleen jij ziet waarmee die botst: de eerste twee afspraken en daarna hoeveel andere. Een to-do waar je niets mee hebt gedaan, wordt automatisch gesloten als je een van de twee afspraken verplaatst, annuleert of afwijst, als de botsing op een andere to-do staat of als er toch geen botsing was.

## Goed voorbereid op je meetings

Voor een meeting met mensen van buiten je bedrijf maakt The Machine één to-do: **Voorbereiden op** de meeting. Je krijgt een korte briefing met:

- **Wie:** wie ze zijn volgens je Graph, met informatie over hun achtergrond als die bekend is.
- **Organisatie:** wat hun bedrijf doet, voor wie en tegen welke prijs, als dat van belang is voor de meeting.
- **Tot nu toe:** wat jullie hebben besproken, gevraagd en aangeboden, en wat de stand van zaken is. Die berichten worden na de meeting de bronnen van de to-do.
- **Eerder afgesproken:**, **Sindsdien gewijzigd:** en **Nog open:** wat uit eerdere meetings met dezelfde mensen is gekomen. Bij elke regel staat de meeting of het bericht waar die vandaan komt.
- **Open beloftes:** wat jij of zij nog moeten doen, op basis van de beloftes op je Machine.
- **Open vragen:** wat nog onbeantwoord is.
- **Beslissen of meenemen:** wat er moet worden afgesproken of meegenomen en waar zij waarschijnlijk waarde aan hechten.

Als er later nieuwe berichten over de meeting binnenkomen, komen die bovenaan te staan onder **Sindsdien gewijzigd:**. De rest van de briefing blijft staan.

De briefing verschijnt op de ochtend van een werkdag: op de dag van de meeting zelf als die ’s middags plaatsvindt, anders op de werkdag ervoor. De briefing is bedoeld om te lezen. Tik op **Gedaan** als je deze hebt gelezen. Een belofte of vraag in de briefing die actie vereist, krijgt een eigen to-do.

Vraag in de chat van de meeting iets over de meeting of voeg toe wat je weet. The Machine geeft antwoord of verwerkt je notitie in de briefing, bijvoorbeeld onder **Beslissen of meenemen**, en leert ervan. Vanuit een briefing wordt niets verstuurd.

Eerdere meetings tellen mee als er bij beide iemand van buiten je bedrijf aanwezig was, ongeacht de titel van de meeting en het gebruikte e-mailadres. The Machine leest de notities die je Machine heeft: die van jou, van je meetingapp of de notities die je per e-mail hebt gekregen. Als die er niet zijn, leest The Machine het transcript of de notities in de agenda-afspraak. De nieuwste notities tellen het zwaarst. Een punt dat later is afgehandeld, wordt niet meer als open getoond.

Notities en berichten uit [Geschiedenis](history.md) tellen ook mee. Zo bevat een briefing informatie over meetings van vóór je begon.

In een werkbriefing worden geen persoonlijke notities of gegevens van een Machine van iemand anders gelezen. Misschien bekijk je de briefing op een gedeeld scherm. Daarom worden ook e-mails in je werkmailbox die alleen tot persoonlijke to-do’s hebben geleid, buiten beschouwing gelaten, zoals een vraag over foto’s voor een feest. De tekst blijft bij jou: bij een overdracht wordt die nooit meegenomen en de tekst kan niet ter controle worden verstuurd. Als er geen notities zijn, verschijnen deze regels niet.

De briefing gebruikt wat al op je Machine staat. Voor een eerste meeting met iemand van een bedrijf leest The Machine ook de homepage van de bedrijfswebsite.

The Machine zoekt ook kort op het web naar hun naam en bedrijf. Daarvoor gebruikt die je eigen ChatGPT- of Claude-login, wat een beetje van dat abonnement verbruikt. Als je in OpenClaw een zoekprovider hebt ingesteld, gebruikt The Machine die. Met Inbegrepen AI, een OpenAI API-sleutel of een ander model, en zonder zoekprovider, wordt er niets opgezocht. Wil je alleen zoeken met je login uitschakelen, stel dan `meeting_prep_signin_search` in op `false` in `config.json`.

Alleen hun openbare naam, bedrijfsnaam en website worden meegestuurd voor de zoekopdracht, nooit je berichten. De zoekresultaten bevatten een link en worden 30 dagen opnieuw gebruikt. Bij ChatGPT geeft het model de link op en wordt niets gecontroleerd. Open de link voordat je afgaat op de informatie. In de chat van de to-do staat **Zocht op het web**.

Zo kan een eerste meeting waarmee je hebt ingestemd al een briefing krijgen voordat je ook maar één woord hebt uitgewisseld: wat hun bedrijf doet, wat dat voor jou betekent en, als dat bekend is, wie ze zijn. Als je alleen een voornaam hebt, gebruikt The Machine alleen zoekresultaten die duidelijk naar één persoon verwijzen. Als **Werkcontacten opzoeken** is uitgeschakeld (Instellingen, Beveiliging), worden er geen personen opgezocht en wordt er niet op het web gezocht.

Een terugkerende meeting krijgt alleen een briefing als er sinds de vorige keer iets is gebeurd, zoals een bericht, notities of een belofte. De briefing vermeldt wat nieuw is, niet wat in de vorige briefing stond. De briefing verschijnt zodra de vorige meeting is afgelopen, met maximaal twee briefings per dag voor terugkerende meetings.

Een meeting met alleen je eigen team krijgt alleen een briefing als eerdere notities van dezelfde reeks (of met dezelfde titel en een van dezelfde deelnemers) nog een punt voor jou bevatten: een eigen actiepunt, een vraag aan jou, een beslissing die nog moet worden genomen of een belofte die je hebt gedaan. Actiepunten die alleen voor collega’s zijn, leveren geen briefing op. The Machine zoekt je collega’s niet op. Als dat lukt, verschijnt de briefing op de ochtend van de meeting zelf.

Als er niets nuttigs te melden is, komt er geen to-do. Voor persoonlijke en afgewezen meetings komt er geen to-do. Als een meeting wordt verplaatst, blijft dezelfde to-do staan op het nieuwe tijdstip. Een afgewezen meeting komt niet terug. Een meeting die je afwijst of die wordt geannuleerd, sluit de bijbehorende to-do automatisch.

Als een update de inhoud van een briefing verandert, worden open briefings voor meetings die nog moeten plaatsvinden één keer opnieuw geschreven in de nieuwe vorm. De titel, bronnen en plek in je lijst blijven hetzelfde. Een briefing die je hebt gewijzigd, gesnoozed of gesloten, blijft zoals die is. Dat geldt ook voor een briefing van een meeting die over een paar minuten begint.

De details van de meeting tonen de bijbehorende to-do onder **To-do**. Je opent de chat ervan met één tik.
