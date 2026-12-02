---
title: Meldingen
area: settings
summary: Wat je bereikt, waar en wanneer: alleen wat niet kan wachten geeft een melding. De rest staat in één ochtendoverzicht.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: fd48d09a53f28be6
---
Minder meldingen, of andere? Kies in **Instellingen** bij **Meldingen** waar je elk soort melding wilt ontvangen:

- **Nieuwe to-do's**: alleen wat niet kan wachten, zoals iets met een deadline vandaag of iets urgents.
- **Resultaten en vragen**: een antwoord dat klaarstaat om te versturen, een login die een taak nodig heeft of een vraag van Fleet.
- **Herinneringen**: gesnoozede to-do's en antwoorden waarop je wacht die terugkomen.
- **Ochtendoverzicht**: één kort overzicht van je dag. Zie hieronder.
- **Avondoverzicht**: wat je vandaag hebt gedaan en wat er morgen nog openstaat. Zie hieronder.

Voor elk soort melding kun je meldingen aan- of uitzetten voor **Telefoon** (de telefoonapp of meldingen in de browser van een telefoon), **Computer** (de desktopapp of meldingen in de browser van een computer), **Telegram** zodra dat is ingesteld en **E-mail** op een gehoste Machine of een Machine op The Machine Network. Alles staat aan, behalve de overzichten via Telegram. De instellingen voor Telefoon en Computer komen overeen met je oude schakelaar voor **Push**.

Bij een kolom zonder apparaat staat **Nog geen**. De schakelaars blijven uitgeschakeld totdat een apparaat meldingen heeft ingeschakeld. Onder de tabel staat per apparaat of het een telefoon of computer is.

Je **Werkuren** staan in hetzelfde tabblad: werkdagen, wanneer meldingen kunnen binnenkomen, wanneer gesnoozede items terugkomen, de tijden van de overzichten en je tijdzone. Zie [Werkuren](work-hours.md).

## Alleen wat niet kan wachten

Een pushmelding, een melding via Telegram of een e-mail wordt alleen verstuurd voor:

- een to-do met een deadline vandaag of die als urgent is gemarkeerd;
- een antwoord waarop iemand wacht, dat als concept klaarstaat om te versturen;
- een taak waarvoor je moet inloggen;
- een snooze die terugkomt op het tijdstip dat je hebt gekozen.

Al het andere verschijnt stil op het dashboard (en zonder melding in Telegram) en wacht op het ochtendoverzicht. Op een vrije dag krijg je alleen meldingen voor urgente items of items met een deadline vandaag. Je krijgt maximaal 8 pushmeldingen per dag. Als je het dashboard 3 dagen niet opent, krijg je alleen het ochtendoverzicht totdat je terug bent.

## Wanneer je een melding krijgt

The Machine controleert of je het dashboard echt gebruikt, niet alleen of het openstaat:

- In gebruik (op de voorgrond, en je hebt in de afgelopen 10 minuten geklikt, getypt of gescrold): je krijgt geen melding. Telegram-berichten komen zonder melding binnen. Alleen openen of herladen telt niet.
- Niet aanwezig (op de achtergrond, gesloten of 10 minuten inactief): een pushmelding wordt een minuut nadat je weg bent verstuurd, tenzij je bent teruggekomen en de melding hebt gezien. De melding gaat naar je telefoons, je computers of allebei, zoals in de rij voor dat soort melding staat.
- Je hebt 15 minuten later nog niets ontvangen en het kan niet wachten: je krijgt één e-mail, maximaal één per uur. Wat je al hebt gezien of afgehandeld, wordt weggelaten. Elke to-do staat er één keer in, met de huidige status. Op de meeste dagen is het ochtendoverzicht de enige e-mail.
- Je hebt iets ontvangen als er een melding op je telefoon of in je browser is verschenen, of als Telegram het bericht heeft ontvangen. Een telefoon die uitstaat, offline is of meldingen heeft uitgeschakeld, telt niet mee. Telegram telt ook niet mee zolang je het dashboard gebruikt. Als een melding alleen op een computer is verschenen, krijg je voor urgente items of items met een deadline vandaag toch een e-mail: misschien ben je niet in de buurt.
- Geen telefoonapp, browsermeldingen of Telegram? Dan krijg je voor alles hierboven een e-mail.
- Telegram is niet bereikbaar: de pushmelding wordt alsnog verstuurd, één keer. The Machine probeert het daarna zelf opnieuw via Telegram.
- Een teamgenoot geeft je een to-do en je Machine kan je niet bereiken via telefoon of Telegram: als je de to-do na 15 minuten nog niet hebt gezien, krijg je één e-mail met de titel en een link. Zet **E-mail** voor **Resultaten en vragen** uit om dit te stoppen.
- Je Claude-login verloopt binnen 3 dagen of is verlopen: je krijgt één e-mail met **Opnieuw inloggen**, één keer per login. Zet **E-mail** voor **Resultaten en vragen** uit om dit te stoppen.
- Buiten je werkuren krijg je geen meldingen. Het staat in het ochtendoverzicht.
- Een nieuwe werk-to-do op een vrije dag wacht tot het tijdstip van het overzicht op je volgende werkdag. Bij de to-do staat wanneer je een melding krijgt, bijvoorbeeld Melding ma 2 nov · 08:30.

Voortgang en wijzigingen geven geen meldingen. Een nieuw resultaat bij een to-do die je nog niet hebt gezien, wordt bijgewerkt zonder nieuwe melding. Bij meerdere meldingen kort na elkaar krijg je er maar één. Het app-icoon laat zien hoeveel to-do's je aandacht nodig hebben.

## Knoppen in meldingen

Elke melding heeft knoppen voor de volgende stap. In de telefoonapp:

- Nieuwe to-do: **Doe het**, **Snooze**, **Als gedaan markeren**.
- Concept klaar: **Concept openen**, **Snooze**, **Als gedaan markeren**.
- Resultaat klaar: **Openen**, **Als gedaan markeren**, **Snooze**.
- Je antwoord nodig, vastgelopen of een login nodig: **Antwoorden**, **Openen** of **Inloggen**, daarna **Snooze** en **Als gedaan markeren**.
- Herinnering: **Als gedaan markeren**, **Snooze**, **Openen**.
- Ochtendoverzicht: tik erop om het te openen.

In een browser en in Telegram zie je twee van die knoppen. Bij vragen van Fleet blijven **Antwoorden** en **Weigeren** beschikbaar.

Je verstuurt, betaalt of verzendt niets vanuit een melding. Een concept wordt altijd eerst geopend, zodat je het kunt bekijken voordat het wordt verstuurd. Met **Concept openen** zie je de to-do in je lijst, met het volledige concept erbij. **Doe het** start alleen het werk aan een nieuwe to-do.

In de telefoonapp moet je eerst ontgrendelen om **Snooze** of **Als gedaan markeren** te gebruiken. In een browser openen ze het dashboard, waar de actie wordt uitgevoerd en je **Ongedaan maken** ziet. Met **Snooze** komt de to-do over twee uur terug, of de volgende ochtend als het om een herinnering gaat.

E-mails hebben links om items te openen (en om te snoozen als je ergens op wacht). Ze openen alleen het dashboard.

Als je op een melding tikt, of op **Openen** in een e-mail of Telegram, zie je de to-do uitgelicht in je lijst, waar die nu ook staat: **Net gedaan**, **Gedaan**, **Komt later terug** of een andere weergave. De chat wordt nooit geopend. Als de pagina nog niet is bijgewerkt, volgt hij de to-do zodra dat wel zo is.

## Het ochtendoverzicht

Het wordt op werkdagen verstuurd op het tijdstip van **Ochtendoverzicht**, tenzij er niets te melden is. Valt dat tijdstip vóór **Gesnoozede items komen terug om**, dan wacht het overzicht tot 5 minuten daarna, zodat de to-do's die die ochtend terugkomen erin staan. Met **Voorbeeld** bekijk je het overzicht zonder het te versturen. Standaard krijg je een pushmelding en een e-mail. Het overzicht is kort genoeg om in één oogopslag te lezen:

- een begroeting met wat er vandaag belangrijk is, zoals "Goedemorgen Sam, 2 antwoorden staan klaar om te versturen" of, bij één to-do, "Goedemorgen Sam, klaar voor je akkoord: het bestelformulier versturen". Alleen to-do's met een concept of resultaat dat je moet goedkeuren tellen als klaar. Een to-do waarvoor je eerst nog antwoord moet geven, telt niet mee;
- de to-do's die in de begroeting zijn meegeteld, elk met een link om ze te openen, en wat vandaag een deadline heeft. Anders staan er maximaal drie dingen om te doen;
- maximaal vijf to-do's die je zelf hebt toegevoegd en die op jou wachten, ongeacht wat er in de begroeting is meegeteld;
- hoeveel andere to-do's nog kunnen wachten en hoelang je er op jouw tempo over doet, zoals "Er kunnen nog 12 wachten, ongeveer 5 min om ze af te handelen." To-do's die op jouw antwoord wachten tellen niet mee in die tijd. Een to-do met een deadline vandaag die tot later is gesnoozed, of waaraan The Machine nog werkt, telt pas mee zodra die op jou wacht. Het aantal komt overeen met de to-do's die in je lijst op je wachten.
- je meetings in één regel.

Met **Openen** zie je de to-do uitgelicht in je lijst, ook als die is afgerond of gesnoozed. Een belofte opent de bijbehorende to-do, of de eigen pagina als die nog geen to-do heeft.

De pushmelding bevat hetzelfde, maar zonder links. Tik erop, of op de link onderaan de e-mail, om dit overzicht opnieuw te lezen in **To-do's**.

## Het avondoverzicht

Het wordt op werkdagen één keer verstuurd, op het tijdstip bij **Werkuren**. Standaard is dat 15 minuten vóór **Tot**, via de kanalen die je in de rij hierboven hebt gekozen. Je krijgt het alleen op een dag waarop je actief was: je hebt het dashboard gebruikt of een keuze gemaakt bij een to-do, in Telegram, in de chat of met je stem. Op een dag zonder afgeronde to-do's of gehouden meetings krijg je het niet.

Het begint met een telling van je dag, zoals "Goedenavond Sam, vandaag 4 to-do's gedaan". Daarna volgen de delen **Werk** en **Privé**. Een deel zonder items wordt weggelaten. Een melding over je Machine zelf staat in geen van beide delen. Elk deel bevat:

- **Vandaag gedaan**: maximaal drie to-do's die jij of je Machine heeft afgerond, gevolgd door "+12 meer" en de meetings van die dag, zoals "+3 meetings: prijsoverleg en nog 2";
- **Open voor morgen** (op vrijdag voor je volgende werkdag): de eerste meetings en wat een deadline heeft.

Aan het einde staat hoeveel to-do's nog op jou wachten. Tik op de pushmelding, of op de link onderaan de e-mail, om het overzicht opnieuw te lezen, met **Werk kopiëren** en **Privé kopiëren**. Zet de rij uit om het overzicht stop te zetten.

## Privacy

Pushmeldingen gaan rechtstreeks van je Machine naar je apparaat en zijn daarvoor versleuteld. E-mail loopt via de mailserver van The Machine en je e-mailprovider. Als [Voorzichtig](security-levels.md) to-do-tekst in meldingen verbergt, bevatten e-mails alleen aantallen. Zet **E-mail** voor een soort melding uit om die niet meer via e-mail te ontvangen.

Schakel pushmeldingen voor een apparaat in bij **Dit apparaat**, of bekijk [De app installeren](phone-app.md). De [mobiele app](mobile-app.md) ontvangt een gewone melding via Apple of Google en vraagt daarna je Machine om de titel en de volgende stap.
