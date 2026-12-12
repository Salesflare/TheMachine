---
title: Chat over een to-do
area: cards
summary: Stel vragen over een to-do of wijzig het concept in de chat die erbij hoort.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: da64992ae7aec8b6
---
## Openen

Tik op **Chat** bij de to-do of kies de to-do in de lijst in de zijbalk. Tik of klik op de titel om die te bewerken.

Bij een to-do met keuzes per item, zoals **Houden** of **Opzeggen** bij elk abonnement, zie je die keuzes ook in de chat.

## E-mails in de chat

Elke e-mail toont alleen wat er nieuw in is. Eerdere berichten waarnaar wordt verwezen, zijn ingeklapt onder **Eerdere berichten**. Met **Lees de thread** open je de e-mails volledig.

## Wat er gebeurt

Terwijl de chat bezig is, staat **Ermee bezig…** boven het invoerveld en zie je typstippen in de chat. Als de chat de browser gebruikt, zie je ook een kleine afbeelding van de pagina.

Wat er bij elke uitvoering gebeurt, verschijnt als één rustige regel met een oplopende teller, zoals "12 dingen gecontroleerd". Open de regel om elke stap één keer te zien, met het aantal keer dat die is uitgevoerd: "Browser gebruikt op example.com · 7". De regel vermeldt de sitenaam, nooit het adres, een opdracht of een bestand.

Met Claude Code verschijnen de stappen niet in de chat terwijl het bezig is. De meest recente stap verschijnt in plaats daarvan boven de typstippen, bijvoorbeeld "E-mail lezen". Boven het invoerveld verschijnt niets.

Als de chat is gestopt om je iets te vragen, verschijnt de vraag ook als rustige regel, bijvoorbeeld "Gevraagd: Vandaag of maandag versturen?". Je bericht eronder bevat alleen je antwoord.

## Wat je kunt vragen

Voordat je iets typt, kan de chat maximaal drie suggesties tonen op basis van deze to-do, zoals "Stel dinsdag om 10.00 uur voor". Tik op een suggestie om die in het invoerveld te zetten. Je kunt die meteen versturen of aanpassen. Als geen enkele suggestie past, worden er geen getoond.

- Over de thread, de mensen of de achtergrond: "Wat hebben ze de vorige keer gevraagd?"
- Om het concept aan te passen: "Maak het korter" of "Noem de nieuwe datum".

Op een vraag krijg je antwoord en het concept blijft ongewijzigd. Versturen doe je met de knoppen van de to-do. De chat verstuurt nooit een concept in hetzelfde antwoord waarin het is opgesteld. Een wijziging waar niemand anders iets van merkt, zoals een document opruimen, gebeurt meteen, zonder extra bevestiging. Voor alles wat verder gaat dan wat je hebt gevraagd, wacht de chat op je akkoord. Een to-do met meerdere stappen blijft open tot alle stappen zijn afgerond.

Kies **Annuleren** naast **Wacht op versturen** om een goedgekeurd bericht tegen te houden. Het blijft als concept bij de to-do staan. Kies **Bewerken** om het opnieuw te openen. Zodra het bericht **Versturen…** toont, kun je het hier niet meer annuleren.

Als je antwoordt op een Outlook-thread en die snoozet, toont de to-do **Versturen…** en **Controleren of het verstuurd is…** terwijl Outlook het antwoord bevestigt. Je kunt het antwoord niet bewerken zolang dit wordt gecontroleerd. Als Outlook het niet kan bevestigen, wordt de thread niet gesnoozed. Controleer Outlook voordat je het opnieuw verstuurt.

Op een computer verstuur je met Enter of Ctrl+Enter (Cmd+Enter op een Mac). Met Shift+Enter begin je een nieuwe regel. Gebruik op een telefoon de verstuurknop.

## Als er iets niet klopt

Zeg het in de chat, bijvoorbeeld "Hij is niet de CEO" of "Hij werkt niet meer bij het bedrijf". The Machine past het aan bij de bron: een rol, bedrijf, titel, projectfase, het project van de to-do of een regel die hij heeft geleerd. De chat toont wat er is veranderd, bijvoorbeeld "Gecorrigeerd: Sams rol is Head of Sales, volgens zijn e-mailhandtekening", met **Ongedaan maken**. Daarmee wordt de oude waarde teruggezet, tenzij die intussen is veranderd.

Andere concepten die op de verkeerde waarde zijn gebaseerd, worden één voor één opnieuw opgesteld. In de chat staat **Concept opnieuw opstellen na een correctie**. Concepten die je hebt bewerkt of goedgekeurd, en berichten die al worden verstuurd, blijven ongewijzigd. In het antwoord staat hoeveel er van elk zijn.

Op een GBrain-pagina verandert alleen de eigen sectie van The Machine. Wat je daar zelf hebt geschreven, blijft staan. Als The Machine niet kan achterhalen waar iets vandaan komt, leert hij ervan op basis van je notitie.

## Model en denkwerk

Onder het invoerveld toont de chat het model en het denkwerkniveau, bijvoorbeeld "GPT-6.2 Sol" en "Weinig denkwerk". Tik op een van beide om alleen voor deze chat iets anders te kiezen. Nieuwe chats gebruiken wat je hebt ingesteld bij **Instellingen**, onder **Model** (zie [Model](model.md)).

Met **Snel**, onderaan het modelmenu, antwoorden chats over to-do's sneller. Dat kost ongeveer twee keer zoveel (of verbruikt twee keer zoveel van je abonnement). Dit geldt voor de berichten die je verstuurt en voor Doe het, in al je chats over to-do's, maar niet voor werk op de achtergrond. Standaard staat deze optie uit. Voor modellen die de optie niet ondersteunen, is die grijs.

## Een antwoord stoppen

Terwijl een antwoord wordt geschreven, verandert de verstuurknop in **Stoppen**. Daarmee wordt het meteen gestopt en blijft staan wat er tot dat moment is geschreven, met de markering **Gestopt**. Schrijf een nieuw bericht om verder te gaan of tik op **Opnieuw proberen**.

## Bestanden toevoegen

Tik op de paperclip, plak een screenshot of sleep bestanden naar de chat. Elk bestand verschijnt boven het invoerveld. Tik op × om het te verwijderen. Een bericht kan alleen uit bestanden bestaan.

- Afbeeldingen (PNG, JPEG, GIF, WebP) tot 5 MB gaan als afbeeldingen naar het model.
- PDF's, tekstbestanden, spreadsheets (CSV) en Office-bestanden tot 10 MB: The Machine leest ze en kan ze aan een concept toevoegen.
- Maximaal 5 bestanden per bericht.

Bestanden blijven op je Machine staan en zijn versleuteld, net als je berichten. Bestanden die je toevoegt maar nooit verstuurt, worden na een dag verwijderd. Je kunt ook bestanden toevoegen aan een nieuwe to-do via **Nieuwe to-do** (zie [Zelf een to-do maken](cards.md#make-one-yourself)).
