---
title: Chat over een to-do
area: cards
summary: Stel een vraag over een to-do of pas het concept aan in een chat die bij die to-do hoort.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: e4ef3ed5d4f91f78
---
## Openen

Tik op **Chat** bij de to-do of kies de to-do in de lijst in de zijbalk. Tik of klik op de titel om die aan te passen.

Een to-do met een keuze per item, zoals **Houden** of **Opzeggen** bij een abonnement, toont die keuzes ook in de chat.

## E-mails in de chat

Elke e-mail toont alleen wat er nieuw in staat. Eerdere berichten die erin worden geciteerd, staan ingeklapt onder **Eerdere berichten**. Met **Lees de thread** open je de volledige e-mails.

## Wat er is gedaan

Terwijl de assistent aan het werk is, staat **Ermee bezig…** boven het berichtvak en zie je typstippen in de chat. Als de assistent de browser gebruikt, zie je ook een kleine afbeelding van de pagina.

Wat er tijdens elke uitvoering gebeurt, wordt weergegeven op één rustige regel die meetelt, zoals ‘12 dingen gecontroleerd’. Open de regel om elk type stap één keer te zien, met het aantal keer dat die is uitgevoerd: ‘Browser gebruikt op example.com · 7’. De regel vermeldt de website, nooit het adres, een opdracht of een bestand.

Bij Claude Code verschijnen de stappen niet in de chat terwijl de assistent werkt. De nieuwste stap verschijnt boven de typstippen, bijvoorbeeld ‘E-mail lezen’, en er staat niets boven het berichtvak.

Als de assistent is gestopt om je iets te vragen, verschijnt de vraag ook op een rustige regel, bijvoorbeeld ‘Gevraagd: vandaag of maandag versturen?’. Je bericht eronder toont alleen je antwoord.

Snoozes achter elkaar vanuit Todoist, TickTick, Microsoft To Do of Google Tasks worden in de chat op één regel weergegeven. Open de regel om het tijdstip en de bron van elke snooze te zien.

## Wat je kunt vragen

Voordat je iets schrijft, kan de chat maximaal drie suggesties tonen op basis van deze to-do, zoals ‘Stel dinsdag om 10.00 uur voor’. Tik op een suggestie om die in het berichtvak te zetten. Daarna kun je hem versturen of aanpassen. Als er geen passende suggesties zijn, verschijnen ze niet.

- Over de thread, de mensen of de achtergrond: ‘Wat vroegen ze de vorige keer?’
- Om het concept aan te passen: ‘Maak het korter’ of ‘Vermeld de nieuwe datum’.

Een vraag wordt beantwoord zonder het concept aan te passen. Versturen doe je met de knoppen van de to-do. De chat verstuurt nooit een concept in hetzelfde antwoord waarin het is geschreven. Een wijziging die je vraagt en die niemand anders bereikt, zoals een document opschonen, wordt meteen doorgevoerd, zonder extra bevestiging. Voor alles wat verder gaat dan je hebt gevraagd, wacht de assistent op je akkoord. Een to-do met meer dan één stap blijft open tot alle stappen zijn afgerond.

Kies **Annuleren** naast **Wacht op versturen** om een goedgekeurd bericht tegen te houden. Het blijft als concept bij de to-do staan. Kies **Bewerken** om het opnieuw te openen. Zodra het bericht **Versturen…** toont, kun je het hier niet meer annuleren.

Als je een Outlook-thread beantwoordt en snoozet, toont de to-do **Versturen…** en **Controleren of het verstuurd is…** terwijl Outlook de reactie bevestigt. Tijdens deze controle kun je de reactie niet aanpassen. Als Outlook de verzending niet kan bevestigen, wordt de thread niet gesnoozed. Controleer Outlook voordat je het opnieuw verstuurt.

Op een computer verstuur je met Enter of Ctrl+Enter (Cmd+Enter op een Mac). Met Shift+Enter begin je een nieuwe regel. Gebruik op een telefoon de verzendknop.

## Als er iets niet klopt

Zeg dat in de chat, bijvoorbeeld ‘Die persoon is niet de CEO’ of ‘Die persoon is niet meer in dienst’. The Machine corrigeert het bij de bron: een rol, bedrijf, titel, projectfase, het project van de to-do of een aangeleerde regel. In de chat zie je wat er is gewijzigd, bijvoorbeeld ‘Gecorrigeerd: Sams rol is Head of Sales, volgens de e-mailhandtekening’, met **Ongedaan maken**. Daarmee zet je de oude waarde terug, tenzij die inmiddels is gewijzigd.

Andere concepten die op de verkeerde waarde zijn gebaseerd, worden opnieuw opgesteld, één voor één. In de chat staat **Concept opnieuw opstellen na een correctie**. Concepten die je hebt aangepast of goedgekeurd, en concepten die worden verstuurd, blijven ongewijzigd. In het antwoord staat hoeveel concepten er van elk type zijn.

Op een GBrain-pagina wordt alleen het eigen gedeelte van The Machine aangepast. Wat je daar hebt geschreven, blijft staan. Als The Machine niet kan achterhalen waar iets vandaan komt, leert hij in plaats daarvan van je notitie.

## Model en denkwerk

Onder het berichtvak toont de chat het model en het denkwerkniveau, bijvoorbeeld ‘GPT-6.2 Sol’ en ‘Weinig denkwerk’. Tik op een van beide om een ander model of niveau te kiezen, alleen voor deze chat. Nieuwe chats gebruiken wat je hebt ingesteld bij **Instellingen**, **Model** (zie [Model](model.md)).

Met **Snel**, onderaan het modelmenu, reageren to-dochats sneller, tegen ongeveer dubbele kosten (of twee keer zoveel van je abonnement). Dit geldt voor de berichten die je verstuurt en **Doe het**, in al je to-dochats. Achtergrondwerk valt hier niet onder. De optie staat standaard uit en is grijs als een model deze niet ondersteunt.

## Een antwoord stoppen

Terwijl een antwoord wordt geschreven, verandert de verzendknop in **Stoppen**. Daarmee beëindig je het meteen en bewaar je wat er tot dan toe is geschreven, met de status **Gestopt**. Schrijf een nieuw bericht om verder te gaan of tik op **Opnieuw proberen**.

Als de AI-dienst overbelast is of even niet reageert, vertelt de chat waarom en gaat hij vanzelf verder. Je kunt nog steeds op **Stoppen** drukken als je niet meer wilt dat hij doorgaat.

## Bestanden toevoegen

Tik op de paperclip, plak een screenshot of sleep bestanden naar de chat. Elk bestand verschijnt boven het berichtvak. Tik op × om het te verwijderen. Een bericht kan alleen uit bestanden bestaan.

- Afbeeldingen (PNG, JPEG, GIF, WebP) van maximaal 5 MB worden als afbeeldingen naar het model gestuurd.
- PDF's, tekstbestanden, spreadsheets (CSV) en Office-bestanden van maximaal 10 MB: The Machine leest ze en kan ze aan een concept toevoegen.
- Maximaal 5 bestanden per bericht.

Bestanden blijven op je Machine en zijn versleuteld, net als je berichten. Bestanden die je toevoegt maar niet verstuurt, worden na een dag verwijderd. Je kunt ook bestanden toevoegen aan een nieuwe to-do via **Nieuwe to-do** (zie [Zelf een to-do maken](cards.md#make-one-yourself)).
