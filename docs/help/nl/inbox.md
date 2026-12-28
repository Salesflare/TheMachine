---
title: Inbox
area: getting-started
summary: Lees en beantwoord e-mails en chats. Zie ook wie op wie wacht.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 12aada9c25ebebde
---
## Wat je in Inbox ziet

Open **Inbox** in de zijbalk. Open op je telefoon eerst het menu. Inbox staat standaard aan en alleen jij kunt deze zien. Je gesprekken uit gekoppelde e-mail- en chataccounts staan hier bij elkaar, met de nieuwste bovenaan.

Een rij linkt naar de bijbehorende to-do in **Voor jou**, ook als de melding pas later wordt verstuurd. Een to-do in **Wacht op anderen** heeft een eigen label. Dat label wordt weggelaten als de titel van de to-do al begint met ‘Wacht op’. Bij een open belofte zie je wie wat heeft beloofd en, als die er is, de datum. Je kunt ook doorklikken naar de belofte. To-do's die **Lijkt gedaan** zijn, worden niet onder het gesprek getoond, ook niet nadat ze zijn gesloten.

E-mails van Salesflare staan onder de naam van de klant. Het onderwerp wordt op dezelfde manier getoond als bij Gmail. Bij een intern gesprek zie je de naam van de andere persoon. Als de nieuwste e-mail heeft geleid tot een to-do die als gedaan of niet nodig is gemarkeerd, linkt de rij er nog steeds naartoe en toont die het label. Bij andere bronnen worden gesloten to-do's niet getoond.

- **Inbox** toont alle open gesprekken, met de nieuwste bovenaan.
- **To-do** toont open gesprekken met een to-do of belofte die jij moet opvolgen.
- **In afwachting** toont open gesprekken waarin iemand anders jou nog een antwoord of een volgende stap verschuldigd is.
- **Gesnoozed**, **Gedaan** en **Alle** vind je achter de knop **⋯** aan het einde van de rij. Zodra je een optie kiest, toont de knop de naam ervan. Op een smal scherm kan **In afwachting** ook achter deze knop staan. In de lijst **Gesnoozed** zie je onder het voorbeeld wanneer elk gesprek terugkomt, met het eerstvolgende bovenaan.

**To-do** en **In afwachting** zijn gebaseerd op wat nog openstaat, ongeacht wie het laatst heeft geschreven. Met de kanaalkiezer beperk je elke weergave. **Alle** bevat open, gesnoozede en afgehandelde gesprekken.

Met **Werk** en **Privé** in de zijbalk beperk je ook Inbox. Als een van deze opties aanstaat, staat er boven de gesprekken een regel, bijvoorbeeld **Alleen werk**. Tik daar op **Alles tonen** om alle gesprekken weer te zien.

Elk gesprek valt onder Werk of Privé op basis van het onderwerp, niet alleen van het account waarop het binnenkwam. Een WhatsApp-chat met een collega over een deal staat onder Werk, terwijl een familiechat onder Privé blijft. The Machine kijkt naar het gebied van de to-do's in het gesprek en naar de deelnemers. Een gemengde groep of een chat waarvan niet duidelijk is waar die thuishoort, blijft bij het bijbehorende account. E-mail in een werkaccount valt altijd onder Werk.

Je kunt dit aanpassen door het gesprek te openen en in het menu **⋮** **Naar Werk verplaatsen** of **Naar Privé verplaatsen** te kiezen. Inbox onthoudt je keuze. Alleen de plek waar het gesprek wordt getoond, verandert. De to-do's houden hun eigen gebied en wat je team ziet, verandert niet.

## Zoeken

Selecteer het vergrootglas in de kop van Inbox en begin met typen van een naam, kanaal of onderwerp. Je kunt alleen het begin van elk woord typen. Zoeken vindt ook woorden in berichten en toont per gesprek het nieuwste overeenkomende bericht. Open een resultaat en ga daarna terug om verder te zoeken vanaf waar je gebleven was.

Zoeken omvat open, gesnoozede en afgehandelde gesprekken. De filters voor kanaal en Werk of Privé blijven van toepassing. Kies **Overal zoeken** om de filters te wissen als er overeenkomsten buiten die filters zijn.

## Markeren als gedaan of snoozen

Veeg op je telefoon een rij naar rechts om deze als gedaan te markeren, of naar links om deze te snoozen. Veeg voorbij het punt waarop het pictogram groter wordt, of veeg snel en laat dan los. Met een kortere veeg zet je de rij terug. Bij snoozen wordt de tijdkiezer geopend. Sluit je die zonder een tijd te kiezen, dan komt de rij terug. Veeg bij een gesnoozed of afgehandeld gesprek naar links om het terug te zetten.

Beweeg op een computer de aanwijzer over een rij, of geef die focus, en kies **Als gedaan markeren** of **Snoozen**. In een geopend gesprek staan beide acties in de kop, naast het menu **⋮** als dat wordt getoond. Gebruik **Ongedaan maken** na een van beide acties, of **Heropenen** bij een afgehandeld gesprek.

Als je een gesprek als gedaan markeert of snoozet, gebeurt hetzelfde met de open [to-do's](cards.md) die eraan gekoppeld zijn. Als je de laatste gekoppelde to-do afrondt, wordt een e-mailgesprek ook als gedaan gemarkeerd, tenzij er nog een nieuwer bericht is dat gecontroleerd moet worden. Een chat, zoals WhatsApp, Signal, Telegram of Slack, blijft in Inbox staan totdat je de chat zelf als gedaan markeert.

Als je een to-do snoozet, wordt alleen de to-do gesnoozed, waar je dat ook doet: in To-do's, Telegram, je taak-app of een chat. Het gesprek blijft staan op basis van de berichten, met een regel eronder zoals ‘To-do gesnoozed tot ma 09:00 · Stuur de presentatie’. Een gesnoozede to-do telt pas weer mee voor **To-do** of **In afwachting** als die terug is.

Wanneer de snooze van een gesprek afloopt, komt het weer bovenaan in Inbox te staan. De plek wordt bepaald door het tijdstip waarop het terugkwam, dat ook wordt getoond. Tot je het opent, valt het op als nieuw, met een regel die aangeeft wanneer je het hebt gesnoozed, bijvoorbeeld ‘3 dagen geleden gesnoozed’.

Als iemand anders een bericht stuurt in een gesnoozed gesprek, komt het meteen terug: bovenaan, op basis van het tijdstip van dat bericht, en als nieuw totdat je het opent. Gesnoozede to-do's blijven gesnoozed tot hun ingestelde tijd. Je eigen berichten en reacties en automatische meldingen halen het gesprek niet terug.

In een geopend gesprek zie je tussen de berichten wat je ermee hebt gedaan en wanneer: ‘Gesprek gesnoozed tot wo 15:11’, ‘Terug van snooze’, ‘Snooze opgeheven’, ‘Als gedaan gemarkeerd’, ‘Heropend’ en ‘Niet nodig’. Dit geldt ook voor de to-do's, waar je de keuze ook hebt gemaakt (‘Gedaan in Todoist’, ‘To-do gesnoozed tot ma 09:00’). Als je taak-app dezelfde wijziging opnieuw doorgeeft, wordt die maar één keer getoond.

Een afgeronde to-do blijft gedaan, tenzij je door een nieuw bericht weer actie moet ondernemen.

Als je Gmail-koppeling al toestemming heeft om berichten te verplaatsen, archiveert **Als gedaan markeren** de e-mailthread in Gmail. Met **Snoozen** wordt de thread uit je Gmail-inbox gehaald totdat die terugkomt. Zonder die toestemming, en bij Outlook en andere e-mailaccounts, geldt de wijziging alleen in The Machine.

## Openen en beantwoorden

Selecteer een gesprek om het te openen. Op een breed scherm blijft de lijst links staan. Tik op je telefoon op de pijl terug om naar de lijst te gaan. Als je een gesprek ergens anders hebt geopend, kies je **Openen in Inbox** in het menu **⋮**, als die optie beschikbaar is.

Als een LinkedIn-, X- of Teams-bericht eerst is binnengekomen via [Android-meldingen](android.md), kan onderaan het gesprek een gelabeld voorbeeld staan. Je Machine toont dit alleen als duidelijk is bij welke chat het hoort. Zodra de koppeling is bijgewerkt, vervangt het volledige bericht het voorbeeld.

Bijlagen bij een [LinkedIn](linkedin.md)-bericht staan onder de tekst. Selecteer een bijlage om het gesprek in LinkedIn te openen. Als het nieuwste bericht alleen een foto, GIF, video of spraakbericht is, geeft het voorbeeld in Inbox aan wat er is bijgevoegd.

In chatballonnen en e-mails staat ruimte tussen alinea's. Met één regeleinde begin je een nieuwe regel zonder extra ruimte. Bij oudere opgeslagen e-mails kan het even duren voordat deze opmaak wordt getoond. The Machine werkt ze op de achtergrond bij, te beginnen met recente e-mails. Selecteer in een e-mail de drie puntjes onder een antwoord om de geciteerde berichtgeschiedenis te lezen als die is ingeklapt.

Kies voor e-mail **Antwoorden** of **Allen beantwoorden**. In een chat waarin je kunt antwoorden, typ je in het vak onderaan. Druk op **Versturen** om je antwoord naar hetzelfde gesprek te sturen, ook als jij het laatst hebt geschreven. In een rechtstreeks Slack-bericht gaat je antwoord naar het bericht zelf, niet naar een thread. Als antwoorden niet mogelijk is, vertelt het gesprek waarom.

In een Werk-Fleet kan boven het tekstvak staan dat [een teamgenoot net contact heeft gehad](team-graph.md#before-you-write-to-someone) met de persoon aan wie je antwoordt.

Je antwoord wordt verstuurd zodra je op **Versturen** drukt. Je hoeft niet te wachten op de volgende Inbox-synchronisatie. Sluit het gesprek en open het opnieuw om je antwoord te zien en te controleren of het nog wordt verstuurd. Zodra de dienst het antwoord heeft bevestigd, wordt het tijdstip getoond. Sommige diensten spreiden opeenvolgende berichten of vragen je even te wachten.

Als je het gesprek vanuit een to-do hebt geopend, telt een verstuurd antwoord mee voor die to-do. Vanuit Inbox kan het ook meetellen als er één duidelijke to-do aan het gesprek is gekoppeld. Met **Openen** in de melding over het versturen ga je naar die to-do, als die er is.

Kies **Annuleren** naast **Wacht op versturen** om het versturen van een antwoord te stoppen. Het antwoord verdwijnt uit de thread en de tekst komt terug in het lege berichtvak. Als je al aan een ander concept bent begonnen of als het antwoord bestanden bevat, kies je **Bewerken** om het geannuleerde concept opnieuw te openen. Zodra bij het antwoord **Versturen…** staat, kun je het hier niet meer annuleren.

Als je in een WhatsApp- of Signal-gesprek typt, wordt een gewoon bericht verstuurd zonder een eerder bericht te citeren. Dat geldt ook als je de chat vanuit Inbox of een to-do opent.

Lange gesprekstitels en afzendernamen worden ingekort zodat er ruimte blijft voor de bedieningselementen. Beweeg op een computer de aanwijzer over een titel of naam om die volledig te zien.

Een vervaagde rand bij een e-mailtabel betekent dat er meer kolommen buiten beeld staan. Scrol horizontaal in de tabel om ze te zien.

Tik in antwoorden op e-mails en WhatsApp-berichten op de paperclip om een bestand te kiezen. Je kunt ook een screenshot in het antwoord plakken met Ctrl+V (Cmd+V op een Mac) of bestanden naar het gesprek slepen. Tik in de telefoonapp op de camera om een foto te maken. Controleer het voorbeeld van de bijlage voordat je het bericht verstuurt.

Laat de bestanden los zodra **Laat los om toe te voegen** in het midden van het gesprek verschijnt. Verwijder een bijlage met de × rechtsboven. Met een toetsenbord ga je met Tab naar de verwijderknop en druk je op Enter.

Als je tekst met een afbeelding plakt, komt de tekst in het antwoord. Een afbeelding wordt alleen als bijlage toegevoegd als die als bestand op het klembord staat. Een afbeeldingslink alleen voegt geen bestand toe.

Bij je WhatsApp-berichten betekent één grijs vinkje dat het bericht is verstuurd, twee grijze vinkjes dat het is afgeleverd en twee gemarkeerde vinkjes dat het is gelezen. Als de status onbekend is, wordt alleen het tijdstip getoond. Als je de chat hier opent, wordt er geen leesbevestiging verstuurd. Zie [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) gebruikt omcirkelde vinkjes, die worden ingevuld als het bericht is gelezen. [Telegram](telegram-chats.md) gebruikt één vinkje voor verstuurd en twee voor gelezen. [LinkedIn](linkedin.md) toont **Gelezen** onder het laatste bericht waarvan de dienst meldt dat het is gelezen. Als het nieuwste bericht in een voorbeeld dezelfde markering heeft, wordt die daar ook getoond.

## Reageren op een bericht

Beweeg de aanwijzer over een bericht, houd het ingedrukt op je telefoon of ga met Tab naar **Reageren op bericht** en druk op Enter. Kies een emoji of open **Meer reacties**. Druk op Escape om de kiezer met het toetsenbord te sluiten.

Kies een van je eigen reacties opnieuw om die in te trekken, als de app dat toestaat. Gmail verstuurt de reactie als e-mail. Na bezorging kun je die niet meer intrekken. Als er geen kiezer is, ondersteunt het bericht of de koppeling hier geen reacties.

Een reactie verschijnt als kleine emoji in de hoek van het bericht waarop je reageert. Dit geldt ook voor oudere WhatsApp-reacties. Als dat bericht nog niet wordt getoond, verschijnt de reactie erop zodra je eerdere berichten laadt.

## Gespreksinformatie en personen

Open **Gespreksinformatie** vanuit de kop of het menu **⋮**. Je ziet wie er aan het gesprek deelnemen en eventuele bijbehorende to-do's, foto's, bestanden en links. Op een scherm dat breed genoeg is, blijft deze informatie rechts van het gesprek openstaan.

Bij e-mails van Salesflare tonen de kop van het gesprek en **Gespreksinformatie** dezelfde klant als Inbox. **Personen** toont de andere deelnemers, inclusief teamgenoten, maar niet jou of de persoon die al bovenaan staat. Controleer de ontvangers in het antwoordvak om te zien wie je antwoord ontvangt.

Bij andere e-mails met meerdere deelnemers toont de kop van het gesprek hun namen als die bekend zijn, en anders hun e-mailadressen. **Gespreksinformatie** toont het adres van elke deelnemer.

Selecteer de naam of foto van iemand in een bericht of in **Gespreksinformatie** om diens [profiel](people.md) of contactgegevens te bekijken. Ga terug om verder te lezen waar je gebleven was.
