---
title: Wear OS-app voor je horloge
area: getting-started
summary: Voeg to-do’s toe met je stem, krijg direct antwoord, praat met The Machine, neem meetingnotities op en luister de hele dag (een experiment) vanaf een Wear OS-horloge.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 56b8edaedfccd616
---
De Wear OS-app wordt meegeleverd met [The Machine voor Android](mobile-app.md) op Google Play (Wear OS 4 en hoger). De app gebruikt de bestaande login op je gekoppelde Android-telefoon. Je hoeft je horloge niet apart te koppelen of erop in te loggen.

Je horloge bewaart nooit het adres, de cookies of inloggegevens van je Machine. Elk verzoek gaat via Google's Wearable Data Layer van je horloge naar de telefoonapp. De telefoon communiceert met je Machine.

## Instellen

1. Installeer The Machine op je Android-telefoon via Google Play en log in.
2. Open Google Play op je Wear OS-horloge en installeer The Machine onder Apps op je telefoon.
3. Je to-do's komen vanzelf vanaf je telefoon binnen, zonder dat je de telefoonapp hoeft te openen. Tot de eerste to-do's binnenkomen, staat er **Bijwerken…** op je horloge.
4. Optioneel: voeg de tegel **To-do toevoegen**, de tegel **Praten**, de tegel **To-do's**, de complicatie **To-do's** op je wijzerplaat en de tegel **The Machine** toe (de kleine Machine, hieronder).

## Een to-do toevoegen met je stem

**To-do toevoegen** is de eerste knop op het hoofdscherm van je horloge en heeft ook een eigen tegel. Druk erop en zeg wat er moet gebeuren. Je horloge luistert meteen. Als je klaar bent met praten, voegt je Machine het toe als to-do, net als met **Nieuwe to-do** in de app. **Toegevoegd** toont de titel. Met **Ongedaan maken** verwijder je de to-do de eerste paar minuten, alsof die nooit was toegevoegd. Wil je liever typen? Druk op **Toetsenbord**. De eerste keer vraagt je horloge om toegang tot de microfoon.

Als je telefoon niet in de buurt is, bewaart je horloge de to-do. Zodra je telefoon er weer is, stuurt het horloge de to-do naar je Machine.

## Direct antwoord

Stel The Machine in als de digitale assistent-app die je start door de knop op je horloge ingedrukt te houden. Houd de knop ingedrukt en stel je vraag. Een paar veelgestelde vragen krijgen binnen ongeveer een seconde antwoord, op basis van de to-do's en meetings die al op je horloge staan. Daarvoor is geen AI-verzoek nodig:

- 'Wat staat er op mijn lijst?': het aantal to-do's in **Voor jou** en de eerste drie.
- 'Wat komt hierna?': de bovenste to-do in **Voor jou**.
- 'Is er iets dringend?': to-do's met een deadline vandaag of die al verlopen zijn.
- 'Wat is mijn volgende meeting?': de volgende meeting in de komende 24 uur en wanneer die is.
- 'Voeg … toe aan mijn lijst' of 'Herinner me eraan om …': voegt een to-do toe, net als **To-do toevoegen**.

Je horloge herkent deze vragen in de taal die erop is ingesteld. Tik op een to-do in het antwoord om die te openen, of tik op **Praten** om verder te praten. Alles wat je anders vraagt, start meteen **Praten**. Stel je vraag daar opnieuw. Als je dezelfde vragen stelt via **To-do toevoegen**, krijg je antwoord in plaats van dat er een to-do wordt aangemaakt.

## Praat live via je horloge

Tik op **Praten** op het hoofdscherm of op de tegel **Praten**. Je kunt ook iets anders vragen aan de assistent die je start door de knop ingedrukt te houden. Zo start de volledige Talk in de zijbalk. Die loopt **Voor jou** een voor een langs, leest concepten voor en past ze aan, snoozet ze, markeert ze als gedaan, voegt to-do's toe, zoekt mensen, projecten, meetings en beloftes op, onthoudt eerdere gesprekken en ondersteunt 'doe het' en 'meld een bug'. Lees meer over [Live praten](talk-live.md#on-your-watch).

Als een andere app The Machine opent, wacht Talk tot je op **Praten** tikt.

Open een to-do op je horloge en tik op **Praten** om alleen over die to-do te praten (maximaal 10 minuten; Talk in de zijbalk duurt maximaal 30 minuten en toont een aftelling in de laatste minuut).

Je horloge gebruikt de microfoon en luidspreker van het horloge, of verbonden Bluetooth-oordopjes als die beschikbaar zijn. De audio wordt via je gekoppelde Android-telefoon gestreamd. Praat erdoorheen om te onderbreken. De microfoon van je horloge staat alleen aan als **Live** actief is en het geluid niet gedempt is. Audio wordt nooit opgeslagen. Een actieve activiteit houdt Talk gaande als het scherm uit is. Als je afscheid neemt, wordt Talk beëindigd.

Als de verbinding met je telefoon even wegvalt, toont je horloge **Opnieuw verbinden…** en wordt dezelfde Talk hervat. Als Talk al openstaat op je computer, biedt je horloge **Beëindigen en hier starten** aan.

Versturen met je stem werkt volgens dezelfde regels als op je Machine: het volledige concept wordt hardop voorgelezen (ontvangers, Cc, Bcc, onderwerp, bestanden en tekst), alleen een duidelijk ja verstuurt het bericht, **Ongedaan maken** telt af op het scherm van je horloge en via je stem, en te lange concepten wachten tot je telefoonscherm of computerscherm beschikbaar is.

Je horloge toont geen concepten en markeert ze niet als gelezen. Je kunt concepten zelf lezen op je telefoon of computer.

## To-do's om je pols

Voeg de complicatie **To-do's** toe aan je wijzerplaat om te zien hoeveel to-do's er in **Voor jou** staan. Dat is hetzelfde aantal als in **Voor jou** in de app. Tik erop om de horloge-app te openen. De tegel **To-do's** toont de titels van de eerste 3 to-do's. De horloge-app toont alles in **Voor jou**, in dezelfde volgorde als in de app. Verzoeken uit je Fleet en to-do's na de eerste 100 blijven op je telefoon. Onderaan de lijst staat hoeveel het er zijn.

Tik op een to-do om de titel, een samenvatting van één regel en de deadline te lezen ('Morgen', 'Do'). Tik daarna op **Praten**, **Als gedaan markeren** of **Snoozen**. Er is geen aparte knop om te versturen op het horloge. Versturen kan alleen via het voorlezen en bevestigen in Talk, of op je telefoon of computer.

Om batterij te besparen, controleert het horloge niet op vaste tijden op updates. Je telefoon stuurt nieuwe to-do's zodra je Machine een update verstuurt, na een actie en elke 15 minuten zolang een horloge gekoppeld is, ook als de telefoonapp gesloten is. Als je de horloge-app, de tegel of de complicatie opent terwijl de to-do's ouder zijn dan dat, vraagt je horloge je telefoon om nieuwe to-do's.

## De kleine Machine

Voeg de tegel **The Machine** toe om de robot van je Machine om je pols te zien. Het ledgezicht laat zien hoe het gaat: rustig met een aantal van wat je aandacht nodig heeft, druk terwijl hij to-do's klaarmaakt waarvoor je op **Doe het** hebt gedrukt, blij als alles gedaan is en slapend totdat je telefoon is ingelogd. Tik erop om de horloge-app te openen.

Op andere wijzerplaten is onze complicatie **To-do's**. Die toont het aantal dingen dat je aandacht nodig heeft en werkt op elke wijzerplaat.

### De wijzerplaat van The Machine

Op Wear OS 6 heeft de horloge-app een eigen wijzerplaat. Die verschijnt in de lijst met wijzerplaten zodra de app is geïnstalleerd, maar je wijzerplaat verandert niet vanzelf. Druk onderaan in de horloge-app op **De wijzerplaat van The Machine gebruiken** of houd je wijzerplaat ingedrukt en kies **The Machine**. Wear OS vraagt één keer of de app je wijzerplaat mag wijzigen. Als je nee hebt gezegd, kies je de wijzerplaat in de lijst.

De knop wordt alleen getoond zolang je deze wijzerplaat nog niet gebruikt.

De wijzerplaat toont de tijd en datum, de kleine Machine in het midden met een badge voor wat je aandacht nodig heeft en onderaan je batterij. The Machine maakt deel uit van de wijzerplaat en is geen verwisselbare complicatie. Tik erop om de horloge-app te openen. The Machine zwaait als je je pols optilt, wordt druk terwijl hij to-do's klaarmaakt en juicht als alles gedaan is. Na ongeveer 15 seconden gaat hij rusten om batterij te besparen.

Je kunt de twee ringen aan de zijkanten zelf kiezen. Ze tonen standaard het weer (of het aantal stappen als er geen weergegevens zijn) en je hartslag. Houd de wijzerplaat ingedrukt en druk op **Aanpassen** om ze te wijzigen. Tik op een ring om de bijbehorende app te openen. De ring voor je hartslag opent de hartslag-app van je horloge.

Op een scherm dat altijd aan staat, wordt de wijzerplaat grijs en donker. Er is geen gloed, kleur of beweging. De tijd, batterij, ringen en het aantal to-do's worden wel bijgewerkt.

## Meetingnotities opnemen

Tik op **Meeting opnemen** op je horloge of op de tegel **Praten**. Op het scherm staat een herinnering om de anderen in de meeting te laten weten dat de opname aanstaat. De opname begint pas als je op **Opname starten** drukt.

Tijdens het opnemen toont je horloge een timer die live wordt bijgewerkt, de knoppen **Pauzeren** en **Stoppen** en een indicator op de wijzerplaat. Je kunt maximaal 2 uur opnemen. Met **Pauzeren** zet je de microfoon uit en stopt de timer. Met **Hervatten** ga je verder met dezelfde opname.

Is de batterij van je horloge halverwege leeggeraakt, is het opnieuw gestart of is het bijgewerkt? De notities zijn gebaseerd op wat er tot dat moment is opgenomen, maximaal tot de laatste halve minuut. Ze worden verwerkt zodra je horloge weer aanstaat en in de buurt van je telefoon is. Open The Machine op je horloge om ze meteen te versturen.

De audio wordt in clips van 30 seconden naar je telefoon gestreamd. Je Machine schrijft die uit zoals bij [spraak invoeren](voice-input.md), koppelt de opname aan de meeting in je agenda waarmee die overlapt en maakt meetingnotities en vervolgto-do's. Als er meerdere meetings overlappen, gaat een meeting met anderen voor een meeting die je alleen hebt. Een meeting met een Zoom-, Meet- of Teams-link gaat voor een meeting zonder link. Als er geen duidelijke meeting is, worden de notities als eigen notities opgeslagen.

Als de notities klaar zijn, tonen je telefoon en horloge **Notities klaar**. Een to-do met de naam **Notities van je opname van 14:02** (of **Notities van** gevolgd door de naam van de meeting) bevat de volledige samenvatting. Met **Notities lezen** open je de notities. Een vervolgstap waar niemand anders aan werkt, wordt aan jou toegewezen.

De audio wordt meteen van je horloge en telefoon verwijderd zodra je Machine bevestigt dat elke clip is ontvangen. Er gaat niets naar externe partijen buiten de AI-provider die je voor je Machine hebt ingesteld.

## De hele dag luisteren

Een experiment dat standaard uitstaat. Je kunt het zelf inschakelen met `"wear_listen_all_day": true` in de `config.json` van je Machine. Het is nergens anders beschikbaar. Daarna staat **De hele dag luisteren** op het hoofdscherm van je horloge.

Als het horloge luistert, staat **De hele dag luisteren** bovenaan het hoofdscherm met een rode stip. Op de wijzerplaat staat het pictogram voor een actieve activiteit. Tik één keer om het luisteren te pauzeren en de microfoon uit te zetten. Met **Stoppen met luisteren** beëindig je het luisteren.

Je horloge bewaart alleen stemmen: geluid met de toonhoogte van iemand die praat, die verandert zoals een stem dat doet. Elk spraakfragment, dat eindigt na een minuut stilte of na 10 minuten, wordt naar je Machine gestuurd. Een fragment tijdens een meeting in je agenda wordt aan de notities van die meeting toegevoegd.

De rest wordt stilletjes als gesprekken bewaard. Fragmenten die een paar minuten of minder uit elkaar liggen, worden samengevoegd tot één gesprek met één transcriptie en één set notities. Ze worden gebruikt voor zoeken, je Graph en geheugen, net als je andere bronnen, maar maken geen to-do 'Notities van je opname' aan. Alleen een echte vervolgactie wordt een to-do, bijvoorbeeld iets wat je hebt beloofd of wat iemand je heeft gevraagd, met het gesprek als bron.

Stilte, geluiden zoals geritsel, voetstappen of verkeer, een constant geluid zoals een ventilator of koelkast en korte geluiden verlaten je horloge nooit. Dat geldt ook voor een fragment met maar een beetje stemgeluid en voor muziek met nauwelijks pauzes, zoals veel popmuziek. Gesprekken op tv of met zacht spelende muziek op de achtergrond worden wel bewaard. Gesprekken boven muziek die bijna even hard staat, misschien niet. De audio van elk fragment wordt van je horloge en telefoon verwijderd zodra je Machine die heeft.

Na een app-update of herstart van het horloge, of als het horloge de app stopt om geheugen te besparen, mag Android een app de microfoon niet vanzelf weer laten inschakelen. Je horloge toont dan **Luisteren gestopt na een update** (of na een herstart) op de wijzerplaat en in meldingen. Tik één keer om weer te luisteren. Als je het luisteren hebt gepauzeerd of gestopt, blijft dat zo en wordt er niets getoond.

Een open microfoon kost batterij. Daarom neemt je horloge bij stilte alleen af en toe geluid op: een halve seconde luisteren per 5 seconden, met de microfoon uit en het horloge tussendoor in slaapstand. Zodra het iets hoort dat op een stem kan lijken, blijft de microfoon aan tot het spraakfragment voorbij is. Daardoor mis je meestal de eerste 2 of 3 seconden van een gesprek, en soms tot ongeveer 5 seconden. Korte opmerkingen werden toch al niet bewaard.

De microfoon gaat ook vanzelf uit als je het horloge afdoet, de bedtijdmodus inschakelt of de theatermodus inschakelt. Op het hoofdscherm staat dan **Niet om je pols: microfoon uit** of **Bedtijd: microfoon uit**. Zodra je het horloge weer omdoet, gaat het luisteren vanzelf verder. Niet elk horloge laat apps weten wanneer je het afdoet.

Om minder data te versturen, comprimeert het horloge de audio tot ongeveer een tiende van de oorspronkelijke grootte (met een bijgewerkte telefoonapp). De audio wordt vervolgens om de paar minuten in batches verstuurd in plaats van elke 30 seconden, en meteen wanneer het horloge wordt opgeladen. Daardoor zijn de notities een paar minuten later klaar.

Een tweede experiment boven op het eerste, `"listen_richer_notes": true`, maakt de notities uitgebreider. Een fragment wordt alleen aan een meeting gekoppeld waar je naartoe gaat: nooit aan een meeting die je hebt geweigerd, aan een meeting van een collega op een gedeelde agenda waar jij niet aan deelneemt, of aan een focusblok. Als er een eigen transcriptie van de meeting is, bijvoorbeeld van Google Meet, Zoom of een andere meeting-app, worden de notities na afloop op basis daarvan geschreven.

Als dit experiment aanstaat, krijgt een gesprek buiten een meeting een korte titel die vertelt waar het over ging, in plaats van 'Gesprek'.

Een derde experiment, `"listen_voice_labels": true`, geeft aan wie wat heeft gezegd. Je Machine herkent zelf wie er spreekt. Jouw bijdragen worden weergegeven als 'Jij', die van anderen als 'Spreker 2', 'Spreker 3' enzovoort. In de notities wordt elke belofte toegewezen aan de persoon die die heeft gedaan. Als de gasten van de meeting of een hardop genoemde naam duidelijk maken wie iemand is, gebruiken de notities die naam.

Je Machine leert je stem alleen kennen via je eigen spraakinvoer. Gebruik spraakinvoer eerst ongeveer een minuut in totaal. Wat je Machine leert, blijft op je Machine. Met **Instellingen**, **Algemeen**, **Je stem**, **Verwijderen** wis je dit. Andere stemmen worden alleen bewaard terwijl een fragment wordt verwerkt en nooit opgeslagen. Hiervoor verlaat er geen audio je Machine. De labels kunnen soms onjuist zijn, vooral bij korte opmerkingen.

Onder **Stoppen met luisteren** toont je horloge na 15 minuten het batterijverbruik per uur en daarna het batterijniveau toen het luisteren begon en nu. Tijd aan de oplader telt niet mee. De meting begint opnieuw zodra je het horloge van de oplader haalt. Als je stopt, blijft de laatste meting staan. Laat de mensen om je heen weten wanneer het luisteren aanstaat.

## Als je telefoon niet in de buurt is

Als je telefoon niet in de buurt is, toont je horloge **Telefoon niet verbonden**. Voor live **Praten** is je telefoon nodig. Praten start pas weer zodra de verbinding is hersteld. Acties zoals **To-do toevoegen**, **Als gedaan markeren**, **Snoozen** en opgenomen meetingclips blijven privé in de wachtrij op je horloge staan. Ze worden automatisch verstuurd zodra je telefoon weer verbinding heeft. Als je Machine niet bereikbaar is, blijven ze in de wachtrij en probeert het horloge het opnieuw.

Een opname die nog moet worden verstuurd, wordt nooit vanzelf verwijderd. **Meeting opnemen** toont de opname met de opties **Nu versturen** en **Weggooien**.

Alles in de wachtrij hoort bij de Machine waarop je telefoon was ingelogd toen je het maakte. Als je telefoon nu op een andere Machine is ingelogd, verwijdert je horloge de opname uit de wachtrij en laat het je dat weten, in plaats van die naar die Machine te sturen.
