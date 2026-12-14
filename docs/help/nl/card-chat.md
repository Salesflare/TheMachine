---
title: Chat over een to-do
area: cards
summary: Stel vragen over een to-do of pas het concept aan in een chat die bij die to-do hoort.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 2999742c9ce20389
---
## Openen

Tik op **Chat** op de to-do of kies de to-do in de lijst in de zijbalk. Tik of klik op de titel om die te bewerken.

Een to-do met een keuze per item, zoals **Houden** of **Opzeggen** voor elk abonnement, toont die keuzes ook in de chat.

## E-mails in de chat

Elke e-mail toont alleen wat er nieuw in staat. Eerdere berichten die erin worden geciteerd, zijn samengevouwen onder **Eerdere berichten**. Met **Lees de thread** open je de e-mails volledig.

## Wat hij heeft gedaan

Terwijl hij bezig is, staat **Ermee bezig…** boven het berichtenveld en zie je typstipjes in de chat. Als hij de browser gebruikt, zie je ook een kleine afbeelding van de pagina.

Wat hij bij elke uitvoering doet, staat op één subtiele regel die meetelt, zoals '12 dingen gecontroleerd'. Open de regel om elk type stap één keer te zien, met het aantal keer: 'Browser gebruikt op example.com · 7'. De regel noemt de website, nooit het adres, een opdracht of een bestand.

Bij Claude Code verschijnen de stappen niet in de chat terwijl hij bezig is. De meest recente stap staat dan boven de typstipjes, bijvoorbeeld 'E-mail lezen', en er staat niets boven het berichtenveld.

Als hij is gestopt om je iets te vragen, staat de vraag ook op een subtiele regel, zoals 'Gevraagd: vandaag of maandag versturen?', en je bericht eronder bevat alleen je antwoord.

Snoozes achter elkaar vanuit Todoist, Microsoft To Do of Google Tasks staan in de chat op één regel. Open de regel om het tijdstip en de bron van elke snooze te zien.

## Wat je kunt vragen

Voordat je iets schrijft, kan de chat maximaal drie suggesties tonen op basis van deze to-do, zoals 'Stel dinsdag 10:00 voor'. Tik op een suggestie om die in het berichtenveld te zetten. Verstuur de suggestie of pas die aan. Als er geen passende suggesties zijn, worden er geen getoond.

- Over de thread, de mensen of de achtergrond: 'Wat vroegen ze de vorige keer?'
- Om het concept aan te passen: 'Maak het korter' of 'Noem de nieuwe datum'.

Een vraag krijgt antwoord en laat het concept ongemoeid. Versturen doe je met de knoppen van de to-do: de chat verstuurt nooit een concept in hetzelfde antwoord waarin hij het heeft geschreven. Een wijziging die je vraagt en die niemand anders bereikt, zoals een tekst opschonen in een document, wordt meteen uitgevoerd, zonder extra bevestiging. Voor alles wat verder gaat dan je hebt gevraagd, wacht hij op je akkoord. Een to-do met meerdere stappen blijft open tot elke stap is afgerond.

Kies **Annuleren** naast **Wacht op versturen** om een goedgekeurd bericht tegen te houden. Het blijft als concept bij de to-do staan. Kies **Bewerken** om het opnieuw te openen. Zodra het bericht **Versturen…** toont, kun je het hier niet meer tegenhouden.

Als je antwoordt op een Outlook-thread en die snoozet, toont de to-do **Versturen…** en **Controleren of het verstuurd is…** terwijl Outlook het antwoord bevestigt. Je kunt het antwoord tijdens deze controle niet bewerken. Als Outlook het niet kan bevestigen, wordt de thread niet gesnoozed. Controleer Outlook voordat je het opnieuw verstuurt.

Op een computer verstuur je met Enter of Ctrl+Enter (Cmd+Enter op een Mac). Met Shift+Enter begin je een nieuwe regel. Gebruik op een telefoon de verzendknop.

## Als er iets niet klopt

Zeg dat in de chat, bijvoorbeeld 'Diegene is niet de CEO' of 'Diegene werkt niet meer bij het bedrijf'. The Machine corrigeert het bij de bron: een rol, bedrijf, titel, projectfase, het project van de to-do of een regel die hij heeft geleerd. In de chat zie je wat er is veranderd, bijvoorbeeld 'Gecorrigeerd: Sams rol is Head of Sales, op basis van de e-mailhandtekening', met **Ongedaan maken**. Als de waarde intussen niet is gewijzigd, zet je die met Ongedaan maken terug op de oude waarde.

Je andere concepten die zijn gebaseerd op de verkeerde waarde, worden één voor één opnieuw opgesteld. In de chat staat **Het concept opnieuw maken na een correctie**. Concepten die je hebt bewerkt of goedgekeurd, en berichten die worden verstuurd, blijven ongewijzigd. In het antwoord staat hoeveel het er van elk zijn.

Op een GBrain-pagina wordt alleen de eigen sectie van The Machine aangepast. Wat je daar hebt geschreven, blijft staan. Als hij niet kan bepalen waar iets vandaan komt, leert hij in plaats daarvan van je notitie.

## Model en denkwerk

Onder het berichtenveld toont de chat het model en het denkwerkniveau, bijvoorbeeld 'GPT-6.2 Sol' en 'Weinig denkwerk'. Tik op een van beide om alleen voor deze chat iets anders te kiezen. Nieuwe chats gebruiken wat je hebt ingesteld in **Instellingen**, **Model** (zie [Model](model.md)).

**Snel**, onderaan het modelmenu, zorgt dat chats over to-do's sneller antwoorden, tegen ongeveer dubbele kosten (of twee keer zoveel van je abonnement). Dit geldt voor berichten die je verstuurt en voor Doe het, in al je chats over to-do's, maar nooit voor werk op de achtergrond. Standaard staat dit uit. Voor modellen die deze optie niet hebben, is die grijs weergegeven.

## Een antwoord stoppen

Terwijl een antwoord wordt geschreven, verandert de verzendknop in **Stoppen**. Hiermee beëindig je het antwoord meteen en behoud je wat er tot dat moment is geschreven, met de markering **Gestopt**. Schrijf een nieuw bericht om verder te gaan, of tik op **Opnieuw proberen**.

## Bestanden toevoegen

Tik op de paperclip, plak een screenshot of sleep bestanden naar de chat. Elk bestand staat boven het berichtenveld. Tik op × om het te verwijderen. Een bericht mag alleen uit bestanden bestaan.

- Afbeeldingen (PNG, JPEG, GIF, WebP) van maximaal 5 MB worden als afbeeldingen naar het model gestuurd.
- Pdf's, tekstbestanden, spreadsheets (CSV) en Office-bestanden van maximaal 10 MB: The Machine leest ze en kan ze aan een concept toevoegen.
- Maximaal 5 bestanden per bericht.

Bestanden blijven op je Machine en zijn versleuteld, net als je berichten. Bestanden die je toevoegt maar niet verstuurt, worden na een dag verwijderd. Je kunt ook bestanden toevoegen aan een nieuwe to-do via **Nieuwe to-do** (zie [Zelf een to-do maken](cards.md#make-one-yourself)).
