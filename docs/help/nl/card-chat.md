---
title: Chat over een to-do
area: cards
summary: Stel vragen over een to-do of wijzig het concept in een chat die bij die to-do hoort.
covers: card-chat
code: dashboard.html, assistant.py, machine/chat_files.py, machine/learning/corrections.py
order: 4
translated: 2f93b2d5ac14559e
---
## Openen

Druk op **Chat** bij de to-do of kies de to-do in de lijst in de zijbalk. Tik of klik op de titel om die te bewerken.

Bij een to-do waarbij je per item een keuze kunt maken, zoals **Houden** of **Opzeggen** bij een abonnement, zie je die keuzes ook in de chat.

## E-mails in de chat

Elke e-mail toont alleen wat er nieuw in staat. Eerdere berichten die erin worden geciteerd, staan ingeklapt onder **Eerdere berichten**. Met **Lees de thread** open je de volledige e-mails.

## Wat er is gebeurd

Terwijl de assistent bezig is, zie je typende puntjes in de chat en staat **Stoppen** naast **Versturen**, of op die plek totdat je begint te typen. Duurt het antwoord even, dan zie je naast de puntjes hoelang het al duurt en waarom de assistent wacht als de AI het druk heeft. Als hij de browser gebruikt, zie je ook een kleine afbeelding van de pagina.

Wat er tijdens elke uitvoering gebeurt, staat op één subtiele regel met een oplopend aantal, zoals "12 dingen gecontroleerd". Open de regel om elk type stap één keer te zien, met het aantal keer: "Browser gebruikt op example.com · 7". De regel noemt de website, nooit het adres, een opdracht of een bestand.

Bij Claude Code verschijnen de stappen niet in de chat terwijl het bezig is. In plaats daarvan zie je de meest recente stap naast de typende puntjes, zoals "De e-mail lezen".

Als de assistent is gestopt om je iets te vragen, zie je de vraag ook op een subtiele regel, zoals "Gevraagd: vandaag of maandag versturen?". Je bericht eronder toont alleen je antwoord.

Snoozes achter elkaar vanuit Todoist, TickTick, Microsoft To Do of Google Tasks staan samen op één regel in de chat. Open de regel om het tijdstip en de bron van elke snooze te zien.

## Wat je kunt vragen

Voordat je iets typt, kan de chat maximaal drie suggesties tonen die zijn gebaseerd op deze to-do, zoals "Dinsdag om 10.00 uur voorstellen". Tik op een suggestie om die in het berichtveld te zetten. Je kunt de tekst daarna versturen of aanpassen. Als er geen passende suggesties zijn, zie je er geen.

- Over de thread, de betrokken personen of de achtergrond: "Wat vroegen ze de vorige keer?"
- Om het concept te wijzigen: "Maak het korter" of "Noem de nieuwe datum".

Een vraag wordt beantwoord zonder het concept te wijzigen. Je krijgt antwoord in de taal waarin je schrijft, ook als je dashboard een andere taal gebruikt. Na slechts een paar woorden kan het antwoord in de taal van je dashboard zijn.

Als je de to-do snoozet, een andere naam geeft of er een routine van maakt, blijft het concept ook ongewijzigd. Het blijft staan tot je het verstuurt, aangeeft dat je het niet wilt of de to-do is afgerond. Als er twee concepten klaarstaan, blijft het andere staan wanneer je er één wijzigt, tenzij je vraagt om het over te slaan.

Versturen doe je via de knoppen van de to-do. De chat verstuurt nooit een concept in hetzelfde antwoord waarin het is opgesteld. Een wijziging die niemand anders bereikt, zoals een document opschonen, wordt meteen uitgevoerd, zonder extra bevestiging. Voor alles wat verder gaat dan je hebt gevraagd, wacht de assistent op je akkoord. Een to-do met meer dan één stap blijft open tot elke stap is afgerond.

Als je Machine al een antwoord op dezelfde e-mail heeft verstuurd vanaf hetzelfde account naar dezelfde personen, inclusief Cc en Bcc, zie je wanneer dat was bij **Al beantwoord**. Open de link om de eerdere to-do te bekijken. Je kunt nog steeds een vervolgbericht versturen. Alleen een overeenkomend onderwerp is nooit genoeg om deze melding te tonen.

Kies **Annuleren** naast **Wacht op versturen** om een goedgekeurd bericht te stoppen. Het blijft als concept bij de to-do staan. Kies **Bewerken** om het opnieuw te openen. Zodra het bericht **Versturen…** toont, kun je het hier niet meer annuleren.

Als je op een Outlook-thread antwoordt en die snoozet, toont de to-do **Versturen…** en **Controleren of het verstuurd is…** terwijl Outlook het antwoord bevestigt. Tijdens deze controle kun je het antwoord niet bewerken. Als Outlook het niet kan bevestigen, wordt de thread niet gesnoozed. Controleer Outlook voordat je het opnieuw verstuurt.

Op een computer verstuur je het bericht met Enter of Ctrl+Enter (Cmd+Enter op een Mac). Met Shift+Enter begin je een nieuwe regel. Gebruik op een telefoon de knop Versturen.

## Als er iets niet klopt

Zeg het in de chat, bijvoorbeeld: "Ze zijn niet de CEO" of "Ze werken niet meer bij het bedrijf". De Machine past de informatie aan op de plek waar die staat: een rol, bedrijf, titel, projectfase, het project van de to-do of een regel die hij heeft geleerd. In de chat zie je wat er is gewijzigd, zoals "Gecorrigeerd: Sam is Head of Sales, volgens de e-mailhandtekening", met **Ongedaan maken**. Ongedaan maken herstelt de oude waarde, tenzij die intussen is gewijzigd.

Je andere concepten die zijn gebaseerd op de verkeerde waarde, worden één voor één opnieuw opgesteld. In de chat staat **Concept opnieuw opstellen na een correctie**. Concepten die je hebt bewerkt of goedgekeurd, en berichten die worden verstuurd, blijven ongewijzigd. In het antwoord staat hoeveel er van elk zijn.

Op een GBrain-pagina wordt alleen de eigen sectie van The Machine aangepast. Wat je daar hebt geschreven, blijft staan. Als de assistent niet kan achterhalen waar informatie vandaan komt, leert hij in plaats daarvan van je notitie.

## Model en denktijd

Onder het berichtveld toont de chat het model en de denktijd, zoals "GPT-6.2 Sol" en "Weinig denktijd". Tik op een van beide om een andere optie te kiezen, alleen voor deze chat. Nieuwe chats gebruiken wat je hebt ingesteld bij **Instellingen**, **Model** (zie [Model](model.md)).

**Snel**, onderaan het modelmenu, zorgt ervoor dat chats over to-do's sneller antwoord geven, tegen ongeveer twee keer de kosten (of twee keer zoveel van je abonnement). Dit geldt voor berichten die je verstuurt en voor Doe het, in al je chats over to-do's, maar nooit voor achtergrondwerk. Deze optie staat standaard uit en wordt grijs weergegeven voor modellen die hem niet ondersteunen.

## Een antwoord stoppen

Terwijl een antwoord wordt geschreven, staat **Stoppen** naast **Versturen**, of op die plek totdat je begint te typen. Met **Stoppen** beëindig je het meteen. Wat er tot dan toe is geschreven, blijft staan met de status **Gestopt**. Een bericht dat nog niet was gelezen, blijft staan en wordt samen met het volgende bericht verwerkt. Schrijf een nieuw bericht om verder te gaan, of tik op **Opnieuw proberen**.

Als de AI-dienst overbelast is of even niet reageert, vertelt de chat waarom en gaat de assistent vanzelf verder. Je kunt nog steeds op **Stoppen** drukken als je niet meer wilt dat hij doorgaat.

## Iets toevoegen terwijl de assistent bezig is

Bedenk je iets terwijl je Machine aan de to-do werkt? Schrijf het in de chat en verstuur het, bijvoorbeeld: „Alleen mensen die vóór maart kunnen beginnen”. Met GPT-6.1 Terra en GPT-6.2 Sol begint de assistent niet opnieuw. Hij leest je bericht voordat hij aan de volgende stap begint en gaat verder met wat hij al heeft.

Tot die tijd staat je bericht onderaan de chat met **Nog niet gelezen** eronder. Je kunt meerdere berichten versturen. De assistent leest ze op volgorde. Was hij net klaar, dan gaat hij vanzelf verder met je bericht.

Met elke andere AI, zoals Claude of GPT-6 Luna, of terwijl OpenClaw aan het werk is, onderbreekt je bericht het werk. Daarna begint de assistent meteen opnieuw, met je bericht en wat hij al had gevonden.

Een bericht geldt nooit als toestemming om iets te versturen. Een concept dat daardoor verandert, wacht opnieuw op je akkoord. Als er al iets is verstuurd, zegt de chat dat.

## Bestanden toevoegen

Op een computer klik je op de paperclip, plak je een screenshot of sleep je bestanden naar de chat. Op een telefoon of tablet tik je op **+** naast het berichtveld:

- **Camera** opent de camera in de app. Maak een of meer foto's en tik daarna op het vinkje. Als de camera daar niet kan worden weergegeven, opent de camera-app van je telefoon.
- **Foto’s** opent je foto's.
- **Bestanden** opent je bestanden.

Elk bestand verschijnt boven het berichtveld. Tik op × om het te verwijderen. Er wordt niets verstuurd tot je het bericht verstuurt. Een bericht kan alleen uit bestanden bestaan.

- Afbeeldingen (PNG, JPEG, GIF, WebP) van maximaal 5 MB worden als afbeeldingen naar het model gestuurd.
- PDF's, tekstbestanden, spreadsheets (CSV) en Office-bestanden van maximaal 10 MB: The Machine leest ze en kan ze aan een concept toevoegen.
- Maximaal 5 bestanden per bericht.

Bestanden blijven op je Machine en worden versleuteld, net als je berichten. Bestanden die je toevoegt maar nooit verstuurt, worden na een dag verwijderd. Je kunt ook bestanden toevoegen aan een nieuwe to-do via **Nieuwe to-do** (zie [Zelf een to-do maken](cards.md#make-one-yourself)).
