---
title: Wear OS-app voor je horloge
area: getting-started
summary: Voeg met je stem een to-do toe, praat met The Machine, beheer je belangrijkste to-do's en neem meetingnotities op met een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 9698cdab09d470e3
---
De bijbehorende Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login van je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Op je horloge worden nooit het adres, de cookies of de inloggegevens van je Machine opgeslagen. Elk verzoek gaat via Google's Wearable Data Layer van je horloge naar de telefoonapp. Je telefoon communiceert vervolgens met je Machine.

## De app instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's komen vanzelf op je horloge binnen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, staat er **Bijwerken…** op je horloge.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de complicatie **To-do's** aan je wijzerplaat toe.

## Een to-do toevoegen met je stem

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft ook een eigen tegel. Druk erop en zeg wat er moet gebeuren. Je Machine voegt het toe als to-do, net als met **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Je kunt een paar minuten lang op **Ongedaan maken** tikken.

Als je telefoon niet in de buurt is, bewaart je horloge de to-do. Zodra je telefoon weer in de buurt is, gaat de to-do naar je Machine.

## Live praten op je horloge

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel The Machine in als de digitale assistent-app van je horloge die je opent door de knop lang ingedrukt te houden. Zo start je de volledige Talk in de zijbalk. Die loopt **Voor jou** een voor een door, leest concepten voor en bewerkt ze, snoozet to-do's, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt 'Doe het' en 'een bug melden'. Lees meer in [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Talk tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Talk in de zijbalk duurt maximaal 30 minuten en toont in de laatste minuut een aftelling).

Je horloge gebruikt de microfoon en luidspreker van het horloge, of aangesloten Bluetooth-oortjes als die beschikbaar zijn. Het geluid wordt via je gekoppelde Android-telefoon gestreamd. Praat om het gesprek te onderbreken. De microfoon van je horloge staat alleen aan als **Live** actief is en het geluid niet is gedempt. Audio wordt nooit opgeslagen. Een doorlopende activiteit houdt Talk actief als het scherm uit is. Als je afscheid neemt, wordt Talk beëindigd.

Als de verbinding met je telefoon even wegvalt, toont je horloge **Opnieuw verbinden…** en hervat het hetzelfde gesprek. Als Talk al op je computer openstaat, biedt je horloge **Beëindigen en hier starten** aan.

Versturen met je stem volgt dezelfde regels als op je Machine: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ja verstuurt het, **Ongedaan maken** telt af op het horlogescherm en via je stem, en te lange concepten wachten tot je je telefoon of computerscherm kunt gebruiken.

## To-do's op je horloge

Voeg de complicatie **To-do's** aan je wijzerplaat toe om te zien hoeveel to-do's er onder **Voor jou** staan. Dat is hetzelfde aantal als **Voor jou** in de app toont. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de drie belangrijkste to-do's.

Tik op een to-do om de titel, een samenvatting van één regel en de deadline te bekijken ('Deadline morgen', 'Deadline do'). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Je kunt niet rechtstreeks vanaf je horloge op **Versturen** tikken. Versturen kan alleen via het voorlezen en bevestigen in Talk, of via je telefoon of computer.

Om de batterij te sparen, vraagt je horloge niet op vaste tijden om updates. Je telefoon stuurt nieuwe to-do's door zodra je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge is gekoppeld, ook als de telefoonapp gesloten is. Als je de horloge-app, tegel of complicatie opent en de to-do's ouder zijn dan dat, vraagt je horloge je telefoon om nieuwe to-do's.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Je ziet een herinnering om de mensen in de meeting te vertellen dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens de opname toont je horloge een timer die live aftelt, een knop **Stoppen** en een indicator op de wijzerplaat. De opname duurt maximaal 2 uur.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet de audio om in tekst, net als bij [spraak invoeren](voice-input.md), koppelt de opname aan de agenda-meeting die ermee overlapt (alleen als er precies één is) en maakt meetingnotities en vervolgto-do's. Als er geen overlappende meeting is, worden de notities als je eigen notities opgeslagen.

Als de notities klaar zijn, meldt je telefoon **Notities klaar** en doet je horloge dat ook. Een to-do **Notities van je opname van 14:02** (of **Notities van** de naam van de meeting) opent de notities. Een vervolgstap waar niemand anders mee aan de slag gaat, is voor jou.

De audio wordt van zowel je horloge als je telefoon verwijderd zodra je Machine bevestigt dat elk fragment is ontvangen. Er wordt niets gedeeld met derden buiten de AI-provider die voor je Machine is ingesteld.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont je horloge **Telefoon niet verbonden**. Voor **Praten** heb je je telefoon nodig. De functie start pas zodra de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten blijven privé op je horloge in de wachtrij staan. Ze worden automatisch verstuurd zodra je telefoon weer verbinding heeft. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en probeert je horloge het later opnieuw.

Een opname die nog verstuurd moet worden, wordt nooit vanzelf verwijderd. Onder **Meeting opnemen** staat de opname met **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het aanmaakte. Als je telefoon nu is ingelogd op een andere Machine, verwijdert je horloge het en meldt het dat, in plaats van het daarheen te versturen.
