---
title: Wear OS-horloge-app
area: getting-started
summary: Voeg to-do's toe met je stem, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (een experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 5c96d37e0123a5e6
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login van je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Je horloge bewaart nooit het adres, de cookies of de inloggegevens van je Machine. Elk verzoek gaat via Google's Wearable Data Layer van je horloge naar de telefoonapp, en je telefoon communiceert met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's komen vanzelf vanaf je telefoon binnen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, staat er **Bijwerken…** op je horloge.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's**, de complicatie **To-do's** op je wijzerplaat en de tegel **The Machine** toe (de kleine Machine, hieronder).

## Met je stem een to-do toevoegen

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft ook een eigen tegel. Druk erop en zeg wat er moet gebeuren. Je horloge luistert meteen. Als je stopt met praten, voegt je Machine het toe als to-do, net zoals **Nieuwe to-do** dat in de app doet. **Toegevoegd** toont de titel. Een paar minuten lang kun je de to-do met **Ongedaan maken** verwijderen alsof je hem nooit had toegevoegd. Wil je liever typen, druk dan op **Toetsenbord**. De eerste keer vraagt je horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart je horloge de to-do. Die gaat naar je Machine zodra je telefoon weer in de buurt is.

## Direct antwoord

Stel The Machine in als de digitale assistent-app van je horloge voor lang indrukken. Houd de knop lang ingedrukt en stel je vraag. Enkele veelgestelde vragen krijgen binnen ongeveer een seconde antwoord, op basis van de to-do's en meetings die al op je horloge staan, zonder AI-aanroep:

- 'Wat staat er op mijn lijst?': het aantal to-do's in **Voor jou** en de eerste drie.
- 'Wat is het volgende?': de bovenste to-do in **Voor jou**.
- 'Is er iets dringends?': to-do's met een deadline vandaag of een verstreken deadline.
- 'Wat is mijn volgende meeting?': de volgende meeting in de komende 24 uur en wanneer die is.
- 'Voeg … toe aan mijn lijst' of 'Herinner me eraan om …': voegt een to-do toe, net zoals **To-do toevoegen**.

Je horloge herkent deze vragen in de taal die het zelf gebruikt. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Bij elke andere vraag start **Praten** meteen, zodat je je vraag daar opnieuw kunt stellen. Als je dezelfde vragen stelt via **To-do toevoegen**, krijg je het antwoord in plaats van dat er een to-do wordt aangemaakt.

## Live praten vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**. Je kunt ook iets anders vragen aan de assistent die je activeert door lang indrukken. Zo start je de volledige zijbalkfunctie Praten. Die loopt **Voor jou** stap voor stap door, leest concepten voor en past ze aan, snoozet ze, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt 'doe het' en 'meld een bug'. Bekijk [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Praten tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Praten in de zijbalk duurt maximaal 30 minuten, met een aftelling in de laatste minuut).

De audio gebruikt de microfoon en luidspreker van je horloge, of aangesloten Bluetooth-oortjes als die verbonden zijn. De audio wordt via je gekoppelde Android-telefoon gestreamd. Praat erdoorheen om te onderbreken. De microfoon van je horloge staat alleen aan wanneer **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Dankzij een actieve taak blijft Praten werken wanneer het scherm uit is. Als je afscheid neemt, wordt het gesprek beëindigd.

Als de verbinding met je telefoon even wegvalt, toont je horloge **Opnieuw verbinden…** en hervat het hetzelfde gesprek. Als Praten al openstaat op je computer, biedt je horloge **Daar stoppen en hier starten** aan.

Bij versturen met je stem gelden dezelfde regels als op je Machine: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk 'ja' verstuurt het bericht, **Ongedaan maken** telt af op het scherm van je horloge en met je stem, en concepten die te lang zijn wachten tot je het scherm van je telefoon of computer gebruikt.

Je horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do's om je pols

Voeg de complicatie **To-do's** toe aan je wijzerplaat om te zien hoeveel to-do's er in **Voor jou** staan. Dat is hetzelfde aantal dat **Voor jou** in de app toont. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de bovenste 3 to-do's. De horloge-app toont alle to-do's in **Voor jou**, in dezelfde volgorde als in de app. Verzoeken vanuit je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, een samenvatting van één regel en de deadline te lezen ('Morgen', 'Do') en tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Je kunt niet rechtstreeks versturen vanaf je horloge. Versturen kan alleen via Praten, met voorlezen en bevestigen, of vanaf je telefoon of computer.

Om batterij te besparen, controleert je horloge niet op vaste tijden of er updates zijn. Je telefoon stuurt nieuwe to-do's door wanneer je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge gekoppeld is, zelfs als de telefoonapp gesloten is. Als je de horloge-app, tegel of complicatie opent terwijl de to-do's ouder zijn, vraagt je horloge je telefoon om nieuwe to-do's.

## De kleine Machine

Voeg de tegel **The Machine** toe om de robot van je Machine om je pols te zien. Zijn ledgezicht laat zien hoe het gaat: rustig met een aantal van de dingen die je aandacht nodig hebben, af en toe denkend terwijl hij aan een **Doe het** werkt, blij als alles gedaan is en slapend als je telefoon is uitgelogd of nog niet heeft gereageerd. Tik erop om de horloge-app te openen.

Als hij in slaap valt omdat je telefoon niet reageerde, probeert hij het vanzelf opnieuw en wordt hij wakker zodra je telefoon reageert. Je hoeft de app niet te openen.

Op andere wijzerplaten is onze complicatie **To-do's**: het aantal dingen dat je aandacht nodig heeft. Die werkt op elke wijzerplaat.

### De wijzerplaat van The Machine

Op Wear OS 6 heeft de horloge-app een eigen wijzerplaat. Die verschijnt in de lijst met wijzerplaten zodra de app is geïnstalleerd, maar je wijzerplaat verandert niet tenzij je daar zelf voor kiest. Druk onderaan in de horloge-app op **De wijzerplaat van The Machine gebruiken**, of houd je wijzerplaat ingedrukt en kies **The Machine**. Wear OS vraagt eenmalig of de app je wijzerplaat mag aanpassen. Als je dat hebt geweigerd, kies je de wijzerplaat uit de lijst.

De knop is alleen zichtbaar zolang je deze wijzerplaat nog niet gebruikt.

De wijzerplaat toont de tijd en datum, de kleine Machine in het midden met een badge voor wat je aandacht nodig heeft, en onderaan je batterijniveau. The Machine is onderdeel van de wijzerplaat en geen verwisselbare complicatie. Tik erop om de horloge-app te openen. Als alles gedaan is, viert hij dat even en gaat daarna rusten om batterij te besparen.

Als iets je aandacht nodig heeft, neemt hij steeds één houding aan en beweegt hij een beetje wanneer je naar je horloge kijkt: hij zwaait, leest of drinkt koffie. Een paar minuten later vind je hem in een andere houding. 's Ochtends rekt hij zich uit, laat op de avond gaapt hij en in het weekend luistert hij naar muziek of geeft hij een plant water.

Terwijl je Machine aan een **Doe het** werkt, is hij af en toe aan het werk: hij typt, denkt of leest de krant. Het aantal blijft staan. Hij stopt zodra het werk klaar is, of na 10 minuten als een taak langer duurt.

Je kunt zelf kiezen wat de twee ringen aan de zijkanten tonen. Standaard tonen ze het weer (of stappen als er geen weer beschikbaar is) en je hartslag. Houd de wijzerplaat ingedrukt en druk op **Aanpassen** om ze te wijzigen. Tik op een ring om de bijbehorende app te openen. De hartslagring opent de hartslagapp van je horloge.

Op een scherm dat altijd aan staat, wordt de wijzerplaat grijs en donker: geen gloed, kleur of beweging. De kleine Machine behoudt zijn houding en stemming: rustig met zijn aantal, juichend of slapend. De tijd, batterij, ringen en het aantal to-do's blijven bijgewerkt.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de mensen in de meeting te vertellen dat er wordt opgenomen. De opname begint pas als je op **Opname starten** drukt.

Tijdens de opname toont je horloge een live timer, de knoppen **Pauzeren** en **Stoppen**, en een indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** zet je de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

Is de batterij van je horloge leeggeraakt, is het opnieuw opgestart of is er tijdens de opname een update uitgevoerd? De notities worden gemaakt op basis van wat er tot dan toe is opgenomen (maximaal de laatste halve minuut), zodra je horloge weer aan staat en in de buurt van je telefoon is. Open The Machine op je horloge om de opname meteen te versturen.

De audio wordt in clips van 30 seconden naar je telefoon gestreamd. Je Machine zet de audio om naar tekst, zoals bij [spraakinput](voice-input.md), koppelt die aan de meeting in je agenda waarmee de opname overlapt en maakt meetingnotities en opvolgto-do's. Als meerdere meetings tegelijk plaatsvinden, komt een meeting met andere mensen vóór een meeting die je alleen hebt. Ook komt een meeting met een Zoom-, Meet- of Teams-link vóór een meeting zonder link. Als er niet één duidelijke meeting is, worden de notities opgeslagen als persoonlijke notities.

Zodra de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. Een to-do met de titel **Notities van je opname van 14:02** (of **Notities van** gevolgd door de naam van de meeting) bevat de volledige samenvatting. Met **Notities lezen** open je de notities. Een vervolgstap waar niemand anders mee aan de slag is gegaan, is voor jou.

De audio wordt van je horloge en telefoon verwijderd zodra je Machine bevestigt dat hij elke clip heeft ontvangen. Er gaat niets naar derden buiten de AI-provider die op je Machine is ingesteld.

## De hele dag luisteren

Dit is een experiment dat standaard uitstaat. Je kunt het zelf inschakelen met `"wear_listen_all_day": true` in de `config.json` van je Machine. Het is nergens anders beschikbaar. Daarna toont het hoofdscherm van je horloge **De hele dag luisteren**.

Terwijl de functie luistert, staat **De hele dag luisteren** bovenaan het hoofdscherm, met een rood punt. De wijzerplaat toont ook het pictogram dat aangeeft dat de functie actief is. Met één tik pauzeer je de functie en zet je de microfoon uit. Met **Stoppen met luisteren** beëindig je de functie.

Je horloge bewaart alleen stemmen: geluid met de toonhoogte van iemand die praat, waarbij de toonhoogte verandert zoals bij een stem. Elk spraakfragment, dat eindigt na een minuut stilte of na 10 minuten, wordt naar je Machine gestuurd. Een fragment tijdens een meeting in je agenda wordt aan de notities van die meeting toegevoegd.

De rest wordt stilletjes bewaard als gesprekken. Fragmenten die een paar minuten of minder uit elkaar liggen, worden samengevoegd tot één gesprek, met één transcript en één set notities. Ze worden doorzoekbaar en komen in je Graph en geheugen terecht, net als je andere bronnen, maar maken geen to-do 'Notities van je opname' aan. Alleen een echte vervolgstap wordt een to-do, bijvoorbeeld iets wat je hebt beloofd of wat iemand je heeft gevraagd, met het gesprek als bron.

Stilte, geluiden zoals geritsel, voetstappen of verkeer, een constant gezoem zoals van een ventilator of koelkast en korte geluiden verlaten je horloge nooit. Dat geldt ook voor fragmenten met maar een beetje stemgeluid en muziek met nauwelijks stiltes, zoals veel popmuziek. Gesprekken op tv of met zachte muziek op de achtergrond worden bewaard. Gesprekken boven muziek die bijna net zo hard staat, worden mogelijk niet bewaard. De audio van elk fragment wordt van je horloge en telefoon verwijderd zodra je Machine het heeft ontvangen.

Na een app-update, een herstart van je horloge of wanneer je horloge de app stopt om geheugen te besparen, kan Android de app niet vanzelf de microfoon weer laten inschakelen. Je horloge toont dan **Luisteren gestopt na update** (of na een herstart) op de wijzerplaat en in meldingen. Met één tik start het luisteren opnieuw. Als je de functie zelf hebt gepauzeerd of gestopt, blijft die zo en verschijnt er niets.

Een actieve microfoon kost batterij. Daarom luistert je horloge alleen af en toe wanneer het stil is: elke 5 seconden luistert het een halve seconde, met de microfoon uit en het horloge tussendoor in slaapstand. Zodra het iets hoort dat een stem kan zijn, blijft de microfoon aan totdat het spraakfragment eindigt. Daardoor mis je meestal de eerste 2 of 3 seconden van een gesprek, en soms tot ongeveer 5 seconden. Korte opmerkingen werden toch al niet bewaard.

De microfoon wordt ook vanzelf uitgeschakeld wanneer je het horloge afdoet, de bedtijdmodus of theatermodus inschakelt. Het hoofdscherm toont dan **Niet om je pols: microfoon uit** of **Bedtijd: microfoon uit**. Zodra je het horloge weer omdoet, gaat het luisteren vanzelf verder. Niet elk horloge laat apps weten wanneer je het afdoet.

Om minder data te versturen, comprimeert je horloge de audio tot ongeveer een tiende van de oorspronkelijke grootte (met een bijgewerkte telefoonapp) en verstuurt die om de paar minuten in batches in plaats van elke 30 seconden. Tijdens het opladen worden de batches meteen verstuurd. Daardoor zijn je notities een paar minuten later klaar.

Een tweede experiment, `"listen_richer_notes": true`, maakt de notities uitgebreider. Een fragment wordt alleen gekoppeld aan een meeting die je zelf bijwoont. Het wordt nooit gekoppeld aan een meeting die je hebt geweigerd, aan een meeting van een collega op een gedeelde agenda waarvoor je niet bent uitgenodigd, of aan een focusblok. Als er voor die meeting een eigen transcript is van Google Meet, Zoom of een andere meetingapp, worden de notities op basis daarvan gemaakt zodra de meeting is afgelopen.

Als deze functie aanstaat, krijgt een gesprek buiten een meeting een korte titel die aangeeft waar het over ging, in plaats van 'Gesprek'.

Een derde experiment, `"listen_voice_labels": true`, geeft aan wie wat heeft gezegd. Je Machine herkent zelf wie er praat: jouw bijdragen worden aangeduid als 'Jij', die van anderen als 'Spreker 2', 'Spreker 3' enzovoort. In de notities wordt elke belofte gekoppeld aan degene die die heeft gedaan. Als de gastenlijst of een hardop uitgesproken naam duidelijk maakt wie iemand is, gebruiken de notities die naam.

Je Machine leert je stemgeluid alleen van je eigen spraakinput. Gebruik spraakinput eerst in totaal ongeveer een minuut. Wat je Machine leert, blijft op je Machine. Met **Instellingen**, **Algemeen**, **Je stem** en **Verwijderen** wis je dit. Andere sprekers worden alleen bewaard zolang een fragment wordt verwerkt en worden nooit opgeslagen. Hiervoor verlaat geen audio je Machine. De labels kunnen soms verkeerd zijn, vooral bij korte opmerkingen.

Onder **Stoppen met luisteren** toont je horloge na 15 minuten het batterijverbruik per uur, gevolgd door het batterijniveau toen het luisteren begon en het huidige niveau. De tijd aan de oplader telt niet mee. De meting begint opnieuw zodra je het horloge van de oplader haalt. Nadat je stopt, blijft de laatste meting staan. Vertel de mensen om je heen wanneer de functie aanstaat.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont je horloge **Telefoon niet verbonden**. Live **Praten** vereist je telefoon en start pas weer zodra de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingclips blijven privé in de wachtrij op je horloge staan. Ze worden automatisch verstuurd zodra je telefoon weer verbinding heeft. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en wordt het opnieuw geprobeerd.

Een opname die nog moet worden verstuurd, wordt nooit vanzelf verwijderd. **Meeting opnemen** toont de opname met de opties **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu is ingelogd op een andere Machine, verwijdert je horloge het item en laat het je weten in plaats van het naar die Machine te sturen.
