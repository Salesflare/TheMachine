---
title: Inbox
area: getting-started
summary: Lees en beantwoord e-mails en chats, en zie wie op wie wacht.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: eb30630a2d8ab3b5
---
## Wat je in Inbox ziet

Open **Inbox** in de zijbalk. Open op je telefoon eerst het menu. Inbox staat standaard aan en is alleen voor jou zichtbaar. Je gesprekken uit gekoppelde e-mail- en chataccounts staan hier bij elkaar, met de nieuwste bovenaan.

Elke rij linkt naar de bijbehorende to-do in **Voor jou**, ook als de melding pas later wordt verstuurd. Een to-do in **Wacht op anderen** heeft een eigen label, behalve als de titel van de to-do al begint met "Wacht op". Bij een open belofte zie je wie wat heeft beloofd en de datum als die er is, met een link naar de belofte. To-do's die **Lijkt gedaan** zijn, staan niet onder het gesprek, ook niet nadat ze zijn gesloten.

E-mails uit Salesflare staan onder de naam van de klant, met het onderwerp zoals dat ook bij Gmail wordt weergegeven. Bij een intern gesprek zie je de naam van de andere persoon. Als de nieuwste e-mail heeft geleid tot een to-do die als gedaan of niet nodig is gemarkeerd, linkt de rij nog steeds naar die to-do met dat label. Andere bronnen tonen gesloten to-do's niet.

- **Inbox** toont alle open gesprekken, met de nieuwste bovenaan.
- **To-do** toont open gesprekken met een to-do of belofte die jij moet opvolgen.
- **In afwachting** toont open gesprekken waarin iemand anders je nog een antwoord of een volgende stap verschuldigd is.
- **Gesnoozed**, **Gedaan** en **Alle** staan in dezelfde rij. Veeg op een smal scherm zijwaarts over de rij om ze te bereiken. In de lijst **Gesnoozed** zie je onder het voorbeeld wanneer elk gesprek terugkomt, met het eerstvolgende bovenaan.

**To-do** en **In afwachting** zijn gebaseerd op wat er nog moet gebeuren, ongeacht wie als laatste schreef. Met de kanaalkiezer kun je elke weergave filteren. **Alle** bevat open, gesnoozede en afgeronde gesprekken.

## Markeer als gedaan of snooze

Veeg op je telefoon een rij naar rechts om die als gedaan te markeren, of naar links om die te snoozen. Veeg voorbij het punt waarop het pictogram groter wordt, of veeg snel en laat dan los. Met een kortere veeg zet je de rij terug. Bij snoozen wordt de tijdkiezer geopend. Sluit die zonder een tijd te kiezen en de rij komt terug. Veeg bij een gesnoozed of afgerond gesprek naar links om het terug te zetten.

Beweeg op een computer de aanwijzer over een rij of geef die focus, en kies **Als gedaan markeren** of **Snoozen**. In een geopend gesprek staan beide acties in de kop, naast het menu **⋮** als dat wordt weergegeven. Kies **Ongedaan maken** na een van beide acties, of **Heropenen** bij een afgerond gesprek.

Als je een gesprek als gedaan markeert of snoozet, gebeurt dat ook met de gekoppelde open [to-do's](cards.md). Met **Als gedaan markeren** wordt het gesprek gesloten zodra er geen gekoppelde open to-do's meer zijn.

Als je een to-do snoozet, wordt alleen die to-do gesnoozed, waar je dat ook doet: in To-do's, Telegram, je taak-app of een chat. Het gesprek blijft staan op basis van de berichten erin, met daaronder een regel zoals "To-do gesnoozed tot ma 09:00". Een gesnoozede to-do telt niet mee voor **To-do** of **In afwachting** totdat die terugkomt.

Als de snoozeperiode van een gesprek voorbij is, komt het terug bovenaan in Inbox. Het staat op basis van het moment waarop het terugkwam en toont die tijd. Tot je het opent, valt het op als nieuw, met een regel die aangeeft wanneer je het hebt gesnoozed, zoals "3 dagen geleden gesnoozed".

Als iemand anders schrijft in een gesnoozed gesprek, komt het meteen terug: bovenaan, op basis van het tijdstip van dat bericht, en als nieuw totdat je het opent. De gesnoozede to-do's blijven gesnoozed tot hun ingestelde tijd. Je eigen berichten, reacties en automatische meldingen brengen het gesprek niet terug.

In een geopend gesprek zie je tussen de berichten wat je ermee hebt gedaan en wanneer: "Gesprek gesnoozed tot wo 15:11", "Terug na snooze", "Snooze opgeheven", "Als gedaan gemarkeerd", "Heropend" en "Niet nodig". Dit geldt ook voor de to-do's, waar je die keuze ook hebt gemaakt ("Gedaan in Todoist", "To-do gesnoozed tot ma 09:00"). Een wijziging die je taak-app herhaalt, wordt maar één keer weergegeven.

Een afgeronde to-do blijft gedaan, tenzij er een nieuw bericht is waarop je opnieuw moet reageren.

Als je Gmail-koppeling al toestemming heeft om berichten te verplaatsen, archiveert **Als gedaan markeren** de conversatie daar en haalt **Snoozen** die uit je Gmail-inbox totdat die terugkomt. Zonder die toestemming wordt de wijziging alleen in The Machine toegepast.

## Openen en beantwoorden

Selecteer een gesprek om het te openen. Op een breed scherm blijft de lijst links staan. Gebruik op je telefoon de pijl terug om terug te gaan naar de lijst. Als je een gesprek vanuit een andere plek hebt geopend, kies je **Openen in Inbox** in het menu **⋮**, als die optie beschikbaar is.

In chatberichten en e-mails staat ruimte tussen alinea's. Met één regeleinde begin je een nieuwe regel zonder extra ruimte. Het kan even duren voordat oudere opgeslagen e-mails die ruimte tonen: The Machine vernieuwt ze op de achtergrond, te beginnen met recente e-mails. Selecteer in een e-mail de drie puntjes onder een antwoord om de geciteerde berichtgeschiedenis te lezen als die is ingeklapt.

Kies bij e-mail **Antwoorden** of **Allen beantwoorden**. In een chat waarop je kunt reageren, typ je in het vak onderaan. Als je op **Versturen** drukt, gaat je antwoord naar hetzelfde gesprek, ook als jij als laatste hebt geschreven. In een Slack-privébericht gaat het antwoord naar het bericht zelf, niet naar een thread. Als antwoorden niet mogelijk is, staat in het gesprek waarom.

Je antwoord wordt verstuurd zodra je op **Versturen** drukt, zonder te wachten op de volgende Inbox-synchronisatie. De tijd van het antwoord wordt weergegeven zodra de dienst het bevestigt. Sommige diensten spreiden opeenvolgende berichten en vragen je om even te wachten.

Kies **Annuleren** naast **Wacht op versturen** om een antwoord te stoppen. Het antwoord verdwijnt uit de thread en de tekst komt terug in het lege berichtvak. Als je al aan een ander concept bent begonnen of het antwoord bestanden bevat, kies je **Bewerken** om het geannuleerde concept opnieuw te openen. Zodra het antwoord **Versturen…** toont, kun je het hier niet meer annuleren.

Als je typt in een WhatsApp- of Signal-gesprek, verstuur je een gewoon bericht zonder een eerder bericht te citeren, ongeacht of je de chat vanuit Inbox of een to-do opent.

Lange gesprekstitels en namen van afzenders worden ingekort zodat er ruimte is voor de bedieningselementen. Beweeg op een computer de aanwijzer over een titel of naam om die volledig te zien.

Een vervaagde rand bij een e-mailtabel betekent dat er meer kolommen buiten beeld staan. Scrol binnen de tabel zijwaarts om ze te bekijken.

Tik in antwoorden op e-mails en WhatsApp-berichten op de paperclip om een bestand te kiezen, plak een schermafbeelding in het antwoord met Ctrl+V (Cmd+V op een Mac), of sleep bestanden naar het gesprek. Tik in de telefoonapp op de camera om een foto te maken. Controleer het voorbeeld van de bijlage voordat je het antwoord verstuurt.

Laat de bestanden los wanneer **Laat los om toe te voegen** in het midden van het gesprek verschijnt. Verwijder een bijlage met de × rechtsboven. Gebruik je een toetsenbord, druk dan op Tab om naar de verwijderknop te gaan en druk op Enter.

Als je tekst met een afbeelding plakt, komt de tekst in het antwoord te staan. Een afbeelding wordt alleen als bijlage toegevoegd als die als bestand op het klembord staat. Een afbeeldingslink voegt op zichzelf geen bestand toe.

Bij je WhatsApp-berichten betekent één grijs vinkje dat het bericht is verstuurd, betekenen twee grijze vinkjes dat het is afgeleverd en betekenen twee gemarkeerde vinkjes dat het is gelezen. Als de status onbekend is, wordt alleen de tijd weergegeven. Als je de chat hier opent, wordt er geen leesbevestiging verstuurd. Zie [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) gebruikt omcirkelde vinkjes, die worden ingevuld wanneer het bericht is gelezen. [Telegram](telegram-chats.md) gebruikt één vinkje voor verstuurd en twee voor gelezen. Bij [LinkedIn](linkedin.md) staat **Gelezen** onder het laatste bericht waarvan de leesstatus bekend is. In het Inbox-voorbeeld staat hetzelfde vinkje als het nieuwste bericht er een heeft.

## Reageren op een bericht

Beweeg de aanwijzer over een bericht, houd het op je telefoon ingedrukt, of ga met Tab naar **Reageren op bericht** en druk op Enter. Kies een emoji of open **Meer reacties**. Druk op Escape om de kiezer met het toetsenbord te sluiten.

Kies een van je eigen reacties opnieuw om die te verwijderen, als de app dat toestaat. Gmail verstuurt de reactie als e-mail en je kunt die na bezorging niet meer verwijderen. Als er geen kiezer is, ondersteunt het bericht of de verbinding hier geen reacties.

Als het oorspronkelijke bericht niet wordt getoond, geeft een korte regel aan wie heeft gereageerd en wordt een deel van het bericht geciteerd als dat beschikbaar is.

## Gespreksinformatie en personen

Open **Gespreksinformatie** vanuit de kop of het menu **⋮**. Je ziet wie er in het gesprek zit en eventuele gerelateerde to-do's, foto's, bestanden en links. Op een scherm dat breed genoeg is, blijft dit rechts van het gesprek openstaan.

Bij e-mails uit Salesflare tonen de gesprekskop en **Gespreksinformatie** dezelfde klant als Inbox. Bij **Personen** staan de andere deelnemers, inclusief teamgenoten. Jijzelf en de persoon die al bovenaan staat, worden niet getoond. Bekijk de ontvangers in het antwoordvak om te zien wie je antwoord krijgt.

Bij andere e-mails met meerdere deelnemers toont de gesprekskop hun namen als die bekend zijn en anders hun e-mailadressen. In **Gespreksinformatie** zie je het e-mailadres van elke deelnemer.

Selecteer de naam of foto van iemand in een bericht of in **Gespreksinformatie** om diens [profiel](people.md) of contactgegevens te bekijken. Ga terug om verder te lezen waar je gebleven was.
