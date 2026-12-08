---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Je kunt live praten in de chat van een to-do. Een concept wordt pas verstuurd nadat je daar ja op zegt.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 31683e45e9bfc9bc
---
## Een gesprek starten

Tik in de chat van een to-do op de golf naast de microfoon en geef toegang tot de microfoon als daarom wordt gevraagd. Praat zodra de balk **Live** aangeeft, net als in een telefoongesprek. The Machine antwoordt hardop. Praat erdoorheen om hem te onderbreken.

The Machine kent deze to-do: de berichten, het concept en de chat. Hij kan ook je andere to-do's opzoeken. Zeg bijvoorbeeld 'markeer dit als gedaan', 'snooze dit tot morgen om 9 uur' of 'niet nodig', en hij doet het. Zeg meteen daarna 'nee, niet dat' om het ongedaan te maken. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

The Machine luistert in de taal van de app en in de talen die je browser vermeldt. Op hoesten, lawaai en andere talen reageert hij niet. Die komen ook niet in het transcript.

De balk bevat **Dempen** en **Stoppen**. Zeg gedag en het gesprek wordt vanzelf beëindigd. Een gesprek duurt maximaal 10 minuten. In de laatste minuut zie je een aftelling. Start opnieuw om verder te gaan.

## Praten over al je to-do's

Tik op **Praten** in de zijbalk (op je telefoon vind je dit in het menu). The Machine vertelt hoeveel to-do's er zijn en behandelt de to-do's onder **Voor jou** één voor één, in de volgorde van je lijst. Hij laat weten wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina. De to-do waar je mee bezig bent staat bovenaan, met het concept en **Chat openen**.

Vraag The Machine om een concept voor te lezen, aan te passen, te snoozen, als gedaan te markeren of door te gaan naar de volgende to-do. Wat je over een to-do zegt, komt in de chat ervan terecht. Tijdens een pauze vertelt hij over nieuwe to-do's. Zeg 'voeg een to-do toe om...' om er een toe te voegen zonder je plek te verliezen.

Vraag iets over een persoon, organisatie, project, meeting of belofte. The Machine zoekt het op en laat het zien. Hij kan lezen wat er vlak voor en na een bericht kwam, of berichten op een rij zetten op basis van de afzender en het tijdstip. Hij kan ook to-do's afwijzen, hernoemen of heropenen, ook to-do's onder **Gedaan / afgewezen**. Voor al het andere geeft hij je vraag door aan de chat van een nieuwe to-do en vertelt hij je het antwoord.

The Machine onthoudt eerdere gesprekken met jou. Vraag bijvoorbeeld 'wat had ik ook alweer besloten over de offsite?' en hij vertelt het je, inclusief wanneer je dat zei. Alleen Praten in de zijbalk kan dit.

Je kunt ondertussen andere pagina's openen. De balk blijft onderaan staan en met **Praten** ga je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android gaat het op de achtergrond door. Op een iPhone stopt het zodra de app niet meer op het scherm staat.

## Op je horloge

Op een gekoppeld Wear OS-horloge start **Praten** op het hoofdscherm, de tegel **Praten** of de knop voor de assistent die je op het horloge ingedrukt houdt, de volledige Praten-functie uit de zijbalk. Die behandelt de to-do's onder **Voor jou** één voor één, werkt met concepten en zoekopdrachten, onthoudt eerdere gesprekken en voert opdrachten als 'doe het' en 'een bug melden' uit. Als je op het horloge een to-do opent, kun je ook **Praten** over alleen die to-do.

Het geluid wordt opgenomen met de microfoon en afgespeeld via de luidspreker van het horloge, of via een gekoppelde Bluetooth-oortelefoon als die verbonden is. De livesessie draait in de app op de gekoppelde telefoon. Als de telefoon geen verbinding heeft, zegt het horloge **Telefoon niet verbonden** en start de sessie niet.

Versturen werkt precies volgens dezelfde regels: concepten worden volledig voorgelezen, inclusief elke Cc, Bcc, het onderwerp, bestanden en tekst. Je moet duidelijk ja zeggen. De aftelling van **Ongedaan maken** verschijnt op het horlogescherm en is ook te horen. Concepten die te lang zijn, wachten tot je het scherm opent. Op het horloge zie je **Live**, de huidige to-do, **Dempen**, **Stoppen** en de aftelling van de laatste minuut. De sessie gaat door als het scherm uitstaat en wordt beëindigd als je gedag zegt. Bekijk de [Wear OS-app voor je horloge](wear-os.md).

## Vraag iets en verstuur met een ja

Vraag bijvoorbeeld 'schrijf een antwoord waarin staat dat donderdag goed uitkomt'. The Machine geeft dit door aan de chat van de to-do, alsof je het zelf hebt getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat hij bezig is en kunt ondertussen blijven praten. Als het antwoord klaar is, vertelt The Machine je het en waar hij de informatie heeft gevonden.

Zeg dat je een concept wilt versturen. The Machine leest het voor, inclusief de ontvangers, elke Cc en Bcc, het onderwerp, eventuele bestanden en de tekst. Daarna vraagt hij bijvoorbeeld: 'Deze e-mail met antwoord naar Sam versturen?' Dit werkt ook als je telefoon in je zak zit. Zeg duidelijk ja, bijvoorbeeld 'ja, verstuur maar', en het concept wordt verstuurd.

- The Machine verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, Cc of Bcc, bestand, bedrag, 'niet' of de bestemming van een link heeft overgeslagen, wordt er niets verstuurd en vertelt hij wat hij heeft gemist. Als hij twee keer iets mist, wacht het concept op je scherm. Als het concept verandert, leest hij het opnieuw voor en vraagt hij opnieuw om toestemming.
- Een concept dat te lang is om voor te lezen (meer dan 4.000 tekens of meer dan 20 personen) wacht op je scherm. Een vraag waarop je niet binnen 3 minuten antwoordt, verloopt.
- Zonder duidelijk ja wordt er niets verstuurd.
- Een concept dat je al hebt gezien of gehoord, wordt niet opnieuw voorgelezen. The Machine vraagt alleen bijvoorbeeld: 'Naar Pat versturen?'
- Zeg 'verstuur alle klaargezette concepten' en The Machine noemt iedereen in één vraag. Met één keer ja verstuurt hij ze allemaal.
- Na je ja toont Praten **Ongedaan maken** met een aftelling. Tik erop of zeg 'ongedaan maken' of 'wacht'.
- Na het versturen zegt Praten 'Verstuurd.' De to-do toont **Verstuurd naar** die persoon, met het tijdstip. Als het versturen niet lukt, vertelt Praten waarom. Vraag op elk moment 'is het verstuurd?' en The Machine controleert het. Hij gokt nooit.

Je kunt ook op **Goedkeuren** tikken.

Zeg 'doe het' om The Machine met de to-do aan de slag te laten gaan, net als met **Doe het**. Zeg 'meld een bug' om een bugrapport te versturen, net als met **Een bug melden** in Hulp.

## Een stem kiezen

Kies in **Instellingen**, onder **Algemeen** bij **Spraakinvoer**, een **Stem** en tik op afspelen om die te beluisteren. **Cedar** is de standaardstem. De Cove-stem van ChatGPT is niet beschikbaar.

## Een registratie in de chat

Alles wat je zegt, komt in de chat van de to-do te staan, onder de regel **Live gepraat**, zodat je het later kunt teruglezen.

## Wat je nodig hebt

Live praten gebruikt de stem van OpenAI. Je Machine heeft daarom een van deze opties nodig:

- Een ChatGPT-login: inbegrepen bij abonnementen die dit aanbieden.
- Een OpenAI API-sleutel: OpenAI brengt kosten per minuut in rekening. De balk vermeldt dit. Als je beide hebt, gebruikt je Machine de API-sleutel.

Onder **Instellingen**, **Algemeen** en **Spraakinvoer** zie je of Live praten klaar is. Zonder OpenAI wordt de golf niet getoond. Je audio gaat rechtstreeks vanuit je browser naar OpenAI.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toegang tot de microfoon via de browserinstellingen.
- **De microfoon staat uit voor The Machine**: schakel hem in de desktopapp in via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kon niet starten**: misschien gebruikt een andere app de microfoon. Sluit die app en probeer het opnieuw.
- **Live praten kon niet starten**: controleer je ChatGPT-login of OpenAI-sleutel en probeer het opnieuw.
- **Het starten van Praten duurde te lang** of de AI op je Machine **antwoordt niet**: probeer het over een minuut opnieuw.
- **Live praten heeft geen verbinding meer**: start opnieuw. Wat je hebt gezegd, blijft in de chat staan.
- The Machine zegt dat hij je niet kan verstaan: controleer je microfoon of typ in de chat.
