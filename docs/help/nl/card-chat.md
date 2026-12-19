---
title: Chat over een to-do
area: cards
summary: Stel vragen over een to-do of pas het concept aan in een chat die bij die to-do hoort.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: b11640313619593c
---
## Openen

Tik op **Chat** bij de to-do of kies de to-do in de lijst in de zijbalk. Tik of klik op de titel om die te bewerken.

Bij een to-do met keuzes per item, zoals **Houden** of **Opzeggen** per abonnement, zie je die keuzes ook in de chat.

## E-mails in de chat

Elke e-mail toont alleen wat er nieuw in staat. Eerdere berichten die erin worden geciteerd, staan ingeklapt onder **Eerdere berichten**. Met **Lees de thread** open je de e-mails volledig.

## Wat de chat doet

Terwijl de chat bezig is, staat **Ermee bezig…** boven het berichtenveld en zie je typstipjes in de chat. Als de chat de browser gebruikt, zie je ook een kleine afbeelding van de pagina.

Wat er tijdens elke uitvoering gebeurt, staat op één subtiele regel die meetelt, zoals ‘12 dingen gecontroleerd’. Open de regel om elke soort stap één keer te zien, met het aantal keer dat die is uitgevoerd: ‘Browser gebruikt op example.com · 7’. De regel vermeldt de site, nooit het adres, een opdracht of een bestand.

Bij Claude Code verschijnen de stappen niet in de chat terwijl het bezig is. De laatste stap staat dan boven de typstipjes, bijvoorbeeld ‘De e-mail lezen’, en er staat niets boven het berichtenveld.

Als de chat pauzeert om je iets te vragen, staat de vraag ook op een subtiele regel, bijvoorbeeld ‘Gevraagd: vandaag of maandag versturen?’. Je bericht eronder bevat alleen je antwoord.

To-do's die achter elkaar worden gesnoozed vanuit Todoist, TickTick, Microsoft To Do of Google Tasks, delen één regel in de chat. Open de regel om het tijdstip en de bron van elke snooze te zien.

## Wat je kunt vragen

Voordat je iets schrijft, kan de chat maximaal drie suggesties tonen op basis van deze to-do, zoals ‘Stel dinsdag om 10:00 voor’. Tik op een suggestie om die in het berichtenveld te zetten. Je kunt de tekst versturen of aanpassen. Als er geen passende suggestie is, worden er geen getoond.

- Over de thread, de mensen of de achtergrond: ‘Wat vroegen ze de vorige keer?’
- Om het concept aan te passen: ‘Maak het korter’ of ‘Noem de nieuwe datum’.

Een vraag wordt beantwoord zonder het concept aan te passen. Versturen doe je met de knoppen van de to-do. De chat verstuurt nooit een concept in hetzelfde antwoord waarin het is opgesteld. Een aanpassing die niemand anders bereikt, zoals iets opruimen in een document, wordt meteen uitgevoerd, zonder extra bevestiging. Voor alles wat verder gaat dan je hebt gevraagd, wordt op je akkoord gewacht. Een to-do met meer dan één stap blijft open tot alle stappen zijn afgerond.

Als je Machine al op dezelfde e-mail heeft geantwoord vanuit hetzelfde account aan dezelfde mensen, inclusief Cc en Bcc, zie je wanneer dat was bij **Al beantwoord**. Open de link om de eerdere to-do te bekijken. Je kunt nog steeds een vervolgbericht versturen. Alleen een overeenkomend onderwerp is nooit genoeg om deze melding te tonen.

Kies **Annuleren** naast **Wacht op versturen** om een goedgekeurd bericht tegen te houden. Het blijft als concept bij de to-do staan. Kies **Bewerken** om het opnieuw te openen. Zodra het bericht **Versturen…** toont, kun je het hier niet meer annuleren.

Wanneer je antwoordt op een Outlook-thread en die snoozet, toont de to-do **Versturen…** en **Controleren of het verstuurd is…** terwijl Outlook het antwoord bevestigt. Je kunt het antwoord tijdens deze controle niet bewerken. Als Outlook het niet kan bevestigen, wordt de thread niet gesnoozed. Controleer Outlook voordat je het opnieuw verstuurt.

Op een computer verstuur je met Enter of Ctrl+Enter (Cmd+Enter op een Mac). Met Shift+Enter begin je een nieuwe regel. Gebruik op een telefoon de verstuurknop.

## Als er iets niet klopt

Zeg het in de chat, bijvoorbeeld ‘Die persoon is geen CEO’ of ‘Die persoon is niet meer bij het bedrijf’. Je Machine past het aan bij de bron: een functie, bedrijf, titel, projectfase, het project van de to-do of een regel die hij heeft geleerd. De chat toont wat er is aangepast, bijvoorbeeld ‘Aangepast: Sams functie is Head of Sales, volgens de e-mailhandtekening’, met **Ongedaan maken**. Daarmee wordt de oude waarde teruggezet, tenzij die intussen is gewijzigd.

Andere concepten die op de verkeerde waarde zijn gebaseerd, worden één voor één opnieuw opgesteld. In de chat staat dan **Concept opnieuw maken na een aanpassing**. Concepten die je hebt bewerkt of goedgekeurd, en berichten die worden verstuurd, blijven ongewijzigd. Het antwoord vermeldt hoeveel er van elk zijn.

Op een GBrain-pagina wordt alleen de eigen sectie van The Machine aangepast. Wat je daar hebt geschreven, blijft staan. Als de chat niet kan achterhalen waar iets vandaan komt, leert hij het van je opmerking.

## Model en denkwerk

Onder het berichtenveld toont de chat het model en het niveau van het denkwerk, bijvoorbeeld ‘GPT-6.2 Sol’ en ‘Weinig denkwerk’. Tik op een van beide om alleen voor deze chat iets anders te kiezen. Nieuwe chats gebruiken wat je hebt ingesteld in **Instellingen**, onder **Model** (zie [Model](model.md)).

**Snel**, onderaan het modelmenu, zorgt dat chats over to-do's sneller antwoorden, tegen ongeveer dubbele kosten (of twee keer zoveel van je abonnement). Dit geldt voor berichten die je verstuurt en voor Doe het, in al je chats over to-do's, maar nooit voor werk op de achtergrond. Deze optie staat standaard uit en is grijs als een model deze niet ondersteunt.

## Een antwoord stoppen

Terwijl een antwoord wordt geschreven, verandert de verstuurknop in **Stoppen**. Daarmee stop je het meteen en bewaar je wat er tot dan toe is geschreven, met de status **Gestopt**. Stuur een nieuw bericht om verder te gaan of tik op **Opnieuw proberen**.

Als de AI-dienst overbelast is of tijdelijk niet reageert, vertelt de chat waarom en gaat hij vanzelf verder. Je kunt nog steeds op **Stoppen** drukken als je niet wilt dat hij verdergaat.

## Bestanden toevoegen

Tik op de paperclip, plak een screenshot of sleep bestanden naar de chat. Elk bestand verschijnt boven het berichtenveld. Tik op × om het weer te verwijderen. Een bericht mag alleen uit bestanden bestaan.

- Afbeeldingen (PNG, JPEG, GIF, WebP) van maximaal 5 MB gaan als afbeeldingen naar het model.
- PDF's, tekstbestanden, spreadsheets (CSV) en Office-bestanden van maximaal 10 MB: The Machine leest ze en kan ze aan een concept toevoegen.
- Maximaal 5 bestanden per bericht.

Bestanden blijven op je Machine staan en zijn versleuteld, net als je berichten. Bestanden die je toevoegt maar nooit verstuurt, worden na een dag verwijderd. Je kunt ook bestanden toevoegen aan een nieuwe to-do via **Nieuwe to-do** (zie [Zelf een to-do maken](cards.md#make-one-yourself)).
