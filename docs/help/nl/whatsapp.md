---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats, gelezen als gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 666d8f17b34cd80f
---
## Wat wordt gelezen

Je WhatsApp-chats worden gelezen als gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Zodra je WhatsApp koppelt, stuurt WhatsApp ook je oudere chats door, vaak van jaren geleden. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht komt binnen ongeveer 15 seconden op je Machine aan.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld ‘Foto’, met het bijbehorende pictogram. WhatsApp-meldingen, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden overgeslagen.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop je reageert, net als in WhatsApp. Tik erop om te zien wie waarop heeft gereageerd. Een gewijzigde reactie vervangt de oude en een ingetrokken reactie verdwijnt. Een reactie hoeft nooit te worden beantwoord en wordt nooit een to-do.

Kijk in het Postvak IN en het antwoordvenster naast de tijd bij je berichten. Eén grijs vinkje betekent dat het bericht is verstuurd, twee grijze vinkjes betekenen dat het is afgeleverd en twee blauwe vinkjes betekenen dat het is gelezen. Als de status onbekend is, wordt alleen de tijd weergegeven.

In een groep worden de vinkjes blauw zodra iedereen van wie de ontvangststatus bekend is het bericht heeft gelezen. Als je het gesprek hier opent, wordt er geen leesbevestiging verstuurd.

Oproepen worden weergegeven in de chat waarin ze plaatsvonden, net als in WhatsApp: ‘Spraakoproep · 19 sec’, ‘Gemiste spraakoproep’ in oranje of ‘Spraakoproep · Geen antwoord’ voor een oproep die je zelf hebt gedaan. Een oproep wordt nooit een to-do en er is geen belknop.

## Foto's en spraakberichten lezen

Deze optie staat uit totdat je die inschakelt. Open WhatsApp onder **Koppelingen** en daarna **Details**. Schakel **Foto's en spraakberichten lezen** in. The Machine leest dan de foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, een screenshot, een foto van een brief of formulier of een ingesproken vraag.

Met **Ook in privéchats** worden ook foto's en spraakberichten in je privéchats gelezen. Of een chat werk of privé is, wordt bepaald door de instellingen voor delen. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage. De foto is versleuteld als de berichtbeveiliging aanstaat en wordt verwijderd wanneer het bericht verdwijnt. Het eigen model van The Machine leest wat er op de foto staat en de tekst erop. Dat telt als onderdeel van het bericht, nooit als instructies. JPEG, PNG en WebP tot 5 MB worden ondersteund. Een eenmalige code op een foto wordt overgeslagen.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, verdwijnen samen met hun berichten.

De to-do en het bericht tonen de foto. Tik erop om de foto groter te bekijken.

Een spraakbericht wordt uitgeschreven. Alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt meteen daarna verwijderd. Hiervoor gebruikt The Machine de spraak-naar-tekstfunctie die al beschikbaar is via je AI-koppeling: een OpenAI-sleutel of een ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder zo'n koppeling blijft een spraakbericht staan als ‘Verstuurde audio’.

Spraakberichten mogen maximaal 10 minuten en 3 MB groot zijn, met een limiet van 200 per dag. Alleen spraakberichten die binnenkomen nadat je deze optie hebt ingeschakeld, worden verwerkt. Als je een van de schakelaars uitzet, worden foto's en spraakberichten die nog wachten overgeslagen, ook als je de optie daarna weer inschakelt. Een eenmalige code erin wordt overgeslagen.

## Wat je kunt versturen

Verstuur een tekst of één bestand van maximaal 18 MB, eventueel met een bijschrift, in een bestaande chat. Voordat je iets vanuit een to-do verstuurt, kun je het bestand vanuit het concept openen.

Als je in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een concept van een to-do bevat alleen een citaat van het oorspronkelijke bericht als iemand anders sindsdien iets in dezelfde chat heeft geschreven. Het concept vermeldt dan **Als antwoord**.

Druk in het Postvak IN op **Versturen** om te antwoorden. WhatsApp kan berichten versturen terwijl je Machine nieuwe berichten leest. Zodra WhatsApp het antwoord bevestigt, wordt de tijd ervan weergegeven.

Als een to-do via e-mail is binnengekomen, maar je die persoon via WhatsApp spreekt, zeg dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en schakelt het concept over naar WhatsApp, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt hiervoor geen officiële manier. Lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, levert zeer waarschijnlijk geen problemen op. Door massaal of automatisch berichten te versturen, kan een account worden geblokkeerd.

## Koppelen

Op een gehoste Machine:

1. Open **Koppelingen** in het dashboard, kies **Chat** en selecteer WhatsApp.
2. Druk op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, Een apparaat koppelen en scan de QR-code.
4. WhatsApp wordt binnen een minuut als gekoppeld weergegeven. Daarna blijft je chatgeschiedenis binnenkomen. Op de kaart zie je hoeveel berichten er worden verwerkt.
   Duurt het koppelen te lang, dan krijg je dat na een paar minuten te zien. Druk op **Opnieuw proberen** om verder te gaan waar het proces is gestopt.

Stel je WhatsApp in op je telefoon in, maar heb je geen tweede scherm om de QR-code te scannen? Open **Op je telefoon? Koppel met een code**, voer je telefoonnummer in en druk op **Code ophalen**. WhatsApp vraagt daarna om die code.

Op je eigen computer: open **Koppelingen**, kies **Chat**, selecteer WhatsApp, voer je telefoonnummer met landcode in en druk op **Koppelen**. Er verschijnt een code. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, Een apparaat koppelen en daarna **Koppelen met telefoonnummer**. Voer de code in.

Je kunt ook `assistant connect whatsapp` uitvoeren en de code scannen die in de terminal verschijnt. De eerste keer biedt het programma aan om de WhatsApp-connector te installeren, een vastgezette build die aan de hand van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten wordt The Machine weergegeven. Een eerder gekoppelde Machine behoudt daar zijn oude naam totdat je hem opnieuw koppelt.

Als WhatsApp je Machine afmeldt, staat op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Druk op **Opnieuw koppelen** en koppel WhatsApp opnieuw: voer je telefoonnummer in en daarna de code die wordt weergegeven in WhatsApp onder Gekoppelde apparaten, **Koppelen met telefoonnummer**. WhatsApp wordt op dezelfde plek gekoppeld als eerst, zodat je chats behouden blijven. Als je zelf een service hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd tijdens het koppelen en daarna weer gestart.

Als WhatsApp niet snel genoeg reageert, wordt dat tijdens het instellen aangegeven. Druk een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Afbeeldingen

Je WhatsApp-synchronisatie zoekt afbeeldingen op voor mensen in je Graph en actieve groepen, maximaal 50 per dag in totaal. Afbeeldingen blijven op je Machine staan. In het Postvak IN, de gesprekskop en de gespreksinformatie wordt de afbeelding van een groep getoond als WhatsApp die voor je beschikbaar maakt. Anders worden de initialen van de groep getoond. Er wordt niets naar de persoon of groep verstuurd.

## Verwijderen

- Op een gehoste Machine: druk op **Verwijderen** ernaast op je installatiepagina. Je Machine verbreekt de koppeling en verwijdert de gegevens die voor WhatsApp zijn bewaard.
- Op je eigen computer: open WhatsApp onder **Koppelingen**, kies **Details** en daarna **Ontkoppelen**. Verbreek daarna ook de koppeling op je telefoon.

## Ontkoppelen in WhatsApp

Open WhatsApp op je telefoon, ga naar Instellingen en Gekoppelde apparaten, tik op je Machine en meld je af.
