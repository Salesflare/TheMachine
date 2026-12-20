---
title: Wear OS-app voor je horloge
area: getting-started
summary: Voeg to-do’s met je stem toe, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (een experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 67f61e319fbdac6f
---
De Wear OS-app werkt samen met [The Machine voor Android](mobile-app.md) en staat op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login van je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Je Machine-adres, cookies en inloggegevens worden nooit op je horloge opgeslagen. Elk verzoek gaat via Google's Wearable Data Layer van je horloge naar de telefoonapp. De telefoon maakt vervolgens verbinding met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine via Apps op je telefoon.
3. Je to-do's verschijnen vanzelf op je horloge, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, staat er **Bijwerken…** op je horloge.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de complicatie **To-do's** aan je wijzerplaat toe.

## Een to-do met je stem toevoegen

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft een eigen tegel. Druk erop en zeg wat er moet gebeuren. Je horloge luistert meteen. Zodra je stopt met praten, voegt je Machine het toe als to-do, net als met **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Je kunt de to-do een paar minuten lang verwijderen met **Ongedaan maken**, alsof je hem nooit had toegevoegd. Druk op **Toetsenbord** om in plaats daarvan te typen. De eerste keer vraagt je horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart je horloge de to-do. Zodra je telefoon weer in de buurt is, wordt de to-do naar je Machine gestuurd.

## Direct antwoord

Stel The Machine in als de digitale assistent-app van je horloge. Houd de knop lang ingedrukt en stel je vraag. Een paar veelgestelde vragen krijgen binnen ongeveer een seconde antwoord op basis van de to-do's en meetings die al op je horloge staan, zonder AI-verzoek:

- ‘Wat staat er op mijn lijst?’: hoeveel to-do's er bij **Voor jou** staan en de eerste drie.
- ‘Wat staat er op de planning?’: de bovenste to-do bij **Voor jou**.
- ‘Is er iets dringends?’: to-do's met een deadline vandaag of een verstreken deadline.
- ‘Wanneer is mijn volgende meeting?’: de volgende meeting in de komende 24 uur en het tijdstip.
- ‘Voeg … toe aan mijn lijst’ of ‘Herinner me eraan om …’: voegt een to-do toe, net als **To-do toevoegen**.

Je horloge herkent deze vragen in de taal die op je horloge is ingesteld. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Als je iets anders vraagt, start **Praten** meteen. Stel je vraag daar opnieuw. Als je een van deze vragen stelt via **To-do toevoegen**, krijg je antwoord in plaats van dat er een to-do wordt gemaakt.

## Live praten vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**. Je kunt ook iets anders vragen aan de assistent die je opent door de knop lang ingedrukt te houden. Zo start je het volledige gesprek in de zijbalk. Het doorloopt **Voor jou** stap voor stap, leest concepten voor en past ze aan, snoozet to-do's, markeert ze als gedaan, voegt to-do's toe, zoekt personen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt ‘doe het’ en ‘meld een bug’. Lees meer over [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Praten tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; een gesprek in de zijbalk duurt maximaal 30 minuten, met een aftelling in de laatste minuut).

Je horloge gebruikt de microfoon en luidspreker, of verbonden Bluetooth-oordopjes als die beschikbaar zijn. Het geluid wordt via je gekoppelde Android-telefoon gestreamd. Praat om het gesprek te onderbreken. De microfoon van je horloge staat alleen aan als **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Een activiteit op de achtergrond houdt Praten actief als het scherm uitstaat. Zeg gedag om het gesprek te beëindigen.

Als de verbinding met je telefoon even wegvalt, toont je horloge **Opnieuw verbinden…** en hervat het hetzelfde gesprek. Als Praten al openstaat op je computer, biedt je horloge **Beëindigen en hier starten** aan.

Versturen met je stem volgt dezelfde regels als op je Machine: het hele concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ja verstuurt het, **Ongedaan maken** telt af op het scherm van je horloge en via je stem, en concepten die te lang zijn wachten tot je je telefoon- of computerscherm gebruikt.

Je horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf op je telefoon of computer lezen.

## To-do's om je pols

Voeg de complicatie **To-do's** aan je wijzerplaat toe om te zien hoeveel to-do's er bij **Voor jou** staan. Het aantal is hetzelfde als bij **Voor jou** in de app. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de eerste 3 titels. In de horloge-app staat de volledige lijst van **Voor jou**, in dezelfde volgorde als in de app. Vragen uit je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, een samenvatting van één regel en de deadline te lezen (‘Deadline morgen’, ‘Deadline do’). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Je kunt niet rechtstreeks vanaf je horloge versturen. Versturen kan alleen via het voorlezen en bevestigen in Praten, of vanaf je telefoon of computer.

Om batterij te besparen, controleert je horloge niet op vaste tijden op nieuwe to-do's. Je telefoon stuurt nieuwe to-do's door wanneer je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge gekoppeld is, ook als de telefoonapp gesloten is. Als je de horloge-app, de tegel of de complicatie opent terwijl de to-do's ouder zijn, vraagt je horloge om nieuwe to-do's.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de mensen in de meeting te vertellen dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens het opnemen toont je horloge een timer die live wordt bijgewerkt, de knoppen **Pauzeren** en **Stoppen** en een indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** zet je de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine transcribeert die, net als bij [spraak invoeren](voice-input.md), koppelt de opname aan de agenda-meeting waarmee die overlapt (alleen als dat precies één meeting is) en maakt meetingnotities en vervolg-to-do's. Als er niet precies één meeting overlapt, worden de notities als jouw eigen notities opgeslagen.

Als de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. De to-do **Notities van je opname van 14:02** (of **Notities van** gevolgd door de naam van de meeting) opent ze. Een vervolgstap waar niemand anders mee aan de slag is gegaan, wordt aan jou toegewezen.

Zodra je Machine bevestigt dat het elk audiofragment heeft ontvangen, wordt de audio van zowel je horloge als je telefoon verwijderd. Er gaat niets naar derden buiten de AI-provider die je voor je Machine hebt ingesteld.

## De hele dag luisteren

Dit is een experiment en staat uit, tenzij je het zelf aanzet met `"wear_listen_all_day": true` in de `config.json` van je Machine. Het is nergens anders beschikbaar. Daarna staat **De hele dag luisteren** op het hoofdscherm van je horloge.

Terwijl je horloge luistert, staat **De hele dag aan het luisteren** bovenaan op het hoofdscherm, met een rode stip. Ook toont de wijzerplaat het bijbehorende activiteitsicoon. Met één tik pauzeer je het luisteren en zet je de microfoon uit. Met **Stop luisteren** beëindig je het.

Je horloge bewaart alleen spraak: geluid met de toonhoogte van iemand die praat. Elk spraakfragment, dat eindigt na een minuut stilte of na 10 minuten, wordt naar je Machine gestuurd zoals een meetingopname. Een fragment tijdens een agendameeting wordt aan de notities van die meeting toegevoegd. Voor de andere fragmenten worden aparte notities en to-do's gemaakt.

Stilte, geluiden zoals geritsel, voetstappen of verkeer en korte geluiden verlaten je horloge nooit. Zodra je Machine een fragment heeft ontvangen, wordt de audio ervan van je horloge en telefoon verwijderd.

Na een app-update, een herstart van je horloge of als je horloge de app stopt om geheugen vrij te maken, kan Android een app de microfoon niet automatisch weer laten inschakelen. Je horloge toont dan **Luisteren gestopt na een update** (of na een herstart) op de wijzerplaat en bij de meldingen. Met één tik start je het luisteren opnieuw. Als je het hebt gepauzeerd of gestopt, blijft dat zo en wordt er niets getoond.

De microfoon staat de hele dag aan, wat batterij kost. Onder **Stop luisteren** toont je horloge het batterijniveau toen het luisteren begon, het huidige niveau en het verbruik per uur zodra er 15 minuten zijn verstreken. Nadat je stopt, blijft die laatste meting staan. Vertel de mensen om je heen wanneer het luisteren aanstaat.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont je horloge **Telefoon niet verbonden**. Live **Praten** vereist je telefoon en start pas zodra die weer verbonden is. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten blijven privé op je horloge in de wachtrij staan. Ze worden automatisch verstuurd zodra je telefoon weer verbinding maakt. Als je Machine niet bereikbaar is, blijven ze in de wachtrij en wordt het opnieuw geprobeerd.

Een opname die nog niet verstuurd is, wordt nooit automatisch verwijderd. Onder **Meeting opnemen** staat de opname met **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu op een andere Machine is ingelogd, verwijdert je horloge het en laat het je dat weten, in plaats van het daarheen te sturen.
