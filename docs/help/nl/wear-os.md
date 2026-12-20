---
title: Wear OS-horloge-app
area: getting-started
summary: Voeg to-do's toe met je stem, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7fb0544723333982
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login van je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Op je horloge worden nooit het adres van je Machine, cookies of inloggegevens opgeslagen. Elk verzoek gaat via Google's Wearable Data Layer van je horloge naar de telefoon-app. Je telefoon maakt vervolgens verbinding met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon vanuit Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine bij Apps op je telefoon.
3. Je to-do's worden vanzelf vanaf je telefoon opgehaald, zonder dat je de telefoon-app hoeft te openen. Tot de eerste to-do's binnenkomen, staat er **Bijwerken…** op je horloge.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's** en de complicatie **To-do's** aan je wijzerplaat toe.

## Een to-do met je stem toevoegen

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft ook een eigen tegel. Druk erop en zeg wat er moet gebeuren. Je horloge luistert meteen. Zodra je stopt met praten, voegt je Machine het toe als to-do, net als **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. De eerste paar minuten kun je de to-do met **Ongedaan maken** verwijderen alsof je hem nooit hebt toegevoegd. Wil je liever typen? Druk dan op **Toetsenbord**. De eerste keer vraagt je horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart je horloge de to-do. Zodra je telefoon er weer is, wordt de to-do naar je Machine gestuurd.

## Direct antwoord

Stel The Machine in als de digitale assistent-app die je opent door je horloge lang ingedrukt te houden. Houd daarna je horloge lang ingedrukt en stel je vraag. Enkele veelgestelde vragen worden binnen ongeveer een seconde beantwoord op basis van de to-do's en meetings die al op je horloge staan, zonder AI-verzoek:

- "Wat staat er op mijn lijst?": hoeveel to-do's er bij **Voor jou** staan en de eerste drie.
- "Wat is de volgende?": de bovenste to-do bij **Voor jou**.
- "Is er iets dringends?": to-do's met een deadline vandaag of een verstreken deadline.
- "Wat is mijn volgende meeting?": de eerstvolgende meeting binnen 24 uur en het tijdstip.
- "Voeg … toe aan mijn lijst" of "Herinner me eraan om …": voegt een to-do toe, net als **To-do toevoegen**.

Je horloge herkent deze vragen in de taal die erop is ingesteld. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te praten. Bij elke andere vraag start **Praten** meteen, zodat je de vraag daar opnieuw kunt stellen. Als je dezelfde vragen stelt via **To-do toevoegen**, krijg je het antwoord in plaats van dat ze een to-do worden.

## Live praten vanaf je pols

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**, of stel de assistent die je opent door je horloge lang ingedrukt te houden een andere vraag. Zo start je de volledige Talk in de zijbalk. Die loopt **Voor jou** één voor één door, leest concepten voor en past ze aan, snoozet ze, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt "doe het" en "meld een bug". Zie [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Talk totdat je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Talk in de zijbalk duurt maximaal 30 minuten en telt in de laatste minuut af).

Je horloge gebruikt de microfoon en luidspreker, of verbonden Bluetooth-oordopjes als die beschikbaar zijn. Het geluid wordt via je gekoppelde Android-telefoon gestreamd. Praat erdoorheen om te onderbreken. De microfoon van je horloge staat alleen aan als **Live** actief is en het geluid niet is gedempt. Audio wordt nooit opgeslagen. Een doorlopende activiteit houdt Talk gaande als het scherm uit is. Als je afscheid neemt, wordt Talk beëindigd.

Als de verbinding met je telefoon even wegvalt, toont je horloge **Opnieuw verbinden…** en wordt hetzelfde Talk-gesprek hervat. Als Talk al openstaat op je computer, biedt je horloge **Beëindigen en hier starten** aan.

Versturen met je stem volgt dezelfde regels als op je Machine: het volledige concept wordt voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ja verstuurt het, **Ongedaan maken** telt af op het scherm van je horloge en met je stem, en concepten die te lang zijn wachten tot je telefoonscherm of computerscherm beschikbaar is.

Je horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do's om je pols

Voeg de complicatie **To-do's** aan je wijzerplaat toe om te zien hoeveel to-do's er bij **Voor jou** staan. Dat is hetzelfde aantal als **Voor jou** in de app toont. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de eerste 3 to-do's. In de horloge-app staan alle to-do's van **Voor jou**, in dezelfde volgorde als in de app. Verzoeken vanuit je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, een samenvatting van één regel en de deadline te lezen ("Deadline morgen", "Deadline do"). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Op je horloge is geen knop om rechtstreeks te versturen. Versturen kan alleen via het voorlezen en bevestigen in Talk, of op je telefoon of computer.

Om de batterij te sparen, haalt je horloge niet op vaste momenten gegevens op. Je telefoon stuurt nieuwe to-do's door wanneer je Machine een update verstuurt, na een actie en elke 15 minuten zolang er een horloge is gekoppeld, ook als de telefoon-app gesloten is. Als je de horloge-app, tegel of complicatie opent terwijl de to-do's ouder zijn, vraagt je horloge je telefoon om nieuwe gegevens.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Op het scherm staat de herinnering om de mensen in de meeting te vertellen dat er wordt opgenomen. De opname start pas als je op **Opname starten** drukt.

Tijdens het opnemen toont je horloge een timer die live wordt bijgewerkt, de knoppen **Pauzeren** en **Stoppen**, en een doorlopende indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** wordt de microfoon uitgeschakeld en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

De audio wordt in clips van 30 seconden naar je telefoon gestreamd. Je Machine zet de audio om in tekst, net als bij [spraakinput](voice-input.md), koppelt die aan de meeting in je agenda waarmee de opname overlapt (alleen als er precies één match is) en maakt meetingnotities en follow-up-to-do's. Als er geen meeting overlapt, worden de notities als je eigen notities opgeslagen.

Als de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. Een to-do met de titel **Notities van je opname van 14:02** (of **Notities van** gevolgd door de naam van de meeting) bevat de volledige samenvatting. Met **Notities lezen** open je de notities. Een volgende stap waar niemand anders mee aan de slag gaat, wordt aan jou toegewezen.

De audio wordt van je horloge en telefoon verwijderd zodra je Machine bevestigt dat elke clip is ontvangen. Er wordt niets gedeeld met derden buiten de AI-provider die op je Machine is ingesteld.

## De hele dag luisteren

Dit is een experiment. De functie staat uit, tenzij je die zelf inschakelt met `"wear_listen_all_day": true` in `config.json` op je Machine. De functie is nergens anders beschikbaar. Daarna staat **De hele dag luisteren** op het hoofdscherm van je horloge.

Tijdens het luisteren staat **De hele dag luisteren** bovenaan het hoofdscherm, met een rode stip. Ook toont de wijzerplaat het bijbehorende pictogram. Met één tik pauzeer je het luisteren en zet je de microfoon uit. Met **Stoppen met luisteren** beëindig je het luisteren.

Je horloge bewaart alleen stemmen: geluid met de toonhoogte van iemand die praat en een toonhoogte die beweegt zoals een stem. Elk spraakfragment, dat eindigt na een minuut stilte of na 10 minuten, wordt naar je Machine gestuurd. Valt het fragment tijdens een meeting in je agenda, dan wordt het aan de notities van die meeting toegevoegd.

De rest wordt stilletjes bewaard als gesprekken. Fragmenten die een paar minuten of minder uit elkaar liggen, worden samengevoegd tot één gesprek met één transcriptie en één set notities. Ze zijn doorzoekbaar en worden toegevoegd aan je Graph en geheugen, net als je andere bronnen. Ze maken geen to-do met de titel "Notities van je opname" aan. Alleen een echte follow-up wordt een to-do, bijvoorbeeld iets wat je hebt beloofd of wat iemand je heeft gevraagd, met het gesprek als bron.

Stilte, geluiden zoals geritsel, voetstappen of verkeer, een constant gezoem zoals van een ventilator of koelkast en korte geluiden verlaten je horloge nooit. Dat geldt ook voor fragmenten met maar een beetje stemgeluid. De audio van elk fragment wordt van je horloge en telefoon verwijderd zodra je Machine die heeft ontvangen.

Na een app-update, een herstart van je horloge of wanneer je horloge het luisteren stopt om geheugen te besparen, kan Android een app de microfoon niet vanzelf weer laten inschakelen. Je horloge toont dan **Luisteren gestopt na een update** (of na een herstart) op de wijzerplaat en in meldingen. Met één tik start je het luisteren opnieuw. Als je het luisteren hebt gepauzeerd of gestopt, blijft dat zo en wordt er niets getoond.

De microfoon staat de hele dag aan en dat kost batterij. Om minder batterij te verbruiken, comprimeert je horloge de audio tot ongeveer een tiende van de oorspronkelijke grootte (met een bijgewerkte telefoon-app) en verstuurt het de audio in batches om de paar minuten in plaats van elke 30 seconden. Als je horloge wordt opgeladen, wordt de audio meteen verstuurd. Daardoor komen de notities een paar minuten later binnen.

Onder **Stoppen met luisteren** toont je horloge het batterijniveau van toen het luisteren begon, het huidige niveau en hoeveel batterij er per uur wordt verbruikt zodra er 15 minuten zijn verstreken. Nadat je stopt, blijft die laatste meting staan. Vertel de mensen om je heen wanneer de functie aanstaat.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont je horloge **Telefoon niet verbonden**. Voor live **Praten** is je telefoon nodig. De functie start pas zodra je telefoon weer verbinding heeft. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingclips worden privé op je horloge in de wachtrij gezet en automatisch verstuurd zodra je telefoon weer verbinding heeft. Als je Machine niet bereikbaar is, blijven ze in de wachtrij en probeert je horloge het opnieuw.

Een opname die nog moet worden verstuurd, wordt nooit automatisch verwijderd. Onder **Meeting opnemen** staat de opname met de opties **Nu versturen** en **Weggooien**.

Alles wat in de wachtrij staat, hoort bij de Machine waarop je telefoon was ingelogd toen je het aanmaakte. Is je telefoon nu ingelogd op een andere Machine, dan verwijdert je horloge het item en laat het je dat weten, in plaats van het daarheen te sturen.
