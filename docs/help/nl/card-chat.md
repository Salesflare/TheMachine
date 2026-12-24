---
title: Chat over een to-do
area: cards
summary: Stel een vraag over een to-do of wijzig het concept in de chat die bij die to-do hoort.
covers: card-chat
code: dashboard.html, assistant.py, machine/chat_files.py, machine/learning/corrections.py
order: 4
translated: af7818c7086bc219
---
## Openen

Tik op **Chat** bij de to-do of kies de to-do in de lijst in de zijbalk. Tik of klik op de titel om die te bewerken.

Bij een to-do met een keuze per item, zoals **Houden** of **Opzeggen** bij een abonnement, zie je die keuzes ook in de chat.

## E-mails in de chat

Elke e-mail toont alleen wat er nieuw in staat. Eerdere berichten die erin worden geciteerd, staan ingeklapt onder **Eerdere berichten**. Met **Lees de thread** open je de volledige e-mails.

## Wat er gebeurt

Terwijl de assistent bezig is, zie je typstippen in de chat en wordt **Versturen** vervangen door **Stoppen**. Duurt het antwoord even, dan zie je naast de stippen hoelang het al duurt en waarom de assistent wacht als de AI het druk heeft. Als de assistent de browser gebruikt, zie je ook een kleine afbeelding van de pagina.

Wat er tijdens elke uitvoering gebeurt, wordt weergegeven als één rustige regel die meetelt, zoals ‘12 dingen gecontroleerd’. Open de regel om elke soort stap één keer te zien, met het aantal keer erbij: ‘Browser gebruikt op example.com · 7’. De regel vermeldt de sitenaam, nooit het adres, een opdracht of een bestand.

Bij Claude Code verschijnen de stappen niet in de chat terwijl het bezig is. In plaats daarvan zie je de meest recente stap naast de typstippen, bijvoorbeeld ‘De e-mail lezen’.

Als de assistent is gestopt om je iets te vragen, verschijnt de vraag ook als rustige regel, bijvoorbeeld ‘Gevraagd: vandaag of maandag versturen?’. Je bericht eronder bevat alleen je antwoord.

Snoozes achter elkaar vanuit Todoist, TickTick, Microsoft To Do of Google Tasks staan samen op één regel in de chat. Open de regel om het tijdstip en de bron van elke snooze te zien.

## Wat je kunt vragen

Voordat je iets typt, kan de chat maximaal drie suggesties tonen op basis van deze to-do, zoals ‘Stel dinsdag om 10.00 uur voor’. Tik op een suggestie om die in het berichtveld te zetten. Je kunt de tekst daarna versturen of aanpassen. Als er geen passende suggesties zijn, worden er geen getoond.

- Over de thread, de betrokkenen of de achtergrond: ‘Wat vroegen ze de vorige keer?’
- Om het concept aan te passen: ‘Maak het korter’ of ‘Noem de nieuwe datum’.

Een vraag krijgt antwoord en laat het concept ongemoeid. Versturen kan alleen via de knoppen van de to-do. De chat verstuurt nooit een concept in hetzelfde antwoord waarin het is opgesteld. Een wijziging die niemand anders bereikt, zoals een document opschonen, wordt meteen doorgevoerd, zonder extra bevestiging. Voor alles wat verder gaat dan wat je hebt gevraagd, wacht de assistent op je akkoord. Een to-do met meerdere stappen blijft open totdat elke stap is afgerond.

Als je Machine al een antwoord heeft verstuurd op dezelfde e-mail, vanuit hetzelfde account en naar dezelfde personen, inclusief Cc en Bcc, zie je wanneer dat was bij **Al beantwoord**. Open de link om de eerdere to-do te bekijken. Je kunt nog steeds een vervolg sturen. Alleen een overeenkomend onderwerp is nooit genoeg om deze melding te tonen.

Kies **Annuleren** naast **Wacht op versturen** om een goedgekeurd bericht tegen te houden. Het blijft als concept op de to-do staan. Kies **Bewerken** om het opnieuw te openen. Zodra het bericht **Versturen…** toont, kun je het hier niet meer annuleren.

Als je antwoordt op een Outlook-thread en die snoozet, toont de to-do **Versturen…** en **Controleren of het verstuurd is…** terwijl Outlook het antwoord bevestigt. Je kunt het antwoord tijdens die controle niet bewerken. Als Outlook het niet kan bevestigen, wordt de thread niet gesnoozed. Controleer Outlook voordat je het opnieuw verstuurt.

Op een computer verstuur je het bericht met Enter of Ctrl+Enter (Cmd+Enter op een Mac). Met Shift+Enter begin je een nieuwe regel. Gebruik op een telefoon de verstuurknop.

## Als er iets niet klopt

Zeg het in de chat, bijvoorbeeld ‘Die persoon is geen CEO’ of ‘Die persoon is niet meer in dienst’. The Machine past de informatie aan bij de bron: een rol, bedrijf, titel, projectfase, het project van de to-do of een regel die hij heeft geleerd. In de chat zie je wat er is gewijzigd, bijvoorbeeld ‘Gecorrigeerd: Sams rol is Head of Sales, volgens de e-mailhandtekening’, met **Ongedaan maken**. Daarmee herstel je de oude waarde, tenzij die inmiddels is gewijzigd.

Andere concepten die op de verkeerde waarde zijn gebaseerd, worden één voor één opnieuw opgesteld. In de chat ervan staat **Concept opnieuw opstellen na een correctie**. Concepten die je hebt bewerkt of goedgekeurd en berichten die al worden verstuurd, blijven ongewijzigd. In het antwoord staat hoeveel er van elk zijn.

Op een GBrain-pagina wordt alleen het eigen gedeelte van The Machine aangepast. Wat je daar hebt geschreven, blijft staan. Als de assistent niet kan achterhalen waar iets vandaan komt, leert hij in plaats daarvan van je notitie.

## Model en denkwerk

Onder het berichtveld toont de chat het model en het denkwerkniveau, bijvoorbeeld ‘GPT-6.2 Sol’ en ‘Weinig denkwerk’. Tik op een van beide om alleen voor deze chat iets anders te kiezen. Nieuwe chats gebruiken wat je hebt ingesteld via **Instellingen** en **Model** (zie [Model](model.md)).

Met **Snel**, onderaan het modelmenu, reageren chats over to-do's sneller. Dat kost ongeveer twee keer zoveel (of twee keer zoveel van je abonnement). Dit geldt voor berichten die je verstuurt en voor Doe het, in al je chats over to-do's, maar nooit voor werk op de achtergrond. Deze optie staat standaard uit en is grijs als het model dit niet ondersteunt.

## Een antwoord stoppen

Terwijl de assistent een antwoord schrijft, verandert de verstuurknop in **Stoppen**. Stoppen beëindigt het antwoord meteen en bewaart wat er tot dan toe is geschreven, met de markering **Gestopt**. Schrijf een nieuw bericht om verder te gaan of tik op **Opnieuw proberen**.

Als de AI-dienst overbelast is of even niet reageert, vertelt de chat waarom en gaat hij vanzelf verder. Je kunt nog steeds op **Stoppen** drukken als je niet wilt dat de assistent doorgaat.

## Bestanden toevoegen

Tik op de paperclip, plak een screenshot of sleep bestanden naar de chat. Elk bestand verschijnt boven het berichtveld. Tik op × om het weer te verwijderen. Een bericht mag alleen uit bestanden bestaan.

- Afbeeldingen (PNG, JPEG, GIF, WebP) tot 5 MB worden als afbeeldingen naar het model gestuurd.
- Pdf's, tekstbestanden, spreadsheets (CSV) en Office-bestanden tot 10 MB: The Machine leest ze en kan ze aan een concept toevoegen.
- Maximaal 5 bestanden per bericht.

Bestanden blijven op je Machine staan en zijn versleuteld, net als je berichten. Bestanden die je toevoegt maar nooit verstuurt, worden na een dag verwijderd. Je kunt ook bestanden toevoegen aan een nieuwe to-do via **Nieuwe to-do** (zie [Zelf een to-do maken](cards.md#make-one-yourself)).
