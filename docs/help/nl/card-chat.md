---
title: Chat over een to-do
area: cards
summary: Stel vragen over een to-do of pas het concept aan in een chat die bij die to-do hoort.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 8114d7232ea6409c
---
## Openen

Druk op **Chat** bij de to-do of kies de to-do in de lijst in de zijbalk. Tik of klik op de titel om die te bewerken.

Een to-do met een keuze per item, zoals **Houden** of **Opzeggen** bij een abonnement, toont die keuzes ook in de chat.

## E-mails in de chat

Elke e-mail toont alleen wat er nieuw in is. Eerdere berichten die erin worden geciteerd, zijn ingeklapt onder **Eerdere berichten**. Met **Lees de thread** open je de e-mails volledig.

## Wat er is gedaan

Terwijl The Machine bezig is, staat **Ermee bezig…** boven het berichtvak en zie je typstipjes in de chat. Als hij de browser gebruikt, zie je ook een kleine afbeelding van de pagina.

Wat er tijdens elke uitvoering gebeurt, staat op één rustige regel die meetelt, zoals '12 dingen gecontroleerd'. Open de regel om elke soort stap één keer te zien, met het aantal keer: 'Browser gebruikt op example.com · 7'. De regel vermeldt de site, nooit het adres, een opdracht of een bestand.

Met Claude Code verschijnen de stappen niet in de chat terwijl hij bezig is. De meest recente stap verschijnt dan boven de typstipjes, bijvoorbeeld 'E-mail lezen', en er staat niets boven het berichtvak.

Als The Machine stopt om je iets te vragen, verschijnt de vraag ook op een rustige regel, bijvoorbeeld 'Gevraagd: vandaag of maandag versturen?'. Je bericht eronder bevat alleen je antwoord.

To-do's die achter elkaar worden gesnoozed vanuit Todoist, TickTick, Microsoft To Do of Google Tasks, delen één regel in de chat. Open de regel om de tijd en bron van elke to-do te zien.

## Wat je kunt vragen

Voordat je iets schrijft, kan de chat maximaal drie suggesties tonen op basis van deze to-do, zoals 'Stel dinsdag om 10.00 uur voor'. Tik op een suggestie om die in het berichtvak te zetten. Daarna kun je die versturen of aanpassen. Als er geen passende suggesties zijn, worden er geen getoond.

- Over de thread, de mensen of de achtergrond: 'Wat vroegen ze de vorige keer?'
- Om het concept aan te passen: 'Maak het korter' of 'Noem de nieuwe datum'.

Een vraag wordt beantwoord zonder het concept aan te passen. Versturen doe je via de knoppen van de to-do. De chat verstuurt nooit een concept in hetzelfde antwoord waarin hij het heeft geschreven. Een wijziging die niemand anders bereikt, zoals een document opschonen, wordt meteen uitgevoerd, zonder extra **Bevestigen**. Alles wat verder gaat dan wat je hebt gevraagd, wacht op je akkoord. Een to-do met meerdere stappen blijft open tot elke stap is afgerond.

Kies **Annuleren** naast **Wacht op versturen** om een goedgekeurd bericht tegen te houden. Het blijft als concept bij de to-do staan. Kies **Bewerken** om het opnieuw te openen. Zodra het bericht **Versturen…** toont, kun je het hier niet meer annuleren.

Als je een Outlook-thread beantwoordt en snoozet, toont de to-do **Versturen…** en **Controleren of het verstuurd is…** terwijl Outlook de reactie bevestigt. Je kunt de reactie niet bewerken tijdens die controle. Als Outlook de reactie niet kan bevestigen, wordt de thread niet gesnoozed. Controleer Outlook voordat je opnieuw verstuurt.

Op een computer verstuur je met Enter of Ctrl+Enter (Cmd+Enter op een Mac). Met Shift+Enter begin je een nieuwe regel. Gebruik op een telefoon de verstuurknop.

## Als er iets niet klopt

Zeg het in de chat, bijvoorbeeld 'Ze zijn niet de CEO' of 'Ze werken niet meer bij het bedrijf'. The Machine corrigeert het bij de bron: een functie, bedrijf, titel, fase van een project, het project van de to-do of een regel die hij heeft geleerd. In de chat zie je wat er is gewijzigd, bijvoorbeeld 'Gecorrigeerd: Sams functie is Head of Sales, volgens de handtekening in de e-mail', met **Ongedaan maken**. Daarmee wordt de vorige waarde teruggezet, tenzij die inmiddels is gewijzigd.

Je andere concepten die op de verkeerde waarde zijn gebaseerd, worden één voor één opnieuw opgesteld. In de chat staat **Concept opnieuw opstellen na een correctie**. Concepten die je hebt bewerkt of goedgekeurd, en berichten die al worden verstuurd, blijven ongewijzigd. In het antwoord staat hoeveel er van elk zijn.

Op een GBrain-pagina wordt alleen het eigen gedeelte van The Machine aangepast. Wat je zelf hebt geschreven, blijft staan. Als The Machine niet kan bepalen waar iets vandaan komt, gebruikt hij je notitie om ervan te leren.

## Model en denkwerk

Onder het berichtvak toont de chat het model en het niveau van het denkwerk, bijvoorbeeld 'GPT-6.2 Sol' en 'Weinig denkwerk'. Tik op een van beide om alleen voor deze chat een andere optie te kiezen. Nieuwe chats gebruiken wat je hebt ingesteld in **Instellingen**, **Model** (zie [Model](model.md)).

**Snel**, onderaan het modelmenu, zorgt dat chats over to-do's sneller antwoorden, tegen ongeveer twee keer de kosten (of twee keer zoveel van je abonnement). Dit geldt voor de berichten die je verstuurt en voor **Doe het**, in al je chats over to-do's. Het geldt nooit voor werk op de achtergrond. Deze optie staat standaard uit en is grijs als het model deze niet ondersteunt.

## Een antwoord stoppen

Terwijl een antwoord wordt geschreven, verandert de verstuurknop in **Stoppen**. Daarmee beëindig je het antwoord meteen en behoud je wat er tot dan toe is geschreven, met de status **Gestopt**. Schrijf een nieuw bericht om verder te gaan of tik op **Opnieuw proberen**.

## Bestanden toevoegen

Tik op de paperclip, plak een screenshot of sleep bestanden naar de chat. Elk bestand verschijnt boven het berichtvak. Met × verwijder je het weer. Een bericht kan alleen uit bestanden bestaan.

- Afbeeldingen (PNG, JPEG, GIF, WebP) tot 5 MB gaan als afbeeldingen naar het model.
- Pdf's, tekstbestanden, spreadsheets (CSV) en Office-bestanden tot 10 MB: The Machine leest ze en kan ze aan een concept toevoegen.
- Maximaal 5 bestanden per bericht.

Bestanden blijven op je Machine en zijn net als je berichten versleuteld. Bestanden die je toevoegt maar nooit verstuurt, worden na een dag verwijderd. Je kunt ook bestanden toevoegen aan een nieuwe to-do via **Nieuwe to-do** (zie [Zelf een to-do maken](cards.md#make-one-yourself)).
