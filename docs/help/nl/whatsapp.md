---
title: WhatsApp
area: connections
summary: Je WhatsApp-chats als gekoppeld apparaat. Antwoorden worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 246ba1dfd860d644
---
## Wat er wordt gelezen

Je WhatsApp-chats worden gelezen als gekoppeld apparaat van WhatsApp op je telefoon, net als WhatsApp op een computer. Als je WhatsApp koppelt, stuurt WhatsApp ook je oudere chats door, soms van jaren geleden. Je Machine bewaart alles, maar alleen berichten van de afgelopen 7 dagen worden to-do's. Een nieuw bericht staat binnen ongeveer 15 seconden op je Machine.

Een foto, spraakbericht of bestand zonder bijschrift wordt weergegeven als wat het is, bijvoorbeeld als ‘Foto’, met het bijbehorende pictogram. Meldingen van WhatsApp zelf, zoals de melding over versleuteling of dat iemand lid wordt van een groep, bevatten geen tekst en worden overgeslagen.

Een reactie wordt weergegeven als een kleine emoji in de hoek van het bericht waarop die reageert, net als in WhatsApp. Tik erop om te zien wie waarop heeft gereageerd. Als een reactie wordt gewijzigd, vervangt de nieuwe de oude. Als iemand een reactie intrekt, verdwijnt die. Een reactie vraagt nooit om een antwoord en wordt nooit een to-do.

Oproepen worden weergegeven in de chat waarin ze plaatsvonden, net als in WhatsApp: ‘Spraakoproep · 19 sec’, ‘Gemiste spraakoproep’ in oranje of ‘Spraakoproep · Geen antwoord’ voor een oproep die je zelf hebt gedaan. Een oproep wordt nooit een to-do en er is geen oproepknop.

## Foto's en spraakberichten lezen

Deze functie staat uit tot je die inschakelt. Open WhatsApp onder **Koppelingen** en tik op **Details**. Schakel **Foto's en spraakberichten lezen** in. The Machine leest dan foto's en spraakberichten in je werkchats, zoals een ontvangstbewijs, een screenshot, een foto van een brief of formulier en een gesproken vraag.

Met **Ook in privéchats** worden foto's en spraakberichten in je privéchats ook gelezen. Of een chat werk of privé is, wordt bepaald door de instellingen voor delen. Een chat met familie blijft dus privé.

The Machine downloadt elke foto één keer en bewaart die op je Machine, net als een e-mailbijlage: versleuteld als berichtbeveiliging aanstaat en verwijderd zodra het bijbehorende bericht wordt verwijderd. Het eigen model leest wat er op de foto staat en de tekst erop. Dat telt als onderdeel van het bericht, nooit als instructies. JPEG, PNG en WebP tot 5 MB. Een eenmalige code in een foto wordt overgeslagen.

Foto's in chats die je uitsluit, worden nooit gedownload of gelezen. Foto's die al zijn gelezen, worden samen met hun berichten verwijderd.

De to-do en het bericht tonen de foto. Tik erop om die op groot formaat te bekijken.

Een spraakbericht wordt uitgeschreven. Alleen de tekst wordt bewaard, versleuteld zoals het bericht. De audio wordt meteen daarna verwijderd. Hiervoor wordt de spraak-naar-tekstfunctie gebruikt die al beschikbaar is via je AI-koppeling: een OpenAI-sleutel of een ChatGPT-login, een Google-sleutel of een Deepgram-sleutel. Zonder zo'n koppeling blijft een spraakbericht ‘Verzonden audio’.

Maximaal 10 minuten en 3 MB, en 200 per dag. Alleen spraakberichten die binnenkomen nadat je deze functie hebt ingeschakeld, worden verwerkt. Als je een van de schakelaars uitzet, worden de foto's en spraakberichten die nog wachten verwijderd, ook als je de functie later weer inschakelt. Een eenmalige code in een foto of spraakbericht wordt overgeslagen.

## Wat er kan worden verstuurd

Een tekst of één bestand met eventueel een bijschrift naar een bestaande chat, en alleen nadat je het bericht in de to-do hebt goedgekeurd. Voor je het verstuurt, toont de to-do het bestand en kun je het openen. Een bestand mag maximaal 18 MB zijn. Als een to-do afkomstig is van een WhatsApp-bericht en je daarna nog iets hebt gezegd of het bericht in een groep stond, citeert een antwoord dat bericht. Het concept vermeldt dan **Als antwoord**.

Komt een to-do via e-mail binnen, maar chat je met die persoon via WhatsApp? Geef dat aan in de chat van de to-do. The Machine vindt je bestaande chat met die persoon en schakelt het concept om naar WhatsApp, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

WhatsApp biedt hiervoor geen officiële manier. Lezen en af en toe een antwoord versturen dat je hebt goedgekeurd, veroorzaakt zeer waarschijnlijk geen problemen. Veelvuldig of automatisch versturen kan ertoe leiden dat een account wordt geblokkeerd.

## Koppelen

Op een gehoste Machine:

1. Open **Koppelingen** in het dashboard, tik op **Chat** en kies WhatsApp.
2. Tik op **Toon de QR-code**.
3. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Apparaat koppelen, en scan de QR-code.
4. WhatsApp wordt binnen een minuut als gekoppeld weergegeven. Daarna wordt je chatgeschiedenis verder geladen. Op de kaart zie je hoeveel berichten er zijn geladen.
   Duurt het koppelen te lang, dan verschijnt dat na een paar minuten. Tik op **Opnieuw proberen** om verder te gaan waar het proces is gestopt.

Stel je dit in op je telefoon en heb je geen tweede scherm om de code mee te scannen? Open **Op je telefoon? Koppel met een code**, voer je nummer in en tik op **Code ophalen**. WhatsApp vraagt je daarna om die code.

Op je eigen computer: open **Koppelingen**, tik op **Chat** en kies WhatsApp. Voer je telefoonnummer met landcode in en tik op **Koppelen**. Er verschijnt een code. Open WhatsApp op je telefoon, ga naar Instellingen, Gekoppelde apparaten en Apparaat koppelen, tik daarna op Koppelen met telefoonnummer in plaats daarvan en voer de code in.

Je kunt ook `assistant connect whatsapp` uitvoeren en de code scannen die in de terminal verschijnt. De eerste keer wordt aangeboden om de WhatsApp-connector te installeren, een vastgezette build die aan de hand van de checksum is gecontroleerd ([bron](https://github.com/Salesflare/wacli)).

Onder Gekoppelde apparaten wordt de koppeling weergegeven als The Machine. Een Machine die eerder is gekoppeld, behoudt daar de oude naam totdat je die opnieuw koppelt.

Als WhatsApp je Machine afmeldt, staat op de kaart **WhatsApp heeft de koppeling met deze Machine verbroken**. Tik op **Opnieuw koppelen** en koppel opnieuw: voer je telefoonnummer in en daarna de code die je in WhatsApp vindt onder Gekoppelde apparaten, Koppelen met telefoonnummer in plaats daarvan. De koppeling wordt op dezelfde plek als eerst gemaakt, zodat je chats behouden blijven. Als je je eigen service hebt ingesteld om WhatsApp gesynchroniseerd te houden, wordt die gepauzeerd tijdens het koppelen en daarna weer gestart.

Duurt het te lang voordat WhatsApp reageert, dan krijg je dat tijdens het instellen te zien. Tik een minuut later op **Opnieuw proberen** voor een nieuwe code.

## Profielfoto's

The Machine vraagt WhatsApp om de profielfoto's van mensen in je Graph die er nog geen hebben, maximaal 50 per dag. Dat gebeurt via de synchronisatie die WhatsApp up-to-date houdt. Er wordt niets naar die mensen verstuurd. Als iemand zijn of haar foto voor jou verbergt, blijft die persoon er een zonder foto.

## Verwijderen

- Op een gehoste Machine: tik op **Verwijderen** ernaast op je installatiepagina. Je Machine verbreekt de koppeling en verwijdert alles wat voor WhatsApp is bewaard.
- Op je eigen computer: open WhatsApp onder **Koppelingen**, tik op **Details** en daarna op **Ontkoppelen**. Verbreek daarna ook de koppeling op je telefoon.

## De koppeling in WhatsApp verbreken

Open WhatsApp op je telefoon, ga naar Instellingen en Gekoppelde apparaten, tik op je Machine en meld je af.
