---
title: Live praten
area: cards
summary: Een gesproken gesprek met The Machine over een to-do, met de stem van OpenAI. Dit werkt in de chat van de to-do. Een concept wordt pas verstuurd nadat je het hebt goedgekeurd.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 8338f471c129780a
---
## Een gesprek starten

Tik in de chat van een to-do op de golf naast de microfoon. Geef toestemming voor de microfoon als daarom wordt gevraagd. Praat zodra de balk **Live** aangeeft, net als tijdens een telefoongesprek. The Machine antwoordt hardop. Praat erdoorheen om hem te onderbreken.

The Machine kent deze to-do: de berichten, het concept en de chat. Hij kan ook je andere to-do's opzoeken. Zeg bijvoorbeeld ‘markeer dit als gedaan’, ‘snooze dit tot morgen om 9 uur’ of ‘niet nodig’. Dan voert hij het uit. Zeg meteen daarna ‘nee, niet dat’ om het ongedaan te maken. Tijden volgen de tijdzone van je [Werkuren](work-hours.md).

The Machine luistert in de taal van de app en de talen die je browser vermeldt. Op een gehoste Machine met de nieuwere stem spreekt hij één taal: de taal die is ingesteld voor Spraakinvoer, of anders die van de app. Vraag om een andere taal en hij schakelt over. Op hoesten, lawaai en andere talen reageert hij niet. Die komen ook niet in het transcript.

In de balk staan **Dempen** en **Beëindigen**. Zeg gedag en het gesprek eindigt vanzelf. Een gesprek duurt maximaal 10 minuten. In de laatste minuut zie je een aftelling. Start opnieuw om verder te gaan.

## Praten over al je to-do's

Tik op **Praten** in de zijbalk (op een telefoon staat dit in het menu). The Machine vertelt hoeveel to-do's er klaarstaan en behandelt de to-do's onder **Voor jou** één voor één, in de volgorde van je lijst. Hij laat weten wanneer een to-do met de status **Aan het voorbereiden…** klaar is.

Praten heeft een eigen pagina. De to-do waar hij mee bezig is, staat bovenaan, samen met het concept en **Chat openen**. Terwijl je Machine aan die to-do werkt, staat de robot onderaan. Daaronder zie je wat hij doet, bijvoorbeeld ‘Het concept schrijven’.

Vraag hem een concept voor te lezen, te wijzigen, te snoozen, als gedaan te markeren of naar de volgende to-do te gaan. Wat je over een to-do zegt, komt in de chat ervan terecht. Tijdens een pauze noemt hij nieuwe to-do's. Zeg ‘voeg een to-do toe om...’ om er een toe te voegen zonder je plek te verliezen.

Bij het opruimen van spam of nieuwsbrieven noemt hij elke e-mail in een paar woorden en vraagt hij wat hij ermee moet doen. Antwoord zoals je tegen iemand zou antwoorden: ‘allemaal spam’, ‘bewaar de tweede’ of ‘overslaan’ om die te laten staan. Hij herhaalt je keuzes en slaat ze pas op nadat je duidelijk ja hebt gezegd, bijvoorbeeld met **Keuzes bewaren**. Tot dat moment verandert er niets.

Een stap die hij niet met je stem kan uitvoeren, zoals Behouden of Annuleren bij abonnementen, inloggen of een concept dat je moet kopiëren, noemt hij iets waarvoor je het scherm nodig hebt. Daarna gaat hij verder. Als gedaan markeren en snoozen werken wel.

Vraag naar een persoon, organisatie, project, meeting of belofte. The Machine zoekt het op en laat het zien. Hij kan het bericht ervoor en erna voorlezen, of berichten op een rij zetten met de afzender en het tijdstip. Hij kan ook to-do's afwijzen, hernoemen of opnieuw openen, ook to-do's onder **Gedaan / afgewezen**. Voor andere vragen stuurt hij die naar de chat van een nieuwe to-do en vertelt hij je het antwoord.

Hij onthoudt eerdere gesprekken met je. Vraag ‘wat had ik besloten over de offsite?’ en hij vertelt het je, inclusief wanneer je dat zei. Alleen Praten in de zijbalk kan dit.

Je kunt ondertussen andere pagina's bekijken. De balk blijft onderaan staan en met **Praten** ga je terug. Dit gesprek duurt maximaal 30 minuten. Op computers en Android gaat het op de achtergrond door. Op iPhone stopt het zodra de app niet meer op het scherm staat.

Als je de pagina herlaadt of sluit, eindigt Praten. Staat het gesprek nog open op een ander apparaat, kies dan **Daar stoppen en hier starten**.

## Op je horloge

Op een gekoppeld Wear OS-horloge start je de volledige versie van Praten in de zijbalk via **Praten** op het hoofdscherm, de tegel **Praten** of de assistentknop van het horloge (na de [directe antwoorden](wear-os.md#instant-answers)). Hij behandelt de to-do's onder **Voor jou** één voor één en kan concepten en eerdere gesprekken verwerken, dingen opzoeken, iets uitvoeren en een bug melden. Als je een to-do op het horloge opent, kun je ook **Praten** kiezen om alleen die to-do te bespreken.

De audio gaat via de microfoon en luidspreker van het horloge, of via verbonden Bluetooth-oordopjes als die er zijn. De livesessie draait in de gekoppelde telefoonapp. Als de telefoon niet is verbonden, meldt het horloge **Telefoon niet verbonden** en start het gesprek niet.

Praten op het horloge telt niet als een concept op het scherm bekijken. Open het op je telefoon of computer om het zelf te lezen.

Versturen werkt precies volgens dezelfde regels: concepten worden volledig voorgelezen, inclusief elke Cc, Bcc, het onderwerp, bestanden en tekst. Je moet duidelijk ja zeggen. **Ongedaan maken** telt af op het horlogescherm en via je stem. Concepten die te lang zijn, blijven op het scherm staan. Op het horloge zie je **Live**, de huidige to-do, **Dempen**, **Beëindigen** en de aftelling van de laatste minuut. Praten gaat door als het scherm uitstaat en eindigt als je gedag zegt. Bekijk de [Wear OS-app voor horloges](wear-os.md).

## Dingen vragen en versturen na een ja

Vraag bijvoorbeeld ‘schrijf een antwoord waarin je zegt dat donderdag goed uitkomt’. The Machine stuurt dit naar de chat van de to-do, alsof je het zelf had getypt. De chat volgt de gebruikelijke regels.

De chat kan ook dingen opzoeken, zoals de openingstijden van een winkel. Je ziet dat hij bezig is en kunt ondertussen blijven praten. Zodra het antwoord klaar is, vertelt The Machine je het antwoord en waar hij het heeft gevonden.

Zeg dat je een concept wilt versturen. The Machine leest het voor (de ontvangers, inclusief elke Cc en Bcc, het onderwerp, eventuele bestanden en de tekst) en vraagt bijvoorbeeld: ‘Deze reactie per e-mail naar Sam versturen?’ Je kunt je telefoon gewoon in je zak laten. Zeg duidelijk ja, bijvoorbeeld ‘ja, verstuur maar’, en het concept wordt verstuurd.

- The Machine verstuurt precies het concept dat hij heeft voorgelezen. Als hij een persoon, Cc of Bcc, bestand, bedrag, ‘niet’ of de bestemming van een link heeft overgeslagen, wordt er niets verstuurd. Hij vertelt je wat hij heeft gemist. Gebeurt dat twee keer, dan blijft het concept op het scherm staan. Als het concept verandert, leest hij het opnieuw voor en vraagt hij opnieuw om toestemming.
- Een concept dat te lang is om hardop voor te lezen (meer dan 4,000 tekens of meer dan 20 personen), blijft op het scherm staan. Een vraag die je niet binnen 3 minuten beantwoordt, verloopt.
- Zonder duidelijk ja wordt er niets verstuurd.
- Een concept dat je al hebt gezien of gehoord, wordt niet opnieuw voorgelezen. The Machine vraagt alleen bijvoorbeeld: ‘Versturen naar Pat?’
- Dit werkt ook voor andere stappen van een to-do, zoals afspraken toevoegen, mensen uitnodigen of een Linear-issue wijzigen. Praten vertelt wat er gaat gebeuren. Met één keer ja kun je meerdere acties goedkeuren.
- Vraag ‘wat heb ik verstuurd?’ om het verstuurde bericht te laten voorlezen.
- Voor sommige dingen heb je nog steeds het scherm nodig, zoals inloggen, een formulier indienen of iets overdragen aan een teamgenoot. Praten vertelt dit vooraf. De knop staat op de kaart.
- Zeg ‘verstuur alle klaargezette’ en The Machine noemt iedereen in één vraag. Met één keer ja verstuurt hij ze allemaal.
- Na je akkoord toont Praten **Ongedaan maken** met een aftelling. Tik erop of zeg ‘ongedaan maken’ of ‘wacht’.
- Na het versturen zegt Praten ‘Verstuurd.’ De to-do toont **Verstuurd naar** die persoon en het tijdstip. Als het versturen niet is gelukt, vertelt Praten waarom. Vraag op elk moment ‘is het verstuurd?’: The Machine controleert het en raadt niet.

Je kunt ook op **Goedkeuren** tikken.

Zeg ‘doe het’ om The Machine aan de to-do te laten beginnen, net als met **Doe het**. Zeg ‘meld een bug’ om een bugrapport te versturen, net als met **Een bug melden** in Help.

## Een stem kiezen

Kies onder **Instellingen**, **Algemeen** en **Spraakinvoer** een **Stem**. Tik op afspelen om hem te horen. Standaard is dit **Cedar**. De stem Cove van ChatGPT is niet beschikbaar.

## Een verslag in de chat

Alles wat je zegt, komt in de chat van de to-do te staan, onder de regel **Live gepraat**, zodat je het later kunt teruglezen.

**Oefenen met je stem** bij een meetingbriefing (een vroege preview die standaard uitstaat) is de uitzondering. Je oefent met een nagebootste gesprekspartner. Er wordt niets bewaard en er kan niets worden opgezocht of verstuurd ([Agenda](calendar.md)).

## Wat je nodig hebt

Voor live praten wordt de stem van OpenAI gebruikt. Je Machine heeft daarom een van deze dingen nodig:

- Een login bij ChatGPT: inbegrepen bij abonnementen waarbij dit beschikbaar is.
- Een OpenAI API-sleutel: OpenAI rekent per minuut en de balk vermeldt dat. Als je beide hebt, gebruikt je Machine de sleutel.

Onder **Instellingen**, **Algemeen** en **Spraakinvoer** zie je of Praten klaar is voor gebruik. Zonder OpenAI verschijnt de golf niet. Na een herstart of een nieuwe login kan het een minuut of twee duren voordat die terugkomt. Je audio gaat rechtstreeks vanuit je browser naar OpenAI.

## Als het niet werkt

- **De microfoon is geblokkeerd**: geef deze site toestemming voor de microfoon in de instellingen van je browser.
- **De microfoon staat uit voor The Machine**: zet hem in de desktopapp aan via de instellingen van je computer. Op een Mac: Systeeminstellingen, Privacy en beveiliging, Microfoon.
- **De microfoon kon niet worden gestart**: misschien gebruikt een andere app hem. Sluit die app en probeer het opnieuw.
- **Praten kon niet worden gestart**: controleer je login bij ChatGPT of je OpenAI-sleutel en probeer het opnieuw.
- **Het duurde te lang om Praten te starten** of de AI op je Machine **antwoordt niet**: probeer het over een minuut opnieuw.
- **Praten heeft de verbinding verloren**: start opnieuw. Wat je hebt gezegd, blijft in de chat staan.
- The Machine zegt dat hij je niet kan verstaan: controleer je microfoon of typ in de chat.
