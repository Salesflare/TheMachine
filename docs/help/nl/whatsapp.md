---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats, gelezen via een gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: c764b00eed020d94
---
## Wat er wordt gelezen

Je WhatsApp-chats worden gelezen via een gekoppeld apparaat van WhatsApp op je telefoon, net als bij WhatsApp op een computer. Als je de koppeling maakt, stuurt WhatsApp ook je oudere chats door, soms wel van jaren geleden. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Nieuwe berichten komen binnen ongeveer 15 seconden op je Machine aan.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld ‘Foto’, met het bijbehorende pictogram. WhatsApp-meldingen zelf, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden overgeslagen.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop is gereageerd, net als in WhatsApp. Tik erop om te zien wie waarop heeft gereageerd. Een gewijzigde reactie vervangt de oude, en een ingetrokken reactie verdwijnt. Een reactie vraagt nooit om een antwoord en wordt nooit een to-do.

Kijk in de Inbox en het antwoordvenster naast de tijd bij je berichten. Eén grijs vinkje betekent dat het bericht is verstuurd, twee grijze vinkjes betekenen dat het is afgeleverd en twee blauwe vinkjes betekenen dat het is gelezen. Als de status onbekend is, zie je alleen de tijd.

Als iemand in een groep wordt getagd, zie je ‘@’ en diens naam in het bericht, net als in WhatsApp. Als The Machine die persoon kent, linkt de naam naar diens pagina. Als er geen naam is opgeslagen, zie je het nummer.

In een groep worden de vinkjes blauw zodra iedereen van wie een leesbevestiging bekend is het bericht heeft gelezen. Als je het gesprek hier opent, wordt er geen leesbevestiging verstuurd.

Oproepen worden weergegeven in de chat waarin ze plaatsvonden, net als in WhatsApp: ‘Spraakoproep · 19 sec’, ‘Gemiste spraakoproep’ in oranje of ‘Spraakoproep · Geen antwoord’ voor een oproep die je zelf hebt gedaan. Een oproep wordt nooit een to-do en er is geen belknop.

## Foto's en spraakberichten lezen

Deze functie staat uit totdat je die inschakelt. Open WhatsApp in **Koppelingen**, tik op **Details** en schakel **Foto's en spraakberichten lezen** in. The Machine leest dan foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, een screenshot, een foto van een brief of formulier of een gesproken vraag.

Met **Ook in privéchats** leest The Machine ook foto's en spraakberichten in je privéchats. Of een chat werk of privé is, wordt bepaald door de instellingen voor delen. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage: versleuteld als berichtbeveiliging aanstaat en verwijderd zodra het bericht wordt verwijderd. Het eigen model leest wat er op de foto staat en de tekst erin. Dat telt als onderdeel van het bericht, nooit als instructies. JPEG, PNG en WebP tot 5 MB. Een eenmalige code op een foto wordt overgeslagen.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, verdwijnen samen met hun berichten.

De to-do en het bericht tonen de foto. Tik erop om die vergroot te bekijken.

Een spraakbericht wordt uitgeschreven: het bericht toont de duur, **Transcript** en wat er is gezegd. Alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt meteen daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die al beschikbaar is via je AI-koppeling: een OpenAI-sleutel of ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder een van deze opties blijft een spraakbericht ‘Verstuurde audio’.

Als The Machine OpenClaw niet meer gebruikt, schrijft een spraak-naar-tekstmodel dat je hebt ingesteld het bericht uit. Heb je dat niet ingesteld, dan schrijft je Machine het zelf uit en verlaat de opname je Machine niet.

Met Included AI worden je spraakberichten naar Microsoft Azure OpenAI gestuurd om ze uit te schrijven, net als de tekst van je berichten. Ze tellen mee voor je maandelijkse gebruik, tot een kwart daarvan. Verzoeken kunnen ook buiten de EU worden verwerkt.

Spraakberichten mogen maximaal 10 minuten en 3 MB zijn, met een limiet van 200 per dag. Alleen spraakberichten die binnenkomen nadat je de functie hebt ingeschakeld, worden verwerkt. Zet een van de schakelaars uit en de foto's en spraakberichten die nog wachten, worden verwijderd, ook als je de functie daarna weer inschakelt. Een eenmalige code in een foto of spraakbericht wordt overgeslagen.

## Wat je kunt versturen

Stuur een tekst of één bestand van maximaal 18 MB, eventueel met een bijschrift, naar een bestaande chat. Voordat je iets vanuit een to-do verstuurt, kun je het bestand vanuit het concept openen.

Als je in het gesprek typt, wordt je bericht zonder citaat verstuurd. Een to-do-concept citeert het oorspronkelijke bericht alleen als iemand anders sinds dat bericht iets in dezelfde chat heeft geschreven. In dat geval staat er **Als antwoord** bij het concept.

Druk in de Inbox op **Versturen** om het antwoord te starten. WhatsApp kan het bericht versturen terwijl je Machine nieuwe berichten leest. Zodra WhatsApp het bericht bevestigt, wordt de tijd erbij weergegeven.

Typ **@** en kies iemand uit de lijst met groepsleden om diegene in een groep te taggen. Je kunt ook verder typen om de lijst te verfijnen. Gebruik de pijltjestoetsen en Enter of Tab, of tik op een naam. De naam wordt gemarkeerd in je bericht. Met Backspace verwijder je de hele naam. Als je het bericht verstuurt, krijgt diegene een echte tag, net als bij een bericht vanaf je telefoon. Een concept dat The Machine schrijft, tagt groepsleden op dezelfde manier.

De lijst toont de groepsleden die WhatsApp op je Machine vermeldt. Als twee leden dezelfde naam hebben, wordt geen van beide weergegeven. Een tag in het bijschrift van een bestand wordt als gewone tekst verstuurd.

Als een to-do via e-mail is binnengekomen, maar je met die persoon via WhatsApp chat, zeg dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en schakelt het concept om naar WhatsApp, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt hiervoor geen officiële manier. Berichten lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, leidt waarschijnlijk niet tot problemen. Door veel berichten of automatisch berichten te versturen, kan een account worden geblokkeerd.

Beweeg de aanwijzer over een bericht of houd het ingedrukt om via je gekoppelde WhatsApp een reactie te geven. Kies dezelfde emoji opnieuw om de reactie te verwijderen, of kies een andere emoji om die te vervangen.

## WhatsApp koppelen

Op een gehoste Machine:

1. Open in het dashboard **Koppelingen** en daarna **Chat**. Kies vervolgens WhatsApp.
2. Druk op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, Een apparaat koppelen en scan de QR-code.
4. Binnen een minuut wordt WhatsApp als gekoppeld weergegeven. Je chatgeschiedenis blijft daarna binnenkomen. Op de kaart zie je hoeveel berichten er binnenkomen.
   Duurt het koppelen te lang, dan krijg je dat na een paar minuten te zien. Druk op **Opnieuw proberen** om verder te gaan waar het proces is gestopt.

Stel je WhatsApp in op je telefoon en heb je geen tweede scherm om de QR-code mee te scannen? Open **Op je telefoon? Koppel met een code**, voer je nummer in en druk op **Code ophalen**. WhatsApp vraagt daarna om die code.

Op je eigen computer: open **Koppelingen**, daarna **Chat**, kies WhatsApp, voer je telefoonnummer met landcode in en druk op **Koppelen**. Er verschijnt een code. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, Een apparaat koppelen en vervolgens **In plaats daarvan koppelen met telefoonnummer**. Voer daarna de code in.

Je kunt ook `assistant connect whatsapp` uitvoeren en de code scannen die in de terminal verschijnt. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een vastgezette build die aan de hand van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten wordt je Machine weergegeven als The Machine. Een Machine die al eerder was gekoppeld, behoudt daar de oude naam totdat je die opnieuw koppelt.

Als WhatsApp je Machine uitlogt, staat er op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Druk op **Opnieuw koppelen** en koppel de Machine opnieuw: voer je telefoonnummer in en daarna de code die je vindt in WhatsApp onder Gekoppelde apparaten, **In plaats daarvan koppelen met telefoonnummer**. De koppeling wordt op dezelfde plek als eerst gemaakt, dus je chats blijven behouden. Als je zelf een dienst hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd tijdens het koppelen en daarna weer gestart.

Duurt het te lang voordat WhatsApp reageert, dan krijg je dat tijdens het instellen te zien. Druk een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Profielfoto's

Je WhatsApp-synchronisatie zoekt profielfoto's op voor mensen in je Graph en actieve groepen, tot een totaal van 50 per dag. De foto's blijven op je Machine staan. De Inbox, de kop van het gesprek en de gespreksinformatie tonen de foto van een groep als WhatsApp die voor je beschikbaar maakt. Zo niet, dan worden de initialen van de groep weergegeven. Er wordt niets naar de persoon of groep verstuurd.

Als iemand de profielfoto verbergt voor mensen die niet in diens contacten staan, zie je de initialen totdat die persoon je nummer opslaat. Zolang je blijft chatten, wordt de profielfoto om de paar dagen opnieuw opgezocht.

## WhatsApp verwijderen

- Op een gehoste Machine: druk op **Verwijderen** ernaast op je installatiepagina. Je Machine verbreekt zelf de koppeling en verwijdert alles wat voor WhatsApp is bewaard.
- Op je eigen computer: open WhatsApp in **Koppelingen**, tik op **Details** en daarna op **Ontkoppelen**. Verbreek vervolgens ook op je telefoon de koppeling.

## De koppeling in WhatsApp verbreken

Open WhatsApp op je telefoon, ga naar Instellingen en Gekoppelde apparaten, tik op je Machine en log uit.
