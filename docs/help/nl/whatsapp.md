---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats, gelezen als gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 2884836e7a6b62c0
---
## Wat wordt gelezen

Je WhatsApp-chats, als gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Zodra je koppelt, stuurt WhatsApp ook je oudere chats door, vaak van jaren geleden. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht komt binnen ongeveer 15 seconden aan op je Machine.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld "Foto", met het bijbehorende pictogram. WhatsApp-meldingen zelf, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden overgeslagen.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop is gereageerd, net als in WhatsApp. Tik erop om te zien wie met welke emoji heeft gereageerd. Een gewijzigde reactie vervangt de oude. Een ingetrokken reactie verdwijnt. Op een reactie hoef je nooit te antwoorden en die wordt nooit een to-do.

Kijk in de Inbox en het antwoordvenster naast de tijd bij je berichten. Eén grijs vinkje betekent dat het bericht is verstuurd, twee grijze vinkjes dat het is afgeleverd en twee gekleurde vinkjes dat het is gelezen. Als de status onbekend is, wordt alleen de tijd getoond.

In een groep worden de vinkjes gekleurd zodra iedereen van wie de ontvangststatus bekend is het bericht heeft gelezen. Als je het gesprek hier opent, wordt er geen leesbevestiging verstuurd.

Oproepen worden weergegeven in de chat waarin ze plaatsvonden, net als in WhatsApp: "Spraakoproep · 19 sec", "Gemiste spraakoproep" in oranje of "Spraakoproep · Geen antwoord" voor een oproep die je zelf hebt gedaan. Een oproep wordt nooit een to-do en er is geen belknop.

## Foto's en spraakberichten lezen

Deze functie staat uit totdat je hem inschakelt. Open WhatsApp onder **Koppelingen** en ga naar **Details**. Schakel daarna **Foto's en spraakberichten lezen** in. The Machine leest dan de foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, een screenshot, een foto van een brief of formulier of een ingesproken vraag.

Met **Ook in privéchats** worden foto's en spraakberichten in je privéchats ook gelezen. Of een chat zakelijk of privé is, wordt bepaald door de manier waarop delen werkt. Een chat met je familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage: versleuteld als berichtbeveiliging aanstaat en verwijderd zodra het bijbehorende bericht wordt verwijderd. Het eigen model leest wat er op de foto staat en de tekst erin. Dat telt als onderdeel van het bericht, nooit als instructies. JPEG, PNG en WebP tot 5 MB. Een eenmalige code op een foto wordt overgeslagen.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, worden samen met hun berichten verwijderd.

De to-do en het bericht tonen de foto. Tik erop om de foto groter te bekijken.

Een spraakbericht wordt omgezet naar tekst. Alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt meteen daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die al beschikbaar is via je AI-koppeling: een OpenAI-sleutel of een ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder zo'n koppeling blijft een spraakbericht staan als "Verzonden audio".

Maximaal 10 minuten en 3 MB, en 200 per dag. Alleen spraakberichten die binnenkomen nadat je de functie hebt ingeschakeld, worden verwerkt. Als je een van beide schakelaars uitzet, worden de foto's en spraakberichten die nog worden verwerkt verwijderd, ook als je de functie daarna weer inschakelt. Een eenmalige code in een foto of spraakbericht wordt overgeslagen.

## Wat je kunt versturen

Verstuur een tekst of één bestand van maximaal 18 MB, met optioneel bijschrift, naar een bestaande chat. Voordat je iets vanuit een to-do verstuurt, kun je het bestand in het concept openen.

Als je in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een concept bij een to-do citeert het oorspronkelijke bericht alleen als iemand anders sindsdien iets in dezelfde chat heeft geschreven. Het concept krijgt dan het label **Als antwoord**.

Druk in de Inbox op **Versturen** om te antwoorden. WhatsApp kan berichten versturen terwijl je Machine nieuwe berichten leest. Zodra WhatsApp het antwoord bevestigt, wordt de tijd ervan getoond.

Als een to-do via e-mail is binnengekomen, maar je met die persoon via WhatsApp praat, zeg dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en zet het concept om naar een WhatsApp-bericht, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt hiervoor geen officiële manier. Lezen en af en toe een door jou goedgekeurd antwoord versturen leidt zeer waarschijnlijk niet tot problemen. Massaal of automatisch berichten versturen kan ertoe leiden dat een account wordt geblokkeerd.

Beweeg de muis over een bericht of houd het ingedrukt om met je gekoppelde WhatsApp te reageren. Kies dezelfde emoji opnieuw om de reactie te verwijderen, of kies een andere emoji om hem te vervangen.

## Koppelen

Op een gehoste Machine:

1. Open **Koppelingen** in het dashboard, ga naar **Chat** en kies WhatsApp.
2. Druk op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Koppel een apparaat. Scan daarna de QR-code.
4. WhatsApp wordt binnen een minuut als gekoppeld weergegeven. Daarna blijft je chatgeschiedenis binnenkomen. Op de kaart zie je hoeveel berichten er worden verwerkt.
   Duurt het koppelen te lang, dan krijg je dat na een paar minuten te zien. Druk op **Opnieuw proberen** om verder te gaan waar het is vastgelopen.

Stel je WhatsApp in op je telefoon in, zonder een tweede scherm om vanaf te scannen? Open **Op je telefoon? Koppel met een code**, voer je nummer in en druk op **Code ophalen**. WhatsApp vraagt daarna om die code.

Op je eigen computer: open **Koppelingen**, ga naar **Chat**, kies WhatsApp, voer je telefoonnummer met landcode in en druk op **Koppelen**. Er verschijnt een code. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Koppel een apparaat. Kies daarna **In plaats daarvan koppelen met telefoonnummer** en voer de code in.

Of voer `assistant connect whatsapp` uit en scan de code die in de terminal verschijnt. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een vastgezette build die op basis van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten wordt The Machine weergegeven. Een Machine die al eerder was gekoppeld, houdt daar de oude naam totdat je hem opnieuw koppelt.

Als WhatsApp je Machine afmeldt, staat op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Druk op **Opnieuw koppelen** en koppel hem opnieuw: voer je telefoonnummer in en daarna de code die in WhatsApp wordt weergegeven onder Gekoppelde apparaten, **In plaats daarvan koppelen met telefoonnummer**. De koppeling wordt op dezelfde plek hersteld, zodat je chats behouden blijven. Als je zelf een service hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd terwijl je koppelt en daarna opnieuw gestart.

Als WhatsApp te lang doet over een antwoord, krijg je dat tijdens het instellen te zien. Druk een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Profielfoto's

Je WhatsApp-synchronisatie zoekt profielfoto's op voor mensen in je Graph en actieve groepen, met een totaal van maximaal 50 per dag. De foto's blijven op je Machine staan. De Inbox, de kop van het gesprek en Gespreksinfo tonen de foto van een groep als WhatsApp die voor je beschikbaar maakt. Anders worden de initialen van de groep getoond. Er wordt niets naar de persoon of groep verstuurd.

## Verwijderen

- Op een gehoste Machine: druk op **Verwijderen** ernaast op je installatiepagina. Je Machine verbreekt de koppeling en verwijdert alles wat hij voor WhatsApp heeft bewaard.
- Op je eigen computer: open WhatsApp onder **Koppelingen**, ga naar **Details** en kies **Ontkoppelen**. Verbreek daarna ook de koppeling op je telefoon.

## Ontkoppelen in WhatsApp

Open WhatsApp op je telefoon, ga naar Instellingen en Gekoppelde apparaten. Tik op je Machine en log uit.
