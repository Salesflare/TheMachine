---
title: Meldingen
area: settings
summary: Wat je ontvangt, waar en wanneer: alleen wat niet kan wachten geeft een melding. De rest staat in één ochtendoverzicht.
covers: settings:notify
code: machine/notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: f07255d7a30493de
---
Wil je minder meldingen of andere meldingen ontvangen? Kies in **Instellingen** bij **Meldingen** waar je elke soort wilt ontvangen:

- **Nieuwe to-do's**: alleen wat niet kan wachten, zoals iets met een deadline vandaag of iets urgents.
- **Resultaten en vragen**: een antwoord dat klaarstaat om te versturen, een taak waarvoor je moet inloggen of een vraag van Fleet.
- **Herinneringen**: to-do's die je hebt gesnoozed en antwoorden waarop je wacht die weer onder je aandacht komen.
- **Ochtendoverzicht**: één kort overzicht van je dag. Zie hieronder.
- **Avondoverzicht**: wat je vandaag hebt gedaan en wat er morgen nog openstaat. Zie hieronder.

Voor elke soort kun je meldingen aan- of uitzetten voor **Telefoon** (de telefoonapp of meldingen in de browser op je telefoon), **Computer** (de desktopapp of meldingen in de browser op je computer), **Telegram** zodra dat is ingesteld, en **E-mail** op een gehoste Machine of een Machine op The Machine Network. Alles staat aan, behalve de overzichten op Telegram. De instellingen voor Telefoon en Computer volgen hoe je oude schakelaar voor **Push** stond.

In een kolom waarvoor nog geen apparaat is ingesteld, staat **Nog geen**. De schakelaars blijven daar inactief totdat er een apparaat is ingesteld waarop meldingen aanstaan. Onder de tabel staat per apparaat of het een telefoon of computer is.

Je **Werkuren** staan in hetzelfde tabblad: werkdagen, wanneer meldingen mogen worden verstuurd, wanneer gesnoozede items terugkomen, de tijden van de overzichten en je tijdzone. Zie [Werkuren](work-hours.md).

## Alleen wat niet kan wachten

Een pushmelding, een melding via Telegram of een e-mail wordt alleen verstuurd voor:

- een to-do met een deadline vandaag of die als urgent is gemarkeerd;
- een antwoord waarop iemand wacht, dat klaarstaat als concept om te versturen;
- een taak waarvoor je moet inloggen;
- een snooze die terugkomt op het tijdstip dat je hebt gekozen.

Ook voor de allereerste to-do krijg je één keer een melding zonder geluid als je Machine bij zijn eerste controle niets voor je heeft gevonden.

Al het andere komt stil op het dashboard te staan (en zonder melding op Telegram) en wacht op het ochtendoverzicht. Op een vrije dag krijg je alleen een melding voor iets urgents of met een deadline vandaag. Je krijgt maximaal 8 pushmeldingen per dag. Als je het dashboard 3 dagen niet opent, ontvang je alleen het ochtendoverzicht totdat je terug bent.

## Wanneer je een melding krijgt

Er wordt gecontroleerd of je het dashboard echt gebruikt, niet alleen of het openstaat:

- Als je het gebruikt (het staat voor je en je hebt de afgelopen 10 minuten geklikt, getypt of gescrold), krijg je geen melding. Telegram-berichten komen stil binnen. Alleen het dashboard openen of opnieuw laden telt niet.
- Als je weg bent (het dashboard staat op de achtergrond, is gesloten of is 10 minuten inactief), wordt een minuut nadat je bent weggegaan een pushmelding verstuurd, tenzij je bent teruggekomen en die hebt gezien. De melding gaat naar je telefoon, computer of beide, zoals aangegeven in de rij voor die soort.
- Als je 15 minuten later nog niets hebt ontvangen en het niet kan wachten, krijg je er één e-mail over, maximaal één per uur. Wat je al hebt gezien of afgehandeld, wordt weggelaten. Elke to-do staat er één keer in, met de huidige status. De meeste dagen is het ochtendoverzicht de enige e-mail.
- Een melding is ontvangen als die op je telefoon of in je browser is weergegeven, of als Telegram het bericht heeft aangenomen. Een telefoon die uitstaat, offline is of meldingen uit heeft staan, telt niet mee. Telegram telt ook niet mee zolang je het dashboard gebruikt. Is de melding alleen op een computer weergegeven, dan krijg je voor iets urgents of met een deadline vandaag toch een e-mail: misschien ben je niet achter je computer.
- Heb je geen telefoonapp, browsermeldingen of Telegram? Dan krijg je voor alles hierboven een e-mail.
- Is Telegram niet bereikbaar? Dan wordt de pushmelding alsnog één keer verstuurd en probeert Telegram het zelf opnieuw.
- Stuurt een teamgenoot je een to-do en kan je Machine je niet bereiken via je telefoon of Telegram? Dan krijg je na 15 minuten één e-mail met de titel en een link, als je de to-do dan nog niet hebt gezien. Zet **E-mail** voor **Resultaten en vragen** uit om dit uit te schakelen.
- Verloopt je AI-login? Dan krijg je tijdens je werkuren één melding via de kanalen die je hebt gekozen voor **Resultaten en vragen**. De pushmelding vertelt wat er wordt gepauzeerd. Heeft je Machine een installatiepagina of dashboardlink, dan bevat de e-mail een knop **Opnieuw inloggen**. Als er een bekende verloopdatum voor je Claude-login is, kan de e-mail tot 3 dagen eerder komen.
- Is een bron niet meer beschikbaar totdat je opnieuw inlogt, of is de toegang ingetrokken? Dan krijg je een uur later één melding via dezelfde kanalen, met de datum waarop er voor het laatst iets is binnengekomen. Drie dagen later krijg je één herinnering. Zie [Koppelingen](connections.md).
- Een LinkedIn-reeks stopt vanzelf: één melding die de bijbehorende to-do opent en drie werkdagen later één herinnering. Zie [LinkedIn](linkedin.md).
- Iets anders dat vanzelf is gestopt: LinkedIn-koppelingen of oudere berichten die al meer dan twee dagen ongelezen zijn, een skill die vanzelf is uitgeschakeld, of een telefoon of Mac die berichten heeft opgehaald en al drie dagen stil is. Eén melding op een werkdag en drie werkdagen later één herinnering.
- Een routine waarvan de laatste dag voorbij is, staat op één regel in het eerstvolgende ochtendoverzicht.

Als meldingen op een telefoon vanzelf stoppen, blijft die onder **Instellingen** en **Meldingen** in de lijst staan. Je ziet sinds wanneer de meldingen zijn gestopt en hoe je ze weer aanzet.
- Buiten je werkuren krijg je geen meldingen. Ze staan in het ochtendoverzicht.
- Een nieuwe to-do voor Werk op een vrije dag wacht tot het tijdstip van je overzicht op de volgende werkdag. Bij de to-do staat wanneer die bij je binnenkomt, bijvoorbeeld Melding ma 2 nov. · 08:30.

Je krijgt geen meldingen over voortgang of wijzigingen. Een nieuw resultaat bij een to-do die je nog niet hebt gezien, wordt bijgewerkt zonder nieuwe melding. Bij meerdere meldingen vlak na elkaar krijg je één melding. Het app-icoon toont hoeveel to-do's je aandacht nodig hebben.

## De robot steekt zijn hand op

Dit wordt getest en is nog niet voor iedereen beschikbaar. Als werk dat je hebt gevraagd klaarstaat of vastloopt op een vraag, steekt de robot op je computer zijn hand op in plaats van een melding. Zonder geluid. Ernaast zie je wat hij heeft gevonden of de vraag. Hij doet hetzelfde bij iets waar je niet om hebt gevraagd als dat niet kan wachten.

Werk waar je om hebt gevraagd en dat kan wachten, kan ook een hand opsteken, maar alleen tijdens je werkuren. Werk dat niets heeft opgeleverd, blijft een stille regel in je lijst. Wat je op deze manier hebt geopend, komt niet terug in het volgende ochtendoverzicht, tenzij het die dag een deadline heeft.

**Bekijken** opent [Chat](main-chat.md) met het antwoord en de volgende stap. **Later** snoozet het item twee uur. Doe je niets, dan laat de robot zijn hand zakken en blijft de to-do in je lijst staan.

Dit gebeurt alleen op de computer die je gebruikt, tijdens je werkuren en nooit terwijl je aan het praten bent of het dashboard gebruikt. Is je scherm vergrendeld of op volledig scherm, ben je aan het presenteren of is de app gesloten, dan geldt de gebruikelijke manier. Dat geldt ook voor een to-do waarvan de tekst niet in meldingen mag worden getoond.

Maximaal drie per dag. Daarna krijg je de gebruikelijke meldingen. Laat je er drie achter elkaar onbeantwoord, dan steekt de robot een week lang zijn hand niet meer op.

## Knoppen in meldingen

Elke melding heeft knoppen voor de volgende stap. In de telefoonapp:

- Nieuwe to-do: **Doe het**, **Snoozen**, **Als gedaan markeren**.
- Concept klaar: **Concept openen**, **Snoozen**, **Als gedaan markeren**.
- Resultaat klaar: **Openen**, **Als gedaan markeren**, **Snoozen**.
- Je antwoord nodig, vastgelopen of een login nodig: **Antwoorden**, **Openen** of **Inloggen**, gevolgd door **Snoozen** en **Als gedaan markeren**.
- Herinnering: **Als gedaan markeren**, **Snoozen**, **Openen**.
- Iemand heeft nog steeds niet geantwoord: **Herinneren**, **Snoozen**, **Als gedaan markeren**. Op iPhone staat op de eerste knop **Doe het**.
- Ochtendoverzicht: tik erop om het te openen.

Een browser en Telegram tonen twee van deze knoppen. Bij Fleet-vragen blijven **Antwoorden** en **Afwijzen** altijd beschikbaar.

Via een melding wordt niets verstuurd, betaald of ingediend. Een concept wordt altijd eerst geopend, zodat je het kunt bekijken voordat het wordt verstuurd. Met **Concept openen** zie je de to-do in je lijst en het volledige concept. **Doe het** start alleen het werk aan een nieuwe to-do. **Herinneren** maakt alleen een concept voor een herinnering.

In de telefoonapp moet je eerst ontgrendelen voordat je **Snoozen** of **Als gedaan markeren** kunt kiezen. In een browser openen de knoppen het dashboard, waar de actie wordt uitgevoerd. Met **Snoozen** komt de to-do over twee uur terug, of de volgende ochtend als het om een herinnering gaat.

E-mails bevatten links om iets te openen (en een link om te snoozen voor zaken waarop je wacht). Ze openen alleen het dashboard.

Als je op een melding tikt, of op **Openen** in een e-mail of op Telegram, zie je de to-do gemarkeerd in je lijst, in de weergave waar die op dat moment staat: **Net gedaan**, **Gedaan**, **Komt later terug** of een andere weergave. De chat wordt nooit geopend. Was de pagina nog niet bijgewerkt, dan wordt de to-do gevolgd zodra dat wel zo is. Een melding over iets anders opent dat item: een pagina die klaarstaat, een routine of een koppeling waarop je opnieuw moet inloggen.

## Het ochtendoverzicht

Je ontvangt het overzicht op werkdagen op het tijdstip van **Ochtendoverzicht**, tenzij er niets te melden is. Valt dat tijdstip vóór **Gesnoozede items komen terug om**, dan wacht het overzicht tot 5 minuten daarna. Zo staan de to-do's die die ochtend terugkomen erin. Met **Voorbeeld** bekijk je het overzicht zonder het te versturen.

Kan het overzicht je nergens bereiken, bijvoorbeeld omdat je computer nog offline is, dan wordt het elke 5 minuten opnieuw geprobeerd, tot maximaal 3 uur en binnen je werkuren. Voor het avondoverzicht geldt hetzelfde.

Standaard ontvang je een pushmelding en een e-mail. Het overzicht is kort genoeg om snel te lezen:

- een begroeting met wat vandaag belangrijk is, zoals "Goedemorgen Sam, 2 antwoorden staan klaar om te versturen" of, bij één to-do, "Goedemorgen Sam, klaar voor je akkoord: het bestelformulier versturen". Alleen to-do's met een concept of resultaat dat je moet goedkeuren tellen als klaar. Een to-do waarvoor eerst je antwoord nodig is, telt niet mee;
- de to-do's die in de begroeting worden genoemd, elk met een link om ze te openen, en wat vandaag een deadline heeft; anders maximaal drie dingen om te doen;
- maximaal vijf to-do's die je zelf hebt toegevoegd en waarvoor jij aan zet bent, ongeacht wat er in de begroeting staat;
- hoeveel andere to-do's nog kunnen wachten en hoelang je er op jouw tempo over doet, bijvoorbeeld "Er kunnen er nog 12 wachten, ongeveer 5 min om ze af te handelen." To-do's waarvoor eerst je antwoord nodig is, tellen niet mee in die tijd. Een to-do met een deadline vandaag die tot later is gesnoozed, of waaraan The Machine nog werkt, telt pas mee als jij aan zet bent. Het aantal komt overeen met de to-do's die in je lijst op je wachten;
- je meetings op één regel.

Met **Openen** zie je de to-do gemarkeerd in je lijst, ook als die is afgerond of gesnoozed. Een belofte opent de bijbehorende to-do, of de eigen pagina als er nog geen to-do is.

De pushmelding bevat hetzelfde, maar zonder links. Tik erop of op de link onderaan de e-mail om dit overzicht opnieuw te bekijken bij **To-do's**. In Telegram staan er een begroeting en een afsluiting bij. Met **Openen** eronder bekijk je het overzicht ook opnieuw.

### Als verhaal

Dit wordt getest en is nog niet voor iedereen beschikbaar. Als **Als verhaal schrijven** is ingeschakeld onder **Ochtendoverzicht** bij **Instellingen** > **Meldingen**, begint het overzicht dat je opent bij **To-do's** met een kort verhaal over je dag: de belangrijkste één of twee dingen en waarom ze belangrijk zijn, wat er sinds je laatste werkdag is veranderd en wat eraan komt. Elk genoemd item is een link.

Niet alles wordt genoemd. De gebruikelijke lijst staat eronder. De melding en e-mail blijven hetzelfde.

**Werk** en **Privé** hebben elk een eigen onderdeel, met alleen de items uit dat onderdeel. Zo bevat **Werk kopiëren** nooit iets uit Privé. Met het filter **Werk** of **Privé** zie en kopieer je alleen dat onderdeel.

Met **Luisteren** wordt het overzicht voorgelezen met de stem van je apparaat. Er wordt daarvoor niets verstuurd. Met **Stoppen** stop je het voorlezen. Op een apparaat zonder stem voor je taal is deze knop niet beschikbaar.

Je Machine controleert elke zin aan de hand van de bijbehorende to-do's en meetings, en laat zinnen weg die niet kloppen. Blijft er te weinig over of is het verhaal niet op tijd klaar, dan ontvang je het overzicht zonder verhaal. Dat geldt ook op een dag waarop er maar één ding te melden is, en wanneer [Voorzichtig](security-levels.md) of **Tekst in meldingen** de tekst van to-do's verbergt.

## Het avondoverzicht

Je ontvangt het overzicht op werkdagen één keer op het tijdstip bij **Werkuren**, standaard 15 minuten vóór **Tot**, via de kanalen die je in de rij hierboven hebt gekozen. Je ontvangt het alleen op een dag waarop je actief was: je hebt het dashboard gebruikt of daar, in Telegram, in de chat of met je stem een keuze gemaakt voor een to-do. Op een dag waarop geen to-do is afgerond en geen meeting heeft plaatsgevonden, krijg je geen overzicht.

Het begint met een telling van je dag, zoals "Goedenavond Sam, vandaag 4 to-do's gedaan", gevolgd door een onderdeel **Werk** en een onderdeel **Privé**. Een onderdeel zonder inhoud wordt weggelaten. Een melding over je Machine zelf staat niet in een van beide onderdelen. Elk onderdeel bevat:

- **Vandaag gedaan**: maximaal drie to-do's die jij of je Machine heeft afgerond, gevolgd door bijvoorbeeld "+12 meer" en de meetings van die dag, zoals "+3 meetings: prijsgesprek en nog 2";
- **Open voor morgen** (op vrijdag voor je volgende werkdag): de eerstvolgende meetings en wat een deadline heeft.

Het overzicht eindigt met het aantal to-do's dat nog op je wacht. Tik op de pushmelding of gebruik de link onderaan de e-mail om het opnieuw te bekijken, met **Werk kopiëren** en **Privé kopiëren**. Zet de rij uit om het overzicht niet meer te ontvangen.

## Privacy

Pushmeldingen gaan versleuteld rechtstreeks van je Machine naar je apparaat. E-mail gaat via de mailserver van The Machine en je e-mailprovider. Als [Voorzichtig](security-levels.md) de tekst van to-do's in meldingen verbergt, bevatten e-mails alleen aantallen. Zet **E-mail** voor een soort uit om die meldingen niet meer per e-mail te ontvangen.

Zet pushmeldingen voor een apparaat aan bij **Dit apparaat** of bekijk [De app installeren](phone-app.md). De [mobiele app](mobile-app.md) stuurt een korte melding via Apple of Google en vraagt daarna je Machine om de titel en de volgende stap.
