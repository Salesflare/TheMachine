---
title: Wear OS-app
area: getting-started
summary: Voeg met je stem to-do's toe, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (experiment) met een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 915091cccd249be4
---
De Wear OS-app wordt samen met [The Machine voor Android](mobile-app.md) aangeboden op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login op je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of in te loggen.

Je horloge bewaart nooit het adres, de cookies of de inloggegevens van je Machine. Elk verzoek gaat via Google's Wearable Data Layer van het horloge naar de telefoonapp, en de telefoon communiceert met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine bij Apps op je telefoon.
3. Je to-do's komen automatisch vanaf je telefoon binnen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, staat er **Bijwerken…** op je horloge.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de complicatie **To-do's** aan je wijzerplaat toe.

## Een to-do toevoegen met je stem

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft een eigen tegel. Druk erop en zeg wat er moet gebeuren. Je horloge luistert meteen. Als je stopt met praten, voegt je Machine het toe als to-do, net als met **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Een paar minuten lang kun je de to-do met **Ongedaan maken** verwijderen alsof je hem nooit hebt toegevoegd. Wil je liever typen, druk dan op **Toetsenbord**. De eerste keer vraagt je horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart je horloge de to-do. Hij wordt naar je Machine gestuurd zodra je telefoon weer in de buurt is.

## Direct antwoord

Stel The Machine in als de digitale assistent-app van je horloge voor lang indrukken. Houd daarna de knop lang ingedrukt en stel je vraag. Een paar veelgestelde vragen krijgen binnen ongeveer een seconde antwoord op basis van de to-do's en meetings die al op je horloge staan, zonder AI-verzoek:

- 'Wat staat er op mijn lijst?': hoeveel to-do's er bij **Voor jou** staan en de eerste drie.
- 'Wat is de volgende?': de bovenste to-do bij **Voor jou**.
- 'Is er iets dringends?': to-do's met een deadline vandaag of die over tijd zijn.
- 'Wat is mijn volgende meeting?': de eerstvolgende meeting in de komende 24 uur en wanneer die is.
- 'Voeg … toe aan mijn lijst' of 'Herinner me eraan om …': voegt een to-do toe, net als **To-do toevoegen**.

Je horloge herkent deze vragen in de taal die erop is ingesteld. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Al het andere dat je vraagt, start meteen **Praten**. Stel je vraag daar dus opnieuw. Als je deze vragen stelt via **To-do toevoegen**, krijg je antwoord in plaats van dat er een to-do wordt aangemaakt.

## Live praten via je horloge

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel de digitale assistent voor lang indrukken een andere vraag om een volledige Talk-sessie in de zijbalk te starten. Die neemt **Voor jou** stap voor stap met je door, leest concepten voor en past ze aan, snoozet to-do's, markeert ze als gedaan, voegt to-do's toe, zoekt personen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt 'doe het' en 'meld een bug'. Lees [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Talk tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Talk in de zijbalk duurt maximaal 30 minuten en toont een aftelling in de laatste minuut).

Audio gebruikt de microfoon en luidspreker van je horloge, of aangesloten Bluetooth-oordopjes als die beschikbaar zijn, en wordt via je gekoppelde Android-telefoon gestreamd. Praat erdoorheen om te onderbreken. De microfoon van je horloge staat alleen aan wanneer **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Een actieve activiteit houdt Talk gaande als het scherm uit is. Als je afscheid neemt, wordt Talk beëindigd.

Als de verbinding met je telefoon even wegvalt, toont je horloge **Opnieuw verbinden…** en hervat het dezelfde Talk-sessie. Als Talk al op je computer openstaat, biedt je horloge **Beëindigen en hier starten** aan.

Voor versturen met je stem gelden dezelfde regels als op je Machine: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ja verstuurt het, **Ongedaan maken** telt af op het horlogescherm en via je stem, en concepten die te lang zijn wachten tot je je telefoon of computerscherm gebruikt.

Je horloge toont geen concepten en markeert ze ook niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do's via je horloge

Voeg de complicatie **To-do's** aan je wijzerplaat toe om te zien hoeveel to-do's er bij **Voor jou** staan. Dat is hetzelfde aantal als **Voor jou** in de app toont. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de eerste 3 to-do's. De horloge-app toont alle to-do's bij **Voor jou**, in dezelfde volgorde als in de app. Vragen vanuit je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, samenvatting van één regel en deadline te lezen ('Deadline morgen', 'Deadline do'). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Er is geen aparte knop **Versturen** op het horloge. Versturen kan alleen via het voorlezen en bevestigen in Talk, of op je telefoon of computer.

Om de batterij te sparen, controleert je horloge niet op vaste tijden op updates. Je telefoon stuurt nieuwe to-do's naar je horloge wanneer je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge is gekoppeld, ook als de telefoonapp gesloten is. Als de to-do's op je horloge ouder zijn dan dat, vraagt het openen van de horloge-app, tegel of complicatie je telefoon om nieuwe to-do's.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de mensen in de meeting te vertellen dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens het opnemen toont je horloge een live timer, de knoppen **Pauzeren** en **Stoppen**, en een actieve indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** gaat de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet die om in tekst, net als bij [spraak invoeren](voice-input.md), koppelt de opname aan de agenda-meeting waarmee die overlapt en maakt meetingnotities en follow-up-to-do's. Als er meerdere meetings overlappen, gaat een meeting met andere mensen voor een meeting die je alleen hebt. Een meeting met een Zoom-, Meet- of Teams-link gaat voor een meeting zonder zo'n link. Is er niet één duidelijke meeting, dan worden de notities als van jezelf opgeslagen.

Als de notities klaar zijn, toont je telefoon en horloge **Notities klaar**. Er wordt een to-do gemaakt met de volledige samenvatting, bijvoorbeeld **Notities van je opname van 14:02** of **Notities van** gevolgd door de naam van de meeting. Met **Notities lezen** open je de notities. Een volgende stap die niemand anders op zich heeft genomen, is voor jou.

De audio wordt van zowel je horloge als je telefoon verwijderd zodra je Machine bevestigt dat elk fragment is ontvangen. Er gaat niets naar derden buiten de AI-provider die op je Machine is ingesteld.

## De hele dag luisteren

Dit is een experiment dat standaard uitstaat. Je kunt het zelf inschakelen met `"wear_listen_all_day": true` in de `config.json` van je Machine. Het is nergens anders beschikbaar. Daarna staat **De hele dag luisteren** op het hoofdscherm van je horloge.

Als de microfoon luistert, staat **De hele dag luisteren** bovenaan het hoofdscherm, met een rode stip. Op de wijzerplaat staat dan ook het actieve pictogram. Met één tik pauzeer je het luisteren en gaat de microfoon uit. Met **Stoppen met luisteren** beëindig je het.

Je horloge houdt alleen stemmen bij: geluid met de toonhoogte van iemand die praat, waarbij de toonhoogte beweegt zoals een stem dat doet. Elk spraakfragment, dat eindigt na een minuut stilte of na 10 minuten, wordt naar je Machine gestuurd. Een fragment tijdens een agendameeting wordt toegevoegd aan de notities van die meeting.

De rest wordt stilletjes bewaard als gesprekken. Fragmenten die maar een paar minuten of korter uit elkaar liggen, worden samengevoegd tot één gesprek met één transcriptie en één set notities. Ze zijn beschikbaar in de zoekfunctie, je Graph en je geheugen, net als je andere bronnen, maar maken geen to-do 'Notities van je opname' aan. Alleen een echte follow-up wordt een to-do, bijvoorbeeld iets wat je hebt beloofd of iemand je heeft gevraagd, met het gesprek als bron.

Stilte, geluiden zoals geritsel, voetstappen of verkeer, een constant gezoem zoals van een ventilator of koelkast en korte geluiden verlaten je horloge nooit. Dat geldt ook voor een fragment met maar een beetje stemgeluid en voor muziek die bijna niet pauzeert, zoals veel popmuziek. Praten op een tv of praten met zacht spelende muziek op de achtergrond wordt bewaard. Praten met muziek die bijna even hard staat, wordt mogelijk niet bewaard. De audio van elk fragment wordt van je horloge en telefoon verwijderd zodra je Machine die heeft ontvangen.

Na een app-update, een herstart van je horloge of als je horloge stopt om geheugen te besparen, laat Android een app de microfoon niet vanzelf weer aanzetten. Je horloge toont dan **Luisteren gestopt na een update** (of na een herstart) op de wijzerplaat en bij de meldingen. Met één tik start je het luisteren opnieuw. Als je zelf hebt gepauzeerd of gestopt, blijft dat zo en wordt er niets getoond.

Een open microfoon verbruikt batterij. Als het stil is, neemt je horloge daarom alleen korte steekproeven: elke 5 seconden luistert het een halve seconde, met de microfoon uit en het horloge in slaapstand tussendoor. Zodra het iets hoort dat een stem kan zijn, blijft de microfoon aan tot het spraakfragment eindigt. Daardoor mis je meestal de eerste 2 of 3 seconden van een gesprek, en soms wel ongeveer 5 seconden. Korte opmerkingen werden toch al niet bewaard.

De microfoon gaat ook vanzelf uit als je het horloge niet om hebt, de bedtijdmodus actief is of de theatermodus aanstaat. Op het hoofdscherm staat dan **Niet om de pols: microfoon uit** of **Bedtijd: microfoon uit**. Zodra je het horloge weer omdoet, gaat het luisteren vanzelf verder. Niet elk horloge laat apps weten wanneer je het afdoet.

Om minder data te versturen, verkleint je horloge de audio tot ongeveer een tiende van de oorspronkelijke grootte (met een bijgewerkte telefoonapp) en verstuurt het die in batches om de paar minuten in plaats van elke 30 seconden. Tijdens het opladen verstuurt het de audio meteen. Daardoor zijn de notities een paar minuten later klaar.

Een tweede experiment erbovenop, `"listen_richer_notes": true`, maakt de notities uitgebreider. Een fragment wordt alleen gekoppeld aan een meeting die je bijwoont, nooit aan een meeting die je hebt geweigerd, aan een collega-meeting op een gedeelde agenda waarvoor je niet bent uitgenodigd, of aan een focusblok. Als er voor die meeting al een transcriptie is van Google Meet, Zoom of een andere meeting-app, worden de notities na afloop van de meeting op basis daarvan gemaakt.

Als dit experiment aanstaat, krijgt een gesprek buiten een meeting een korte titel die vertelt waar het over ging, in plaats van 'Gesprek'.

Een derde experiment, `"listen_voice_labels": true`, laat zien wie wat heeft gezegd. Je Machine herkent zelf wie er praat: jouw beurten worden weergegeven als 'Jij', de anderen als 'Spreker 2', 'Spreker 3' enzovoort. In de notities wordt elke belofte toegewezen aan degene die die heeft gedaan. Als de genodigden van de meeting of een hardop uitgesproken naam duidelijk maken om wie het gaat, gebruiken de notities die naam.

Je Machine leert hoe je klinkt alleen van je eigen spraakopnames. Gebruik spraakinvoer eerst in totaal ongeveer een minuut. Wat je Machine leert, blijft op je Machine. Met **Instellingen**, **Algemeen**, **Je stem**, **Verwijderen** laat je je Machine dit vergeten. Andere sprekers worden alleen bewaard zolang een fragment wordt verwerkt en nooit opgeslagen. Hiervoor verlaat er geen audio je Machine. De labels kunnen soms verkeerd zijn, vooral bij korte opmerkingen.

Onder **Stoppen met luisteren** toont je horloge na 15 minuten het batterijverbruik per uur, gevolgd door het batterijniveau bij de start en nu. De tijd aan de oplader telt niet mee. De meting begint opnieuw wanneer je het horloge van de oplader haalt. Nadat je stopt, blijft de laatste meting staan. Vertel de mensen om je heen wanneer het luisteren aanstaat.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont je horloge **Telefoon niet verbonden**. Live **Praten** vereist je telefoon en start pas wanneer de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren** en **Snoozen**, en opgenomen meetingfragmenten, blijven privé in de wachtrij op je horloge staan. Ze worden automatisch verstuurd zodra je telefoon weer verbinding maakt. Als je Machine niet bereikbaar is, blijven ze in de wachtrij en probeert je horloge het opnieuw.

Een opname die nog niet is verstuurd, wordt nooit vanzelf verwijderd. Bij **Meeting opnemen** staat de opname in een lijst met **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu op een andere Machine is ingelogd, verwijdert je horloge het item en laat het dat weten, in plaats van het naar die Machine te sturen.
