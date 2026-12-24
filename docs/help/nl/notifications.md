---
title: Meldingen
area: settings
summary: Wat je ontvangt, waar en wanneer: alleen wat niet kan wachten geeft een melding, de rest staat in één ochtendoverzicht.
covers: settings:notify
code: machine/notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 981a8611f5e02b17
---
Wil je minder meldingen of andere meldingen? Kies in **Instellingen** > **Meldingen** waar je elk type melding ontvangt:

- **Nieuwe to-do's**: alleen wat niet kan wachten, zoals iets met een deadline vandaag of iets urgents.
- **Resultaten en vragen**: een antwoord dat klaarstaat om te versturen, een login die nodig is voor een taak of een vraag van Fleet.
- **Herinneringen**: to-do's die je hebt gesnoozed en antwoorden waar je op wacht.
- **Ochtendoverzicht**: één kort overzicht van je dag. Zie hieronder.
- **Avondoverzicht**: wat je vandaag hebt gedaan en wat er morgen nog openstaat. Zie hieronder.

Voor elk type kun je meldingen aan- of uitzetten voor **Telefoon** (de telefoonapp of meldingen in de browser op je telefoon), **Computer** (de computerapp of meldingen in de browser op je computer), **Telegram** zodra dat is ingesteld, en **E-mail** op een gehoste Machine of een Machine op The Machine Network. Alles staat aan, behalve de overzichten op Telegram. De instellingen voor Telefoon en Computer volgen de oude instelling voor **Push**.

In een kolom zonder apparaat staat **Nog geen**. De schakelaars werken pas zodra er voor dat apparaat meldingen aanstaan. Onder de tabel staat bij elk apparaat of het een telefoon of computer is.

Je **Werkuren** staan in hetzelfde tabblad: je werkdagen, wanneer meldingen mogen worden verstuurd, wanneer gesnoozede items terugkomen, de tijden van je overzichten en je tijdzone. Zie [Werkuren](work-hours.md).

## Alleen wat niet kan wachten

Je krijgt alleen een pushmelding, een melding op Telegram of een e-mail voor:

- een to-do met een deadline vandaag of die als urgent is gemarkeerd;
- een antwoord waar iemand op wacht, dat als concept klaarstaat om te versturen;
- een taak waarvoor je moet inloggen;
- een snooze die terugkomt op het tijdstip dat je hebt gekozen.

Al het andere verschijnt stilletjes op het dashboard en zonder geluid op Telegram. Het wacht op het ochtendoverzicht. Op een vrije dag krijg je alleen een melding voor iets urgents of met een deadline vandaag. Je krijgt maximaal 8 pushmeldingen per dag. Als je het dashboard 3 dagen niet opent, krijg je alleen het ochtendoverzicht tot je terug bent.

## Wanneer je een melding krijgt

Er wordt gecontroleerd of je het dashboard echt gebruikt, niet alleen of het openstaat:

- Als je het gebruikt (het staat op de voorgrond en je hebt in de afgelopen 10 minuten geklikt, getypt of gescrold), krijg je geen melding. Telegram-meldingen komen zonder geluid binnen. Alleen het dashboard openen of opnieuw laden telt niet.
- Als je weg bent (het dashboard staat op de achtergrond, is gesloten of is 10 minuten niet gebruikt), krijg je een minuut nadat je bent weggegaan een pushmelding, tenzij je bent teruggekomen en die hebt gezien. De melding gaat naar je telefoons, computers of allebei, zoals aangegeven in de rij voor dat type.
- Als je 15 minuten later nog niets hebt ontvangen en het niet kan wachten, krijg je er één e-mail over, maximaal één per uur. Wat je al hebt gezien of afgehandeld, wordt weggelaten. Elke to-do staat er één keer in, zoals die er op dat moment uitziet. Op de meeste dagen is het ochtendoverzicht de enige e-mail.
- Een melding is ontvangen als die op je telefoon of in je browser is getoond, of als Telegram het bericht heeft ontvangen. Een telefoon die uitstaat, offline is of meldingen uit heeft staan, telt niet mee. Telegram telt ook niet mee terwijl je het dashboard gebruikt. Als een melding alleen op een computer is getoond, krijg je toch een e-mail over iets urgents of met een deadline vandaag: je bent misschien niet in de buurt.
- Heb je geen telefoonapp, browsermeldingen of Telegram? Dan krijg je voor alles hierboven een e-mail.
- Is Telegram niet bereikbaar? Dan wordt de pushmelding één keer verstuurd en probeert Telegram het daarna zelf opnieuw.
- Geeft een teamgenoot je een to-do en kan je Machine je niet bereiken via je telefoon of Telegram? Dan krijg je 15 minuten later één e-mail met de titel en een link, als je de to-do nog niet hebt gezien. Zet **E-mail** bij **Resultaten en vragen** uit om dit uit te schakelen.
- Loopt je AI-login af? Dan krijg je tijdens je werkuren één melding via de kanalen die je hebt gekozen bij **Resultaten en vragen**. De pushmelding vertelt wat er wordt gepauzeerd. Als je Machine een installatiepagina of een link naar het dashboard heeft, bevat de e-mail de knop **Opnieuw inloggen**. Als bekend is wanneer je Claude-login afloopt, kan die e-mail maximaal 3 dagen eerder komen.
- Buiten je werkuren krijg je niets. Het komt in het ochtendoverzicht.
- Een nieuwe werk-to-do op een vrije dag wacht tot de tijd van je ochtendoverzicht op je volgende werkdag. Bij de to-do staat wanneer je de melding krijgt, bijvoorbeeld: Melding ma 2 nov · 08:30.

Je krijgt geen meldingen over voortgang of wijzigingen. Een nieuw resultaat voor een to-do die je nog niet hebt gezien, wordt bijgewerkt zonder nieuwe melding. Bij meerdere meldingen kort na elkaar krijg je er maar één. Het appicoon toont hoeveel to-do's je aandacht nodig hebben.

## Knoppen in meldingen

Elke melding heeft knoppen voor de volgende stap. In de telefoonapp:

- Nieuwe to-do: **Doe het**, **Snoozen**, **Als gedaan markeren**.
- Concept klaar: **Concept openen**, **Snoozen**, **Als gedaan markeren**.
- Resultaat klaar: **Openen**, **Als gedaan markeren**, **Snoozen**.
- Je antwoord is nodig, iets zit vast of je moet inloggen: **Beantwoorden**, **Openen** of **Inloggen**, gevolgd door **Snoozen** en **Als gedaan markeren**.
- Herinnering: **Als gedaan markeren**, **Snoozen**, **Openen**.
- Iemand heeft nog steeds niet geantwoord: **Herinneren**, **Snoozen**, **Als gedaan markeren**. Op iPhone staat op de eerste knop **Doe het**.
- Ochtendoverzicht: tik erop om het te openen.

In een browser en op Telegram zie je er twee. Bij Fleet-vragen blijven **Beantwoorden** en **Afwijzen** staan.

Er wordt niets verstuurd, betaald of ingediend vanuit een melding. Een concept wordt altijd eerst geopend, zodat je het kunt bekijken voordat het wordt verstuurd. Met **Concept openen** zie je de to-do in je lijst, inclusief het volledige concept. **Doe het** start alleen het werk aan een nieuwe to-do. **Herinneren** maakt alleen een concept van de herinnering.

In de telefoonapp moet je eerst ontgrendelen voordat je **Snoozen** of **Als gedaan markeren** kunt kiezen. In een browser openen de knoppen het dashboard, waar de actie wordt uitgevoerd. Met snoozen komt de to-do over twee uur terug, of bij een herinnering de volgende ochtend.

E-mails bevatten links om iets te openen (en een link om te snoozen voor items waarop je wacht). Ze openen alleen het dashboard.

Als je op een melding tikt, of op **Openen** in een e-mail of op Telegram, zie je de to-do gemarkeerd in je lijst, waar die op dat moment ook staat: **Net gedaan**, **Gedaan**, **Komt later terug** of een andere weergave. De chat wordt nooit geopend. Als de pagina nog niet is bijgewerkt, wordt de to-do alsnog getoond zodra dat wel zo is.

## Het ochtendoverzicht

Je krijgt het op werkdagen op het tijdstip van **Ochtendoverzicht**, tenzij er niets te melden is. Valt dat tijdstip vóór **Gesnoozede items komen terug om**, dan wacht het overzicht tot 5 minuten daarna. Zo staan de to-do's die die ochtend terugkomen er ook in. Met **Voorbeeld** bekijk je het overzicht zonder het te versturen.

Als je nergens bereikbaar bent, bijvoorbeeld omdat je computer nog niet online is, wordt het elke 5 minuten opnieuw geprobeerd, maximaal 3 uur lang en binnen je werkuren. Het avondoverzicht werkt hetzelfde.

Standaard krijg je een pushmelding en een e-mail. Het overzicht is kort genoeg om in één oogopslag te lezen:

- een begroeting met wat vandaag belangrijk is, zoals "Goedemorgen Sam, 2 antwoorden staan klaar om te versturen" of, bij één to-do, "Goedemorgen Sam, klaar voor je akkoord: het bestelformulier versturen". Alleen to-do's met een concept of resultaat dat je moet goedkeuren tellen als klaargezet. Een to-do waarvoor eerst je antwoord nodig is, telt niet mee;
- de to-do's die in de begroeting worden genoemd, elk met een link om ze te openen, en wat vandaag een deadline heeft. Anders staan er maximaal drie to-do's;
- maximaal vijf to-do's die je zelf hebt toegevoegd en waarvoor jij aan zet bent, ongeacht wat er in de begroeting staat;
- hoeveel andere to-do's kunnen wachten en hoe lang je er op jouw tempo over doet, bijvoorbeeld: "Er kunnen nog 12 to-do's wachten, ongeveer 5 min om ze af te handelen." To-do's waarvoor jouw antwoord nodig is, tellen niet mee voor die tijd. Een to-do met een deadline vandaag die je tot later hebt gesnoozed, of waaraan The Machine nog werkt, telt pas mee zodra jij aan zet bent. Het aantal komt overeen met de to-do's die in je lijst op je wachten;
- je meetings op één regel.

Met **Openen** zie je de to-do gemarkeerd in je lijst, ook als die is afgerond of gesnoozed. Een belofte opent de bijbehorende to-do, of de eigen pagina als er nog geen to-do is.

De pushmelding bevat hetzelfde overzicht zonder links. Tik erop, of op de link onderaan de e-mail, om het overzicht opnieuw te lezen in **To-do's**.

## Het avondoverzicht

Je krijgt het één keer op werkdagen, op het tijdstip bij **Werkuren**, standaard 15 minuten vóór **Tot**, via de kanalen die je hierboven in de rij hebt gekozen. Je krijgt het alleen op een dag waarop je actief was: je hebt het dashboard gebruikt of daar, op Telegram, in de chat of met je stem een keuze gemaakt voor een to-do. Als je die dag geen to-do hebt afgerond en geen meeting hebt gehad, krijg je het niet.

Het begint met een telling van de dag, zoals "Goedenavond Sam, vandaag 4 to-do's gedaan", gevolgd door een deel **Werk** en een deel **Privé**. Een deel zonder inhoud wordt weggelaten. Een melding over je Machine zelf staat in geen van beide delen. Beide delen bevatten:

- **Vandaag gedaan**: maximaal drie to-do's die jij of je Machine heeft afgerond, gevolgd door bijvoorbeeld "+12 meer" en de meetings van die dag, zoals "+3 meetings: gesprek over prijzen en nog 2";
- **Open voor morgen** (op vrijdag je volgende werkdag): de eerste meetings en wat een deadline heeft.

Het overzicht eindigt met het aantal to-do's dat nog op je wacht. Tik op de pushmelding of op de link onderaan de e-mail om het opnieuw te lezen, met **Werk kopiëren** en **Privé kopiëren**. Zet de rij uit om het overzicht stop te zetten.

## Privacy

Pushmeldingen gaan versleuteld rechtstreeks van je Machine naar je apparaat. E-mail gaat via de mailserver van The Machine en je e-mailprovider. Als [Voorzichtig](security-levels.md) de tekst van to-do's in meldingen verbergt, bevatten e-mails alleen aantallen. Zet **E-mail** voor een type uit om dat type niet via e-mail te ontvangen.

Zet pushmeldingen voor een apparaat aan bij **Dit apparaat**, of bekijk [De app installeren](phone-app.md). De [mobiele app](mobile-app.md) stuurt een eenvoudige melding via Apple of Google en vraagt daarna je Machine om de titel en volgende stap.
