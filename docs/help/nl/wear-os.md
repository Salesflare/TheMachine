---
title: Wear OS-app voor je horloge
area: getting-started
summary: Voeg to-do’s toe met je stem, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 8d6665e21140dd3c
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login van je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Op je horloge worden nooit het adres, de cookies of inloggegevens van je Machine opgeslagen. Elk verzoek gaat via Google's Wearable Data Layer van je horloge naar de telefoonapp. Je telefoon maakt vervolgens verbinding met je Machine.

## Installeren

1. Installeer The Machine via Google Play op je Android-telefoon en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do’s komen vanzelf vanaf je telefoon binnen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do’s binnenkomen, staat er op je horloge **Bijwerken…**.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's**, de complicatie **To-do's** op je wijzerplaat en de tegel **The Machine** toe (de kleine Machine, hieronder).

## Met je stem een to-do toevoegen

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft een eigen tegel. Druk erop en zeg wat er moet gebeuren. Je horloge luistert meteen. Als je klaar bent met praten, voegt je Machine het toe als to-do, net als **Nieuwe to-do** in de app. Bij **Toegevoegd** zie je de titel. Met **Ongedaan maken** verwijder je de to-do de eerste paar minuten, alsof je hem nooit had toegevoegd. Wil je liever typen, druk dan op **Toetsenbord**. De eerste keer vraagt je horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart je horloge de to-do. Zodra je telefoon weer in de buurt is, wordt die naar je Machine gestuurd.

## Direct antwoord

Stel The Machine in als de digitale assistent-app van je horloge die je opent door lang te drukken. Druk lang en stel je vraag. Een paar veelvoorkomende vragen worden binnen ongeveer een seconde beantwoord op basis van de to-do’s en meetings die al op je horloge staan, zonder AI-verzoek:

- ‘Wat staat er op mijn lijst?’: het aantal to-do’s in **Voor jou** en de eerste drie.
- ‘Wat moet ik hierna doen?’: de bovenste to-do in **Voor jou**.
- ‘Is er iets dringends?’: to-do’s met een deadline vandaag of een verstreken deadline.
- ‘Wat is mijn volgende meeting?’: je volgende meeting binnen 24 uur en wanneer die is.
- ‘Voeg … toe aan mijn lijst’ of ‘Herinner me eraan om …’: voegt een to-do toe, net als **To-do toevoegen**.

Je horloge herkent deze vragen in de taal van je horloge. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Alle andere vragen openen meteen **Praten**. Stel ze daar opnieuw. Als je dezelfde vragen stelt via **To-do toevoegen**, krijg je antwoord in plaats van dat er een to-do wordt gemaakt.

## Live praten vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**. Je kunt ook iets anders vragen aan de assistent die je opent door lang te drukken. Zo start je het volledige gesprek in de zijbalk. The Machine loopt **Voor jou** één voor één door, leest concepten voor en past ze aan, snoozet to-do’s, markeert ze als gedaan, voegt to-do’s toe, zoekt personen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt ‘doe het’ en ‘meld een bug’. Bekijk [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Praten tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Praten in de zijbalk duurt maximaal 30 minuten en toont in de laatste minuut een aftelling).

De audio gebruikt de microfoon en luidspreker van je horloge, of verbonden Bluetooth-oortjes als je die gebruikt. De audio wordt via je gekoppelde Android-telefoon gestreamd. Praat erdoorheen om te onderbreken. De microfoon van je horloge staat alleen aan wanneer **Live** actief is en het geluid niet is gedempt. Audio wordt nooit opgeslagen. Een activiteit die bezig is, houdt Praten actief als het scherm uit is. Als je gedag zegt, wordt het beëindigd.

Als de verbinding met je telefoon even wegvalt, staat er op je horloge **Opnieuw verbinden…**. Daarna wordt hetzelfde gesprek hervat. Als Praten al openstaat op je computer, biedt je horloge **Daar stoppen en hier starten** aan.

Versturen met je stem werkt volgens dezelfde regels als op je Machine: het hele concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ‘ja’ verstuurt het, **Ongedaan maken** telt af op het horlogescherm en met je stem, en te lange concepten wachten tot je telefoonscherm of computerscherm beschikbaar is.

Je horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do’s om je pols

Voeg de complicatie **To-do's** toe aan je wijzerplaat om te zien hoeveel to-do’s er in **Voor jou** staan. Dat is hetzelfde aantal als bij **Voor jou** in de app. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de eerste 3 to-do’s. De horloge-app toont alles in **Voor jou**, in dezelfde volgorde als in de app. Vragen vanaf je Fleet en to-do’s die verder staan dan de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, een samenvatting van één regel en de deadline te lezen (‘Morgen deadline’, ‘Deadline do.’). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Je kunt niet rechtstreeks versturen vanaf je horloge. Versturen kan alleen via het voorlezen en bevestigen in Praten, of op je telefoon of computer.

Om batterij te besparen, controleert je horloge niet op vaste tijden op nieuwe to-do’s. Je telefoon stuurt bijgewerkte to-do’s zodra je Machine een update stuurt, na een actie en elke 15 minuten zolang er een horloge is gekoppeld, zelfs als de telefoonapp is gesloten. Als je de horloge-app, tegel of complicatie opent terwijl de to-do’s ouder zijn, vraagt die je telefoon om nieuwe op te halen.

## De kleine Machine

Voeg de tegel **The Machine** toe om de robot van je Machine om je pols te zien. Het ledgezicht laat zien hoe het gaat: rustig met een aantal van wat je aandacht nodig heeft, af en toe aan het denken terwijl hij aan **Doe het** werkt, blij als alles klaar is en slapend als je telefoon is uitgelogd of nog niet heeft geantwoord. Tik erop om de horloge-app te openen.

Als hij in slaap valt omdat je telefoon niet heeft geantwoord, probeert hij het vanzelf opnieuw en wordt hij wakker zodra je telefoon antwoordt. Je hoeft de app niet te openen.

Op andere wijzerplaten is onze complicatie **To-do's**: het aantal dingen dat je aandacht nodig heeft. Die werkt op elke wijzerplaat.

### De wijzerplaat van The Machine

Op Wear OS 6 heeft de horloge-app een eigen wijzerplaat. Die verschijnt in de lijst met wijzerplaten zodra de app is geïnstalleerd, maar je wijzerplaat verandert niet vanzelf. Druk op **De wijzerplaat van The Machine gebruiken** onderaan in de horloge-app, of houd je wijzerplaat ingedrukt en kies **The Machine**. Wear OS vraagt één keer of de app je wijzerplaat mag aanpassen. Als je nee hebt gezegd, kies je de wijzerplaat in de lijst.

De knop wordt alleen getoond als je deze wijzerplaat nog niet gebruikt.

De wijzerplaat toont de tijd en datum, de kleine Machine in het midden met een badge voor wat je aandacht nodig heeft, en je batterij onderaan. The Machine is onderdeel van de wijzerplaat, geen complicatie die je kunt vervangen. Tik erop om de horloge-app te openen. Hij juicht als alles klaar is en rust daarna uit om batterij te besparen.

Als iets je aandacht nodig heeft, beweegt hij wanneer je naar je horloge kijkt: hij zwaait, leest, rekt zich uit of jongleert. De volgende keer gaat hij verder waar hij gebleven was. 's Ochtends drinkt hij koffie, 's avonds laat gaapt hij en in het weekend luistert hij naar muziek of geeft hij een plant water.

Als je Machine aan **Doe het** werkt, zie je hem af en toe aan het werk: typen, nadenken of de krant lezen. Het aantal blijft staan. Hij stopt als het werk klaar is, of na 10 minuten als het langer duurt.

Je kunt de twee ringen aan de zijkanten zelf kiezen. Ze tonen eerst het weer (of het aantal stappen als er geen weergegevens zijn) en je hartslag. Houd de wijzerplaat ingedrukt en tik op **Aanpassen** om ze te wijzigen. Tik op een ring om de bijbehorende app te openen. De hartslagring opent de hartslagapp van je horloge.

Op een scherm dat altijd aan staat, wordt de wijzerplaat grijs en donker: geen gloed, kleur of beweging. De kleine Machine blijft in dezelfde stemming: rustig met het aantal, juichend of slapend. De tijd, batterij, ringen en het aantal to-do’s blijven bijgewerkt.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de mensen in de meeting te vertellen dat de opname aanstaat. De opname start pas als je op **Opname starten** drukt.

Tijdens het opnemen toont je horloge een timer die live wordt bijgewerkt, de knoppen **Pauzeren** en **Stoppen** en een indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** zet je de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

Is de batterij van je horloge leeggeraakt, is het opnieuw opgestart of is het tijdens de opname bijgewerkt? De notities zijn gebaseerd op wat er tot dat moment is opgenomen, tot een halve minuut voor het einde. Ze zijn beschikbaar zodra je horloge weer aanstaat en in de buurt van je telefoon is. Open The Machine op je horloge om ze meteen te versturen.

De audio wordt in clips van 30 seconden naar je telefoon gestreamd. Je Machine zet die om in tekst zoals bij [spraakinput](voice-input.md), koppelt de opname aan de meeting in je agenda die ermee overlapt en maakt meetingnotities en vervolgto-do’s. Als er meerdere meetings overlappen, gaat een meeting met anderen voor een meeting die je alleen hebt. Een meeting met een Zoom-, Meet- of Teams-link gaat voor een meeting zonder link. Is er geen duidelijke meeting, dan worden de notities als je eigen notities opgeslagen.

Als de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. Een to-do met de titel **Notities van je opname van 14:02** (of **Notities van** gevolgd door de naam van de meeting) bevat de volledige samenvatting. Met **Notities lezen** open je de notities. Een actiepunt waar niemand anders mee aan de slag ging, is voor jou.

De audio wordt van je horloge en telefoon verwijderd zodra je Machine bevestigt dat hij elke clip heeft ontvangen. Er gaat niets naar derden buiten de AI-provider die voor je Machine is ingesteld.

## De hele dag luisteren

Een experiment dat uitstaat, tenzij je het zelf inschakelt met `"wear_listen_all_day": true` in de `config.json` van je Machine. Het is nergens anders beschikbaar. Daarna verschijnt **De hele dag luisteren** op het hoofdscherm van je horloge.

Als het luisteren aanstaat, staat **De hele dag luisteren** bovenaan het hoofdscherm, met een rode stip. Op de wijzerplaat staat dan het pictogram voor een activiteit die bezig is. Met één tik pauzeer je het luisteren en zet je de microfoon uit. Met **Stoppen met luisteren** beëindig je het.

Je horloge bewaart alleen stemgeluid: geluid met de toonhoogte van een stem, die verandert zoals een stem dat doet. Elk stukje spraak, dat eindigt na een minuut stilte of na 10 minuten, wordt naar je Machine gestuurd. Een stukje spraak tijdens een meeting in je agenda wordt toegevoegd aan de notities van die meeting.

De rest wordt stilletjes bewaard als gesprekken. Stukjes die een paar minuten of minder uit elkaar liggen, worden samengevoegd tot één gesprek met één transcriptie en één set notities. Ze worden gebruikt voor zoeken, je Graph en geheugen, net als je andere bronnen, maar maken geen to-do met ‘Notities van je opname’. Alleen een echt actiepunt wordt een to-do, bijvoorbeeld iets wat je hebt beloofd of iemand je heeft gevraagd, met het gesprek als bron.

Stilte, geluiden zoals geritsel, voetstappen of verkeer, een constant gezoem zoals van een ventilator of koelkast en korte geluiden verlaten je horloge nooit. Dat geldt ook voor een stukje met maar een beetje stemgeluid of muziek met nauwelijks pauzes, zoals veel popmuziek. Gesprekken op een tv en gesprekken met zachtjes spelende muziek op de achtergrond worden bewaard. Gesprekken met bijna even luide muziek op de achtergrond misschien niet. De audio van elk stukje wordt van je horloge en telefoon verwijderd zodra je Machine het heeft ontvangen.

Na een app-update, het opnieuw opstarten van je horloge of wanneer je horloge het luisteren stopt om geheugen te besparen, staat Android niet toe dat een app de microfoon zelf weer aanzet. Op de wijzerplaat en in meldingen staat dan **Luisteren gestopt na een update** (of na een herstart). Met één tik start je het luisteren opnieuw. Als je het hebt gepauzeerd of gestopt, blijft het zo en wordt er niets getoond.

Een open microfoon kost batterij. Daarom neemt je horloge tijdens stiltes alleen korte stukjes geluid op: elke 5 seconden luistert het een halve seconde, terwijl de microfoon tussendoor uitstaat en het horloge slaapt. Zodra het iets hoort dat een stem kan zijn, blijft de microfoon aan totdat het stukje spraak is afgelopen. Daardoor mis je meestal de eerste 2 of 3 seconden van een gesprek, soms zelfs ongeveer 5 seconden. Korte opmerkingen werden toch al niet bewaard.

De microfoon gaat ook vanzelf uit als je het horloge niet om je pols draagt, in de bedtijdmodus staat of in de theatermodus staat. Op het hoofdscherm staat dan **Niet om de pols: microfoon uit** of **Bedtijd: microfoon uit**. Zodra je het horloge weer omdoet, gaat het luisteren vanzelf verder. Niet elk horloge laat apps weten wanneer je het afdoet.

Om minder data te versturen, comprimeert het horloge de audio tot ongeveer een tiende van de oorspronkelijke grootte (met een bijgewerkte telefoonapp). Het verstuurt de audio in batches om de paar minuten in plaats van elke 30 seconden, en meteen wanneer het horloge wordt opgeladen. Daardoor komen de notities een paar minuten later.

Een tweede experiment, `"listen_richer_notes": true`, maakt de notities uitgebreider. Een stukje wordt alleen gekoppeld aan een meeting waaraan je deelneemt. Het wordt nooit gekoppeld aan een meeting die je hebt afgewezen, aan een meeting van een collega in een gedeelde agenda waarvoor je niet bent uitgenodigd, of aan een focusblok. Als die meeting een eigen transcriptie heeft, bijvoorbeeld van Google Meet, Zoom of een andere meeting-app, worden de notities na afloop van de meeting op basis daarvan gemaakt.

Als dit aanstaat, krijgt een gesprek buiten een meeting een korte titel die beschrijft waar het over ging, in plaats van ‘Gesprek’.

Een derde experiment, `"listen_voice_labels": true`, geeft aan wie wat heeft gezegd. Je Machine herkent de sprekers zelf: jouw bijdragen worden aangeduid als ‘Jij’, de andere sprekers als ‘Spreker 2’, ‘Spreker 3’ enzovoort. In de notities wordt elke belofte gekoppeld aan degene die hem heeft gedaan. Als duidelijk is wie het is aan de hand van de gastenlijst of een naam die hardop is genoemd, gebruiken de notities die naam.

Je Machine leert hoe je klinkt alleen van je eigen spraakinput. Gebruik die eerst in totaal ongeveer een minuut. Wat je Machine leert, blijft op je Machine. Via **Instellingen**, **Algemeen**, **Je stem**, **Verwijderen** laat je hem dit vergeten. Andere sprekers worden alleen bewaard terwijl een stukje wordt verwerkt en nooit opgeslagen. Hiervoor verlaat er geen audio je Machine. De labels kunnen soms onjuist zijn, vooral bij korte opmerkingen.

Onder **Stoppen met luisteren** toont je horloge het batterijverbruik per uur zodra je 15 minuten hebt geluisterd, gevolgd door het batterijniveau toen je begon en nu. De tijd aan de oplader telt niet mee. De meting begint opnieuw zodra je het horloge van de oplader haalt. Nadat je stopt, blijft de laatste meting staan. Vertel de mensen om je heen wanneer het luisteren aanstaat.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, staat er op je horloge **Telefoon niet verbonden**. Live **Praten** vereist je telefoon en start pas wanneer de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingclips blijven privé in de wachtrij op je horloge staan. Ze worden automatisch verstuurd zodra je telefoon weer verbinding maakt. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en wordt het opnieuw geprobeerd.

Een opname die nog moet worden verstuurd, wordt nooit vanzelf verwijderd. Onder **Meeting opnemen** staat de opname met **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu is ingelogd op een andere Machine, verwijdert je horloge het en laat het je dat weten, in plaats van het naar die Machine te sturen.
