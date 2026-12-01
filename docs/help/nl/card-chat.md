---
title: Chat over een to-do
area: cards
summary: Stel een vraag over een to-do of wijzig het concept in een chat die bij die to-do hoort.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 6bd2543e277db31e
---
## Openen

Tik of klik op **Chat** bij de to-do, of kies de to-do in de lijst in de zijbalk. Tik of klik op de titel om die te bewerken.

Bij een to-do met een keuze per item, zoals **Houden** of **Opzeggen** bij elk abonnement, zie je die keuzes ook in de chat.

## E-mails in de chat

Elke e-mail toont alleen wat er nieuw in is. Eerdere berichten die erin worden geciteerd, staan ingeklapt onder **Eerdere berichten**. Met **Lees de thread** open je de e-mails helemaal.

## Wat er is gebeurd

Terwijl de chat bezig is, zie je **Ermee bezig…** boven het berichtenveld en typstipjes in de chat. Als de chat de browser gebruikt, zie je ook een kleine afbeelding van de pagina.

Wat er tijdens elke uitvoering gebeurt, verschijnt op één rustige regel met een oplopende teller, zoals ‘12 dingen gecontroleerd’. Open de regel om elke soort stap één keer te zien, met het aantal keer dat die is uitgevoerd: ‘Browser gebruikt op example.com · 7’. De regel noemt de site, nooit het adres, een opdracht of een bestand.

Bij Claude Code verschijnen de stappen niet in de chat terwijl het bezig is. De laatste stap verschijnt in plaats daarvan boven de typstipjes, bijvoorbeeld ‘De mail lezen’. Boven het berichtenveld verschijnt niets.

Als de chat is gestopt om je iets te vragen, verschijnt de vraag ook op een rustige regel, bijvoorbeeld ‘Gevraagd: Vandaag of maandag versturen?’. Je bericht eronder bevat alleen je antwoord.

## Wat je kunt vragen

Voordat je iets typt, kan de chat maximaal drie suggesties geven op basis van deze to-do, zoals ‘Dinsdag om 10.00 uur voorstellen’. Tik op een suggestie om die in het berichtenveld te zetten. Je kunt die versturen of aanpassen. Als er geen passende suggesties zijn, worden er geen getoond.

- Over de thread, de mensen of de context: ‘Wat hebben ze de vorige keer gevraagd?’
- Om het concept te wijzigen: ‘Maak het korter’ of ‘Noem de nieuwe datum’.

Een vraag krijgt antwoord en laat het concept ongemoeid. Versturen doe je met de knoppen van de to-do. De chat verstuurt nooit een concept in hetzelfde antwoord waarin het is opgesteld. Een wijziging waar niemand anders iets van merkt, zoals een document opschonen, wordt meteen doorgevoerd, zonder extra bevestiging. Voor alles wat verder gaat dan je vroeg, wacht de chat op je akkoord. Een to-do met meerdere stappen blijft open tot elke stap is afgerond.

Op een computer verstuur je met Enter of Ctrl+Enter (Cmd+Enter op een Mac). Met Shift+Enter begin je een nieuwe regel. Gebruik op een telefoon de verzendknop.

## Als er iets niet klopt

Zeg het in de chat, bijvoorbeeld ‘Ze zijn niet de CEO’ of ‘Ze zijn niet meer bij het bedrijf’. The Machine corrigeert het op de juiste plek: een rol, bedrijf, titel, projectfase, het project van de to-do of een aangeleerde regel. De chat laat zien wat er is gewijzigd, bijvoorbeeld ‘Gecorrigeerd: Sams rol is Head of Sales, op basis van de e-mailhandtekening’, met **Ongedaan maken**. Daarmee wordt de oude waarde teruggezet, tenzij die inmiddels is gewijzigd.

Je andere concepten die op de verkeerde waarde zijn gebaseerd, worden één voor één opnieuw opgesteld. In de chat daarvan staat **Het concept opnieuw opstellen na een correctie**. Concepten die je hebt bewerkt of goedgekeurd, en concepten die worden verstuurd, blijven zoals ze zijn. In het antwoord staat hoeveel er van elk zijn.

Op een GBrain-pagina wordt alleen de eigen sectie van The Machine gewijzigd. Wat je daar zelf hebt geschreven, blijft staan. Als niet duidelijk is waar iets vandaan komt, leert The Machine in plaats daarvan van je opmerking.

## Model en denkwerk

Onder het berichtenveld toont de chat het model en het denkwerkniveau, bijvoorbeeld ‘GPT-6.2 Sol’ en ‘Weinig denkwerk’. Tik op een van beide om die alleen voor deze chat te wijzigen. Nieuwe chats gebruiken wat je hebt ingesteld bij **Instellingen**, **Model** (zie [Model](model.md)).

Met **Snel**, onderaan het modelmenu, reageren chats over to-do's sneller. Dat kost ongeveer twee keer zoveel (of gebruikt twee keer zoveel van je abonnement). Dit geldt voor berichten die je verstuurt en voor Doe het, in al je chats over to-do's, maar nooit voor werk op de achtergrond. Standaard staat dit uit. Het is grijs weergegeven voor modellen die deze optie niet ondersteunen.

## Een antwoord stoppen

Terwijl een antwoord wordt geschreven, verandert de verzendknop in **Stoppen**. Daarmee stop je het meteen en bewaar je wat er tot dan toe is geschreven, met de status **Gestopt**. Stuur een nieuw bericht om verder te gaan, of tik op **Opnieuw proberen**.

## Bestanden toevoegen

Tik op de paperclip, plak een screenshot of sleep bestanden naar de chat. Elk bestand verschijnt boven het berichtenveld. Met × verwijder je het weer. Een bericht mag alleen uit bestanden bestaan.

- Afbeeldingen (PNG, JPEG, GIF, WebP) tot 5 MB worden als afbeeldingen naar het model gestuurd.
- PDF's, tekstbestanden, spreadsheets (CSV) en Office-bestanden tot 10 MB: The Machine leest ze en kan ze aan een concept toevoegen.
- Maximaal 5 bestanden per bericht.

Bestanden blijven op je Machine staan en zijn versleuteld, net als je berichten. Bestanden die je toevoegt maar nooit verstuurt, worden na een dag verwijderd. Je kunt ook bestanden toevoegen aan een nieuwe to-do, via **Nieuwe to-do** (zie [Zelf een to-do maken](cards.md#make-one-yourself)).
