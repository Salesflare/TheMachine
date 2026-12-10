---
title: Wear OS-app voor je horloge
area: getting-started
summary: Voeg met je stem een to-do toe, praat met The Machine, beheer je to-do's en neem meetingnotities op met een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: c64e342e47a0ec33
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login van je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Op je horloge worden nooit het adres, de cookies of de inloggegevens van je Machine bewaard. Elk verzoek gaat via Google's Wearable Data Layer van je horloge naar de telefoonapp. Je telefoon communiceert vervolgens met je Machine.

## Installeren

1. Installeer The Machine vanuit Google Play op je Android-telefoon en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine via Apps op je telefoon.
3. Je to-do's komen vanzelf van je telefoon binnen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, staat er **Bijwerken…** op je horloge.
4. Optioneel: voeg de tegel **Een to-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de complicatie **To-do's** aan je wijzerplaat toe.

## Met je stem een to-do toevoegen

**Een to-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft ook een eigen tegel. Druk erop en zeg wat er moet gebeuren. Je horloge begint meteen te luisteren. Zodra je stopt met praten, voegt je Machine het toe als to-do, net als met **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Een paar minuten lang kun je de to-do met **Ongedaan maken** verwijderen alsof je hem nooit hebt toegevoegd. Wil je liever typen? Druk dan op **Toetsenbord**. De eerste keer vraagt je horloge om toegang tot de microfoon.

Zonder je telefoon in de buurt bewaart je horloge de to-do. Zodra je telefoon weer in de buurt is, wordt de to-do naar je Machine gestuurd.

## Live praten vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**. Je kunt ook The Machine instellen als de digitale assistent-app die start als je de knop op je horloge lang indrukt. Zo start je de volledige functie Praten in de zijbalk. Die loopt je lijst **Voor jou** stap voor stap door, leest concepten voor en past ze aan, snoozet ze, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en begrijpt "Doe het" en "meld een bug". Zie [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Praten tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Praten in de zijbalk duurt maximaal 30 minuten, met een aftelling in de laatste minuut).

Je horloge gebruikt de microfoon en luidspreker, of verbonden Bluetooth-oordopjes als die beschikbaar zijn. De audio wordt via je gekoppelde Android-telefoon gestreamd. Praat eroverheen om te onderbreken. De microfoon van je horloge staat alleen aan als **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Een lopende activiteit houdt Praten actief als het scherm uit is. Zeg gedag om te stoppen.

Als de verbinding met je telefoon even wegvalt, toont je horloge **Opnieuw verbinden…** en wordt hetzelfde gesprek hervat. Als Praten al openstaat op je computer, biedt je horloge **Op computer beëindigen en hier starten** aan.

Bij versturen met je stem worden dezelfde regels gebruikt als op je Machine: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ja verstuurt het bericht, de aftelling voor **Ongedaan maken** is zichtbaar op het horlogescherm en hoorbaar, en concepten die te lang zijn, wachten tot je ze op je telefoon- of computerscherm kunt bekijken.

Je horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do's om je pols

Voeg de complicatie **To-do's** aan je wijzerplaat toe om te zien hoeveel to-do's er in **Voor jou** staan. Het aantal is hetzelfde als bij **Voor jou** in de app. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de eerste 3 titels. In de horloge-app staat je volledige lijst **Voor jou**, in dezelfde volgorde als in de app. Verzoeken uit je Fleet en to-do's na de eerste 100 blijven op je telefoon staan. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, een samenvatting van één regel en de deadline te lezen ("Morgen deadline", "Do deadline"). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Er is geen knop om direct te versturen op het horloge. Versturen kan alleen via het voorlezen en bevestigen in Praten, of op je telefoon of computer.

Om batterij te besparen, controleert je horloge niet op vaste tijden op nieuwe to-do's. Je telefoon stuurt bijgewerkte to-do's door wanneer je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge gekoppeld is, ook als de telefoonapp gesloten is. Als je de horloge-app, de tegel of de complicatie opent terwijl de to-do's ouder zijn dan dat, vraagt je horloge je telefoon om nieuwe to-do's.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de mensen in de meeting te laten weten dat er wordt opgenomen. De opname begint pas nadat je op **Opname starten** drukt.

Tijdens de opname toont je horloge een timer die live loopt, de knoppen **Pauzeren** en **Stoppen** en een actieve-indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** zet je de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet die om in tekst, net als bij [spraak invoeren](voice-input.md), koppelt de opname aan de meeting in je agenda waarmee die overlapt (alleen als er precies één meeting overlapt) en maakt meetingnotities en vervolgto-do's. Als er geen enkele meeting overlapt, worden de notities als je eigen notities opgeslagen.

Zodra de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. Een to-do met de titel **Notities van je opname van 14:02** (of **Notities van** de naam van de meeting) opent de notities. Een vervolgstap waar niemand anders mee aan de slag is gegaan, is voor jou.

Audio wordt van zowel je horloge als je telefoon verwijderd zodra je Machine bevestigt dat elk fragment is ontvangen. Er gaat niets naar derden buiten de AI-provider die voor je Machine is ingesteld.

## Als je telefoon niet in de buurt is

Zonder je telefoon in de buurt toont je horloge **Telefoon niet verbonden**. Live **Praten** heeft je telefoon nodig en start pas als die weer verbonden is. Acties zoals **Een to-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten blijven privé op je horloge in de wachtrij staan. Zodra je telefoon weer verbinding heeft, worden ze automatisch verstuurd. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en wordt het opnieuw geprobeerd.

Een opname die nog moet worden verstuurd, wordt nooit vanzelf verwijderd. Bij **Meeting opnemen** staat de opname in een lijst met **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu bij een andere Machine is ingelogd, verwijdert je horloge het item en laat het je dat weten, in plaats van het naar die Machine te sturen.
