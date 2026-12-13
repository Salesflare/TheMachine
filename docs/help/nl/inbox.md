---
title: Inbox
area: getting-started
summary: Lees en beantwoord e-mails en chats, en bekijk wie op wie wacht.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: c96b46204ef92f37
---
## Wat je in Inbox ziet

Open **Inbox** in de zijbalk. Open op je telefoon eerst het menu. Inbox staat standaard aan en alleen jij kunt deze zien. Je gesprekken uit gekoppelde e-mail- en chataccounts staan hier bij elkaar, met de nieuwste bovenaan.

Elke rij verwijst naar de bijbehorende to-do in **Voor jou**, ook als de melding pas later wordt verstuurd. Een to-do in **Wacht op anderen** heeft een eigen label. Bij een open belofte zie je wie wat heeft beloofd en, als die er is, de datum. Je kunt ook naar de belofte gaan. To-do's met het label **Lijkt gedaan** staan niet onder het gesprek, ook niet nadat ze zijn gesloten.

E-mails van Salesflare staan onder de naam van de klant, met het onderwerp zoals dat ook voor Gmail wordt weergegeven. Bij een intern gesprek zie je de naam van de andere persoon. Als de nieuwste e-mail heeft geleid tot een to-do die als gedaan of niet nodig is gemarkeerd, verwijst de rij er nog steeds naar met dat label. Andere bronnen tonen gesloten to-do's niet.

- **Inbox** toont alle open gesprekken, met de nieuwste bovenaan.
- **To-do** toont open gesprekken met een to-do of belofte die jij moet afhandelen.
- **In afwachting** toont open gesprekken waarin iemand anders je nog een antwoord of volgende stap verschuldigd is.
- Daarna volgen **Gesnoozed**, **Gedaan** en **Alle** op dezelfde rij. Veeg op een smal scherm zijwaarts over de rij om ze te bereiken. In de lijst **Gesnoozed** zie je onder het voorbeeld wanneer elk gesprek terugkomt, met het gesprek dat het eerst terugkomt bovenaan.

**To-do** en **In afwachting** zijn gebaseerd op wat nog openstaat, ongeacht wie het laatst heeft geschreven. Met de kanaalkiezer beperk je elke weergave. **Alle** bevat open, gesnoozede en afgeronde gesprekken.

## Markeren als gedaan of snoozen

Veeg op je telefoon een rij naar rechts om die als gedaan te markeren, of naar links om die te snoozen. Veeg voorbij het punt waarop het pictogram groter wordt, of veeg snel en laat los. Met een kortere veeg zet je de rij terug. Bij snoozen wordt de tijdkiezer geopend. Sluit die zonder een tijd te kiezen en de rij komt terug. Veeg op een gesnoozed of afgerond gesprek naar links om het terug te zetten.

Beweeg op een computer de aanwijzer over een rij of geef die focus. Kies daarna **Als gedaan markeren** of **Snoozen**. In een geopend gesprek staan beide acties in de kop, naast het menu **⋮** als dat wordt weergegeven. Kies **Ongedaan maken** na een van beide acties, of **Heropenen** bij een afgerond gesprek.

Als je een gesprek als gedaan markeert of snoozet, gebeurt hetzelfde met de gekoppelde open [to-do's](cards.md). **Als gedaan markeren** sluit het gesprek zodra er geen gekoppelde to-do's meer openstaan.

Als je een to-do **Snoozet**, wordt het gesprek ook gesnoozed. Staan alle open to-do's van een gesprek op **Later**, waar ze ook zijn gesnoozed, dan staat het gesprek onder **Gesnoozed**, niet onder **To-do** of **In afwachting**. Als je de to-do heropent of het snoozen ongedaan maakt, komt het gesprek terug.

Wanneer een snoozeperiode afloopt, komen het gesprek en de gesnoozede to-do terug bovenaan hun lijsten. In Inbox staat het gesprek op basis van het tijdstip waarop het terugkwam en wordt dat tijdstip weergegeven. Tot je het opent, valt het op als nieuw, met een regel die aangeeft wanneer je het hebt gesnoozed, zoals '3 dagen geleden gesnoozed'.

In een geopend gesprek zie je tussen de berichten wat je ermee hebt gedaan en wanneer: 'Gesnoozed tot wo. 15:11', 'Terug van snooze', 'Snoozen ongedaan gemaakt', 'Als gedaan gemarkeerd', 'Heropend' en 'Niet nodig'. Dit geldt ook voor de to-do's, ongeacht waar je de keuze hebt gemaakt: het dashboard, Telegram, een gekoppelde AI of je taakapp ('Gedaan in Todoist'). Een wijziging die je taakapp opnieuw doorstuurt, wordt maar één keer weergegeven.

Een nieuw binnenkomend bericht brengt het gesprek en alle gekoppelde gesnoozede to-do's terug, zonder op een controle te wachten. Een afgeronde to-do blijft afgerond, tenzij het nieuwe bericht betekent dat je er weer iets mee moet doen.

Als je Gmail-koppeling al toestemming heeft om berichten te verplaatsen, archiveert **Als gedaan markeren** de thread daar. **Snoozen** haalt de thread uit je Gmail-inbox totdat die terugkomt. Zonder die toestemming geldt de wijziging alleen in The Machine.

## Openen en beantwoorden

Selecteer een gesprek om het te openen. Op een breed scherm blijft de lijst links staan. Gebruik op je telefoon de pijl naar links om terug te gaan naar de lijst. Heb je een gesprek ergens anders geopend, kies dan **Openen in Inbox** in het menu **⋮**, als die optie beschikbaar is.

Chatberichten en e-mails hebben ruimte tussen alinea's. Met één regeleinde begint een nieuwe regel zonder extra ruimte. Bij oudere opgeslagen e-mails kan het even duren voordat die opmaak zichtbaar is. The Machine ververst ze op de achtergrond, te beginnen met recente e-mails. Selecteer in een e-mail de drie puntjes onder een antwoord om de geciteerde geschiedenis te lezen als die is ingeklapt.

Kies bij e-mail **Antwoorden** of **Allen beantwoorden**. Typ in een chat waarop je kunt antwoorden in het vak onderaan. Als je op **Versturen** drukt, wordt je antwoord aan hetzelfde gesprek toegevoegd. Als antwoorden niet mogelijk zijn, staat in het gesprek waarom.

Je antwoord wordt verstuurd zodra je op **Versturen** drukt, zonder te wachten op de volgende Inbox-synchronisatie. Het tijdstip van het antwoord wordt weergegeven zodra de service de verzending bevestigt. Sommige services spreiden opeenvolgende berichten of vragen je om te wachten.

Kies **Annuleren** naast **Wacht op versturen** om een antwoord te stoppen. Het antwoord verdwijnt uit de thread en de tekst komt terug in het lege berichtvak. Als je al aan een ander concept bent begonnen of als het antwoord bestanden bevat, kies je **Bewerken** om het geannuleerde concept opnieuw te openen. Zodra bij het antwoord **Versturen…** staat, kun je het hier niet meer annuleren.

Als je in een WhatsApp- of Signal-gesprek typt, verstuur je een gewoon bericht zonder een eerder bericht te citeren, of je de chat nu vanuit Inbox of een to-do opent.

Lange gesprekstitels en afzendernamen worden ingekort om ruimte te maken voor de bedieningselementen. Beweeg op een computer de aanwijzer over een titel of naam om die volledig te zien.

Een vervaagde rand bij een e-mailtabel betekent dat er meer kolommen buiten beeld staan. Scroll zijwaarts in de tabel om ze te bekijken.

Tik in antwoorden op e-mails en WhatsApp-berichten op de paperclip om een bestand te kiezen. Je kunt ook een schermafbeelding in het antwoord plakken met Ctrl+V (Cmd+V op een Mac), of bestanden naar het gesprek slepen. Tik in de telefoonapp op de camera om een foto te maken. Controleer het voorbeeld van de bijlage voordat je die verstuurt.

Laat de bestanden los wanneer **Laat los om toe te voegen** in het midden van het gesprek verschijnt. Verwijder een bijlage met de × rechtsboven. Gebruik je een toetsenbord, ga dan met Tab naar de verwijderknop en druk op Enter.

Als je tekst met een afbeelding plakt, wordt de tekst in het antwoord geplaatst. Een afbeelding wordt alleen als bijlage toegevoegd als die als bestand op het klembord staat. Een afbeeldingslink op zichzelf voegt geen bestand toe.

Bij je WhatsApp-berichten betekent één grijs vinkje dat het bericht is verstuurd, betekenen twee grijze vinkjes dat het is afgeleverd en betekenen twee gemarkeerde vinkjes dat het is gelezen. Als de status onbekend is, wordt alleen het tijdstip weergegeven. Als je de chat hier opent, wordt er geen leesbevestiging verstuurd. Zie [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) gebruikt omcirkelde vinkjes, die worden ingevuld zodra het bericht is gelezen. [Telegram](telegram-chats.md) gebruikt één vinkje voor verstuurd en twee voor gelezen. Bij [LinkedIn](linkedin.md) staat **Gelezen** onder het laatste bericht waarvan de leesstatus wordt doorgegeven. Als het nieuwste bericht in het Inbox-voorbeeld zo'n vinkje heeft, zie je daar hetzelfde vinkje.

## Reageren op een bericht

Beweeg de aanwijzer over een bericht, houd het op je telefoon ingedrukt of ga met Tab naar **Reageren op bericht** en druk op Enter. Kies een emoji of open **Meer reacties**. Druk op Escape om de kiezer met het toetsenbord te sluiten.

Selecteer een van je eigen reacties opnieuw om die ongedaan te maken, als de app dat toestaat. Gmail verstuurt de reactie als e-mail. Na bezorging kun je die niet meer ongedaan maken. Is er geen kiezer, dan kun je via dit bericht of deze koppeling geen reacties versturen.

Als het oorspronkelijke bericht niet wordt getoond, staat er een korte regel met wie heeft gereageerd en, als dat beschikbaar is, een citaat uit het bericht.

## Gespreksinformatie en personen

Open **Gespreksinformatie** via de kop of het menu **⋮**. Je ziet wie er in het gesprek zitten en eventuele bijbehorende to-do's, foto's, bestanden en links. Op een breed genoeg scherm blijft dit rechts van het gesprek openstaan.

Bij e-mails van Salesflare tonen de gesprekskop en **Gespreksinformatie** dezelfde klant als Inbox. Onder **Personen** staan de andere deelnemers, ook teamgenoten. Jijzelf en de persoon die al bovenaan staat, worden niet weergegeven. Controleer de ontvangers in het antwoordvak om te zien wie je antwoord ontvangt.

Bij andere e-mails met meerdere deelnemers toont de gesprekskop hun namen als die bekend zijn, en anders hun e-mailadressen. Onder **Gespreksinformatie** staat het e-mailadres van elke deelnemer.

Selecteer de naam of foto van iemand in een bericht of onder **Gespreksinformatie** om het [profiel](people.md) of de contactgegevens te bekijken. Ga terug om verder te lezen waar je gebleven was.
