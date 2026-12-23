---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats, gelezen als gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: f2f0ede5e9f022d6
---
## Wat wordt er gelezen

Je WhatsApp-chats worden gelezen als gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Als je WhatsApp koppelt, stuurt WhatsApp ook je oudere chats door, soms van jaren geleden. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht staat binnen ongeveer 15 seconden op je Machine.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld als "Foto", met het bijbehorende pictogram. Meldingen van WhatsApp zelf, zoals de melding over versleuteling of dat iemand lid is geworden van een groep, bevatten geen tekst en worden overgeslagen.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop die reageert, net als in WhatsApp. Tik erop om te zien wie met welke emoji heeft gereageerd. Een gewijzigde reactie vervangt de vorige en een ingetrokken reactie verdwijnt. Op een reactie hoeft nooit te worden gereageerd en die wordt nooit een to-do.

Kijk in de Inbox en het antwoordvenster naast de tijd bij je berichten. Eén grijs vinkje betekent dat het bericht is verstuurd, twee grijze vinkjes dat het is afgeleverd en twee gekleurde vinkjes dat het is gelezen. Als de status onbekend is, wordt alleen de tijd weergegeven.

Als iemand in een groep wordt genoemd, staat er "@" met de naam van die persoon in het bericht, net als in WhatsApp. Als The Machine die persoon kent, linkt de naam naar diens pagina. Als de naam niet is opgeslagen, wordt het nummer weergegeven.

In een groep worden de vinkjes gekleurd zodra iedereen van wie de leesbevestiging bekend is het bericht heeft gelezen. Als je het gesprek hier opent, wordt er geen leesbevestiging verstuurd.

Oproepen worden weergegeven in de chat waarin ze plaatsvonden, net als in WhatsApp: "Spraakoproep · 19 sec", "Gemiste spraakoproep" in oranje of "Spraakoproep · Geen antwoord" voor een oproep die je zelf hebt gedaan. Een oproep wordt nooit een to-do en er is geen belknop.

## Foto's en spraakberichten lezen

Deze functie staat uit totdat je die inschakelt. Open WhatsApp onder **Koppelingen**, tik op **Details** en zet **Foto's en spraakberichten lezen** aan. The Machine leest dan foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, screenshot, foto van een brief of formulier, of een gesproken vraag.

Met **Ook in privéchats** worden ook foto's en spraakberichten in je privéchats gelezen. Een chat geldt als werk of privé op basis van de deelinstellingen. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage: versleuteld als de berichtbeveiliging aanstaat, en verwijderd zodra het bericht wordt verwijderd. Het eigen model leest wat er op de foto staat en de tekst erop. Die informatie wordt gezien als onderdeel van het bericht, nooit als instructies. JPEG, PNG en WebP tot 5 MB. Een eenmalige code op een foto wordt overgeslagen.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, worden samen met hun berichten verwijderd.

De to-do en het bericht tonen de foto. Tik erop om die op groot formaat te bekijken.

Een spraakbericht wordt uitgeschreven: het bericht toont de lengte, **Transcript** en wat er is gezegd. Alleen de tekst wordt bewaard, versleuteld net als het bericht. De audio wordt meteen daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die je AI-koppeling al biedt: een OpenAI-sleutel of een ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder een van deze opties blijft een spraakbericht staan als "Verzonden audio".

Met Inbegrepen AI worden je spraakberichten naar Microsoft Azure OpenAI gestuurd om ze uit te schrijven, net als de tekst van je berichten. Dit telt mee voor je maandelijkse gebruik, tot maximaal een kwart daarvan. Aanvragen kunnen ook buiten de EU worden verwerkt.

Maximaal 10 minuten en 3 MB, tot 200 per dag. Alleen spraakberichten die binnenkomen nadat je de functie hebt ingeschakeld. Zet je een van de schakelaars uit, dan worden foto's en spraakberichten die nog klaarstaan verwijderd, ook als je de functie daarna weer inschakelt. Een eenmalige code erin wordt overgeslagen.

## Wat er kan worden verstuurd

Verstuur een tekst of één bestand van maximaal 18 MB, eventueel met een bijschrift, naar een bestaande chat. Voordat je iets vanuit een to-do verstuurt, kun je het bestand vanuit het concept openen.

Als je in het gesprek een bericht typt, wordt het zonder citaat verstuurd. Een to-do-concept citeert het oorspronkelijke bericht alleen als iemand anders sindsdien iets in dezelfde chat heeft geschreven. In dat geval staat er **Als antwoord**.

Tik in de Inbox op **Versturen** om te antwoorden. WhatsApp kan het bericht versturen terwijl je Machine nieuwe berichten leest. Het antwoord krijgt een tijdstip zodra WhatsApp de verzending bevestigt.

Typ **@** en kies iemand uit de lijst met groepsleden om die persoon in een groep te noemen. Je kunt ook verder typen om de lijst te verfijnen. Gebruik de pijltjestoetsen en Enter of Tab, of tik op een naam. De naam wordt gemarkeerd in je bericht. Met Backspace verwijder je de hele naam. Als je het bericht verstuurt, wordt die persoon echt genoemd, net als wanneer je dit vanaf je telefoon doet. Een concept dat The Machine schrijft, noemt groepsleden op dezelfde manier.

De lijst toont de groepsleden die WhatsApp op je Machine weergeeft. Als twee leden dezelfde naam hebben, wordt geen van beide weergegeven. Een vermelding in het bijschrift van een bestand wordt als gewone tekst verstuurd.

Als een to-do via e-mail binnenkomt, maar je met die persoon chat via WhatsApp, zeg dat dan in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en stelt WhatsApp in als verzendmethode voor het concept, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt hier geen officiële manier voor. Lezen en af en toe een goedgekeurd antwoord versturen levert waarschijnlijk geen problemen op. Massaal of automatisch berichten versturen kan ertoe leiden dat een account wordt geblokkeerd.

Beweeg de aanwijzer over een bericht of houd het ingedrukt om met je gekoppelde WhatsApp-account te reageren. Kies dezelfde emoji opnieuw om die te verwijderen, of kies een andere emoji om de reactie te vervangen.

## WhatsApp koppelen

Op een gehoste Machine:

1. Open **Koppelingen** in het dashboard, tik op **Chat** en kies WhatsApp.
2. Tik op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, Een apparaat koppelen en scan de QR-code.
4. WhatsApp wordt binnen een minuut als gekoppeld weergegeven. Daarna blijft je chatgeschiedenis binnenkomen. De kaart telt de berichten terwijl dat gebeurt.
   Duurt het koppelen te lang, dan krijg je dat na een paar minuten te zien. Tik op **Opnieuw proberen** om verder te gaan waar het is vastgelopen.

Stel je WhatsApp in op je telefoon in, maar heb je geen tweede scherm om de code mee te scannen? Open **Op je telefoon? Koppel met een code**, voer je telefoonnummer in en tik op **Code ophalen**. WhatsApp vraagt je daarna om die code.

Op je eigen computer: open **Koppelingen**, tik op **Chat** en kies WhatsApp. Voer je telefoonnummer met landcode in en tik op **Koppelen**. Er verschijnt een code. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, Een apparaat koppelen en vervolgens **Koppelen met telefoonnummer**. Voer daarna de code in.

Je kunt ook `assistant connect whatsapp` uitvoeren en de code scannen die in de terminal verschijnt. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een vastgezette versie die op de checksom is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten wordt je Machine weergegeven als The Machine. Een Machine die eerder is gekoppeld, houdt daar de oude naam totdat je die opnieuw koppelt.

Als WhatsApp je Machine afmeldt, staat er op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Tik op **Opnieuw koppelen** en koppel WhatsApp weer: voer je telefoonnummer in en daarna de code die wordt weergegeven in WhatsApp onder Gekoppelde apparaten, **Koppelen met telefoonnummer**. WhatsApp wordt op dezelfde plek gekoppeld als eerst, dus je chats blijven behouden. Als je zelf een service hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd tijdens het koppelen en daarna weer gestart.

Duurt het te lang voordat WhatsApp reageert, dan wordt dat tijdens het instellen aangegeven. Tik een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Profielfoto's

Je WhatsApp-synchronisatie zoekt profielfoto's op voor mensen in je Graph en actieve groepen, maximaal 50 per dag in totaal. De foto's blijven op je Machine staan. In de Inbox, de gesprekskop en Gespreksinfo wordt de foto van een groep weergegeven als WhatsApp die voor je beschikbaar maakt. Anders worden de initialen van de groep getoond. Er wordt niets naar de persoon of groep verstuurd.

Iemand die de profielfoto verbergt voor mensen die niet in diens contacten staan, wordt weergegeven met initialen totdat die persoon je nummer opslaat. Zolang je blijft chatten, wordt de profielfoto om de paar dagen opnieuw opgehaald.

## WhatsApp verwijderen

- Op een gehoste Machine: tik op **Verwijderen** ernaast op je installatiepagina. Je Machine verbreekt de koppeling en verwijdert alles wat voor WhatsApp was bewaard.
- Op je eigen computer: open WhatsApp onder **Koppelingen**, tik op **Details** en vervolgens op **Ontkoppelen**. Verbreek daarna ook de koppeling op je telefoon.

## De koppeling in WhatsApp verbreken

Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten, tik op je Machine en log uit.
