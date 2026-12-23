---
title: Chat over een to-do
area: cards
summary: Stel een vraag over een to-do of pas het concept ervan aan in een chat die bij die to-do hoort.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, machine/learning/corrections.py
order: 4
translated: c108c2e81deb587d
---
## De chat openen

Druk op **Chat** bij de to-do of selecteer hem in de lijst in de zijbalk. Tik of klik op de titel om die te bewerken.

Bij een to-do met keuzes per item, zoals **Houden** of **Opzeggen** bij elk abonnement, zie je die keuzes ook in de chat.

## E-mails in de chat

Elke e-mail toont alleen wat er nieuw in is. Eerdere berichten waarnaar wordt verwezen, staan ingeklapt onder **Eerdere berichten**. Met **Lees de thread** open je de volledige e-mails.

## Wat er is gebeurd

Terwijl de chat bezig is, zie je typstipjes en neemt **Stoppen** de plaats in van **Versturen**. Duurt het antwoord even, dan zie je naast de stipjes hoelang het al duurt en waarom de chat wacht als de AI bezig is. Als de chat de browser gebruikt, zie je ook een kleine afbeelding van de pagina.

Wat er tijdens elke uitvoering gebeurt, zie je op één rustige regel met een teller, zoals ‘12 dingen gecontroleerd’. Open de regel om elke soort stap één keer te zien, met het aantal keer dat die is uitgevoerd: ‘Browser gebruikt op example.com · 7’. De regel noemt de website, nooit het adres, een opdracht of een bestand.

Met Claude Code verschijnen de stappen niet in de chat terwijl het bezig is. In plaats daarvan zie je de meest recente stap naast de typstipjes, zoals ‘De e-mail lezen’.

Als de chat is gestopt om je iets te vragen, verschijnt de vraag ook op een rustige regel, zoals ‘Gevraagd: verstuur ik het vandaag of maandag?’. Je bericht eronder bevat alleen je antwoord.

Opeenvolgende snoozes vanuit Todoist, TickTick, Microsoft To Do of Google Tasks staan op één regel in de chat. Open die regel om het tijdstip en de bron van elke snooze te zien.

## Wat je kunt vragen

Voordat je iets schrijft, kan de chat maximaal drie suggesties tonen waarop je kunt tikken, gebaseerd op deze to-do. Bijvoorbeeld: ‘Stel dinsdag om 10.00 uur voor’. Tik op een suggestie om die in het berichtveld te zetten. Je kunt de tekst daarna versturen of aanpassen. Als niets specifieks past, verschijnen er geen suggesties.

- Over de thread, de mensen of de achtergrond: ‘Wat vroegen ze de vorige keer?’
- Om het concept aan te passen: ‘Maak het korter’ of ‘Vermeld de nieuwe datum’.

Een vraag krijgt antwoord en laat het concept ongemoeid. Versturen doe je met de knoppen van de to-do. De chat verstuurt nooit een concept in hetzelfde antwoord waarin hij het heeft opgesteld. Een wijziging die je vraagt en die niemand anders bereikt, zoals een opruiming in een document, wordt meteen uitgevoerd, zonder extra bevestiging. Voor alles wat verder gaat dan je vroeg, wacht de chat op je akkoord. Een to-do met meerdere stappen blijft open tot alle stappen zijn afgerond.

Als je Machine al een antwoord op dezelfde e-mail heeft verstuurd vanaf hetzelfde account naar dezelfde mensen, inclusief Cc en Bcc, zie je wanneer dat was bij **Al beantwoord**. Open de link om de eerdere to-do te bekijken. Je kunt nog steeds een vervolgmail versturen. Alleen een overeenkomend onderwerp is nooit genoeg om deze melding te tonen.

Kies **Annuleren** naast **Wacht op versturen** om een goedgekeurd bericht tegen te houden. Het blijft als concept bij de to-do staan. Kies **Bewerken** om het opnieuw te openen. Zodra het bericht **Versturen…** toont, kun je het hier niet meer annuleren.

Als je een Outlook-thread beantwoordt en snoozet, toont de to-do **Versturen…** en **Controleren of het verstuurd is…** terwijl Outlook het antwoord bevestigt. Je kunt het antwoord niet bewerken tijdens die controle. Als Outlook het niet kan bevestigen, wordt de thread niet gesnoozed. Controleer Outlook voordat je opnieuw verstuurt.

Op een computer verstuur je het bericht met Enter of Ctrl+Enter (Cmd+Enter op een Mac). Met Shift+Enter begin je een nieuwe regel. Gebruik op een telefoon de verzendknop.

## Als er iets niet klopt

Zeg het in de chat, bijvoorbeeld: ‘Ze zijn niet de CEO’ of ‘Ze werken niet meer bij het bedrijf’. De Machine corrigeert de informatie bij de bron: een rol, een bedrijf, een titel, de fase van een project, het project van de to-do of een regel die hij heeft geleerd. De chat laat zien wat er is gewijzigd, zoals ‘Gecorrigeerd: Sams rol is Head of Sales, op basis van de e-mailhandtekening’, met **Ongedaan maken**. Ongedaan maken zet de oude waarde terug, tenzij die intussen is gewijzigd.

Andere concepten die op de verkeerde waarde zijn gebaseerd, worden één voor één opnieuw opgesteld. In hun chat staat **Concept opnieuw opstellen na een correctie**. Concepten die je hebt bewerkt of goedgekeurd, en concepten die worden verstuurd, blijven ongewijzigd. Het antwoord vermeldt hoeveel er van elk zijn.

Op een GBrain-pagina verandert alleen het eigen gedeelte van The Machine. Wat je daar hebt geschreven, blijft staan. Als de chat niet kan achterhalen waar iets vandaan komt, leert hij van je notitie.

## Model en denkwerk

Onder het berichtveld toont de chat het model en het niveau van het denkwerk, zoals ‘GPT-6.2 Sol’ en ‘Weinig denkwerk’. Tik op een van beide om die alleen voor deze chat te wijzigen. Nieuwe chats gebruiken wat je hebt ingesteld in **Instellingen**, **Model** (zie [Model](model.md)).

Met **Snel**, onderaan het modelmenu, reageren chats over to-do's sneller. Dat kost ongeveer twee keer zoveel (of verbruikt ongeveer twee keer zoveel van je abonnement). Dit geldt voor de berichten die je verstuurt en voor **Doe het**, in al je chats over to-do's. Achtergrondwerk valt er niet onder. Deze optie staat standaard uit en is grijs als het model die niet ondersteunt.

## Een antwoord stoppen

Terwijl een antwoord wordt geschreven, verandert de verzendknop in **Stoppen**. Daarmee stop je het meteen en bewaar je wat er tot dan toe is geschreven, met de status **Gestopt**. Schrijf een nieuw bericht om verder te gaan of tik op **Opnieuw proberen**.

Als de AI-service overbelast is of even niet reageert, legt de chat uit waarom en gaat hij vanzelf verder. Je kunt nog steeds op **Stoppen** drukken als je niet meer wilt dat hij doorgaat.

## Bestanden toevoegen

Tik op de paperclip, plak een screenshot of sleep bestanden naar de chat. Elk bestand verschijnt boven het berichtveld. Tik op × om het weer te verwijderen. Een bericht kan alleen uit bestanden bestaan.

- Afbeeldingen (PNG, JPEG, GIF, WebP) van maximaal 5 MB gaan als afbeeldingen naar het model.
- PDF's, tekstbestanden, spreadsheets (CSV) en Office-bestanden van maximaal 10 MB: The Machine leest ze en kan ze aan een concept toevoegen.
- Maximaal 5 bestanden per bericht.

Bestanden blijven op je Machine en worden versleuteld, net als je berichten. Bestanden die je toevoegt maar nooit verstuurt, worden na een dag verwijderd. Je kunt ook bestanden toevoegen aan een nieuwe to-do via **Nieuwe to-do** (zie [Zelf een to-do maken](cards.md#make-one-yourself)).
