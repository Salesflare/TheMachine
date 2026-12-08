---
title: Wear OS-app voor je horloge
area: getting-started
summary: Voeg met je stem een to-do toe, praat met The Machine, beheer je to-do's en neem meetingnotities op met een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 0ded254bdf414e00
---
De companion-app voor Wear OS wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login van je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Je Machine-adres, cookies en inloggegevens worden nooit op het horloge bewaard. Alle verzoeken gaan via de Wearable Data Layer van Google van het horloge naar de telefoonapp. De telefoon communiceert met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's komen vanzelf op je horloge binnen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, staat er **Bijwerken…** op je horloge.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de complicatie **To-do's** aan je wijzerplaat toe.

## Een to-do inspreken

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft ook een eigen tegel. Druk erop en spreek in wat er moet gebeuren. Je horloge begint meteen te luisteren. Zodra je stopt met praten, voegt je Machine het toe als to-do, net als **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Je kunt nog een paar minuten op **Ongedaan maken** tikken. Wil je liever typen? Druk dan op **Toetsenbord**. De eerste keer vraagt je horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart je horloge de to-do. Zodra je telefoon weer in de buurt is, wordt de to-do naar je Machine gestuurd.

## Praat live vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel The Machine in als de assistent-app die opent als je de digitale assistentknop op je horloge lang indrukt. Zo start je de volledige Talk in de zijbalk. Die loopt **Voor jou** één voor één langs, leest concepten voor en past ze aan, snoozet to-do's, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en begrijpt opdrachten als ‘Doe het’ en ‘een bug melden’. Zie [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Talk tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Talk in de zijbalk duurt maximaal 30 minuten en telt de laatste minuut af).

De audio gaat via de microfoon en luidspreker van je horloge, of via verbonden Bluetooth-oordopjes als die zijn aangesloten. De audio wordt gestreamd via je gekoppelde Android-telefoon. Praat erdoorheen om Talk te onderbreken. De microfoon van je horloge staat alleen aan als **Live** is ingeschakeld en het geluid niet is gedempt. Audio wordt nooit opgeslagen. Een activiteit op de achtergrond houdt Talk actief als het scherm uitstaat. Zeg gedag om Talk te beëindigen.

Als de verbinding met je telefoon even wegvalt, toont je horloge **Opnieuw verbinding maken…** en hervat Talk waar je gebleven was. Als Talk al op je computer geopend is, stelt je horloge **Beëindigen en hier starten** voor.

Bij versturen met je stem gebruikt je Machine dezelfde regels: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ‘ja’ verstuurt het bericht, **Ongedaan maken** telt af op het horlogescherm en met je stem, en concepten die te lang zijn, wachten tot je het scherm van je telefoon of computer gebruikt.

## To-do's om je pols

Voeg de complicatie **To-do's** aan je wijzerplaat toe om te zien hoeveel to-do's er in **Voor jou** staan. Dat is hetzelfde aantal als bij **Voor jou** in de app. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de eerste 3 titels. In de horloge-app staan alle to-do's uit **Voor jou**, in dezelfde volgorde als in de app. Verzoeken van je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, samenvatting van één regel en deadline te bekijken (zoals ‘Deadline morgen’ of ‘Deadline do’). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Je kunt niet rechtstreeks versturen vanaf je horloge. Versturen kan alleen via het voorlezen en bevestigen in Talk, of vanaf je telefoon of computer.

Om de batterij te sparen, controleert je horloge niet met vaste tussenpozen op nieuwe to-do's. Je telefoon stuurt nieuwe to-do's door zodra je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge is gekoppeld, ook als de telefoonapp gesloten is. Open je de horloge-app, de tegel of de complicatie terwijl de to-do's ouder zijn dan dat, dan vraagt je horloge je telefoon om nieuwe to-do's.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de anderen in de meeting te laten weten dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens de opname toont je horloge een timer die live oploopt, een knop **Stoppen** en een indicator op de wijzerplaat. Opnemen kan maximaal 2 uur.

De audio wordt in fragmenten van 30 seconden naar je telefoon gestreamd. Je Machine zet die om naar tekst, net als bij [spraak invoeren](voice-input.md), koppelt de opname aan de meeting in je agenda waar die mee overlapt (alleen als er precies één meeting is) en maakt meetingnotities en follow-up-to-do's. Is er geen meeting die ermee overlapt, dan worden de notities als persoonlijk opgeslagen.

Als de notities klaar zijn, geven je telefoon en horloge **Notities klaar** aan. Er wordt een to-do geopend met de titel **Notities van je opname van 14:02** (of **Notities van** gevolgd door de naam van de meeting). Een actiepunt waar niemand anders zich over ontfermt, wordt aan jou toegewezen.

Zodra je Machine bevestigt dat een audiofragment is ontvangen, wordt het fragment van zowel je horloge als je telefoon verwijderd. Er wordt niets gedeeld met derden buiten de AI-provider die je zelf voor je Machine hebt ingesteld.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, staat er **Telefoon niet verbonden** op je horloge. Voor live **Praten** heb je je telefoon nodig. Talk start pas weer zodra de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingfragmenten worden privé op je horloge bewaard en automatisch verstuurd zodra je telefoon weer verbinding maakt. Als je Machine niet bereikbaar is, blijven ze in de wachtrij staan en wordt het opnieuw geprobeerd.

Een opname die nog niet is verstuurd, wordt nooit automatisch verwijderd. Onder **Meeting opnemen** staat de opname met **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Is je telefoon nu ingelogd op een andere Machine, dan verwijdert je horloge de items en laat het je dat weten, in plaats van ze naar die Machine te sturen.
