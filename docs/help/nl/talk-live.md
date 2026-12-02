---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Je praat in de chat van de to-do. Een concept wordt pas verstuurd als je daar ja op zegt.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: c29de216450f0302
---
## Een gesprek beginnen

Tik in de chat van een to-do op de golf naast de microfoon en geef toegang tot je microfoon als daarom wordt gevraagd. Zodra de balk **Live** aangeeft, kun je praten alsof je aan het bellen bent. The Machine antwoordt hardop. Praat erdoorheen om hem te onderbreken.

The Machine kent deze to-do: de berichten, het concept en de chat. Hij kan ook je andere to-do's opzoeken. Zeg bijvoorbeeld ‘markeer dit als gedaan’, ‘snooze dit tot morgen om 9 uur’ of ‘niet nodig’. The Machine voert het uit. Zeg direct daarna ‘nee, niet dat’ om het ongedaan te maken. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

The Machine luistert in de taal van de app en in de talen die je browser vermeldt. Hoesten, achtergrondgeluid en andere talen krijgen geen antwoord en komen niet in het transcript.

In de balk staan **Dempen** en **Beëindigen**. Zeg gedag en het gesprek wordt vanzelf beëindigd. Een gesprek duurt maximaal 10 minuten. Tijdens de laatste minuut zie je een aftelling. Begin opnieuw om verder te gaan.

## Praten over al je to-do's

Tik op **Praten** in de zijbalk, of open het menu op je telefoon. The Machine vertelt hoeveel to-do's er zijn en behandelt de to-do's onder **Voor jou** één voor één, in de volgorde van je lijst. Hij laat weten wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina. De to-do waar je mee bezig bent staat bovenaan, met het concept en **Chat openen**.

Vraag The Machine om een concept voor te lezen of aan te passen, een to-do te snoozen, als gedaan te markeren of naar de volgende te gaan. Wat je over een to-do zegt, komt in de chat ervan. Tijdens een pauze vertelt The Machine over nieuwe to-do's. Zeg ‘voeg een to-do toe om...’ om er een toe te voegen zonder je plek kwijt te raken.

Vraag naar een persoon, organisatie, project, meeting of belofte. The Machine zoekt het op en laat het zien. Hij kan ook to-do's afwijzen, hernoemen of opnieuw openen, ook to-do's onder **Gedaan / afgewezen**. Voor andere vragen geeft hij die door aan de chat van een nieuwe to-do en vertelt hij je het antwoord.

The Machine onthoudt eerdere gesprekken met jou. Vraag bijvoorbeeld ‘wat had ik besloten over de offsite?’ en hij vertelt het je, inclusief wanneer je dat zei. Alleen Praten in de zijbalk kan dit.

Je kunt ondertussen andere pagina's bekijken. De balk blijft onderaan staan en met **Praten** ga je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android gaat het op de achtergrond door. Op een iPhone stopt het zodra de app niet meer op het scherm staat.

## Vraag iets en verstuur het met een ja

Vraag bijvoorbeeld ‘schrijf een antwoord waarin je zegt dat donderdag goed uitkomt’. The Machine geeft je verzoek door aan de chat van de to-do, alsof je het zelf had getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat The Machine ermee bezig is en kunt ondertussen doorpraten. Zodra het antwoord klaar is, vertelt The Machine je het en waar hij het heeft gevonden.

Zeg dat je een concept wilt versturen. The Machine leest het hardop voor en noemt voor wie het is, alle Cc- en Bcc-ontvangers, het onderwerp, eventuele bestanden en de tekst. Daarna vraagt hij bijvoorbeeld: ‘Deze reactie per e-mail naar Sam versturen?’ Je kunt je telefoon in je zak laten. Zeg duidelijk ja, bijvoorbeeld ‘ja, verstuur maar’, en het concept wordt verstuurd.

- The Machine verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, een Cc- of Bcc-ontvanger, een bestand, een bedrag, een ‘niet’ of de bestemming van een link heeft weggelaten, wordt er niets verstuurd. Hij vertelt je wat hij heeft gemist. Als hij het twee keer mist, blijft het concept op het scherm staan. Als het concept verandert, leest hij het opnieuw voor en vraagt hij opnieuw om bevestiging.
- Een concept dat te lang is om hardop voor te lezen, met meer dan 4.000 tekens of meer dan 20 personen, blijft op het scherm staan. Een vraag waarop je niet binnen 3 minuten antwoordt, verloopt.
- Zonder een duidelijk ja wordt er niets verstuurd.
- Een concept dat je al hebt gezien of gehoord, wordt niet opnieuw voorgelezen. The Machine vraagt alleen bijvoorbeeld: ‘Versturen naar Pat?’.
- Zeg ‘verstuur alle klaargezette concepten’ en The Machine noemt iedereen in één vraag. Met één ja verstuurt hij ze allemaal.
- Na je ja toont Praten **Ongedaan maken** met een aftelling. Tik erop of zeg ‘ongedaan maken’ of ‘wacht’.
- Na het versturen zegt Praten ‘Verstuurd’. Bij de to-do zie je **Verstuurd naar** die persoon en het tijdstip. Als het versturen niet is gelukt, vertelt Praten waarom. Vraag op elk moment ‘is het verstuurd?’: The Machine controleert het en doet geen aannames.

Je kunt ook op **Goedkeuren** tikken.

Zeg ‘doe het’ om The Machine aan de to-do te laten werken, net als met **Doe het**. Zeg ‘meld een bug’ om een bugrapport te versturen, net als met **Een bug melden** bij Help.

## Een stem kiezen

Kies onder **Instellingen** en **Algemeen**, bij **Spraakinvoer**, een **Stem**. Tik op afspelen om de stem te horen. **Cedar** is de standaardstem. De Cove-stem van ChatGPT is niet beschikbaar.

## Een verslag in de chat

Alles wat wordt gezegd, komt in de chat van de to-do onder een regel met **Live gepraat**, zodat je het later kunt teruglezen.

## Wat je nodig hebt

Voor Live praten wordt de stem van OpenAI gebruikt. Je Machine heeft daarom een van deze dingen nodig:

- Een login voor ChatGPT: inbegrepen bij abonnementen waarin deze functie beschikbaar is.
- Een OpenAI API-sleutel: OpenAI rekent kosten per minuut. Dat wordt aangegeven in de balk. Als je beide hebt, gebruikt je Machine de sleutel.

Onder **Instellingen**, **Algemeen** en **Spraakinvoer** zie je of Live praten klaar is. Zonder OpenAI wordt de golf niet getoond. Je audio gaat vanuit je browser rechtstreeks naar OpenAI.

## Problemen oplossen

- **De microfoon is geblokkeerd**: geef deze site toegang tot je microfoon in de instellingen van je browser.
- **De microfoon staat uit voor The Machine**: zet hem aan in de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kon niet worden gestart**: een andere app gebruikt hem misschien. Sluit die app en probeer het opnieuw.
- **Live praten kon niet worden gestart**: controleer je login voor ChatGPT of je OpenAI-sleutel en probeer het opnieuw.
- **Het duurde te lang voordat Praten startte** of de AI op je Machine **antwoordt niet**: probeer het over een minuut opnieuw.
- **Live praten heeft de verbinding verloren**: begin opnieuw. Wat er is gezegd, blijft in de chat staan.
- The Machine zegt dat hij je niet kan verstaan: controleer je microfoon of typ in de chat.
