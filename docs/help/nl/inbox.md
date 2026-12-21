---
title: Inbox
area: getting-started
summary: Lees en beantwoord e-mails en chats, en zie wie op wie wacht.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 3a37945628e129f1
---
## Wat je in Inbox ziet

Open **Inbox** in de zijbalk. Open op je telefoon eerst het menu. Inbox staat standaard aan en is alleen voor jou zichtbaar. Hier vind je gesprekken uit je gekoppelde e-mail- en chataccounts, met de nieuwste bovenaan.

Een rij linkt naar de bijbehorende to-do in **Voor jou**, ook als de melding pas later wordt verstuurd. Een to-do in **Wacht op anderen** heeft een eigen label. Dat label wordt weggelaten als de titel van de to-do al begint met ‘Wacht op’. Bij een open belofte zie je wie wat heeft beloofd en, als die er is, de datum. Je kunt doorklikken naar de belofte. To-do’s met het label **Lijkt gedaan** staan niet onder het gesprek, ook niet nadat ze zijn gesloten.

E-mails van Salesflare staan onder de naam van de klant, met het onderwerp zoals bij Gmail. Bij een intern gesprek zie je de naam van de andere persoon. Als de nieuwste e-mail heeft geleid tot een to-do die als gedaan of niet nodig is gemarkeerd, linkt de rij nog steeds naar die to-do met dat label. Andere bronnen tonen gesloten to-do’s niet.

- **Inbox** toont alle open gesprekken, met de nieuwste bovenaan.
- **To-do** toont open gesprekken met een to-do of belofte die jij moet opvolgen.
- **In afwachting** toont open gesprekken waarin iemand anders je nog een antwoord of een volgende stap verschuldigd is.
- **Gesnoozed**, **Gedaan** en **Alle** vind je achter de knop **⋯** aan het einde van de rij. Zodra je er een kiest, krijgt de knop die naam. Op een smal scherm kan **Wacht** daar ook staan. In de lijst **Gesnoozed** zie je onder het voorbeeld wanneer elk gesprek terugkomt, met de eerstvolgende bovenaan.

**To-do** en **In afwachting** zijn gebaseerd op wat nog openstaat, ongeacht wie als laatste heeft geschreven. Met de kanaalkiezer beperk je elke weergave. **Alle** bevat open, gesnoozede en afgeronde gesprekken.

Met **Werk** en **Privé** in de zijbalk beperk je ook wat je in Inbox ziet. Als een van die opties aanstaat, staat dat boven de gesprekken, bijvoorbeeld met **Alleen werk**. Tik daar op **Alles tonen** om alle gesprekken weer te zien.

Elk gesprek valt onder Werk of Privé op basis van het onderwerp, niet alleen van het account waarmee het is binnengekomen. Een WhatsApp-chat met een collega over een deal staat onder Werk, terwijl een familiechat onder Privé blijft. The Machine kijkt naar het gebied van de to-do’s bij het gesprek en naar de deelnemers. Een gemengde groep of een chat waarvan hij het niet kan bepalen, blijft bij het account horen. E-mail in een werkaccount valt altijd onder Werk.

Wil je dit wijzigen? Open het gesprek en kies **Naar Werk verplaatsen** of **Naar Privé verplaatsen** in het menu **⋮**. Inbox onthoudt je keuze. Alleen de plek waar het gesprek wordt getoond verandert. De to-do’s houden hun eigen gebied en wat je team ziet verandert niet.

## Zoeken

Selecteer het vergrootglas in de kop van Inbox en begin een naam, kanaal of onderwerp te typen. Je kunt ook alleen het begin van elk woord typen. Zoeken vindt ook woorden in berichten en toont per gesprek het nieuwste bericht dat overeenkomt. Open een resultaat en ga daarna terug om verder te zoeken vanaf waar je was gebleven.

Zoeken omvat open, gesnoozede en afgeronde gesprekken. De filters voor kanaal en Werk of Privé blijven actief. Als er overeenkomsten buiten die filters zijn, kies je **Overal zoeken** om ze te wissen.

## Markeren als gedaan of snoozen

Veeg op je telefoon een rij naar rechts om die als gedaan te markeren, of naar links om die te snoozen. Veeg voorbij het punt waarop het pictogram groter wordt, of veeg snel en laat dan los. Met een kortere veeg zet je de rij terug. Bij snoozen wordt de tijdkiezer geopend. Sluit die zonder iets te kiezen en de rij komt terug. Veeg bij een gesnoozed of afgerond gesprek naar links om het terug te zetten.

Beweeg op een computer de aanwijzer over een rij of focus die, en kies **Als gedaan markeren** of **Snoozen**. In een geopend gesprek staan beide acties in de kop, naast het menu **⋮** als dat zichtbaar is. Gebruik **Ongedaan maken** na een van beide acties, of **Heropenen** bij een afgerond gesprek.

Als je een gesprek als gedaan markeert of snoozet, gebeurt dat ook met de gekoppelde open [to-do’s](cards.md). Als je de laatste gekoppelde to-do afrondt, wordt een e-mailgesprek ook als gedaan gemarkeerd. Een chat, zoals WhatsApp, Signal, Telegram of Slack, blijft in Inbox staan totdat je de chat zelf als gedaan markeert.

Als je een to-do snoozet, wordt alleen die to-do gesnoozed, waar je dat ook doet: bij To-do’s, in Telegram, in je taak-app of in een chat. Het gesprek blijft staan op basis van de berichten. Er verschijnt bijvoorbeeld de regel ‘To-do gesnoozed tot ma 09:00 · Verstuur de presentatie’. Een gesnoozede to-do telt pas weer mee voor **To-do** of **In afwachting** wanneer die terug is.

Als de snooze van een gesprek afloopt, komt het weer bovenaan in Inbox te staan. Het wordt gerangschikt op het tijdstip waarop het terugkwam en toont dat tijdstip. Totdat je het opent, valt het op als nieuw, met een regel die aangeeft wanneer je het hebt gesnoozed, zoals ‘3 dagen geleden gesnoozed’.

Als iemand anders in een gesnoozed gesprek schrijft, komt het meteen terug: bovenaan, op basis van het tijdstip van dat bericht, en als nieuw totdat je het opent. De gesnoozede to-do’s blijven gesnoozed tot hun tijd is aangebroken. Je eigen berichten, reacties en automatische meldingen brengen het gesprek niet terug.

In een geopend gesprek zie je tussen de berichten wat je ermee hebt gedaan en wanneer: ‘Gesprek gesnoozed tot wo 15:11’, ‘Terug van snooze’, ‘Snooze opgeheven’, ‘Als gedaan gemarkeerd’, ‘Heropend’ en ‘Niet nodig’. Dit geldt ook voor de to-do’s, waar je de keuze ook hebt gemaakt (‘Gedaan in Todoist’, ‘To-do gesnoozed tot ma 09:00’). Als een wijziging ook door je taak-app wordt gemeld, wordt die maar één keer getoond.

Een afgeronde to-do blijft gedaan, tenzij een nieuw bericht betekent dat je er weer iets mee moet doen.

Als je Gmail-verbinding al toestemming heeft om berichten te verplaatsen, archiveert **Als gedaan markeren** de e-mailthread in Gmail. Met **Snoozen** verdwijnt die tijdelijk uit je Gmail-inbox en komt die terug zodra de snooze afloopt. Zonder die toestemming en bij Outlook en andere e-mailaccounts geldt de wijziging alleen in The Machine.

## Openen en beantwoorden

Selecteer een gesprek om het te openen. Op een breed scherm blijft de lijst links staan. Tik op je telefoon op de pijl terug om naar de lijst te gaan. Als je een gesprek ergens anders hebt geopend, kies je **Openen in Inbox** in het menu **⋮**, als die optie beschikbaar is.

Als een bericht van LinkedIn, X of Teams eerst via [Android-meldingen](android.md) is binnengekomen, kan onderaan het gesprek een gelabeld voorbeeld staan. Je Machine toont dit alleen als hij kan bepalen bij welke chat het hoort. Zodra de verbinding is bijgewerkt, wordt het vervangen door het volledige bericht.

Bijlagen in een [LinkedIn](linkedin.md)-bericht staan onder de tekst. Selecteer een bijlage om het gesprek in LinkedIn te openen. Als het nieuwste bericht alleen een foto, GIF, video of spraakbericht bevat, staat in het Inbox-voorbeeld wat er is meegestuurd.

Chatballonnen en e-mails laten ruimte tussen alinea’s. Met één regeleinde begin je een nieuwe regel zonder extra ruimte. Bij oudere opgeslagen e-mails kan het even duren voordat die tussenruimte verschijnt. The Machine werkt ze op de achtergrond bij, te beginnen met recente e-mail. Tik in e-mail op de drie puntjes onder een antwoord om de geciteerde geschiedenis te lezen als die is ingeklapt.

Kies bij e-mail **Antwoorden** of **Allen beantwoorden**. In een chat waarop je kunt antwoorden, typ je in het vak onderaan. Als je op **Versturen** drukt, wordt je antwoord aan hetzelfde gesprek toegevoegd, ook als jij als laatste hebt geschreven. In een privébericht op Slack gaat je antwoord naar het bericht zelf en niet naar een thread. Als antwoorden niet beschikbaar is, vertelt het gesprek je waarom.

Je antwoord wordt verstuurd zodra je op **Versturen** drukt, zonder te wachten op de volgende Inbox-synchronisatie. Sluit het gesprek en open het opnieuw om je antwoord te zien en te controleren of het nog wordt verstuurd. Zodra de service bevestigt dat het is verstuurd, verschijnt de tijd erbij. Sommige services spreiden opeenvolgende berichten of vragen je even te wachten.

Als je het gesprek vanuit een to-do hebt geopend, telt een verstuurd antwoord mee voor die to-do. Vanuit Inbox kan het ook meetellen als er één duidelijke to-do aan het gesprek is gekoppeld. Met **Openen** bij de verzendmelding ga je naar die to-do, als die er is.

Kies **Annuleren** naast **Wacht op versturen** om een antwoord te stoppen. Het antwoord verdwijnt uit de thread en de tekst komt terug in het lege berichtvak. Als je al een ander concept bent begonnen of als het antwoord bestanden bevat, kies je **Bewerken** om het geannuleerde concept opnieuw te openen. Zodra bij het antwoord **Versturen…** staat, kun je het hier niet meer annuleren.

Als je in een WhatsApp- of Signal-gesprek typt, verstuur je een gewoon bericht zonder een eerder bericht te citeren, of je de chat nu vanuit Inbox of een to-do opent.

Lange gesprekstitels en namen van afzenders worden ingekort zodat er ruimte is voor de bedieningselementen. Beweeg op een computer de aanwijzer over een titel of naam om die volledig te zien.

Een vervaagde rand aan een e-mailtabel betekent dat er meer kolommen buiten beeld staan. Scrol horizontaal in de tabel om ze te zien.

Tik in antwoorden op e-mail en WhatsApp op de paperclip om een bestand te kiezen, plak een schermafbeelding in je antwoord met Ctrl+V (Cmd+V op een Mac), of sleep bestanden naar het gesprek. Tik in de telefoonapp op de camera om een foto te maken. Controleer het voorbeeld van de bijlage voordat je die verstuurt.

Laat de bestanden los zodra **Laat los om toe te voegen** in het midden van het gesprek verschijnt. Verwijder een bijlage met de × rechtsboven. Gebruik je een toetsenbord, tab dan naar de verwijderknop en druk op Enter.

Als je tekst met een afbeelding plakt, komt de tekst in je antwoord. Een afbeelding wordt alleen als bijlage toegevoegd als die als bestand op het klembord staat. Een afbeeldingslink voegt op zichzelf geen bestand toe.

Bij je WhatsApp-berichten betekent één grijs vinkje dat het bericht is verstuurd, twee grijze vinkjes dat het is afgeleverd en twee gekleurde vinkjes dat het is gelezen. Als de status onbekend is, wordt alleen de tijd getoond. Als je de chat hier opent, wordt er geen leesbevestiging verstuurd. Zie [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) gebruikt omcirkelde vinkjes, die worden ingevuld zodra het bericht is gelezen. [Telegram](telegram-chats.md) gebruikt één vinkje voor verstuurd en twee voor gelezen. [LinkedIn](linkedin.md) toont **Gelezen** onder het laatste bericht waarvan het meldt dat het is gelezen. Het Inbox-voorbeeld toont hetzelfde vinkje als het nieuwste bericht er een heeft.

## Reageren op een bericht

Beweeg de aanwijzer over een bericht, houd het op je telefoon ingedrukt of tab naar **Reageren op bericht** en druk op Enter. Kies een emoji of open **Meer reacties**. Druk op Escape om de kiezer met het toetsenbord te sluiten.

Selecteer een van je eigen reacties opnieuw om die ongedaan te maken, als de app dat toestaat. Gmail verstuurt de reactie als e-mail. Na aflevering kun je die niet meer ongedaan maken. Als er geen kiezer verschijnt, ondersteunt het bericht of de verbinding hier geen reacties.

Als het oorspronkelijke bericht niet wordt getoond, staat er een korte regel met wie heeft gereageerd en, als dat beschikbaar is, een citaat uit het bericht.

## Gespreksinformatie en personen

Open **Gespreksinformatie** vanuit de kop of het menu **⋮**. Je ziet wie er in het gesprek zit en eventuele bijbehorende to-do’s, foto’s, bestanden en links. Op een scherm dat breed genoeg is, blijft dit rechts van het gesprek openstaan.

Bij e-mail van Salesflare tonen de gesprekskop en **Gespreksinformatie** dezelfde klant als Inbox. Bij **Personen** staan de andere deelnemers, waaronder teamgenoten. Jijzelf en de persoon die al bovenaan staat, worden weggelaten. Controleer de ontvangers in het antwoordvak om te zien wie je antwoord krijgt.

Bij andere e-mails met meerdere deelnemers toont de gesprekskop hun namen als die bekend zijn, en anders hun e-mailadressen. In **Gespreksinformatie** zie je het e-mailadres van elke deelnemer.

Selecteer de naam of foto van iemand in een bericht of in **Gespreksinformatie** om diens [profiel](people.md) of contactgegevens te bekijken. Ga terug om verder te lezen waar je gebleven was.
