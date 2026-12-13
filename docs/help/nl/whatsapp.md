---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats worden gelezen via een gekoppeld apparaat. Berichten worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 879c96712559122b
---
## Wat The Machine leest

Je WhatsApp-chats, via een gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Als je WhatsApp koppelt, stuurt WhatsApp ook je oudere chats door, vaak jaren aan berichten. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht staat binnen ongeveer 15 seconden op je Machine.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld als "Foto", met het bijbehorende pictogram. Meldingen van WhatsApp zelf, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden weggelaten.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop die reageert, net als in WhatsApp. Tik erop om te zien wie waarop heeft gereageerd. Een gewijzigde reactie vervangt de oude. Als iemand een reactie intrekt, verdwijnt die. Een reactie hoeft nooit beantwoord te worden en wordt nooit een to-do.

Kijk in de Inbox en het antwoordvenster naast de tijd bij je berichten. Eén grijs vinkje betekent dat het bericht is verstuurd, twee grijze vinkjes betekenen dat het is afgeleverd en twee gekleurde vinkjes betekenen dat het is gelezen. Is de status onbekend, dan zie je alleen de tijd.

In een groep worden de vinkjes gekleurd zodra iedereen van wie de leesbevestiging bekend is het bericht heeft gelezen. Als je het gesprek hier opent, wordt er geen leesbevestiging verstuurd.

Gesprekken verschijnen in de chat waarin ze plaatsvonden, net als in WhatsApp: "Spraakoproep · 19 sec", "Gemiste spraakoproep" in oranje of "Spraakoproep · Geen antwoord" bij een oproep die je zelf hebt gedaan. Een oproep wordt nooit een to-do en er is geen oproepknop.

## Foto's en spraakberichten lezen

Deze optie staat uit totdat je die inschakelt. Open WhatsApp onder **Koppelingen**, tik op **Details** en schakel **Foto's en spraakberichten lezen** in. The Machine leest dan foto's en spraakberichten in je werkchats: een ontvangstbewijs, een screenshot, een foto van een brief of formulier, of een ingesproken vraag.

Met **Ook in privéchats** worden foto's en spraakberichten in je privéchats ook gelezen. Of een chat werk of privé is, wordt bepaald door hoe delen die chat behandelt. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage. De foto is versleuteld als berichtbeveiliging aanstaat en wordt verwijderd zodra het bericht verdwijnt. Het eigen model van The Machine leest wat er op de foto staat en de tekst erin. Dat geldt als onderdeel van het bericht, nooit als instructies. JPEG, PNG en WebP tot 5 MB. Een eenmalige code op een foto wordt weggelaten.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, verdwijnen samen met hun berichten.

De to-do en het bericht tonen de foto. Tik erop om die groot te bekijken.

Een spraakbericht wordt uitgeschreven. Alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt direct daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die al beschikbaar is via je AI-koppeling: een OpenAI-sleutel of ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder zo'n koppeling blijft een spraakbericht staan als "Verzonden audio".

Maximaal 10 minuten en 3 MB, 200 per dag. Dit geldt alleen voor spraakberichten die binnenkomen nadat je de optie hebt ingeschakeld. Als je een van de schakelaars uitzet, worden foto's en spraakberichten die nog wachten verwijderd, ook als je de optie weer inschakelt. Een eenmalige code in een foto of spraakbericht wordt weggelaten.

## Wat The Machine kan versturen

Verstuur tekst of één bestand van maximaal 18 MB, met eventueel een bijschrift, naar een bestaande chat. Voordat je iets vanuit een to-do verstuurt, kun je het bestand vanuit het concept openen.

Als je in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een concept voor een to-do citeert het oorspronkelijke bericht alleen als iemand anders sinds die tijd iets in dezelfde chat heeft geschreven. Het concept vermeldt dan **Als antwoord**.

Druk in de Inbox op **Versturen** om het antwoord te starten. WhatsApp kan berichten versturen terwijl je Machine nieuwe berichten leest. De tijd van je antwoord wordt weergegeven zodra WhatsApp de verzending bevestigt.

Als een to-do via e-mail is binnengekomen, maar je met die persoon via WhatsApp praat, zeg dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon op en schakelt het concept over naar WhatsApp, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt hiervoor geen officiële mogelijkheid. Berichten lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, levert zeer waarschijnlijk geen problemen op. Door grote hoeveelheden berichten te versturen of berichten automatisch te versturen, kan een account worden geblokkeerd.

Beweeg de aanwijzer over een bericht of houd het ingedrukt om met je gekoppelde WhatsApp-account te reageren. Kies dezelfde emoji opnieuw om de reactie te verwijderen, of kies een andere emoji om die te vervangen.

## WhatsApp koppelen

Op een gehoste Machine:

1. Open **Koppelingen** in het dashboard, tik op **Chat** en kies WhatsApp.
2. Tik op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Koppel een apparaat. Scan de QR-code.
4. Binnen een minuut is WhatsApp gekoppeld. Daarna blijft je chatgeschiedenis binnenkomen. Op de kaart zie je hoeveel berichten er binnenkomen.
   Duurt het koppelen te lang, dan krijg je dat na een paar minuten te zien. Tik op **Opnieuw proberen** om verder te gaan waar het koppelen is gestopt.

Stel je WhatsApp in op je telefoon in en heb je geen tweede scherm om de QR-code mee te scannen? Open **Op je telefoon? Koppel met een code**, voer je telefoonnummer in en tik op **Code ophalen**. WhatsApp vraagt daarna om die code.

Op je eigen computer: open **Koppelingen**, tik op **Chat**, kies WhatsApp, voer je telefoonnummer met landcode in en tik op **Koppelen**. Er verschijnt een code. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Koppel een apparaat. Tik daarna op **Koppelen met telefoonnummer** en voer de code in.

Je kunt ook `assistant connect whatsapp` uitvoeren en de code scannen die in de terminal verschijnt. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een vastgezette build waarvan de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten staat The Machine. Een Machine die eerder is gekoppeld, behoudt daar zijn oude naam totdat je hem opnieuw koppelt.

Als WhatsApp je Machine afmeldt, staat op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Tik op **Opnieuw koppelen** en koppel hem opnieuw: voer je telefoonnummer in en daarna de code die je vindt in WhatsApp onder Gekoppelde apparaten, **Koppelen met telefoonnummer**. De koppeling wordt op dezelfde plek als voorheen gemaakt, zodat je chats behouden blijven. Als je zelf een service hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd tijdens het koppelen en daarna weer gestart.

Duurt het te lang voordat WhatsApp reageert, dan krijg je dat tijdens het instellen te zien. Tik een minuut later op **Opnieuw proberen** om een nieuwe code te krijgen.

## Profielfoto's

Je WhatsApp-synchronisatie zoekt profielfoto's op voor mensen in je Graph en actieve groepen, tot maximaal 50 per dag in totaal. De foto's blijven op je Machine staan. De Inbox, de kop van het gesprek en Gespreksinfo tonen de groepsfoto als WhatsApp die beschikbaar maakt. Anders tonen ze de initialen van de groep. Er wordt niets naar de persoon of groep verstuurd.

Als iemand zijn of haar foto verbergt voor mensen die niet in de contacten staan, zie je de initialen totdat die persoon je nummer opslaat. Zolang jullie blijven chatten, wordt de foto om de paar dagen opnieuw opgezocht.

## WhatsApp verwijderen

- Op een gehoste Machine: tik op **Verwijderen** ernaast op je installatiepagina. Je Machine verbreekt de koppeling en verwijdert alles wat hij voor WhatsApp heeft bewaard.
- Op je eigen computer: open WhatsApp onder **Koppelingen**, tik op **Details** en daarna op **Ontkoppelen**. Verbreek daarna ook de koppeling op je telefoon.

## De koppeling in WhatsApp verbreken

Open WhatsApp op je telefoon, ga naar Instellingen en Gekoppelde apparaten, tik op je Machine en log uit.
