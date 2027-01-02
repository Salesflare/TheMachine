---
title: Inbox
area: getting-started
summary: Lees en beantwoord e-mails en chats. Bekijk ook wie op wie wacht.
covers: tab:conversations
code: machine/app/inbox.py, machine/app/archive_on_done.py, dashboard/todos-archive.js, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: ad5e6e4d283846f0
---
## Wat je in Inbox ziet

Open **Inbox** in de zijbalk. Op je telefoon open je eerst het menu. Inbox staat standaard aan en is alleen voor jou zichtbaar. Je e-mail- en chatgesprekken van gekoppelde accounts staan hier bij elkaar, met de nieuwste bovenaan.

Een rij linkt naar de bijbehorende to-do in **Voor jou**, ook als de melding pas later wordt getoond. Een to-do in **Wacht op anderen** heeft een eigen label. Dat label wordt weggelaten als de titel van de to-do al begint met “Wacht op”. Bij een openstaande belofte zie je wie wat heeft beloofd en, als die er is, de datum. Je kunt doorklikken naar de belofte. To-do's met het label **Lijkt gedaan** staan niet onder het gesprek, ook niet nadat ze zijn gesloten.

E-mails van Salesflare staan onder de naam van de klant, met het onderwerp zoals bij Gmail. Bij een intern gesprek zie je de naam van de andere persoon. Als de nieuwste e-mail heeft geleid tot een to-do die als gedaan of niet nodig is gemarkeerd, linkt de rij nog steeds naar die to-do en toont het label. Andere bronnen tonen gesloten to-do's niet.

- **Inbox** toont alle open gesprekken, met de nieuwste bovenaan.
- **To-do** toont open gesprekken met een to-do of belofte die jij moet opvolgen.
- **In afwachting** toont open gesprekken waarin iemand jou nog een antwoord of volgende stap verschuldigd is.
- **Gesnoozed**, **Gedaan** en **Alle** vind je achter de knop **⋯** aan het einde van de rij. Nadat je een optie hebt gekozen, toont de knop de naam ervan. Op een smal scherm kan **In afwachting** daar ook naartoe verplaatsen. In de lijst **Gesnoozed** zie je onder het voorbeeld wanneer elk gesprek terugkomt, met het eerstvolgende bovenaan.

**To-do** en **In afwachting** zijn gebaseerd op wat er nog openstaat, ongeacht wie het laatst heeft geschreven. Met de kanaalkiezer kun je elke weergave filteren. **Alle** bevat open, gesnoozede en afgeronde gesprekken.

Met **Werk** en **Privé** in de zijbalk filter je ook Inbox. Als een van beide is ingeschakeld, staat dat boven de gesprekken, bijvoorbeeld **Alleen werk**. Tik op **Alles tonen** om alle gesprekken weer te zien.

Elk gesprek wordt ingedeeld bij Werk of Privé op basis van het onderwerp, niet alleen van het account waarop het is binnengekomen. Een WhatsApp-chat met een collega over een deal staat bij Werk, terwijl een familiegesprek bij Privé blijft. The Machine kijkt naar het gebied van de to-do's in het gesprek en naar de deelnemers. Een gemengde groep, of een chat waarvan de indeling niet duidelijk is, blijft bij het account staan. E-mail in een werkaccount valt altijd onder Werk.

Je kunt dit wijzigen door het gesprek te openen en in het menu **⋮** **Naar Werk verplaatsen** of **Naar Privé verplaatsen** te kiezen. Inbox onthoudt je keuze. Alleen de plek van het gesprek verandert. De to-do's houden hun eigen gebied en wat je team ziet verandert niet.

## Zoeken

Selecteer het vergrootglas in de kop van Inbox en begin een naam, kanaal of onderwerp te typen. Je kunt ook alleen het begin van elk woord typen. Zoeken vindt ook woorden in berichten en toont per gesprek het nieuwste overeenkomende bericht. Open een resultaat en ga daarna terug om verder te zoeken waar je was gebleven.

Zoeken omvat open, gesnoozede en afgeronde gesprekken. De filters voor kanaal en Werk of Privé blijven actief. Als er overeenkomsten zijn buiten die filters, kies je **Overal zoeken** om de filters te wissen.

## Als gedaan markeren of snoozen

Veeg op je telefoon een rij naar rechts om die als gedaan te markeren, of naar links om die te snoozen. Veeg voorbij het punt waarop het pictogram groter wordt, of veeg snel en laat dan los. Met een kortere veeg zet je de rij terug. Bij snoozen verschijnt de tijdkiezer. Sluit die zonder een tijd te kiezen en de rij komt terug. Veeg bij een gesnoozed of afgerond gesprek naar links om het terug te zetten.

Beweeg op een computer de aanwijzer over een rij of geef de rij focus. Kies dan **Als gedaan markeren** of **Snoozen**. In een geopend gesprek staan beide acties in de kop, naast het menu **⋮** als dat wordt weergegeven. Kies **Ongedaan maken** na een van beide acties, of **Heropenen** bij een afgerond gesprek.

Als je een gesprek als gedaan markeert of snoozet, gebeurt dat ook met de gekoppelde open [to-do's](cards.md). Als je de laatste gekoppelde to-do afrondt, wordt een e-mailgesprek ook als gedaan gemarkeerd, tenzij er nog een nieuwer bericht is dat moet worden gecontroleerd. Een chat, zoals WhatsApp, Signal, Telegram of Slack, blijft in Inbox staan tot je de chat zelf als gedaan markeert.

Als je een to-do snoozet, wordt alleen die to-do gesnoozed, waar je dat ook doet: in To-do's, Telegram, je takenapp of een chat. Het gesprek blijft staan op basis van de berichten. Er staat dan bijvoorbeeld “To-do gesnoozed tot ma 09:00 · De presentatie versturen” onder. Een gesnoozede to-do telt niet mee voor **To-do** of **In afwachting** tot die terugkomt.

Als de snooze van een gesprek afloopt, komt het weer bovenaan in Inbox te staan. De positie is gebaseerd op het moment waarop het terugkwam, dat ook wordt weergegeven. Tot je het opent, valt het op als nieuw en staat er wanneer je het hebt gesnoozed, bijvoorbeeld “3 dagen geleden gesnoozed”.

Als iemand anders iets schrijft in een gesnoozed gesprek, komt het meteen terug: bovenaan, op basis van het tijdstip van dat bericht, en als nieuw tot je het opent. De gesnoozede to-do's blijven gesnoozed tot hun ingestelde tijd. Je eigen berichten, reacties en automatische meldingen halen het gesprek niet terug.

In een geopend gesprek zie je tussen de berichten wat je ermee hebt gedaan en wanneer dat gebeurde: “Gesprek gesnoozed tot wo 15:11”, “Terug van snooze”, “Snooze opgeheven”, “Als gedaan gemarkeerd”, “Opnieuw geopend” en “Niet nodig”. Dit geldt ook voor de to-do's, ongeacht waar je de keuze hebt gemaakt (“Gedaan in Todoist”, “To-do gesnoozed tot ma 09:00”). Als je takenapp een wijziging nog eens doorgeeft, wordt die maar één keer getoond.

Een afgeronde to-do blijft afgerond, tenzij er een nieuw bericht is waarop je opnieuw moet reageren.

Als je Gmail-koppeling al toestemming heeft om berichten te verplaatsen, archiveert **Als gedaan markeren** de thread daar en haalt **Snoozen** die uit de Gmail-inbox tot die terugkomt. Zonder die toestemming, en bij Outlook en andere e-mailaccounts, geldt de wijziging alleen in The Machine.

## De e-mail van een afgeronde to-do archiveren

Deze functie wordt eerst op een paar Machines uitgeprobeerd. Daar vraagt de app, wanneer je de laatste [to-do](cards.md) in een e-mailgesprek als gedaan markeert: **Gedaan. De e-mail ook archiveren?** Kies **Archiveren** om het gesprek uit je Gmail- of Outlook-inbox te halen. Laat het bericht staan of veeg het weg, dan blijft het daar.

Nadat je twee keer hebt gearchiveerd, biedt de app je één keer de optie om dit voortaan altijd te doen. Als je twee keer achter elkaar wegveegt of vijf keer niets kiest, vraagt de app dit 30 dagen niet. Je kunt dit wijzigen via **Instellingen**, **Algemeen**, **E-mail archiveren als ik die als gedaan markeer**: **Vragen**, **Altijd** of **Nooit**. Met **Altijd** wordt een e-mail ook gearchiveerd als je een to-do in Telegram als gedaan markeert.

Een gesprek blijft in je inbox staan zolang er iets in openstaat: een andere to-do, ook een gesnoozede, een belofte, een antwoord dat een concept is, ingepland staat of onderweg is, of een nieuwer bericht dat je nog niet hebt gelezen. Vlak voordat je Machine iets verplaatst, controleert hij dit opnieuw. Als er iets is veranderd nadat **Gedaan en gearchiveerd.** verscheen, meldt hij één keer dat de e-mail in je inbox blijft.

Met **Ongedaan maken** en **Heropenen** herstel je zowel de to-do als het gesprek. E-mail die je intussen zelf hebt verplaatst of verwijderd, blijft staan waar je die hebt gezet.

Dit werkt voor Outlook als The Machine daaruit mag versturen, en voor Gmail alleen als je koppeling al toestemming heeft om berichten te verplaatsen. Elders vraagt de app dit niet. **Als gedaan markeren** in een gesprek in Inbox is een aparte knop: die archiveert ook in Gmail, zelfs als **Nooit** is ingesteld.

## Openen en antwoorden

Selecteer een gesprek om het te openen. Op een breed scherm blijft de lijst links staan. Tik op je telefoon op de pijl terug om naar de lijst te gaan. Als je een gesprek vanaf een andere plek hebt geopend, kies je **Openen in Inbox** in het menu **⋮**, als die optie beschikbaar is.

Als een LinkedIn-, X- of Teams-bericht eerst via [Android-meldingen](android.md) is binnengekomen, kan onderaan het gesprek een voorbeeld met een label staan. Je Machine toont dit alleen als hij kan vaststellen bij welke chat het hoort. Zodra de koppeling is bijgewerkt, vervangt het volledige bericht het voorbeeld.

Bijlagen in een [LinkedIn](linkedin.md)-bericht staan onder de tekst. Selecteer een bijlage om het gesprek in LinkedIn te openen. Als het nieuwste bericht alleen een foto, GIF, video of spraakbericht is, staat in het Inbox-voorbeeld wat er is meegestuurd.

Chatberichten en e-mails laten ruimte tussen alinea's. Met één regeleinde begin je een nieuwe regel zonder extra ruimte. Bij oudere opgeslagen e-mails kan het even duren voordat die afstand zichtbaar is: The Machine werkt ze op de achtergrond bij, te beginnen met recente e-mail. Selecteer in een e-mail de drie puntjes onder een antwoord om de geciteerde berichtgeschiedenis te lezen als die is ingeklapt.

Kies bij e-mail **Antwoorden** of **Allen beantwoorden**. In een chat waarop je kunt antwoorden, typ je in het vak onderaan. Als je op **Versturen** drukt, komt je antwoord in hetzelfde gesprek terecht, ook als jij als laatste hebt geschreven. In een Slack-directbericht wordt je antwoord aan het bericht zelf toegevoegd, niet aan een thread. Als antwoorden niet mogelijk is, staat in het gesprek waarom.

In een Werk-Fleet kan boven het vak een regel staan om te laten zien dat [een teamgenoot net contact heeft gehad](team-graph.md#before-you-write-to-someone) met de persoon aan wie je antwoordt.

Antwoorden worden verstuurd zodra je op **Versturen** drukt, zonder te wachten op de volgende synchronisatie van Inbox. Sluit het gesprek en open het opnieuw om je antwoord te zien en te controleren of het nog wordt verstuurd. Zodra de service het antwoord bevestigt, wordt het tijdstip weergegeven. Sommige services spreiden opeenvolgende berichten of vragen je om even te wachten.

Als je het gesprek vanuit een to-do hebt geopend, telt een verstuurd antwoord mee voor die to-do. Vanuit Inbox kan het ook meetellen als er één duidelijke to-do aan het gesprek is gekoppeld. Met **Openen** in de melding over het versturen ga je naar die to-do, als die er is.

Kies **Annuleren** naast **Wacht op versturen** om een antwoord te stoppen. Het antwoord verdwijnt uit de thread en de tekst komt terug in het lege berichtenvak. Als je al aan een ander concept bent begonnen of als het antwoord bestanden bevat, kies je **Bewerken** om het geannuleerde concept opnieuw te openen. Zodra bij het antwoord **Versturen…** staat, kun je het hier niet meer annuleren.

Als je typt in een WhatsApp- of Signal-gesprek, verstuur je een gewoon bericht zonder een eerder bericht te citeren, of je de chat nu vanuit Inbox of een to-do opent.

Lange gesprekstitels en afzendernamen worden ingekort zodat er ruimte is voor de bedieningselementen. Beweeg er op een computer met de aanwijzer over om de volledige tekst te zien.

Een vervaagde rand bij een e-mailtabel betekent dat er meer kolommen buiten beeld staan. Scrol horizontaal in de tabel om ze te bekijken.

Tik in antwoorden via e-mail en WhatsApp op de paperclip om een bestand te kiezen, plak een schermafbeelding in het antwoord met Ctrl+V (Cmd+V op een Mac) of sleep bestanden naar het gesprek. Tik in de telefoonapp op de camera om een foto te maken. Controleer het voorbeeld van de bijlage voordat je het bericht verstuurt.

Laat de bestanden los zodra **Laat los om toe te voegen** in het midden van het gesprek verschijnt. Verwijder een bijlage met de × rechtsboven. Gebruik je een toetsenbord, tab dan naar de verwijderknop en druk op Enter.

Als je tekst met een afbeelding plakt, komt de tekst in je antwoord terecht. Een afbeelding wordt alleen als bijlage toegevoegd als die als bestand op het klembord staat. Een afbeeldingslink op zichzelf voegt geen bestand toe.

Bij je WhatsApp-berichten betekent één grijs vinkje dat het bericht is verstuurd, betekenen twee grijze vinkjes dat het is afgeleverd en betekenen twee gekleurde vinkjes dat het is gelezen. Als de status onbekend is, wordt alleen het tijdstip getoond. Als je de chat hier opent, wordt er geen leesbevestiging verstuurd. Zie [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) gebruikt omcirkelde vinkjes, die worden gevuld als het bericht is gelezen. [Telegram](telegram-chats.md) gebruikt één vinkje voor verstuurd en twee voor gelezen. [LinkedIn](linkedin.md) toont **Gelezen** onder het laatste bericht waarvan de app meldt dat het is gelezen. Het Inbox-voorbeeld toont hetzelfde vinkje als het nieuwste bericht er een heeft.

## Reageren op een bericht

Beweeg met de aanwijzer over een bericht, houd het ingedrukt op je telefoon of ga met Tab naar **Reageren op bericht** en druk op Enter. Kies een emoji of open **Meer reacties**. Druk op Escape om de kiezer met het toetsenbord te sluiten.

Als je je eigen reactie wilt verwijderen, open je dezelfde kiezer en druk je op **Reactie verwijderen**, als dat kan. Gmail verstuurt de reactie als e-mail. Na bezorging kun je die niet meer ongedaan maken. Zie je geen kiezer, dan kun je hier geen reactie versturen voor dit bericht of deze koppeling.

Een reactie wordt als kleine emoji in de hoek van het bericht getoond waarop die reageert, ook bij oudere WhatsApp-reacties. Als dat bericht nog niet wordt getoond, verschijnt de reactie erop zodra je eerdere berichten laadt.

## Gespreksinformatie en personen

Open **Gespreksinformatie** via de kop of het menu **⋮**. Je ziet wie er aan het gesprek deelnemen en welke to-do's, foto's, bestanden en links ermee te maken hebben. Op een breed genoeg scherm blijft dit rechts van het gesprek openstaan.

Bij Salesflare-e-mail tonen de kop van het gesprek en **Gespreksinformatie** dezelfde klant als Inbox. **Personen** toont de andere deelnemers, waaronder teamgenoten, maar niet jou of de persoon die al bovenaan staat. Controleer de ontvangers in het antwoordvak om te zien wie je antwoord ontvangt.

Bij andere e-mails met meerdere deelnemers toont de kop van het gesprek hun namen als die bekend zijn, en anders hun e-mailadressen. **Gespreksinformatie** toont het e-mailadres van elke deelnemer.

Selecteer de naam of foto van iemand in een bericht of in **Gespreksinformatie** om het [profiel](people.md) of de contactgegevens te bekijken. Ga terug om verder te lezen waar je was gebleven.
