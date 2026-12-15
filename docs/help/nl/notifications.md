---
title: Meldingen
area: settings
summary: Wat je bereikt, waar en wanneer: alleen wat niet kan wachten geeft een melding. De rest staat in één ochtendoverzicht.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: dd1a06fd9ac02a0a
---
Wil je minder meldingen of andere meldingen? Kies in **Instellingen** bij **Meldingen** waar je elk soort melding wilt ontvangen:

- **Nieuwe to-do's**: alleen wat niet kan wachten, zoals iets met een deadline vandaag of iets urgents.
- **Resultaten en vragen**: een antwoord dat klaarstaat om te versturen, een login die nodig is voor een taak of een vraag van Fleet.
- **Herinneringen**: to-do's die je hebt gesnoozed en antwoorden waar je op wacht.
- **Ochtendoverzicht**: één kort overzicht van je dag. Zie hieronder.
- **Avondoverzicht**: wat er vandaag is gedaan en wat er morgen nog openstaat. Zie hieronder.

Voor elk soort melding kun je meldingen aan- of uitzetten op **Telefoon** (de telefoonapp of meldingen in de browser op een telefoon), **Computer** (de desktopapp of meldingen in de browser op een computer), **Telegram** zodra dat is ingesteld en **E-mail** op een gehoste Machine of een Machine op The Machine Network. Alles staat aan, behalve de overzichten op Telegram. De instellingen voor Telefoon en Computer zijn overgenomen van je oude schakelaar voor **Push**.

In een kolom zonder apparaat staat **Nog geen**. De schakelaars werken pas zodra meldingen op een apparaat zijn ingeschakeld. Onder de tabel staat bij elk apparaat of het een telefoon of computer is.

Je **Werkuren** staan in hetzelfde tabblad: werkdagen, wanneer meldingen kunnen binnenkomen, wanneer gesnoozede items terugkomen, de tijden van je overzichten en je tijdzone. Zie [Werkuren](work-hours.md).

## Alleen wat niet kan wachten

Een pushmelding, Telegram-melding of e-mail wordt alleen verstuurd voor:

- een to-do met een deadline vandaag of die als urgent is gemarkeerd;
- een antwoord waar iemand op wacht, dat is opgesteld en klaarstaat om te versturen;
- een taak waarvoor je moet inloggen;
- een snooze die terugkomt op het tijdstip dat je hebt gekozen.

Al het andere verschijnt stil op het dashboard (en zonder melding op Telegram) en wacht op het ochtendoverzicht. Op een vrije dag krijg je alleen een melding voor iets urgents of met een deadline vandaag. Je krijgt maximaal 8 pushmeldingen per dag. Als je het dashboard 3 dagen niet opent, krijg je alleen het ochtendoverzicht tot je terug bent.

## Wanneer je een melding krijgt

Er wordt gecontroleerd of je het dashboard echt gebruikt, niet alleen of het openstaat:

- Als je het gebruikt (het staat op de voorgrond en je hebt de afgelopen 10 minuten geklikt, getypt of gescrold), krijg je geen melding. Op Telegram komt de melding stil binnen. Alleen openen of vernieuwen telt niet.
- Als je er niet bent (het staat op de achtergrond, is gesloten of je bent 10 minuten inactief), wordt een pushmelding verstuurd een minuut nadat je bent weggegaan, tenzij je bent teruggekomen en de melding hebt gezien. De melding gaat naar je telefoons, computers of allebei, zoals staat aangegeven bij de rij voor dat soort melding.
- Als je het 15 minuten later nog niet hebt ontvangen en het niet kan wachten, krijg je er één e-mail over, maximaal één per uur. Wat je al hebt gezien of afgehandeld, wordt weggelaten. Elke to-do staat er maar één keer in, in de huidige staat. De meeste dagen is het ochtendoverzicht de enige e-mail.
- Je hebt een melding ontvangen zodra die op je telefoon of in je browser is weergegeven, of Telegram het bericht heeft aangenomen. Een telefoon die uitstaat, offline is of meldingen uit heeft staan, telt niet mee. Telegram telt ook niet mee zolang je het dashboard gebruikt. Als de melding alleen op een computer is weergegeven, wordt iets urgents of met een deadline vandaag toch per e-mail verstuurd: misschien ben je niet achter je computer.
- Heb je geen telefoonapp, browsermeldingen of Telegram? Dan krijg je voor alles hierboven een e-mail.
- Is Telegram niet bereikbaar? Dan wordt de pushmelding toch één keer verstuurd en wordt Telegram automatisch opnieuw geprobeerd.
- Als een teamgenoot je een to-do geeft en je Machine geen telefoon of Telegram heeft om je te bereiken, krijg je één e-mail met de titel en een link, 15 minuten later als je de to-do dan nog niet hebt gezien. Zet **E-mail** voor **Resultaten en vragen** uit om dit uit te schakelen.
- Als je AI-login verloopt, krijg je tijdens je werkuren één melding via de kanalen die je hebt gekozen voor **Resultaten en vragen**. In de pushmelding staat wat er wordt gepauzeerd. Als je Machine een installatiepagina of dashboardlink heeft, staat er in de e-mail een knop **Opnieuw inloggen**. Als er een bekende einddatum voor je Claude-login is, kan de e-mail tot 3 dagen eerder komen.
- Buiten je werkuren krijg je niets. Het staat in het ochtendoverzicht.
- Een nieuwe werk-to-do op een vrije dag wacht tot de tijd van het overzicht op je eerstvolgende werkdag. Bij de to-do staat wanneer je de melding krijgt, bijvoorbeeld Melding ma 2 nov · 08:30.

Voortgang en wijzigingen geven nooit een melding. Een nieuw resultaat bij een to-do die je nog niet hebt gezien, wordt bijgewerkt zonder nieuwe melding. Bij meerdere meldingen vlak na elkaar krijg je er maar één. Het appicoon laat zien hoeveel to-do's je aandacht nodig hebben.

## Knoppen in meldingen

Elke melding heeft knoppen voor de volgende stap. In de telefoonapp:

- Nieuwe to-do: **Doe het**, **Snoozen**, **Als gedaan markeren**.
- Concept klaar: **Concept openen**, **Snoozen**, **Als gedaan markeren**.
- Resultaat klaar: **Openen**, **Als gedaan markeren**, **Snoozen**.
- Je antwoord nodig, vastgelopen of een login nodig: **Antwoorden**, **Openen** of **Inloggen**, daarna **Snoozen** en **Als gedaan markeren**.
- Herinnering: **Als gedaan markeren**, **Snoozen**, **Openen**.
- Iemand heeft nog steeds niet geantwoord: **Herinneren**, **Snoozen**, **Als gedaan markeren**. Op iPhone staat er eerst **Doe het**.
- Ochtendoverzicht: tik erop om het te openen.

Een browser en Telegram tonen er twee. Bij Fleet-vragen blijven **Antwoorden** en **Afwijzen** altijd staan.

Vanuit een melding wordt er niets verstuurd, betaald of ingediend. Een concept wordt altijd eerst geopend, zodat je het kunt bekijken voordat het wordt verstuurd. Met **Concept openen** zie je de to-do met het volledige concept in je lijst. **Doe het** start alleen het werk aan een nieuwe to-do. **Herinneren** maakt alleen een herinnering klaar.

In de telefoonapp moet je eerst ontgrendelen voordat je **Snoozen** of **Als gedaan markeren** gebruikt. In een browser openen de knoppen het dashboard, waar de actie wordt uitgevoerd. Met **Snoozen** komt de to-do over twee uur terug, of de volgende ochtend als het om een herinnering gaat.

E-mails bevatten links om iets te openen (en om te snoozen als je ergens op wacht). Die openen alleen het dashboard.

Als je op een melding tikt, of op **Openen** in een e-mail of op Telegram, zie je de to-do gemarkeerd in je lijst, waar die nu ook staat: **Net gedaan**, **Gedaan**, **Komt later terug** of een ander overzicht. De chat wordt nooit geopend. Als de pagina nog niet is bijgewerkt, wordt de to-do alsnog geopend zodra dat wel zo is.

## Het ochtendoverzicht

Je krijgt het op werkdagen op de tijd die is ingesteld bij **Ochtendoverzicht**, tenzij er niets te melden is. Valt die tijd vóór **Gesnoozede items komen terug om**, dan wacht het overzicht tot 5 minuten daarna, zodat de to-do's die die ochtend terugkomen erin staan. Met **Voorbeeld** bekijk je het zonder het te versturen. Standaard krijg je een pushmelding en een e-mail, kort genoeg om in één oogopslag te lezen:

- een begroeting met wat vandaag belangrijk is, zoals "Goedemorgen Sam, 2 antwoorden staan klaar om te versturen" of, bij één to-do, "Goedemorgen Sam, klaar voor je akkoord: het bestelformulier versturen". Alleen to-do's met een concept of resultaat dat je moet goedkeuren tellen mee als klaar. Een to-do waarvoor eerst je antwoord nodig is, telt niet mee;
- de to-do's die in de begroeting worden meegeteld, elk met een link om ze te openen, en wat vandaag een deadline heeft; anders staan er maximaal drie dingen om te doen;
- maximaal vijf to-do's die je zelf hebt toegevoegd en die op jou wachten, ongeacht wat er in de begroeting wordt meegeteld;
- hoeveel andere dingen kunnen wachten en hoe lang je er in jouw tempo over doet, bijvoorbeeld "Nog 12 dingen kunnen wachten, ongeveer 5 min om af te handelen." To-do's die op je antwoord wachten, tellen niet mee voor die tijd. Een to-do met een deadline vandaag die tot later is gesnoozed, of waar The Machine nog aan werkt, telt pas mee zodra die op jou wacht. Het aantal komt overeen met het aantal to-do's dat in je lijst op je wacht.
- je meetings op één regel.

Met **Openen** zie je de to-do gemarkeerd in je lijst, ook als die is afgerond of gesnoozed. Een belofte opent de bijbehorende to-do, of de eigen pagina als die nog geen to-do heeft.

De pushmelding bevat hetzelfde, maar zonder links. Tik erop of op de link onderaan de e-mail om het overzicht opnieuw te lezen in **To-do's**.

## Het avondoverzicht

Je krijgt het op werkdagen één keer op de tijd die is ingesteld bij **Werkuren**, standaard 15 minuten vóór **Tot**, via de kanalen die je in de rij hierboven hebt gekozen. Je krijgt het alleen op een dag waarop je aanwezig was: je hebt het dashboard gebruikt of daar, op Telegram, in de chat of via spraak een keuze gemaakt over een to-do. Krijg je een dag geen to-do gedaan en houd je geen meeting, dan krijg je geen overzicht.

Het begint met een telling van je dag, zoals "Goedenavond Sam, vandaag 4 to-do's gedaan", gevolgd door een deel **Werk** en een deel **Privé**. Een deel zonder inhoud wordt weggelaten. Een melding over je Machine zelf staat niet in een van beide delen. Elk deel bevat:

- **Vandaag gedaan**: maximaal drie to-do's die jij of je Machine heeft afgerond, daarna "+12 meer" en de meetings van die dag, bijvoorbeeld "+3 meetings: prijsgesprek en nog 2";
- **Open voor morgen** (op vrijdag voor je eerstvolgende werkdag): de eerste meetings en wat een deadline heeft.

Het eindigt met het aantal to-do's dat nog op jou wacht. Tik op de pushmelding of op de link onderaan de e-mail om het opnieuw te lezen, met **Werk kopiëren** en **Privé kopiëren**. Zet de rij uit om het overzicht stop te zetten.

## Privacy

Pushmeldingen gaan versleuteld rechtstreeks van je Machine naar je apparaat. E-mail gaat via de mailserver van The Machine en je e-mailprovider. Als [Voorzichtig](security-levels.md) de tekst van to-do's in meldingen verbergt, bevatten e-mails alleen aantallen. Zet **E-mail** voor een soort melding uit om die niet per e-mail te ontvangen.

Zet pushmeldingen voor een apparaat aan bij **Dit apparaat**, of bekijk [De app installeren](phone-app.md). De [mobiele app](mobile-app.md) stuurt via Apple of Google een gewone melding en vraagt daarna je Machine om de titel en de volgende stap.
