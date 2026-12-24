---
title: Wear OS-app voor horloges
area: getting-started
summary: Voeg to-do’s toe met je stem, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: f0720e7bb5b379dc
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login van je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Je Machine bewaart nooit je adres, cookies of inloggegevens op het horloge. Alle verzoeken gaan via Google's Wearable Data Layer van het horloge naar de telefoonapp. De telefoon communiceert met je Machine.

## Instellen

1. Installeer The Machine vanuit Google Play op je Android-telefoon en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do’s komen vanzelf van je telefoon binnen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do’s binnenkomen, toont het horloge **Bijwerken…**.
4. Optioneel: voeg de tegel **Een to-do toevoegen**, de tegel **Praten**, de tegel **To-do's**, de complicatie **To-do's** op je wijzerplaat en de tegel **The Machine** toe (de kleine Machine hieronder).

## Een to-do toevoegen met je stem

**Een to-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft een eigen tegel. Druk erop en zeg wat er moet gebeuren. Het horloge luistert meteen. Zodra je stopt met praten, voegt je Machine het als to-do toe, net als met **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Je kunt de to-do enkele minuten lang met **Ongedaan maken** verwijderen, alsof je hem nooit hebt toegevoegd. Druk op **Toetsenbord** om in plaats daarvan te typen. De eerste keer vraagt het horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart het horloge de to-do. Je Machine ontvangt hem zodra je telefoon weer in de buurt is.

## Direct antwoord

Stel The Machine in als de digitale assistent-app van je horloge voor lang indrukken. Houd de knop lang ingedrukt en stel je vraag. Een paar veelgestelde vragen krijgen binnen ongeveer een seconde antwoord op basis van de to-do’s en meetings die al op je horloge staan, zonder AI-verzoek:

- 'Wat staat er op mijn lijst?': hoeveel to-do’s er onder **Voor jou** staan en de eerste drie.
- 'Wat komt hierna?': de bovenste to-do onder **Voor jou**.
- 'Is er iets dringends?': to-do’s met een deadline vandaag of een verlopen deadline.
- 'Wat is mijn volgende meeting?': de volgende meeting binnen 24 uur en het tijdstip ervan.
- 'Voeg … toe aan mijn lijst' of 'Herinner me eraan om …': voegt een to-do toe, net als **Een to-do toevoegen**.

Het horloge herkent deze vragen in de taal die het zelf gebruikt. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Bij alle andere vragen start **Praten** meteen. Stel je vraag daar opnieuw. Als je dezelfde vragen stelt via **Een to-do toevoegen**, krijg je antwoord in plaats van dat ze een to-do worden.

## Live praten vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel de assistent voor lang indrukken een andere vraag om de volledige zijbalk voor Praten te starten. Die loopt de to-do’s onder **Voor jou** een voor een langs, leest concepten voor en bewerkt ze, snoozet en markeert to-do’s als gedaan, voegt to-do’s toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt 'doe het' en 'meld een bug'. Lees [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Praten tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Praten in de zijbalk duurt maximaal 30 minuten en telt in de laatste minuut af).

Audio wordt opgenomen met de microfoon en luidspreker van je horloge, of met verbonden Bluetooth-oortjes als die beschikbaar zijn, en wordt via je gekoppelde Android-telefoon gestreamd. Praat erdoorheen om te onderbreken. De microfoon van het horloge staat alleen aan als **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Een actieve taak houdt Praten gaande als het scherm uit is. Als je afscheid neemt, wordt de sessie beëindigd.

Als de verbinding met je telefoon even wegvalt, toont het horloge **Opnieuw verbinden…** en wordt dezelfde sessie hervat. Als Praten al openstaat op je computer, biedt het horloge **Daar stoppen en hier starten** aan.

Versturen met je stem volgt dezelfde regels als je Machine: het hele concept wordt voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk 'ja' verstuurt het bericht, **Ongedaan maken** telt af op het horlogescherm en met je stem, en concepten die te lang zijn wachten tot je telefoonscherm of computerscherm beschikbaar is.

Het horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do’s om je pols

Voeg de complicatie **To-do's** toe aan je wijzerplaat om te zien hoeveel to-do’s er onder **Voor jou** staan. Dat is hetzelfde aantal als bij **Voor jou** in de app. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de eerste 3 to-do’s. De horloge-app toont alle to-do’s onder **Voor jou** in de volgorde van de app. Verzoeken vanuit je Fleet en to-do’s na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, samenvatting van één regel en deadline te lezen ('Morgen deadline', 'Deadline do'). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Er is geen knop om rechtstreeks vanaf het horloge iets te versturen. Versturen kan alleen via het voorlezen en bevestigen in Praten, of vanaf je telefoon of computer.

Om de batterij te sparen, controleert het horloge niet volgens een timer of er updates zijn. De telefoon stuurt nieuwe to-do’s door wanneer je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge gekoppeld is, ook als de telefoonapp gesloten is. Als je de horloge-app, tegel of complicatie opent en de to-do’s ouder zijn, vraagt het horloge je telefoon om nieuwe to-do’s.

## De kleine Machine

Voeg de tegel **The Machine** toe om de robot van je Machine om je pols te zien. Het ledgezicht laat zien hoe het gaat: rustig met een aantal dingen die je aandacht nodig hebben, af en toe denkend terwijl je Machine aan een **Doe het** werkt, blij als alles gedaan is, en slapend als je telefoon is uitgelogd of nog niet heeft geantwoord. Tik erop om de horloge-app te openen.

Als de robot in slaap valt omdat je telefoon niet heeft geantwoord, probeert hij het vanzelf opnieuw en wordt hij wakker zodra je telefoon antwoordt. Je hoeft de app niet te openen.

Op andere wijzerplaten is onze complicatie **To-do's**: het aantal dingen dat je aandacht nodig heeft. Die werkt op elke wijzerplaat.

### De wijzerplaat van The Machine

Op Wear OS 6 heeft de horloge-app een eigen wijzerplaat. Die staat in de lijst met wijzerplaten zodra de app is geïnstalleerd, maar je wijzerplaat verandert pas als je die zelf kiest. Tik op **De wijzerplaat van The Machine gebruiken** onderaan de horloge-app, of houd je wijzerplaat ingedrukt en kies **The Machine**. Wear OS vraagt één keer of de app je wijzerplaat mag wijzigen. Als je nee hebt gezegd, kies je de wijzerplaat via de lijst.

De knop wordt alleen getoond zolang je deze wijzerplaat nog niet hebt gekozen.

De wijzerplaat toont de tijd en datum, de kleine Machine in het midden met een badge voor wat je aandacht nodig heeft, en onderaan de batterijstatus. The Machine is onderdeel van de wijzerplaat, geen vervangbare complicatie. Tik erop om de horloge-app te openen. Als alles gedaan is, juicht The Machine en rust daarna uit om de batterij te sparen.

Als iets je aandacht nodig heeft, neemt The Machine steeds één houding aan en beweegt hij een beetje wanneer je naar je horloge kijkt: zwaaien, lezen, rekken, koffie drinken of naar muziek luisteren. Elke drie minuten neemt hij een andere houding aan. Later op de avond gaapt hij en kiest hij rustige houdingen. In het weekend komt er een vlinder langs.

Als je Machine aan een **Doe het** werkt, is hij af en toe aan het werk: typen, nadenken of de krant lezen. Het aantal blijft staan. De animatie stopt als het werk klaar is, of na 10 minuten als het langer duurt.

De twee ringen aan de zijkanten kun je zelf kiezen. Ze staan standaard op het weer (of het aantal stappen als er geen weergegevens zijn) en je hartslag. Houd de wijzerplaat ingedrukt en tik op **Aanpassen** om ze te wijzigen. Tik op een ring om de bijbehorende app te openen. De hartslagring opent de hartslagapp van je horloge.

Op een scherm dat altijd aanstaat, wordt de wijzerplaat grijs en gedimd: geen gloed, kleur of beweging. De kleine Machine behoudt zijn houding en stemming: rustig met zijn aantal, juichend of slapend. De tijd, batterij, ringen en het aantal to-do’s blijven bijgewerkt.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge (of op de tegel **Praten**). Het scherm herinnert je eraan om de mensen in de meeting te vertellen dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens het opnemen toont het horloge een live timer, de knoppen **Pauzeren** en **Stoppen**, en een actieve indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** zet je de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

Was de batterij van het horloge leeg, is het opnieuw opgestart of is het tussendoor bijgewerkt? De notities worden gemaakt op basis van wat er tot dan toe is opgenomen, tot maximaal de laatste halve minuut. Dat gebeurt zodra het horloge weer aanstaat en in de buurt van je telefoon is. Open The Machine op het horloge om de opname meteen te versturen.

Audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet die om naar tekst zoals bij [spraakinput](voice-input.md), koppelt ze aan de agenda-meeting waarmee ze overlappen en maakt meetingnotities en vervolgto-do’s. Als meerdere meetings overlappen, gaat een meeting met andere mensen voor een meeting die je alleen hebt. Een meeting met een Zoom-, Meet- of Teams-link gaat voor een meeting zonder link. Als er geen duidelijke meeting is, worden de notities als persoonlijk opgeslagen.

Als de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. Een to-do met de titel **Notities van je opname van 14:02** (of **Notities van** gevolgd door de naam van de meeting) bevat de volledige samenvatting. Met **Notities lezen** open je de notities. Een vervolgstap waar niemand anders mee aan de slag gaat, wordt aan jou toegewezen.

Audio wordt van zowel het horloge als de telefoon verwijderd zodra je Machine bevestigt dat hij elk fragment heeft ontvangen. Er wordt niets gedeeld met derden buiten de AI-provider die op je Machine is ingesteld.

## De hele dag luisteren

Dit is een experiment dat standaard uitstaat. Je kunt het zelf inschakelen met `"wear_listen_all_day": true` in de `config.json` van je Machine. Het is nergens anders beschikbaar. Daarna staat **De hele dag luisteren** op het hoofdscherm van je horloge.

Als het horloge luistert, staat **De hele dag aan het luisteren** bovenaan het hoofdscherm met een rode stip. Op de wijzerplaat staat het pictogram voor een actieve sessie. Tik één keer om te pauzeren en de microfoon uit te zetten. Met **Stoppen met luisteren** beëindig je de sessie.

Het horloge bewaart alleen stemmen: geluid met de toonhoogte van iemand die praat, waarbij de toonhoogte beweegt zoals bij een stem. Elk spraakfragment wordt naar je Machine gestuurd zodra er een minuut stilte is of de opname 10 minuten duurt. Een fragment tijdens een agendameeting wordt toegevoegd aan de notities van die meeting.

De rest wordt stilletjes bewaard als gesprekken. Fragmenten die maar een paar minuten uit elkaar liggen, worden samengevoegd tot één gesprek, met één transcript en één set notities. Ze worden gebruikt voor zoekopdrachten, je Graph en geheugen, net als je andere bronnen, maar maken geen to-do met de titel 'Notities van je opname'. Alleen een echte vervolgstap wordt een to-do, bijvoorbeeld iets wat je hebt beloofd of wat iemand je heeft gevraagd. Het gesprek is dan de bron.

Stilte, geluiden zoals geritsel, voetstappen of verkeer, een constant gezoem zoals van een ventilator of koelkast en korte geluiden verlaten het horloge nooit. Dat geldt ook voor fragmenten met maar een beetje stemgeluid en muziek met nauwelijks pauzes, zoals veel popmuziek. Praten op tv of praten met zachte muziek op de achtergrond wordt bewaard. Praten boven muziek uit die bijna even luid is, wordt misschien niet bewaard. De audio van elk fragment wordt van het horloge en de telefoon verwijderd zodra je Machine het heeft ontvangen.

Na een app-update, het opnieuw opstarten van het horloge of als het horloge de app stopt om geheugen te besparen, kan Android een app de microfoon niet zelf weer laten inschakelen. Het horloge toont dan **Luisteren gestopt na een update** (of na een herstart) op de wijzerplaat en bij de meldingen. Tik één keer om opnieuw te beginnen met luisteren. Als je het luisteren zelf hebt gepauzeerd of gestopt, blijft dat zo en wordt er niets getoond.

Een actieve microfoon kost batterij. Daarom neemt het horloge bij stilte alleen korte stukjes op: een halve seconde luisteren, elke 5 seconden, met de microfoon uit en het horloge tussendoor in slaapstand. Zodra het een mogelijk stemgeluid hoort, blijft de microfoon aan tot het spraakfragment is afgelopen. Daardoor mis je meestal de eerste 2 of 3 seconden van een gesprek, soms tot ongeveer 5 seconden. Korte opmerkingen werden sowieso niet bewaard.

De microfoon gaat ook vanzelf uit als je het horloge afdoet, de bedtijdmodus of theatermodus aanstaat. Het hoofdscherm toont dan **Niet om de pols: microfoon uit** of **Bedtijd: microfoon uit**. Zodra je het horloge weer omdoet, gaat het luisteren vanzelf verder. Niet elk horloge laat apps weten wanneer je het afdoet.

Om minder data te versturen, comprimeert het horloge de audio tot ongeveer een tiende van de oorspronkelijke grootte (met een bijgewerkte telefoonapp). Het verstuurt de audio om de paar minuten in batches in plaats van elke 30 seconden, en meteen wanneer het horloge wordt opgeladen. Daardoor zijn de notities een paar minuten later beschikbaar.

Een tweede experiment, `"listen_richer_notes": true`, zorgt voor uitgebreidere notities. Een fragment wordt alleen gekoppeld aan een meeting waar je naartoe gaat, nooit aan een meeting die je hebt geweigerd, aan een meeting van een collega op een gedeelde agenda waarvoor je niet bent uitgenodigd, of aan een focusblok. Als die meeting een eigen transcript heeft, bijvoorbeeld van Google Meet, Zoom of een andere meetingapp, worden de notities na afloop van de meeting op basis daarvan gemaakt.

Als dit experiment aanstaat, krijgt een gesprek buiten een meeting een korte titel die vertelt waar het over ging, in plaats van 'Gesprek'.

Een derde experiment, `"listen_voice_labels": true`, geeft aan wie wat heeft gezegd. Je Machine herkent de sprekers zelf. Jouw bijdragen worden weergegeven als 'Jij', die van anderen als 'Spreker 2', 'Spreker 3' enzovoort. De notities koppelen elke belofte aan degene die die heeft gedaan. Als de genodigden van de meeting of een hardop genoemde naam duidelijk maken om wie het gaat, gebruiken de notities die naam.

Je Machine leert je stem alleen van je eigen spraakinvoer. Gebruik die eerst in totaal ongeveer een minuut. Wat je Machine leert, blijft op je Machine. Met **Instellingen**, **Algemeen**, **Je stem** en **Verwijderen** laat je je Machine dit vergeten. Andere sprekers worden alleen verwerkt zolang een fragment wordt verwerkt en nooit opgeslagen. Hiervoor verlaat er geen audio je Machine. De sprekerlabels kunnen soms verkeerd zijn, vooral bij korte opmerkingen.

Onder **Stoppen met luisteren** toont het horloge het batterijverbruik per uur zodra het 15 minuten heeft geluisterd. Daarna toont het het batterijniveau bij de start en nu. Tijd aan de oplader telt niet mee. De meting begint opnieuw zodra je het horloge van de oplader haalt. Nadat je stopt, blijft de laatste meting staan. Vertel de mensen om je heen wanneer luisteren aanstaat.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont het horloge **Telefoon niet verbonden**. Voor live **Praten** heb je je telefoon nodig. De sessie start pas als de verbinding is hersteld. Acties zoals **Een to-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten worden privé op het horloge bewaard en automatisch verstuurd zodra je telefoon weer verbinding heeft. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en probeert het horloge het opnieuw.

Een opname die nog moet worden verstuurd, wordt nooit automatisch verwijderd. Bij **Meeting opnemen** staat de opname in een lijst met **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu is ingelogd op een andere Machine, verwijdert het horloge de items en vertelt het je dat, in plaats van ze daarheen te sturen.
