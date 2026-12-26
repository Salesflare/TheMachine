---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats worden gelezen via een gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py, machine/sources/whatsapp_hd.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 8549be5d91b5a0dc
---
## Wat wordt gelezen

Je WhatsApp-chats worden gelezen via WhatsApp op je telefoon, als gekoppeld apparaat, net als WhatsApp op een computer. Zodra je koppelt, stuurt WhatsApp ook je oudere chats door, soms van jaren terug. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht komt binnen ongeveer 15 seconden op je Machine aan.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld ‘Foto’, met het bijbehorende pictogram. WhatsApp-meldingen, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden weggelaten.

Een foto of video die in HD is verstuurd, telt als één bericht, net als in WhatsApp. Een foto wordt in de scherpe versie weergegeven. Een oudere HD-foto kan nog wel twee keer worden weergegeven. Zodra beide versies op het scherm zijn geweest, worden ze samengevoegd wanneer je de chat de volgende keer opent.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop is gereageerd, net als in WhatsApp. Tik erop om te zien wie met welke emoji heeft gereageerd. Een gewijzigde reactie vervangt de oude en een verwijderde reactie verdwijnt. Een reactie vraagt nooit om een antwoord en wordt nooit een to-do.

Kijk in het Postvak IN en het antwoordvenster naast de tijd bij je berichten. Eén grijs vinkje betekent dat het bericht is verstuurd, twee grijze vinkjes betekenen dat het is afgeleverd en twee gekleurde vinkjes betekenen dat het is gelezen. Als de status onbekend is, wordt alleen de tijd weergegeven.

Als iemand in een groep wordt getagd, toont het bericht ‘@’ en de naam, net als in WhatsApp. Als The Machine die persoon kent, linkt de naam naar diens pagina. Is er geen naam opgeslagen, dan wordt het nummer weergegeven.

In een groep worden de vinkjes gekleurd zodra iedereen van wie de leesbevestiging bekend is, het bericht heeft gelezen. Als je het gesprek hier opent, wordt er geen leesbevestiging verstuurd.

Oproepen worden weergegeven in de chat waarin ze plaatsvonden, net als in WhatsApp: ‘Spraakoproep · 19 sec’, ‘Gemiste spraakoproep’ in oranje of ‘Spraakoproep · Geen antwoord’ voor een oproep die je zelf hebt gedaan. Een oproep wordt nooit een to-do en er is geen belknop.

## Foto's en spraakberichten lezen

Staat standaard uit. Open WhatsApp bij **Koppelingen** en vervolgens **Details**. Schakel **Foto's en spraakberichten lezen** in en The Machine leest de foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, een screenshot, een foto van een brief of formulier, of een gesproken vraag.

Met **Ook in privéchats** worden ook foto's en spraakberichten in je privéchats gelezen. Of een chat als werk of privé wordt gezien, hangt af van hoe delen is ingesteld. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage: versleuteld wanneer berichtbeveiliging aanstaat en verwijderd zodra het bericht wordt verwijderd. Het eigen model van The Machine leest wat er op de foto staat en de tekst erin. Dat geldt als onderdeel van het bericht, nooit als instructie. JPEG, PNG en WebP tot 5 MB. Een eenmalige code op een foto wordt weggelaten.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, worden samen met hun berichten verwijderd.

De to-do en het bericht tonen de foto. Tik erop om de foto op volledig formaat te bekijken.

Een spraakbericht wordt uitgeschreven: het bericht toont de duur, **Transcript** en wat er is gezegd. Alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt meteen daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die al beschikbaar is via je AI-koppeling: een OpenAI-sleutel of ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder een van deze opties blijft een spraakbericht staan als ‘Verstuurde audio’.

Als The Machine OpenClaw niet meer gebruikt, wordt dit gedaan door een spraak-naar-tekstmodel dat je hebt ingesteld. Heb je dat niet, dan schrijft je Machine het zelf uit en verlaat de opname je Machine niet.

Met Included AI worden je spraakberichten naar Microsoft Azure OpenAI gestuurd om ze uit te schrijven, net als de tekst van je berichten. Ze tellen mee voor je maandelijkse gebruik, tot maximaal een kwart daarvan. Verzoeken kunnen ook buiten de EU worden verwerkt.

Maximaal 10 minuten en 3 MB, en 200 per dag. Alleen spraakberichten die binnenkomen nadat je dit hebt ingeschakeld, worden verwerkt. Schakel een van beide opties uit en foto's en spraakberichten die nog worden verwerkt, worden verwijderd, ook als je de optie daarna weer inschakelt. Een eenmalige code erin wordt weggelaten.

## Wat er kan worden verstuurd

Verstuur een tekst of één bestand van maximaal 18 MB, met optioneel bijschrift, naar een bestaande chat. Voordat je een bestand vanuit een to-do verstuurt, kun je het concept openen.

Als je in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een to-do-concept citeert het oorspronkelijke bericht alleen als iemand anders sindsdien iets in dezelfde chat heeft geschreven. Het concept toont dan **Als antwoord**.

Druk in het Postvak IN op **Versturen** om een antwoord te beginnen. WhatsApp kan berichten versturen terwijl je Machine nieuwe berichten leest. Het tijdstip van het antwoord wordt weergegeven zodra WhatsApp de verzending bevestigt.

Typ **@** en kies iemand uit de lijst met groepsleden om diegene in een groep te taggen. Je kunt ook verder typen om de lijst te verfijnen. Gebruik de pijltjestoetsen en Enter of Tab, of tik op een naam. De naam wordt gemarkeerd in je bericht. Met Backspace verwijder je de hele tag. Zodra je het bericht verstuurt, krijgt die persoon een echte tag, net als wanneer je die vanaf je telefoon verstuurt. Een concept dat The Machine schrijft, tagt leden op dezelfde manier.

De lijst toont de groepsleden die WhatsApp op je Machine weergeeft. Als twee leden dezelfde naam hebben, wordt geen van beiden weergegeven. Een tag in het bijschrift van een bestand wordt als gewone tekst verstuurd.

Kwam een to-do via e-mail binnen, maar chat je met die persoon op WhatsApp? Laat dat dan weten in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en zet het concept om naar WhatsApp, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt hiervoor geen officiële manier. Berichten lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, leidt zeer waarschijnlijk niet tot problemen. Massaal of automatisch versturen kan ertoe leiden dat een account wordt geblokkeerd.

Beweeg de cursor over een bericht of houd het ingedrukt om via je gekoppelde WhatsApp te reageren. Kies dezelfde emoji opnieuw om de reactie te verwijderen, of kies een andere emoji om de reactie te vervangen.

## Koppelen

Op een gehoste Machine:

1. Open **Koppelingen** in het dashboard, ga naar **Chat** en kies WhatsApp.
2. Druk op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Een apparaat koppelen. Scan daarna de QR-code.
4. WhatsApp wordt binnen een minuut als gekoppeld weergegeven. Je chatgeschiedenis wordt daarna verder ingeladen. Op de kaart wordt aangegeven hoeveel berichten er zijn ingeladen.
   Duurt het koppelen te lang, dan krijg je daar na een paar minuten een melding van. Druk op **Opnieuw proberen** om verder te gaan waar het proces is gestopt.

Stel je WhatsApp in op je telefoon en heb je geen tweede scherm om de code vanaf te scannen? Open dan **Op je telefoon? Koppel met een code**, voer je telefoonnummer in en druk op **Code ophalen**. WhatsApp vraagt je daarna om die code.

Op je eigen computer: open **Koppelingen**, ga naar **Chat**, kies WhatsApp, voer je telefoonnummer met landcode in en druk op **Koppelen**. Er wordt een code weergegeven. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Een apparaat koppelen. Kies daarna **Koppelen met telefoonnummer** en voer de code in.

Je kunt ook `assistant connect whatsapp` uitvoeren en de code scannen die in de terminal wordt weergegeven. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een vastgezette build die op basis van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Bij Gekoppelde apparaten wordt het weergegeven als The Machine. Een Machine die eerder is gekoppeld, behoudt daar de oude naam totdat je hem opnieuw koppelt.

Als WhatsApp je Machine afmeldt, toont de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Druk op **Opnieuw koppelen** en koppel hem opnieuw: voer je telefoonnummer in en daarna de code die WhatsApp toont bij Gekoppelde apparaten, **Koppelen met telefoonnummer**. De koppeling komt op dezelfde plek als voorheen terecht, zodat je chats behouden blijven. Heb je je eigen dienst ingesteld om WhatsApp gesynchroniseerd te houden, dan wordt die gepauzeerd terwijl je koppelt en daarna weer gestart.

Duurt het te lang voordat WhatsApp reageert, dan wordt dat tijdens het instellen aangegeven. Druk een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Profielfoto's

Je WhatsApp-synchronisatie zoekt profielfoto's op van mensen in je Graph en actieve groepen, tot een totaal van 50 per dag. De foto's blijven op je Machine staan. Het Postvak IN, de gesprekskop en Gespreksinfo tonen de foto van een groep als WhatsApp die voor je beschikbaar maakt. Anders worden de initialen van de groep weergegeven. Er wordt niets naar de persoon of groep verstuurd.

Van iemand die de foto verbergt voor mensen die niet als contact zijn opgeslagen, worden de initialen weergegeven totdat die persoon jouw nummer opslaat. Zolang jullie blijven chatten, wordt de profielfoto om de paar dagen opnieuw opgehaald.

## Verwijderen

- Op een gehoste Machine: druk op **Verwijderen** ernaast op je installatiepagina. Je Machine verbreekt de koppeling en verwijdert wat hij voor WhatsApp heeft bewaard.
- Op je eigen computer: open **Koppelingen**, kies WhatsApp, ga naar **Details** en druk op **Ontkoppelen**. Verbreek daarna ook de koppeling op je telefoon.

## Ontkoppelen in WhatsApp

Open WhatsApp op je telefoon, ga naar Instellingen en Gekoppelde apparaten, tik op je Machine en log uit.
