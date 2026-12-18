---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats, gelezen via een gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: c08fc559f5da2b4a
---
## Wat er wordt gelezen

Je WhatsApp-chats worden gelezen via een gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Wanneer je de koppeling maakt, stuurt WhatsApp ook je oudere chats door, soms van jaren geleden. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Nieuwe berichten komen binnen ongeveer 15 seconden aan op je Machine.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld "Foto", met het bijbehorende pictogram. Meldingen van WhatsApp zelf, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden weggelaten.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop die is geplaatst, net als in WhatsApp. Tik erop om te zien wie met welke emoji heeft gereageerd. Een gewijzigde reactie vervangt de oude en een ingetrokken reactie verdwijnt. Een reactie vraagt nooit om een antwoord en wordt nooit een to-do.

Kijk in de Inbox en het antwoordvenster naast het tijdstip van je berichten. Eén grijs vinkje betekent dat het bericht is verstuurd, twee grijze vinkjes betekenen dat het is afgeleverd en twee gekleurde vinkjes betekenen dat het is gelezen. Als de status onbekend is, wordt alleen het tijdstip getoond.

Als iemand in een groep wordt vermeld, toont het bericht "@" en diens naam, net als in WhatsApp. Als The Machine die persoon kent, linkt de naam naar diens pagina. Als er geen naam is opgeslagen, wordt het telefoonnummer getoond.

In een groep worden de vinkjes gekleurd zodra iedereen van wie de leesbevestiging bekend is, het bericht heeft gelezen. Als je het gesprek hier opent, wordt er geen leesbevestiging verstuurd.

Oproepen worden weergegeven in de chat waarin ze plaatsvonden, net als in WhatsApp: "Spraakoproep · 19 sec", "Gemiste spraakoproep" in oranje of "Spraakoproep · Geen antwoord" voor een oproep die je zelf hebt gedaan. Een oproep wordt nooit een to-do en er is geen belknop.

## Foto's en spraakberichten lezen

Deze optie staat uit totdat je die inschakelt. Open WhatsApp onder **Koppelingen**, tik op **Details** en schakel **Foto's en spraakberichten lezen** in. The Machine leest dan de foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, screenshot, foto van een brief of formulier, of een gesproken vraag.

Met **Ook in privéchats** worden ook foto's en spraakberichten in je privéchats gelezen. Of een chat zakelijk of privé is, wordt bepaald door de instellingen voor delen. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage: versleuteld wanneer berichtbeveiliging is ingeschakeld en verwijderd wanneer het bericht wordt verwijderd. Het eigen model van The Machine leest wat er op de foto staat en de tekst erop. Dat wordt gezien als onderdeel van het bericht, nooit als een instructie. JPEG, PNG en WebP tot 5 MB. Een eenmalige code in een foto wordt weggelaten.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, worden samen met hun berichten verwijderd.

De to-do en het bericht tonen de foto. Tik erop om de foto op groot formaat te bekijken.

Een spraakbericht wordt uitgeschreven. Alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt meteen daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die al beschikbaar is via je AI-koppeling: een OpenAI-sleutel of ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder zo'n koppeling blijft een spraakbericht staan als "Verzonden audio".

Spraakberichten mogen maximaal 10 minuten en 3 MB groot zijn. Er kunnen er 200 per dag worden verwerkt. Alleen spraakberichten die binnenkomen nadat je deze optie hebt ingeschakeld, worden verwerkt. Schakel je een van beide schakelaars uit, dan worden foto's en spraakberichten die nog klaarstaan verwijderd, ook als je de optie later weer inschakelt. Een eenmalige code erin wordt weggelaten.

## Wat je kunt versturen

Verstuur een tekst of één bestand van maximaal 18 MB, eventueel met een bijschrift, naar een bestaande chat. Voordat je iets vanuit een to-do verstuurt, kun je het bestand in het concept openen.

Als je in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een to-do-concept bevat alleen een citaat van het oorspronkelijke bericht als iemand anders sindsdien iets in dezelfde chat heeft geschreven. Het concept vermeldt dan **Als antwoord**.

Tik in de Inbox op **Versturen** om je antwoord te versturen. WhatsApp kan berichten versturen terwijl je Machine nieuwe berichten leest. Het tijdstip van je antwoord wordt getoond zodra WhatsApp de verzending bevestigt.

Kreeg je een to-do via e-mail, maar praat je met die persoon via WhatsApp? Zeg dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon op en zet het concept om naar WhatsApp, zodat je het kunt controleren en versturen. The Machine start nooit een nieuwe chat.

WhatsApp biedt hiervoor geen officiële manier. Lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, leidt zeer waarschijnlijk niet tot problemen. Massaal of automatisch berichten versturen kan ertoe leiden dat een account wordt geblokkeerd.

Beweeg de cursor over een bericht of houd het ingedrukt om met je gekoppelde WhatsApp-account te reageren. Kies dezelfde emoji opnieuw om de reactie te verwijderen, of kies een andere om die te vervangen.

## Koppelen

Op een gehoste Machine:

1. Open in het dashboard **Koppelingen**, tik op **Chat** en kies WhatsApp.
2. Tik op **Toon de QR-code**.
3. Open op je telefoon WhatsApp, ga naar Instellingen, Gekoppelde apparaten en Apparaat koppelen. Scan daarna de QR-code.
4. WhatsApp wordt binnen een minuut als gekoppeld weergegeven. Daarna wordt je chatgeschiedenis verder opgehaald. De kaart toont hoeveel berichten er worden opgehaald.
   Duurt het koppelen te lang, dan krijg je daar na een paar minuten een melding van. Tik op **Opnieuw proberen** om verder te gaan waar het is vastgelopen.

Stel je dit in op je telefoon en heb je geen tweede scherm om de code mee te scannen? Open dan **Op je telefoon? Koppel met een code**, voer je telefoonnummer in en tik op **Code ophalen**. WhatsApp vraagt daarna om die code.

Op je eigen computer: open **Koppelingen**, tik op **Chat** en kies WhatsApp. Voer je telefoonnummer met landcode in en tik op **Koppelen**. Er verschijnt een code. Open op je telefoon WhatsApp, ga naar Instellingen, Gekoppelde apparaten en Apparaat koppelen. Tik daarna op **Koppelen met telefoonnummer** en voer de code in.

Of voer `assistant connect whatsapp` uit en scan de code die in de terminal verschijnt. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een vastgezette build die aan de hand van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

In Gekoppelde apparaten wordt The Machine weergegeven. Een Machine die eerder was gekoppeld, behoudt daar de oude naam totdat je hem opnieuw koppelt.

Als WhatsApp je Machine afmeldt, staat op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Tik op **Opnieuw koppelen** en koppel hem opnieuw: voer je telefoonnummer in en daarna de code die je vindt in WhatsApp onder Gekoppelde apparaten en **Koppelen met telefoonnummer**. De koppeling wordt op dezelfde plek als voorheen gemaakt, dus je chats blijven behouden. Als je zelf een service hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd tijdens het koppelen en daarna weer gestart.

Duurt het te lang voordat WhatsApp reageert, dan krijg je daar tijdens het instellen een melding van. Tik een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Profielfoto's

Je WhatsApp-synchronisatie zoekt profielfoto's op van mensen in je Graph en van actieve groepen, met een maximum van 50 per dag in totaal. De foto's blijven op je Machine staan. In de Inbox, de kop van het gesprek en Gespreksinfo wordt de groepsfoto getoond als WhatsApp die beschikbaar stelt. Anders worden de initialen van de groep getoond. Er wordt niets naar de persoon of groep verstuurd.

Van iemand die de foto verbergt voor mensen die niet in diens contacten staan, worden de initialen getoond totdat die persoon je nummer opslaat. Zolang jullie blijven chatten, wordt de foto om de paar dagen opnieuw opgehaald.

## Verwijderen

- Op een gehoste Machine: tik ernaast op **Verwijderen** op je installatiepagina. Je Machine verbreekt de koppeling en verwijdert alles wat hij voor WhatsApp heeft bewaard.
- Op je eigen computer: open **Koppelingen**, kies WhatsApp en tik op **Details**. Tik daarna op **Ontkoppelen**. Verbreek vervolgens ook de koppeling op je telefoon.

## Ontkoppelen in WhatsApp

Open op je telefoon WhatsApp, ga naar Instellingen en Gekoppelde apparaten, tik op je Machine en log uit.
