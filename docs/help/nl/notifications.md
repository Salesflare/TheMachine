---
title: Meldingen
area: settings
summary: Wat je bereikt, waar en wanneer: alleen wat niet kan wachten geeft een melding. De rest staat in één ochtendoverzicht.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 265fe75dbec57f0d
---
Wil je minder meldingen of andere meldingen? Kies in **Instellingen** > **Meldingen** waar je elk type wilt ontvangen:

- **Nieuwe to-do's**: alleen wat niet kan wachten, zoals iets met een deadline vandaag of iets urgents.
- **Resultaten en vragen**: een antwoord dat klaarstaat om te versturen, een login die nodig is voor een taak of een vraag in Fleet.
- **Herinneringen**: gesnoozede to-do's en antwoorden waar je op wacht die weer terugkomen.
- **Ochtendoverzicht**: één kort overzicht van je dag. Zie hieronder.
- **Avondoverzicht**: wat je vandaag hebt gedaan en wat er morgen nog openstaat. Zie hieronder.

Voor elk type kun je meldingen aan- of uitzetten voor **Telefoon** (de telefoonapp of meldingen in de browser van je telefoon), **Computer** (de desktopapp of meldingen in de browser van je computer), **Telegram** zodra je dat hebt ingesteld, en **E-mail** op een gehoste Machine of een Machine op The Machine Network. Alles staat aan, behalve de overzichten op Telegram. De instellingen voor Telefoon en Computer zijn overgenomen van je oude schakelaar voor **Push**.

Bij een kolom zonder apparaat staat **Nog geen**. De schakelaars werken pas zodra er meldingen zijn ingeschakeld voor een apparaat. Onder de tabel staat bij elk apparaat of het een telefoon of computer is.

Je **Werkuren** staan in hetzelfde tabblad: werkdagen, wanneer meldingen verstuurd mogen worden, wanneer snoozes terugkomen, de tijden van je overzichten en je tijdzone. Zie [Werkuren](work-hours.md).

## Alleen wat niet kan wachten

Je krijgt alleen een pushmelding, een melding op Telegram of een e-mail voor:

- een to-do met een deadline vandaag of die als urgent is gemarkeerd;
- een antwoord waar iemand op wacht en dat als concept klaarstaat om te versturen;
- een taak waarvoor je moet inloggen;
- een snooze die terugkomt op het tijdstip dat je hebt gekozen.

Al het andere verschijnt stil op het dashboard (en zonder melding in Telegram) en wacht op het ochtendoverzicht. Op een vrije dag krijg je alleen een melding voor iets urgents of met een deadline vandaag. Je krijgt maximaal 8 pushmeldingen per dag. Als je het dashboard 3 dagen niet opent, krijg je alleen het ochtendoverzicht tot je terug bent.

## Wanneer je een melding krijgt

Er wordt gekeken of je het dashboard echt gebruikt, niet alleen of het openstaat:

- In gebruik (op de voorgrond, en je hebt in de afgelopen 10 minuten geklikt, getypt of gescrold): je krijgt geen melding. Telegram-berichten komen zonder melding binnen. Alleen het dashboard openen of opnieuw laden telt niet.
- Niet actief (op de achtergrond, gesloten of 10 minuten inactief): één minuut nadat je weg bent, krijg je een pushmelding, tenzij je terugkwam en die al zag. De melding gaat naar je telefoons, computers of allebei, zoals aangegeven in de rij van dat type.
- Heb je 15 minuten later nog niets ontvangen en kan het niet wachten? Dan krijg je er één e-mail over, maximaal één per uur. Wat je al hebt gezien of afgehandeld, wordt weggelaten. Elke to-do staat er één keer in, met de huidige status. Op de meeste dagen is het ochtendoverzicht de enige e-mail.
- Je hebt iets ontvangen zodra er een melding op je telefoon of in je browser verscheen, of Telegram het bericht heeft aangenomen. Een telefoon die uitstaat, offline is of meldingen heeft uitgeschakeld telt niet mee. Telegram telt ook niet mee zolang je het dashboard gebruikt. Als de melding alleen op een computer is verschenen, wordt iets urgents of met een deadline vandaag alsnog gemaild: misschien ben je niet bij je computer.
- Geen telefoonapp, browsermeldingen of Telegram? Dan krijg je voor alles hierboven een e-mail.
- Telegram is niet bereikbaar: de pushmelding wordt toch één keer verstuurd. Telegram wordt daarna automatisch opnieuw geprobeerd.
- Een teamgenoot geeft je een to-do en je Machine kan je niet bereiken via telefoon of Telegram: als je de to-do nog niet hebt gezien, krijg je 15 minuten later één e-mail met de titel en een link. Zet **E-mail** voor **Resultaten en vragen** uit om dit te stoppen.
- Je AI-login verloopt: tijdens je werkuren krijg je één melding via de kanalen die je hebt gekozen voor **Resultaten en vragen**. In de pushmelding staat wat er wordt gepauzeerd. Als je Machine een installatiepagina of dashboardlink heeft, bevat de e-mail een knop **Opnieuw inloggen**. Als bekend is wanneer je Claude-login verloopt, kan de e-mail maximaal 3 dagen eerder komen.
- Buiten je werkuren krijg je niets. Het staat in het ochtendoverzicht.
- Een nieuwe werkto-do op een vrije dag wacht tot het tijdstip van je overzicht op de eerstvolgende werkdag. Bij de to-do staat wanneer je de melding krijgt, bijvoorbeeld: Melding ma 2 nov · 08:30.

Voortgang en bewerkingen geven nooit een melding. Een nieuw resultaat bij een to-do die je nog niet hebt gezien, wordt bijgewerkt zonder nieuwe melding. Bij een reeks meldingen krijg je er maar één. Het pictogram van de app toont hoeveel to-do's je aandacht nodig hebben.

## Knoppen in meldingen

Elke melding heeft knoppen voor de volgende stap. In de telefoonapp:

- Nieuwe to-do: **Doe het**, **Snooze**, **Als gedaan markeren**.
- Concept klaar: **Concept openen**, **Snooze**, **Als gedaan markeren**.
- Resultaat klaar: **Openen**, **Als gedaan markeren**, **Snooze**.
- Je antwoord nodig, iets loopt vast of je moet inloggen: **Beantwoorden**, **Openen** of **Inloggen**, gevolgd door **Snooze** en **Als gedaan markeren**.
- Herinnering: **Als gedaan markeren**, **Snooze**, **Openen**.
- Ochtendoverzicht: tik erop om het te openen.

In een browser en op Telegram worden twee knoppen getoond. Bij vragen van Fleet staan altijd de knoppen **Beantwoorden** en **Afwijzen**.

Vanuit een melding wordt er niets verstuurd, betaald of ingediend. Een concept wordt altijd eerst geopend, zodat je het ziet voordat het wordt verstuurd. Met **Concept openen** verschijnt de to-do in je lijst, met het volledige concept. **Doe het** start alleen het werk aan een nieuwe to-do.

In de telefoonapp moet je eerst ontgrendelen om **Snooze** of **Als gedaan markeren** te gebruiken. In een browser wordt het dashboard geopend, waar de actie wordt uitgevoerd en **Ongedaan maken** wordt getoond. Met **Snooze** komt de to-do over twee uur terug, of de volgende ochtend als het om een herinnering gaat.

E-mails bevatten links om iets te openen (en **Snooze** voor items waarop je wacht). Die openen alleen het dashboard.

Als je op een melding tikt, of op **Openen** in een e-mail of op Telegram, verschijnt de to-do gemarkeerd in je lijst, waar hij op dat moment ook staat: **Net gedaan**, **Gedaan**, **Komt later terug** of een andere weergave. De chat wordt nooit geopend. Als de pagina nog niet is bijgewerkt, wordt de to-do gevolgd zodra dat wel zo is.

## Het ochtendoverzicht

Je krijgt het op werkdagen op het tijdstip van **Ochtendoverzicht**, tenzij er niets te melden is. Valt dat tijdstip vóór **Gesnoozede items komen terug om**, dan wacht het overzicht tot 5 minuten daarna. Zo staan de to-do's die die ochtend terugkomen erin. Met **Voorbeeld** bekijk je het zonder het te versturen. Standaard krijg je het als pushmelding en e-mail. Het is kort genoeg om snel te lezen:

- een begroeting met wat vandaag belangrijk is, zoals "Goedemorgen Sam, 2 antwoorden staan klaar om te versturen" of, bij één to-do, "Goedemorgen Sam, klaar voor je akkoord: het bestelformulier versturen". Alleen to-do's met een concept of resultaat dat je moet goedkeuren tellen als klaar. Een to-do waarvoor eerst je antwoord nodig is, telt niet mee;
- de to-do's die in de begroeting meetellen, elk met een link **Openen**, en wat vandaag een deadline heeft; anders maximaal drie dingen om te doen;
- maximaal vijf to-do's die je zelf hebt toegevoegd en die op jou wachten, ongeacht wat er in de begroeting staat;
- hoeveel andere to-do's kunnen wachten en hoelang je er op jouw tempo over doet, bijvoorbeeld: "12 andere kunnen wachten, ongeveer 5 min om ze af te handelen." To-do's die op je antwoord wachten tellen niet mee voor die tijd. Een to-do met een deadline vandaag die tot later is gesnoozed, of waar The Machine nog aan werkt, telt pas mee zodra hij op jou wacht. Het aantal komt overeen met het aantal to-do's dat in je lijst op je wacht;
- je meetings op één regel.

Met **Openen** verschijnt de to-do gemarkeerd in je lijst, ook als die gedaan of gesnoozed is. Een belofte opent de bijbehorende to-do, of de eigen pagina als die nog geen to-do heeft.

De pushmelding bevat dezelfde informatie, maar zonder links. Tik erop of op de link onderaan de e-mail om dit overzicht opnieuw te lezen bij **To-do's**.

## Het avondoverzicht

Je krijgt het één keer op werkdagen, op het tijdstip in **Werkuren**. Standaard is dat 15 minuten voor **Tot**, via de kanalen die je in de rij hierboven hebt gekozen. Je krijgt het alleen op een dag waarop je aanwezig was: je hebt het dashboard gebruikt of een keuze gemaakt bij een to-do, op Telegram, in de chat of met je stem. Op een dag waarop je geen to-do hebt afgerond en geen meeting hebt gehad, krijg je het niet.

Het begint met een samenvatting van je dag, bijvoorbeeld "Goedenavond Sam, vandaag 4 to-do's gedaan", gevolgd door een deel **Werk** en een deel **Privé**. Een deel zonder inhoud wordt weggelaten. Een melding over je Machine zelf staat in geen van beide delen. Elk deel bevat:

- **Vandaag gedaan**: maximaal drie to-do's die jij of je Machine hebben afgerond, gevolgd door bijvoorbeeld "+12 andere" en de meetings van die dag, zoals "+3 meetings: prijsoverleg en 2 andere";
- **Open voor morgen** (op vrijdag voor je volgende werkdag): de eerste meetings en wat een deadline heeft.

Het eindigt met het aantal to-do's dat nog op je wacht. Tik op de pushmelding of op de link onderaan de e-mail om het opnieuw te lezen, met **Werk kopiëren** en **Privé kopiëren**. Zet de rij uit om het overzicht stop te zetten.

## Privacy

Pushmeldingen gaan rechtstreeks van je Machine naar je apparaat en worden daarvoor versleuteld. E-mail gaat via de mailserver van The Machine en je e-mailprovider. Als [Voorzichtig](security-levels.md) de tekst van to-do's verbergt in meldingen, bevatten e-mails alleen aantallen. Zet **E-mail** voor een type uit om het niet via e-mail te ontvangen.

Schakel pushmeldingen voor een apparaat in bij **Dit apparaat**, of bekijk [De app installeren](phone-app.md). De [mobiele app](mobile-app.md) ontvangt een gewone melding via Apple of Google en vraagt daarna je Machine om de titel en de volgende stap.
