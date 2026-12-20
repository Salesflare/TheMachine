---
title: To-do-chat
area: cards
summary: Stel vragen over een to-do of wijzig het concept in de chat die bij die to-do hoort.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 2aee521cba03c5e8
---
## Openen

Tik op **Chat** bij de to-do of kies de to-do in de lijst in de zijbalk. Tik of klik op de titel om die te bewerken.

Bij een to-do met een keuze per item, zoals **Houden** of **Opzeggen** bij elk abonnement, zie je die keuzes ook in de chat.

## E-mails in de chat

Elke e-mail toont alleen wat er nieuw in is. Eerdere berichten die erin worden geciteerd, staan ingeklapt onder **Eerdere berichten**. Met **Lees de thread** open je de volledige e-mails.

## Wat hij doet

Terwijl hij bezig is, zie je typstipjes in de chat en vervangt **Stoppen** de knop Versturen. Als het antwoord even op zich laat wachten, zie je naast de stipjes hoelang hij al bezig is en waarom hij wacht als de AI het druk heeft. Als hij de browser gebruikt, zie je ook een kleine afbeelding van de pagina.

Wat hij bij elke uitvoering doet, zie je op één rustige regel met een teller, zoals ‘12 dingen gecontroleerd’. Open de regel om elk soort stap één keer te zien, met het aantal keer dat die is uitgevoerd: ‘Browser gebruikt op example.com · 7’. De regel noemt de site, nooit het adres, een opdracht of een bestand.

Bij Claude Code verschijnen de stappen pas in de chat als hij klaar is. De meest recente stap staat ondertussen naast de typstipjes, bijvoorbeeld ‘De e-mail lezen’.

Als hij is gestopt om je iets te vragen, zie je de vraag ook op een rustige regel, bijvoorbeeld ‘Gevraagd: vandaag of maandag versturen?’. Je bericht eronder bevat alleen je antwoord.

To-do's die achter elkaar worden gesnoozed vanuit Todoist, TickTick, Microsoft To Do of Google Tasks, staan samen op één regel in de chat. Open de regel om de tijd en bron van elke to-do te zien.

## Wat je kunt vragen

Voordat je iets typt, kan de chat maximaal drie suggesties tonen op basis van deze to-do, zoals ‘Stel dinsdag om 10.00 uur voor’. Tik op een suggestie om die in het berichtvak te zetten. Daarna kun je het bericht versturen of aanpassen. Als er geen passende suggesties zijn, zie je er geen.

- Over de thread, de mensen of de achtergrond: ‘Wat vroegen ze de vorige keer?’
- Om het concept aan te passen: ‘Maak het korter’ of ‘Vermeld de nieuwe datum’.

Op een vraag krijg je antwoord; het concept blijft ongewijzigd. Je verstuurt berichten met de knoppen van de to-do. De chat verstuurt nooit een concept in hetzelfde antwoord waarin hij het heeft opgesteld. Een wijziging die je vraagt en die niemand anders bereikt, zoals een document opschonen, wordt meteen doorgevoerd, zonder extra bevestiging. Voor alles wat verder gaat dan je hebt gevraagd, wacht hij op je akkoord. Een to-do met meerdere stappen blijft open tot alle stappen zijn afgerond.

Als je Machine al heeft geantwoord op dezelfde e-mail, vanaf hetzelfde account en aan dezelfde mensen, inclusief Cc en Bcc, zie je wanneer dat was bij **Al beantwoord**. Open de link om de eerdere to-do te bekijken. Je kunt nog steeds een vervolgbericht versturen. Alleen een overeenkomend onderwerp is nooit genoeg om deze melding te tonen.

Kies **Annuleren** naast **Wacht op versturen** om een goedgekeurd bericht tegen te houden. Het blijft als concept bij de to-do staan. Kies **Bewerken** om het opnieuw te openen. Zodra **Versturen…** wordt weergegeven, is het te laat om het hier te annuleren.

Als je een Outlook-thread beantwoordt en snoozet, toont de to-do **Versturen…** en **Controleren of het verstuurd is…** terwijl Outlook het antwoord bevestigt. Je kunt het antwoord tijdens die controle niet bewerken. Als Outlook het niet kan bevestigen, wordt de thread niet gesnoozed. Controleer Outlook voordat je het opnieuw verstuurt.

Op een computer verstuur je met Enter of Ctrl+Enter (Cmd+Enter op een Mac) je bericht. Met Shift+Enter begin je een nieuwe regel. Gebruik op een telefoon de verstuurknop.

## Als er iets niet klopt

Zeg het in de chat, bijvoorbeeld ‘Diegene is geen CEO’ of ‘Diegene werkt niet meer bij het bedrijf’. Je Machine past de informatie direct bij de bron aan: een functie, bedrijf, titel, projectfase, het project van de to-do of een regel die hij heeft geleerd. In de chat zie je wat er is gewijzigd, bijvoorbeeld ‘Gecorrigeerd: Sams functie is Head of Sales, op basis van de e-mailhandtekening’, met **Ongedaan maken**. Daarmee wordt de oude waarde teruggezet, tenzij die intussen is gewijzigd.

Andere concepten die op de verkeerde waarde zijn gebaseerd, worden één voor één opnieuw opgesteld. In hun chat staat **Concept opnieuw maken na een correctie**. Concepten die je hebt bewerkt of goedgekeurd, en berichten die worden verstuurd, blijven ongewijzigd. In het antwoord staat hoeveel concepten er van elk soort zijn.

Op een GBrain-pagina wordt alleen het eigen gedeelte van The Machine gewijzigd. Wat je zelf hebt geschreven, blijft staan. Als hij niet kan achterhalen waar iets vandaan komt, leert hij in plaats daarvan van je opmerking.

## Model en denkwerk

Onder het berichtvak toont de chat het model en het denkwerkniveau, bijvoorbeeld ‘GPT-6.2 Sol’ en ‘Weinig denkwerk’. Tik op een van beide om alleen voor deze chat iets anders te kiezen. Nieuwe chats gebruiken wat je hebt ingesteld in **Instellingen**, bij **Model** (zie [Model](model.md)).

**Snel**, onderaan het modelmenu, zorgt dat to-do-chats sneller antwoorden, tegen ongeveer dubbele kosten (of twee keer zoveel van je abonnement). Dit geldt voor berichten die je verstuurt en voor ‘Doe het’, in al je to-do-chats. Het geldt niet voor werk op de achtergrond. Deze optie staat standaard uit en is grijs als het model deze niet ondersteunt.

## Een antwoord stoppen

Terwijl een antwoord wordt geschreven, verandert de verstuurknop in **Stoppen**. Daarmee stop je het meteen en behoud je wat er tot dan toe is geschreven, met de status **Gestopt**. Schrijf een nieuw bericht om verder te gaan of tik op **Opnieuw proberen**.

Als de AI-dienst overbelast is of even niet reageert, vertelt de chat waarom en gaat hij vanzelf verder. Je kunt nog steeds op **Stoppen** drukken als je niet meer wilt dat hij verdergaat.

## Bestanden toevoegen

Tik op de paperclip, plak een screenshot of sleep bestanden naar de chat. Elk bestand staat boven het berichtvak. Tik op × om het weer te verwijderen. Een bericht kan alleen uit bestanden bestaan.

- Afbeeldingen (PNG, JPEG, GIF, WebP) van maximaal 5 MB gaan als afbeeldingen naar het model.
- Pdf's, tekstbestanden, spreadsheets (CSV) en Office-bestanden van maximaal 10 MB: The Machine leest ze en kan ze aan een concept toevoegen.
- Maximaal 5 bestanden per bericht.

Bestanden blijven op je Machine en zijn net als je berichten versleuteld. Bestanden die je toevoegt maar nooit verstuurt, worden na een dag verwijderd. Je kunt ook bestanden toevoegen aan een nieuwe to-do via **Nieuwe to-do** (zie [Zelf een to-do maken](cards.md#make-one-yourself)).
