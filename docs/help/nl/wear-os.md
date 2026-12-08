---
title: Wear OS-horloge-app
area: getting-started
summary: Voeg met je stem een to-do toe, praat met The Machine, beheer je belangrijkste to-do's en neem meetingnotities op met een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: ce88186b5d682e7d
---
De Wear OS-app werkt samen met [The Machine voor Android](mobile-app.md) en is beschikbaar via Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login op je gekoppelde Android-telefoon. Je hoeft het horloge niet apart te koppelen of erop in te loggen.

Op het horloge staan nooit het adres, de cookies of de inloggegevens van je Machine. Elk verzoek gaat via de Wearable Data Layer van Google van het horloge naar de telefoon-app. De telefoon maakt verbinding met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's komen vanzelf van je telefoon binnen, zonder dat je de telefoon-app hoeft te openen. Tot de eerste to-do's binnenkomen, staat er **Bijwerken…** op het horloge.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de complicatie **To-do's** aan je wijzerplaat toe.

## Een to-do toevoegen met je stem

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft ook een eigen tegel. Druk erop en zeg wat er moet gebeuren. Je Machine voegt het toe als to-do, net als met **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Je kunt een paar minuten daarna nog op **Ongedaan maken** tikken.

Als je telefoon niet in de buurt is, bewaart het horloge de to-do. Zodra je telefoon weer in de buurt is, stuurt het horloge de to-do naar je Machine.

## Praat live op je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel The Machine in als de app voor de digitale assistent die start als je de knop op je horloge lang indrukt. Zo start je de volledige Talk in de zijbalk. Die gaat één voor één door **Voor jou**, leest concepten voor en past ze aan, snoozet to-do's, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt 'doe het' en 'meld een bug'. Bekijk [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Talk tot je op **Praten** tikt.

Open een to-do op het horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Talk in de zijbalk duurt maximaal 30 minuten en toont de laatste minuut een aftelling).

De audio gebruikt de microfoon en luidspreker van het horloge, of verbonden Bluetooth-oordopjes als die beschikbaar zijn. De audio wordt via je gekoppelde Android-telefoon gestreamd. Praat erdoorheen om te onderbreken. De microfoon van het horloge staat alleen aan als **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Een lopende activiteit houdt Talk actief als het scherm uitstaat. Zeg gedag om Talk te beëindigen.

Als de verbinding met je telefoon even wegvalt, toont het horloge **Opnieuw verbinden…** en hervat het hetzelfde gesprek in Talk. Als Talk al openstaat op je computer, kun je kiezen voor **Beëindigen en hier starten**.

Bij versturen met je stem gelden dezelfde regels als op je Machine: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ja verstuurt het bericht, **Ongedaan maken** telt af op het horlogescherm en via spraak, en te lange concepten wachten tot je het scherm van je telefoon of computer gebruikt.

## To-do's om je pols

Voeg de complicatie **To-do's** aan je wijzerplaat toe om te zien hoeveel to-do's er in **Voor jou** staan. Dat is hetzelfde aantal als bij **Voor jou** in de app. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de drie belangrijkste to-do's.

Tik op een to-do om de titel, een samenvatting van één regel en de deadline te bekijken ("Deadline morgen", "Deadline do"). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Er is geen knop om rechtstreeks te versturen op het horloge. Versturen kan alleen via het voorlezen en bevestigen in Talk, of op je telefoon of computer.

Om de batterij te sparen, controleert het horloge niet op vaste tijden op nieuwe to-do's. De telefoon stuurt nieuwe to-do's door zodra je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge is gekoppeld, ook als de telefoon-app gesloten is. Als er oudere to-do's staan, vraagt het openen van de horloge-app, de tegel of de complicatie je telefoon om nieuwe op te halen.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op het horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de mensen in de meeting te vertellen dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens de opname toont het horloge een live timer, een knop **Stoppen** en een indicator op de wijzerplaat. Opnemen kan maximaal 2 uur.

Audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet die om naar tekst, net als bij [spraak invoeren](voice-input.md), koppelt de audio aan de afspraak in de agenda waarmee de opname overlapt (alleen als er precies één is) en maakt meetingnotities en follow-up-to-do's. Als er geen afspraak overlapt, worden de notities als persoonlijk opgeslagen.

Audio wordt van zowel het horloge als de telefoon verwijderd zodra je Machine bevestigt dat het elk fragment heeft ontvangen. Er gaat niets naar derden buiten de AI-provider die voor je Machine is ingesteld.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont het horloge **Telefoon niet verbonden**. Live **Praten** vereist een telefoon en start pas als de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten blijven privé in de wachtrij op het horloge staan. Zodra je telefoon weer verbinding maakt, worden ze automatisch verstuurd. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en probeert het horloge het opnieuw.

Een opname die nog moet worden verstuurd, wordt nooit automatisch verwijderd. Onder **Meeting opnemen** vind je de opname met de opties **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het aanmaakte. Is je telefoon nu ingelogd op een andere Machine, dan verwijdert het horloge de items en laat het je dat weten, in plaats van ze daarheen te sturen.
