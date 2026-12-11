---
title: Chat over een to-do
area: cards
summary: Stel vragen over een to-do of pas het concept ervan aan in een chat die bij die to-do hoort.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 9a467eebc7f4d2ec
---
## Openen

Tik op **Chat** bij de to-do of kies de to-do in de lijst in de zijbalk. Tik of klik op de titel om die aan te passen.

Bij een to-do met een keuze per onderdeel, zoals **Houden** of **Opzeggen** bij elk abonnement, zie je die keuzes ook in de chat.

## E-mails in de chat

Elke e-mail toont alleen wat er nieuw in staat. De eerdere berichten die erin worden geciteerd, zijn ingeklapt onder **Eerdere berichten**. Met **Lees de thread** open je de e-mails volledig.

## Wat er gebeurt

Terwijl The Machine bezig is, staat **Ermee bezig…** boven het berichtenveld en zie je typstipjes in de chat. Als hij de browser gebruikt, zie je ook een kleine afbeelding van de pagina.

Wat er tijdens elke uitvoering gebeurt, staat op één rustige regel met een oplopende teller, zoals ‘12 dingen gecontroleerd’. Open de regel om elke stap één keer te zien, met het aantal keer dat die is uitgevoerd: ‘Browser gebruikt op example.com · 7’. De regel noemt de website, nooit het adres, een opdracht of een bestand.

Bij Claude Code verschijnen de stappen niet in de chat terwijl hij bezig is. De meest recente stap staat dan boven de typstipjes, bijvoorbeeld ‘E-mail lezen’, en er staat niets boven het berichtenveld.

Als The Machine is gestopt om je iets te vragen, zie je de vraag ook op een rustige regel, bijvoorbeeld ‘Gevraagd: vandaag of maandag versturen?’. Je bericht eronder bevat alleen je antwoord.

## Wat je kunt vragen

Voordat je iets typt, kan de chat maximaal drie suggesties geven op basis van deze to-do, zoals ‘Stel dinsdag om 10.00 uur voor’. Tik op een suggestie om die in het berichtenveld te zetten. Je kunt de tekst daarna versturen of aanpassen. Als er geen passende suggesties zijn, worden er geen getoond.

- Over de thread, de mensen of de achtergrond: ‘Wat hebben ze de vorige keer gevraagd?’
- Om het concept aan te passen: ‘Maak het korter’ of ‘Noem de nieuwe datum’.

Een vraag wordt beantwoord zonder het concept aan te passen. Versturen doe je met de knoppen van de to-do. De chat verstuurt nooit een concept in hetzelfde antwoord waarin het is geschreven. Een wijziging die je vraagt en die niemand anders bereikt, zoals een document opschonen, wordt meteen uitgevoerd, zonder extra bevestiging. Alles wat verder gaat dan je vraag, wacht op je akkoord. Een to-do met meerdere stappen blijft open tot elke stap is afgerond.

Kies **Annuleren** naast **Wacht op versturen** om een goedgekeurd bericht tegen te houden. Het blijft als concept bij de to-do staan. Kies **Bewerken** om het opnieuw te openen. Zodra het bericht **Versturen…** toont, kun je het hier niet meer annuleren.

Op een computer verstuur je het bericht met Enter of Ctrl+Enter (Cmd+Enter op een Mac). Met Shift+Enter begin je een nieuwe regel. Gebruik op een telefoon de verstuurknop.

## Als er iets niet klopt

Zeg het in de chat, bijvoorbeeld ‘Ze zijn niet de CEO’ of ‘Ze werken niet meer bij het bedrijf’. The Machine herstelt de informatie bij de bron: een rol, bedrijf, functietitel, projectfase, het project van de to-do of een regel die hij heeft geleerd. In de chat zie je wat er is aangepast, bijvoorbeeld ‘Gecorrigeerd: Sams rol is Head of Sales, op basis van de e-mailhandtekening’, met **Ongedaan maken**. Daarmee zet je de oude waarde terug, tenzij die intussen is gewijzigd.

Je andere concepten die op de verkeerde waarde zijn gebaseerd, worden één voor één opnieuw opgesteld. In hun chat staat **Concept opnieuw opstellen na een correctie**. Concepten die je hebt aangepast of goedgekeurd, en concepten die worden verstuurd, blijven ongewijzigd. In het antwoord staat hoeveel er van elk zijn.

Op een GBrain-pagina wordt alleen het eigen gedeelte van The Machine aangepast. Wat je daar hebt geschreven, blijft staan. Als The Machine niet kan achterhalen waar iets vandaan komt, leert hij in plaats daarvan van je opmerking.

## Model en denkwerk

Onder het berichtenveld zie je het model en het denkwerkniveau van de chat, bijvoorbeeld ‘GPT-6.2 Sol’ en ‘Weinig denkwerk’. Tik op een van beide om alleen voor deze chat een andere optie te kiezen. Nieuwe chats gebruiken wat je hebt ingesteld bij **Instellingen**, **Model** (zie [Model](model.md)).

**Snel**, onderaan het modelmenu, zorgt dat chats over to-do’s sneller antwoorden, tegen ongeveer twee keer de kosten (of twee keer zoveel van je abonnement). Dit geldt voor berichten die je verstuurt en voor Doe het, in al je chats over to-do’s. Het geldt niet voor achtergrondwerk. Deze optie staat standaard uit en is grijs als een model die niet ondersteunt.

## Een antwoord stoppen

Terwijl een antwoord wordt geschreven, verandert de verstuurknop in **Stoppen**. Stoppen beëindigt het antwoord meteen en bewaart wat er tot dan toe is geschreven, met de status **Gestopt**. Schrijf een nieuw bericht om verder te gaan of tik op **Opnieuw proberen**.

## Bestanden toevoegen

Tik op de paperclip, plak een schermafbeelding of sleep bestanden naar de chat. Elk bestand verschijnt boven het berichtenveld. Tik op × om het te verwijderen. Een bericht kan alleen uit bestanden bestaan.

- Afbeeldingen (PNG, JPEG, GIF, WebP) tot 5 MB worden als afbeeldingen naar het model gestuurd.
- PDF’s, tekstbestanden, spreadsheets (CSV) en Office-bestanden tot 10 MB: The Machine leest ze en kan ze aan een concept toevoegen.
- Maximaal 5 bestanden per bericht.

Bestanden blijven op je Machine staan en zijn versleuteld, net als je berichten. Bestanden die je toevoegt maar nooit verstuurt, worden na een dag verwijderd. Je kunt ook bestanden toevoegen aan een nieuwe to-do via **Nieuwe to-do** (zie [Zelf een to-do maken](cards.md#make-one-yourself)).
