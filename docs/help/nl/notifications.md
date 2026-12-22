---
title: Meldingen
area: settings
summary: Wat je bereikt, waar en wanneer: alleen wat niet kan wachten geeft een melding, de rest staat in één ochtendoverzicht.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 74dfa8bfec3d411e
---
Wil je minder meldingen of andere meldingen? Kies in **Instellingen** bij **Meldingen** waar je elk soort melding wilt ontvangen:

- **Nieuwe to-do's**: alleen wat niet kan wachten, zoals iets met een deadline vandaag of iets urgents.
- **Resultaten en vragen**: een antwoord dat klaarstaat om te versturen, een login die een taak nodig heeft of een vraag van Fleet.
- **Herinneringen**: gesnoozede to-do's en antwoorden waarop je wacht die weer onder je aandacht komen.
- **Ochtendoverzicht**: één kort overzicht van je dag. Zie hieronder.
- **Avondoverzicht**: wat je vandaag hebt gedaan en wat er morgen nog openstaat. Zie hieronder.

Voor elk soort melding kun je meldingen aan- of uitzetten voor **Telefoon** (de telefoonapp of meldingen in de browser op een telefoon), **Computer** (de desktopapp of meldingen in de browser op een computer), **Telegram** zodra dat is ingesteld, en **E-mail** op een gehoste Machine of een Machine op The Machine Network. Alles staat aan, behalve de overzichten op Telegram. De instellingen voor Telefoon en Computer volgen de oude instelling voor **Push**.

In een kolom zonder apparaat staat **Nog geen**. De schakelaars werken pas zodra er voor dat apparaat meldingen aanstaan. Onder de tabel staat bij elk apparaat of het een telefoon of computer is.

Je **Werkuren** staan in hetzelfde tabblad: werkdagen, wanneer meldingen mogen worden verstuurd, wanneer gesnoozede items terugkomen, de tijden van de overzichten en je tijdzone. Zie [Werkuren](work-hours.md).

## Alleen wat niet kan wachten

Je krijgt alleen een pushmelding, een melding op Telegram of een e-mail voor:

- een to-do met een deadline vandaag of die als urgent is gemarkeerd;
- een antwoord waarop iemand wacht, dat is opgesteld en klaarstaat om te versturen;
- een taak waarvoor je moet inloggen;
- een snooze die terugkomt op het tijdstip dat je hebt gekozen.

Al het andere komt rustig op het dashboard te staan (en stilletjes op Telegram) en wacht op het ochtendoverzicht. Op een vrije dag krijg je alleen een melding voor iets urgents of met een deadline vandaag. Je krijgt maximaal 8 pushmeldingen per dag. Als je het dashboard 3 dagen niet opent, krijg je alleen het ochtendoverzicht, totdat je terug bent.

## Wanneer je een melding krijgt

Er wordt gecontroleerd of je het dashboard echt gebruikt, niet alleen of het openstaat:

- In gebruik (op de voorgrond, en je hebt in de afgelopen 10 minuten geklikt, getypt of gescrold): je krijgt geen melding. Op Telegram komt de melding stilletjes binnen. Alleen openen of vernieuwen telt niet.
- Niet actief (op de achtergrond, gesloten of 10 minuten inactief): een pushmelding wordt verstuurd één minuut nadat je bent weggegaan, tenzij je terugkwam en de melding hebt gezien. De melding gaat naar je telefoon, je computers of beide, afhankelijk van wat er in de rij voor dat soort melding staat.
- Je hebt de melding 15 minuten later nog niet gekregen en die kan niet wachten: je krijgt er één e-mail over, maximaal één per uur. Wat je al hebt gezien of afgehandeld, wordt weggelaten. Elke to-do staat er één keer in, met de huidige status. Op de meeste dagen is het ochtendoverzicht de enige e-mail.
- Een melding is aangekomen als die op je telefoon of in je browser is weergegeven, of als Telegram het bericht heeft ontvangen. Een telefoon die uitstaat, offline is of meldingen uit heeft staan, telt niet mee. Telegram telt ook niet mee als het dashboard in gebruik is. Is de melding alleen op een computer weergegeven, dan wordt iets urgents of met een deadline vandaag nog steeds gemaild: misschien ben je niet in de buurt.
- Heb je geen telefoonapp, browsermeldingen of Telegram? Dan krijg je voor alles hierboven een e-mail.
- Telegram is niet bereikbaar: de pushmelding wordt alsnog één keer verstuurd en Telegram wordt vanzelf opnieuw geprobeerd.
- Een teamgenoot geeft je een to-do en je Machine heeft geen telefoon of Telegram om je te bereiken: als je de melding na 15 minuten nog niet hebt gezien, krijg je één e-mail met de titel en een link. Met **E-mail** voor **Resultaten en vragen** zet je dit uit.
- Je AI-login verloopt: tijdens je werkuren krijg je één melding via de kanalen die je hebt gekozen voor **Resultaten en vragen**. In de pushmelding staat wat er wordt gepauzeerd. Als je Machine een installatiepagina of dashboardlink heeft, bevat de e-mail een knop **Opnieuw inloggen**. Als bekend is wanneer je Claude-login verloopt, kan de e-mail tot 3 dagen eerder komen.
- Buiten je werkuren: geen meldingen. Het ochtendoverzicht bevat de informatie.
- Een nieuwe werk-to-do op een vrije dag wacht tot het tijdstip van het overzicht op je volgende werkdag. Bij de to-do staat wanneer je de melding krijgt, bijvoorbeeld: Melding ma 2 nov · 08:30.

Voortgang en wijzigingen geven geen melding. Een nieuwer resultaat van een to-do die je nog niet hebt gezien, wordt bijgewerkt zonder een nieuwe melding. Bij een reeks meldingen krijg je er maar één. Het appicoon laat zien hoeveel to-do's je aandacht nodig hebben.

## Knoppen in meldingen

Elke melding heeft knoppen voor de volgende stap. In de telefoonapp:

- Nieuwe to-do: **Doe het**, **Snoozen**, **Als gedaan markeren**.
- Concept klaar: **Concept openen**, **Snoozen**, **Als gedaan markeren**.
- Resultaat klaar: **Openen**, **Als gedaan markeren**, **Snoozen**.
- Je antwoord nodig, iets loopt vast of je moet inloggen: **Antwoorden**, **Openen** of **Inloggen**, gevolgd door **Snoozen** en **Als gedaan markeren**.
- Herinnering: **Als gedaan markeren**, **Snoozen**, **Openen**.
- Iemand heeft nog steeds niet geantwoord: **Herinneren**, **Snoozen**, **Als gedaan markeren**. Op iPhone staat op de eerste knop **Doe het**.
- Ochtendoverzicht: tik erop om het te openen.

In een browser en op Telegram zie je twee van de knoppen. Bij Fleet-vragen blijven **Antwoorden** en **Afwijzen** staan.

Vanuit een melding wordt niets verstuurd, betaald of ingediend. Een concept wordt altijd eerst geopend, zodat je het kunt bekijken voordat het wordt verstuurd. Met **Concept openen** zie je de to-do in je lijst, met het volledige concept erbij. **Doe het** start alleen het werk aan een nieuwe to-do, en **Herinneren** maakt alleen een concept voor de herinnering.

In de telefoonapp moet je eerst ontgrendelen om **Snoozen** of **Als gedaan markeren** te gebruiken. In een browser openen de knoppen het dashboard, waar de actie wordt uitgevoerd. Een gesnoozede to-do komt na twee uur terug, of de volgende ochtend als het om een herinnering gaat.

E-mails bevatten links om iets te openen (en voor dingen waarop je wacht ook een link om te snoozen). Die openen alleen het dashboard.

Als je op een melding tikt, of op **Openen** in een e-mail of op Telegram, wordt de to-do gemarkeerd weergegeven in je lijst, waar die nu ook staat: **Net gedaan**, **Gedaan**, **Komt later terug** of een ander overzicht. De chat wordt nooit geopend. Als de pagina nog niet was bijgewerkt, wordt de to-do gevolgd zodra dat wel zo is.

## Het ochtendoverzicht

Je krijgt het op werkdagen op het tijdstip van **Ochtendoverzicht**, tenzij er niets te melden is. Valt dat tijdstip vóór **Gesnoozede items komen terug om**, dan wacht het overzicht tot 5 minuten daarna, zodat de to-do's die die ochtend terugkomen erin staan. Met **Voorbeeld** bekijk je het overzicht zonder het te versturen.

Als je nergens bereikbaar bent, bijvoorbeeld omdat je computer nog niet online is, wordt het elke 5 minuten opnieuw geprobeerd, tot maximaal 3 uur en binnen je werkuren. Voor het avondoverzicht geldt hetzelfde.

Standaard krijg je een pushmelding en een e-mail, kort genoeg om snel te lezen:

- een begroeting met wat vandaag belangrijk is, bijvoorbeeld ‘Goedemorgen Sam, 2 antwoorden staan klaar om te versturen’ of, bij één to-do, ‘Goedemorgen Sam, klaar voor je akkoord: het bestelformulier versturen’. Alleen to-do's met een concept of resultaat dat je moet goedkeuren tellen als klaar. Een to-do waarvoor eerst je antwoord nodig is, telt niet mee;
- de to-do's die in de begroeting worden genoemd, elk met een link om de to-do te openen, en wat vandaag een deadline heeft; anders maximaal drie dingen om te doen;
- maximaal vijf to-do's die je zelf hebt toegevoegd en waar jij nog iets mee moet, ongeacht wat er in de begroeting staat;
- hoeveel andere dingen kunnen wachten en hoe lang je er in jouw tempo over doet, bijvoorbeeld: ‘12 andere dingen kunnen wachten, ongeveer 5 min om ze af te handelen.’ To-do's waarvoor jouw antwoord nodig is, tellen niet mee voor die tijd. Een to-do met een deadline vandaag die tot later is gesnoozed, of waar The Machine nog aan werkt, telt pas mee als jij aan zet bent. Het aantal komt overeen met de to-do's die in je lijst op je wachten;
- je meetings in één regel.

Met **Openen** zie je de to-do gemarkeerd in je lijst, ook als die gedaan of gesnoozed is. Een belofte opent de bijbehorende to-do, of de eigen pagina als er nog geen to-do is.

De pushmelding bevat hetzelfde, maar zonder links. Tik erop of op de link aan het einde van de e-mail om dit overzicht opnieuw te bekijken in **To-do's**.

## Het avondoverzicht

Je krijgt het één keer op werkdagen, op het tijdstip bij **Werkuren**, standaard 15 minuten vóór **Tot**, via de kanalen die je in de rij hierboven hebt gekozen. Je krijgt het alleen op een dag waarop je actief was: je hebt het dashboard gebruikt of een keuze gemaakt bij een to-do, op Telegram, in de chat of met je stem. Op een dag waarop je geen to-do hebt afgerond en geen meeting hebt bijgewoond, krijg je het niet.

Het begint met een aantal voor die dag, bijvoorbeeld ‘Goedenavond Sam, vandaag 4 to-do's gedaan’. Daarna volgen de onderdelen **Werk** en **Privé**. Een leeg onderdeel wordt weggelaten. Een melding over je Machine zelf staat niet in een van beide onderdelen. Elk onderdeel bevat:

- **Vandaag gedaan**: maximaal drie to-do's die jij of je Machine heeft afgerond, daarna ‘+12 meer’ en de meetings van die dag, bijvoorbeeld ‘+3 meetings: prijsgesprek en nog 2’;
- **Open voor morgen** (op vrijdag voor je volgende werkdag): de eerstvolgende meetings en wat een deadline heeft.

Het eindigt met het aantal to-do's dat nog op je wacht. Tik op de pushmelding of op de link aan het einde van de e-mail om het overzicht opnieuw te bekijken, met **Werk kopiëren** en **Privé kopiëren**. Zet de rij uit om het overzicht niet meer te ontvangen.

## Privacy

Pushmeldingen gaan versleuteld rechtstreeks van je Machine naar je apparaat. E-mail gaat via de mailserver van The Machine en je e-mailprovider. Als [Zorgvuldig](security-levels.md) de tekst van to-do's in meldingen verbergt, bevatten e-mails alleen aantallen. Zet **E-mail** voor een soort melding uit om die niet via e-mail te ontvangen.

Zet pushmeldingen voor een apparaat aan via **Dit apparaat**, of bekijk [De app installeren](phone-app.md). De [mobiele app](mobile-app.md) stuurt eerst een korte melding via Apple of Google en vraagt daarna je Machine om de titel en volgende stap.
