---
title: Inbox
area: getting-started
summary: Lees en beantwoord e-mails en chats, en zie wie op wie wacht.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: abe194e7b469125f
---
## Wat je in de Inbox ziet

Open **Inbox** in de zijbalk. Open op je telefoon eerst het menu. De Inbox is standaard ingeschakeld en alleen voor jou zichtbaar. Je ziet er gesprekken uit je gekoppelde e-mail- en chataccounts, met de nieuwste bovenaan.

Elke rij linkt naar de bijbehorende to-do in **Voor jou**, ook als de melding pas later wordt verstuurd. Een to-do in **Wacht op anderen** heeft een eigen label. Dat label wordt weggelaten als de titel van de to-do al begint met ‘Wacht op’. Bij een open belofte zie je wie wat heeft beloofd en, als die er is, de datum. Je ziet ook een link naar de belofte. To-do's met het label **Lijkt gedaan** staan niet onder het gesprek, ook niet nadat ze zijn gesloten.

E-mails van Salesflare staan onder de naam van de klant. Het onderwerp wordt weergegeven zoals bij Gmail. Bij een intern gesprek zie je de naam van de andere persoon. Als de laatste e-mail heeft geleid tot een to-do die als gedaan of niet nodig is gemarkeerd, linkt de rij er nog steeds naartoe en toont hij dat label. Andere bronnen tonen gesloten to-do's niet.

- **Inbox** toont alle open gesprekken, met de nieuwste bovenaan.
- **To-do** toont open gesprekken met een to-do of belofte die jij moet opvolgen.
- **In afwachting** toont open gesprekken waarin iemand anders je nog een antwoord of volgende stap verschuldigd is.
- **Gesnoozed**, **Gedaan** en **Alle** vind je achter de knop **⋯** aan het einde van de rij. Zodra je een optie kiest, toont de knop de naam ervan. Op een smal scherm kan **In afwachting** ook achter deze knop staan. In de lijst **Gesnoozed** zie je onder het voorbeeld wanneer elk gesprek terugkomt, met het eerstvolgende bovenaan.

Bij **To-do** en **In afwachting** gaat het om wat er nog openstaat, ongeacht wie het laatst iets heeft geschreven. Met de kanaalkiezer beperk je elke weergave. **Alle** bevat open, gesnoozede en afgeronde gesprekken.

## Markeren als gedaan of snoozen

Veeg op je telefoon een rij naar rechts om die als gedaan te markeren, of naar links om die te snoozen. Veeg voorbij het punt waarop het pictogram groter wordt, of veeg snel en laat dan los. Bij een kortere veeg komt de rij weer terug. Als je snoozet, verschijnt de tijdkiezer. Sluit die zonder een tijd te kiezen en de rij komt terug. Veeg bij een gesnoozed of afgerond gesprek naar links om het terug te halen.

Beweeg op een computer de muisaanwijzer over een rij of selecteer die, en kies **Als gedaan markeren** of **Snoozen**. In een geopend gesprek staan beide acties in de kop, naast het menu **⋮** als dat wordt weergegeven. Gebruik **Ongedaan maken** na een van beide acties, of kies **Heropenen** bij een afgerond gesprek.

Als je een gesprek als gedaan markeert of snoozet, gebeurt dat ook met de gekoppelde open [to-do's](cards.md). Zodra je de laatste gekoppelde to-do afrondt, wordt een e-mailgesprek ook als gedaan gemarkeerd. Een chat, bijvoorbeeld op WhatsApp, Signal, Telegram of Slack, blijft in de Inbox totdat je de chat zelf als gedaan markeert.

Als je een to-do snoozet, wordt alleen die to-do gesnoozed, waar je dat ook doet: bij To-do's, op Telegram, in je taak-app of in een chat. Het gesprek blijft staan op basis van de berichten. Je ziet er bijvoorbeeld de regel ‘To-do gesnoozed tot ma 09:00 · Verstuur de presentatie’ onder. Een gesnoozede to-do telt pas weer mee voor **To-do** of **In afwachting** als hij terugkomt.

Wanneer de snooze van een gesprek afloopt, komt het weer bovenaan in de Inbox te staan. Het wordt geplaatst op basis van het tijdstip waarop het terugkwam en toont dat tijdstip. Tot je het opent, valt het op als nieuw. Je ziet dan wanneer je het hebt gesnoozed, bijvoorbeeld ‘3 dagen geleden gesnoozed’.

Als iemand anders iets schrijft in een gesnoozed gesprek, komt het meteen terug: bovenaan, op basis van het tijdstip van dat bericht, en als nieuw tot je het opent. De gesnoozede to-do's blijven gesnoozed tot hun ingestelde tijd. Je eigen berichten, reacties en automatische meldingen halen het gesprek niet terug.

In een geopend gesprek zie je tussen de berichten wat je ermee hebt gedaan en wanneer: ‘Gesprek gesnoozed tot wo 15:11’, ‘Terug van snooze’, ‘Snooze opgeheven’, ‘Gemarkeerd als gedaan’, ‘Opnieuw geopend’ en ‘Niet nodig’. Dit geldt ook voor de to-do's, waar je de keuze ook hebt gemaakt, bijvoorbeeld ‘Gedaan in Todoist’ of ‘To-do gesnoozed tot ma 09:00’. Als je taak-app dezelfde wijziging nog eens doorgeeft, wordt die maar één keer getoond.

Een afgeronde to-do blijft gedaan, tenzij een nieuw bericht ervoor zorgt dat je er weer iets mee moet doen.

Als je Gmail-verbinding al toestemming heeft om berichten te verplaatsen, archiveert **Als gedaan markeren** de e-mailthread in Gmail. Met **Snoozen** verdwijnt die uit je Gmail-inbox tot hij terugkomt. Zonder die toestemming geldt de wijziging alleen in The Machine.

## Openen en beantwoorden

Selecteer een gesprek om het te openen. Op een breed scherm blijft de lijst links staan. Gebruik op je telefoon de pijl terug om naar de lijst te gaan. Als je een gesprek vanuit een andere plek hebt geopend, kies je **Openen in Inbox** in het menu **⋮**, als die optie beschikbaar is.

Als een bericht van LinkedIn, X of Teams eerst binnenkwam via [Android-meldingen](android.md), kan onderaan het gesprek een voorbeeld met een label staan. Je Machine toont dit alleen als hij kan bepalen bij welke chat het hoort. Zodra de verbinding is bijgewerkt, vervangt het volledige bericht het voorbeeld.

Chatberichten en e-mails hebben witruimte tussen alinea's. Met één regeleinde begin je een nieuwe regel zonder extra witruimte. Bij oudere opgeslagen e-mails kan het even duren voordat die witruimte wordt weergegeven. The Machine werkt ze op de achtergrond bij, te beginnen met recente e-mails. Selecteer in een e-mail de drie puntjes onder een antwoord om de geciteerde geschiedenis te lezen als die is ingeklapt.

Kies bij e-mail **Antwoorden** of **Allen beantwoorden**. In een chat waarop je kunt reageren, typ je je bericht in het vak onderaan. Als je op **Versturen** drukt, gaat je antwoord naar hetzelfde gesprek, ook als jij de laatste was die iets schreef. In een rechtstreeks Slack-bericht gaat het antwoord naar het bericht zelf, niet naar een thread. Als antwoorden niet mogelijk is, vertelt het gesprek je waarom.

Je antwoord wordt verstuurd zodra je op **Versturen** drukt. Je hoeft niet te wachten tot de Inbox opnieuw is gesynchroniseerd. Zodra de dienst de verzending bevestigt, wordt het tijdstip van je antwoord weergegeven. Sommige diensten spreiden opeenvolgende berichten of vragen je om te wachten.

Als je het gesprek vanuit een to-do hebt geopend, telt een verstuurd antwoord mee voor die to-do. Vanuit de Inbox kan een antwoord ook meetellen als er één duidelijke openstaande to-do is die aan het bericht of de e-mailthread is gekoppeld. Met **Openen** in de verzendmelding ga je naar die to-do, als die er is.

Kies **Annuleren** naast **Wacht op versturen** om het versturen van een antwoord te stoppen. Het antwoord verdwijnt uit de thread en de tekst komt terug in het lege berichtenvak. Als je al aan een ander concept bent begonnen of als het antwoord bestanden bevat, kies je **Bewerken** om het geannuleerde concept opnieuw te openen. Zodra je antwoord **Versturen…** toont, kun je het niet meer annuleren.

Als je in een WhatsApp- of Signal-gesprek typt, verstuur je een gewoon bericht zonder een eerder bericht te citeren, of je de chat nu vanuit de Inbox of een to-do opent.

Lange gesprekstitels en namen van afzenders worden ingekort zodat er ruimte is voor de bedieningselementen. Beweeg op een computer de muisaanwijzer over de titel of naam om die volledig te zien.

Een vervaagde rand bij een e-mailtabel betekent dat er meer kolommen buiten beeld staan. Scrol horizontaal in de tabel om ze te bekijken.

Tik in antwoorden op e-mails en WhatsApp op de paperclip om een bestand te kiezen. Je kunt ook een schermafbeelding in het antwoord plakken met Ctrl+V (Cmd+V op een Mac), of bestanden naar het gesprek slepen. Tik in de telefoonapp op de camera om een foto te maken. Controleer het voorbeeld van de bijlage voordat je die verstuurt.

Laat de bestanden los wanneer **Laat los om toe te voegen** in het midden van het gesprek verschijnt. Gebruik de × rechtsboven op een bijlage om die te verwijderen. Met een toetsenbord tab je naar de knop Verwijderen en druk je op Enter.

Als je tekst met een afbeelding plakt, komt de tekst in je antwoord. Een afbeelding wordt alleen als bijlage toegevoegd als die als bestand op het klembord staat. Een afbeeldingslink voegt zelf geen bestand toe.

Bij je WhatsApp-berichten betekent één grijs vinkje dat het bericht is verstuurd, twee grijze vinkjes dat het is afgeleverd en twee gekleurde vinkjes dat het is gelezen. Als de status onbekend is, wordt alleen het tijdstip getoond. Als je de chat hier opent, wordt er geen leesbevestiging verstuurd. Zie [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) gebruikt omcirkelde vinkjes die worden ingevuld als het bericht is gelezen. [Telegram](telegram-chats.md) gebruikt één vinkje voor verstuurd en twee voor gelezen. [LinkedIn](linkedin.md) toont **Gelezen** onder het laatste bericht waarvan de dienst meldt dat het is gelezen. Het voorbeeld in de Inbox toont hetzelfde vinkje als het nieuwste bericht er een heeft.

## Reageren op een bericht

Beweeg de muisaanwijzer over een bericht, houd het op je telefoon ingedrukt, of ga met Tab naar **Reageren op bericht** en druk op Enter. Kies een emoji of open **Meer reacties**. Druk op Escape om de kiezer met het toetsenbord te sluiten.

Kies opnieuw een van je eigen reacties om die in te trekken, als de app dat toestaat. Gmail verstuurt de reactie als e-mail. Zodra die is afgeleverd, kun je hem niet meer intrekken. Als er geen kiezer verschijnt, ondersteunt het bericht of de verbinding hier geen reacties.

Als het oorspronkelijke bericht niet wordt weergegeven, vertelt een korte regel wie heeft gereageerd en wordt er, als dat kan, een deel van het bericht geciteerd.

## Gespreksinformatie en personen

Open **Gespreksinformatie** vanuit de kop of het menu **⋮**. Je ziet wie er in het gesprek zit en eventuele bijbehorende to-do's, foto's, bestanden en links. Op een breed genoeg scherm blijft het paneel rechts van het gesprek openstaan.

Bij e-mails van Salesflare tonen de gesprekskop en **Gespreksinformatie** dezelfde klant als de Inbox. **Personen** toont de andere deelnemers, onder wie teamgenoten, maar niet jou of de persoon die al bovenaan staat. Controleer de ontvangers in het antwoordvak om te zien wie je antwoord krijgt.

Bij andere e-mails met meerdere deelnemers toont de gesprekskop hun namen als die bekend zijn, en anders hun e-mailadressen. In **Gespreksinformatie** staat het e-mailadres van elke deelnemer.

Selecteer de naam of foto van iemand in een bericht of in **Gespreksinformatie** om diens [profiel](people.md) of contactgegevens te bekijken. Ga terug om verder te lezen waar je gebleven was.
