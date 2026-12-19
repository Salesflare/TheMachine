---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats, gelezen als gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze goedkeurt.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: a9979fb740bab47f
---
## Wat het leest

Je WhatsApp-chats, als gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Als je WhatsApp koppelt, stuurt het ook je oudere chats door, vaak van jaren terug. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht komt binnen ongeveer 15 seconden aan op je Machine.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld 'Foto', met het bijbehorende pictogram. WhatsApp-meldingen, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden weggelaten.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop is gereageerd, net als in WhatsApp. Tik erop om te zien wie met welke emoji heeft gereageerd. Als iemand een reactie wijzigt, vervangt die de vorige. Een ingetrokken reactie verdwijnt. Een reactie vraagt nooit om een antwoord en wordt nooit een to-do.

Kijk in het Postvak IN en het antwoordvenster naast de tijd bij je berichten. Eén grijs vinkje betekent dat het bericht is verstuurd, twee grijze vinkjes betekenen dat het is afgeleverd en twee gemarkeerde vinkjes betekenen dat het is gelezen. Als de status onbekend is, wordt alleen de tijd weergegeven.

Als iemand in een groep wordt getagd, wordt in het bericht '@' met diens naam weergegeven, net als in WhatsApp. Als The Machine die persoon kent, linkt de naam naar diens pagina. Als er geen naam is opgeslagen, wordt het telefoonnummer weergegeven.

In een groep worden de vinkjes gemarkeerd zodra iedereen van wie de leesbevestiging bekend is het bericht heeft gelezen. Als je het gesprek hier opent, wordt er geen leesbevestiging verstuurd.

Oproepen worden weergegeven in de chat waarin ze plaatsvonden, net als in WhatsApp: 'Spraakoproep · 19 sec', 'Gemiste spraakoproep' in oranje of 'Spraakoproep · Geen antwoord' voor een oproep die je zelf hebt gedaan. Een oproep wordt nooit een to-do en er is geen belknop.

## Foto's en spraakberichten lezen

Deze functie staat uit totdat je die inschakelt. Open **Koppelingen**, kies WhatsApp en open **Details**. Schakel **Foto's en spraakberichten lezen** in. The Machine leest dan foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, een schermafbeelding, een foto van een brief of formulier, of een gesproken vraag.

Met **Ook in privéchats** worden ook foto's en spraakberichten in je privéchats gelezen. Of een chat werk of privé is, wordt bepaald door hoe delen die chat behandelt. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage: versleuteld als berichtbeveiliging is ingeschakeld en verwijderd zodra het bijbehorende bericht verdwijnt. Het eigen model leest wat er op de foto staat en welke tekst erop staat. Dat wordt gezien als onderdeel van het bericht, nooit als instructies. JPEG, PNG en WebP tot 5 MB. Een eenmalige code op een foto wordt weggelaten.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al gelezen zijn, verdwijnen samen met hun berichten.

De to-do en het bericht tonen de foto. Tik erop om die groter te bekijken.

Een spraakbericht wordt uitgeschreven. Alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt meteen daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die al beschikbaar is via je AI-koppeling: een OpenAI-sleutel, een ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder zo'n koppeling blijft een spraakbericht 'Verzonden audio'.

Spraakberichten mogen maximaal 10 minuten en 3 MB groot zijn. Er worden er maximaal 200 per dag verwerkt, en alleen spraakberichten die binnenkomen nadat je deze functie hebt ingeschakeld. Als je een van de schakelaars uitzet, worden foto's en spraakberichten die nog worden verwerkt verwijderd, ook als je de functie weer inschakelt. Een eenmalige code in een spraakbericht wordt weggelaten.

## Wat het kan versturen

Verstuur een tekst of één bestand van maximaal 18 MB, eventueel met een bijschrift, naar een bestaande chat. Voordat je iets vanuit een to-do verstuurt, kun je het bestand vanuit het concept openen.

Als je in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een concept van een to-do citeert het oorspronkelijke bericht alleen als iemand anders sindsdien iets in dezelfde chat heeft geschreven. Het concept vermeldt dan **Als antwoord**.

Druk in het Postvak IN op **Versturen** om het antwoord te beginnen. WhatsApp kan het bericht versturen terwijl je Machine nieuwe berichten leest. De tijd wordt bij het antwoord weergegeven zodra WhatsApp de verzending bevestigt.

Typ **@** en kies iemand uit de lijst met groepsleden om diegene in een groep te taggen. Je kunt ook verder typen om de lijst te verfijnen. Gebruik de pijltjestoetsen en Enter of Tab, of tik op een naam. De naam wordt gemarkeerd in je bericht. Met Backspace verwijder je de hele tag. Zodra je het bericht verstuurt, krijgt diegene een echte tag, net als bij een bericht vanaf je telefoon. Een concept dat The Machine schrijft, tagt groepsleden op dezelfde manier.

De lijst toont de groepsleden die WhatsApp op je Machine weergeeft. Als twee leden dezelfde naam hebben, wordt geen van beide weergegeven. Een tag in het bijschrift van een bestand wordt als gewone tekst verstuurd.

Als een to-do via e-mail binnenkomt, maar je die persoon via WhatsApp spreekt, zeg dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en schakelt het concept over naar WhatsApp, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt hiervoor geen officiële manier. Berichten lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, levert zeer waarschijnlijk geen problemen op. Massaal of automatisch versturen kan ertoe leiden dat een account wordt geblokkeerd.

Beweeg de aanwijzer over een bericht of houd het ingedrukt om met je gekoppelde WhatsApp te reageren. Kies dezelfde emoji opnieuw om de reactie te verwijderen, of kies een andere emoji om die te vervangen.

## Koppelen

Op een gehoste Machine:

1. Open in het dashboard **Koppelingen**, kies **Chat** en selecteer WhatsApp.
2. Druk op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Apparaat koppelen. Scan daarna de QR-code.
4. Binnen een minuut wordt WhatsApp als gekoppeld weergegeven. Daarna blijft je chatgeschiedenis binnenkomen. Op de bijbehorende kaart wordt bijgehouden hoeveel berichten binnenkomen.
   Duurt het koppelen te lang, dan krijg je na een paar minuten een melding. Druk op **Opnieuw proberen** om verder te gaan waar het is vastgelopen.

Stel je dit in op je telefoon en heb je geen tweede scherm om de code mee te scannen? Open **Op je telefoon? Koppel met een code**, voer je telefoonnummer in en druk op **Code ophalen**. WhatsApp vraagt daarna om die code.

Op je eigen computer: open **Koppelingen**, kies **Chat** en selecteer WhatsApp. Voer je telefoonnummer met landcode in en druk op **Koppelen**. Er wordt een code weergegeven. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Apparaat koppelen. Kies daarna **Koppelen met telefoonnummer** en voer de code in.

Je kunt ook `assistant connect whatsapp` uitvoeren en de code scannen die in de terminal wordt weergegeven. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een vastgezette versie die aan de hand van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten wordt The Machine weergegeven. Een Machine die eerder is gekoppeld, blijft daar met de oude naam staan totdat je hem opnieuw koppelt.

Als WhatsApp je Machine afmeldt, staat op de bijbehorende kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Druk op **Opnieuw koppelen** en koppel hem opnieuw: voer je telefoonnummer in en daarna de code die WhatsApp weergeeft onder Gekoppelde apparaten, **Koppelen met telefoonnummer**. De koppeling komt op dezelfde plek als voorheen, zodat je chats behouden blijven. Als je zelf een service hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd tijdens het koppelen en daarna weer gestart.

Duurt het te lang voordat WhatsApp reageert, dan krijg je dat tijdens het instellen te zien. Druk een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Profielfoto's

Je WhatsApp-synchronisatie zoekt profielfoto's op voor mensen in je Graph en voor actieve groepen, tot maximaal 50 per dag in totaal. De foto's blijven op je Machine staan. In het Postvak IN, de gesprekskop en de gespreksinformatie wordt de groepsfoto weergegeven als WhatsApp die voor je beschikbaar stelt. Anders worden de initialen van de groep weergegeven. Er wordt niets naar de persoon of groep verstuurd.

Van iemand die de profielfoto verbergt voor mensen die diegene niet heeft opgeslagen, worden de initialen weergegeven totdat diegene je nummer opslaat. Zolang je blijft chatten, wordt de profielfoto om de paar dagen opnieuw opgehaald.

## Verwijderen

- Op een gehoste Machine: druk op **Verwijderen** ernaast op je installatiepagina. Je Machine verbreekt de koppeling en verwijdert alles wat hij voor WhatsApp heeft bewaard.
- Op je eigen computer: open **Koppelingen**, kies WhatsApp en open **Details**. Druk daarna op **Ontkoppelen**. Verbreek daarna ook de koppeling op je telefoon.

## Ontkoppelen in WhatsApp

Open WhatsApp op je telefoon, ga naar Instellingen en Gekoppelde apparaten. Tik op je Machine en log uit.
