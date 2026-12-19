---
title: Wear OS-app
area: getting-started
summary: Voeg to-do’s toe met je stem, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7f95bd471b2115b1
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login op je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Je horloge bewaart nooit het adres, de cookies of de inloggegevens van je Machine. Elk verzoek gaat via Google's Wearable Data Layer van je horloge naar de telefoonapp. De telefoon maakt verbinding met je Machine.

## Installeren

1. Installeer The Machine vanuit Google Play op je Android-telefoon en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do’s komen vanzelf vanaf je telefoon binnen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do’s binnenkomen, zie je **Bijwerken…** op je horloge.
4. Optioneel: voeg de tegels **To-do toevoegen**, **Praten** en **To-do's** toe, en de complicatie **To-do's** aan je wijzerplaat.

## Een to-do toevoegen met je stem

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft een eigen tegel. Druk erop en zeg wat er moet gebeuren. Je horloge luistert meteen. Zodra je klaar bent met praten, voegt je Machine het toe als to-do, net als **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Je kunt de to-do een paar minuten lang verwijderen met **Ongedaan maken**, alsof je hem nooit hebt toegevoegd. Wil je liever typen? Druk dan op **Toetsenbord**. De eerste keer vraagt je horloge om toegang tot de microfoon.

Is je telefoon niet in de buurt, dan bewaart je horloge de to-do. Zodra je telefoon weer in de buurt is, stuurt het horloge de to-do naar je Machine.

## Direct antwoord

Stel The Machine in als de digitale assistent-app van je horloge. Houd de knop voor de assistent ingedrukt en stel je vraag. Een paar veelgestelde vragen krijgen binnen ongeveer een seconde antwoord op basis van de to-do’s en meetings die al op je horloge staan, zonder AI-verzoek:

- ‘Wat staat er op mijn lijst?’: het aantal to-do’s in **Voor jou** en de eerste drie.
- ‘Wat moet ik hierna doen?’: de bovenste to-do in **Voor jou**.
- ‘Is er iets dringends?’: to-do’s met een deadline vandaag of die al verlopen is.
- ‘Wat is mijn volgende meeting?’: de eerstvolgende meeting in de komende 24 uur en het tijdstip.
- ‘Voeg … toe aan mijn lijst’ of ‘Herinner me eraan om …’: voegt een to-do toe, net als **To-do toevoegen**.

Je horloge herkent deze vragen in de taal die daarop is ingesteld. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te gaan. Als je iets anders vraagt, start **Praten** meteen. Stel je vraag daar opnieuw. Stel je dezelfde vragen via **To-do toevoegen**, dan krijg je antwoord in plaats van dat er een to-do wordt aangemaakt.

## Live praten vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel de assistent via lang indrukken een andere vraag om het volledige gesprek in de zijbalk te starten. Je kunt daarin een voor een door **Voor jou** gaan, concepten voorlezen en aanpassen, snoozen, to-do’s als gedaan markeren en toevoegen, mensen, projecten, meetings en beloftes opzoeken, eerdere gesprekken ophalen en ‘doe het’ en ‘meld een bug’ gebruiken. Lees meer in [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Praten tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Praten in de zijbalk duurt maximaal 30 minuten en toont een aftelling in de laatste minuut).

Je horloge gebruikt de microfoon en luidspreker van het horloge, of aangesloten Bluetooth-oordopjes als die beschikbaar zijn. De audio wordt via je gekoppelde Android-telefoon gestreamd. Praat erdoorheen om te onderbreken. De microfoon van je horloge staat alleen aan wanneer **Live** actief is en het geluid niet is gedempt. Audio wordt nooit opgeslagen. Een doorlopende activiteit houdt Praten actief terwijl het scherm uitstaat. Zeg gedag om het gesprek te beëindigen.

Als de verbinding met je telefoon even wegvalt, toont je horloge **Opnieuw verbinden…** en wordt hetzelfde gesprek hervat. Staat Praten al open op je computer, dan biedt je horloge **Beëindigen en hier starten** aan.

Als je iets met je stem verstuurt, gelden dezelfde regels als op je Machine: het volledige concept wordt voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ‘ja’ verstuurt het bericht, **Ongedaan maken** telt af op het horlogescherm en met je stem, en concepten die te lang zijn wachten op het scherm van je telefoon of computer.

Je horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do’s om je pols

Voeg de complicatie **To-do's** toe aan je wijzerplaat om te zien hoeveel to-do’s er in **Voor jou** staan. Dat is hetzelfde aantal als in de app bij **Voor jou**. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de eerste 3 to-do’s. De horloge-app toont alle to-do’s uit **Voor jou**, in dezelfde volgorde als in de app. Vragen vanuit je Fleet en to-do’s na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, samenvatting van één regel en deadline te lezen (‘Deadline morgen’, ‘Deadline do’). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Je kunt niet rechtstreeks vanaf je horloge versturen. Versturen kan alleen via het voorlezen en bevestigen in Praten, of via je telefoon of computer.

Je horloge controleert niet op vaste tijden of er nieuwe to-do’s zijn, om de batterij te sparen. Je telefoon stuurt nieuwe to-do’s naar je horloge wanneer je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge is gekoppeld, ook als de telefoonapp gesloten is. Open je de horloge-app, de tegel of de complicatie terwijl de to-do’s ouder zijn, dan vraagt je horloge je telefoon om nieuwe to-do’s.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de mensen in de meeting te vertellen dat er wordt opgenomen. De opname start pas als je op **Opname starten** drukt.

Tijdens de opname toont je horloge een live timer, de knoppen **Pauzeren** en **Stoppen**, en een indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** zet je de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet die om in tekst, net als bij [spraakinput](voice-input.md), koppelt de opname aan de meeting in je agenda waarmee die overlapt (alleen als er precies één meeting overlapt) en maakt meetingnotities en follow-up-to-do’s. Is er geen enkele overlappende meeting, dan worden de notities opgeslagen als je eigen notities.

Zodra de notities klaar zijn, geven je telefoon en horloge **Notities klaar** weer. De to-do **Notities van je opname van 14:02** (of **Notities van** de naam van de meeting) opent ze. Een vervolgstap waar niemand anders mee aan de slag is gegaan, wordt aan jou toegewezen.

De audio wordt van zowel je horloge als je telefoon verwijderd zodra je Machine heeft bevestigd dat het elk fragment heeft ontvangen. Er gaat niets naar derden buiten de AI-provider die op je Machine is ingesteld.

## De hele dag luisteren

Dit is een experiment dat standaard uitstaat. Je kunt het zelf inschakelen met `"wear_listen_all_day": true` in de `config.json` van je Machine. De functie wordt nergens anders aangeboden. Daarna staat **De hele dag luisteren** op het hoofdscherm van je horloge.

Wanneer je horloge luistert, staat **De hele dag aan het luisteren** bovenaan het hoofdscherm, met een rode stip. Ook toont de wijzerplaat het pictogram voor een actieve opname. Tik één keer om te pauzeren en de microfoon uit te zetten. Met **Stoppen met luisteren** beëindig je het luisteren.

Je horloge bewaart alleen spraak. Elk spraakfragment, dat eindigt na een minuut stilte of na 10 minuten, wordt naar je Machine gestuurd zoals een meetingopname. Een fragment tijdens een meeting in je agenda wordt toegevoegd aan de notities van die meeting. Andere fragmenten krijgen eigen notities en to-do’s. Korte geluiden en stilte verlaten je horloge nooit. De audio van elk fragment wordt van je horloge en telefoon verwijderd zodra je Machine die heeft ontvangen.

De microfoon blijft de hele dag aan, waardoor de batterij sneller leeg raakt. Onder **Stoppen met luisteren** toont je horloge het batterijniveau toen het luisteren begon, het huidige niveau en het verbruik per uur zodra er 15 minuten zijn verstreken. Nadat je stopt, blijft de laatste meting staan. Vertel de mensen om je heen wanneer de functie aanstaat.

## Als je telefoon niet in de buurt is

Is je telefoon niet in de buurt, dan toont je horloge **Telefoon niet verbonden**. Voor live **Praten** is je telefoon nodig. Het start pas wanneer de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten blijven privé in de wachtrij op je horloge. Ze worden automatisch verstuurd zodra je telefoon weer verbinding heeft. Is je Machine niet bereikbaar, dan blijven ze in de wachtrij en probeert je horloge het opnieuw.

Een opname die nog moet worden verstuurd, wordt nooit automatisch verwijderd. Onder **Meeting opnemen** staat de opname met **Nu versturen** en **Weggooien**.

Alles in de wachtrij hoort bij de Machine waarop je telefoon was ingelogd toen je het aanmaakte. Is je telefoon nu ingelogd op een andere Machine, dan verwijdert je horloge het item en laat het dat weten, in plaats van het naar die Machine te sturen.
