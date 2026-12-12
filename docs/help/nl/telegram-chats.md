---
title: Telegram-chats
area: connections
summary: Je Telegram-chats en kleine groepen worden gelezen alsof ze op een apparaat van je eigen account staan. Er worden pas antwoorden verstuurd nadat je ze hebt goedgekeurd.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 08acb70bc3207c6a
---
## Wat er wordt gelezen

Je privéchats en groepen met maximaal 50 mensen, alsof The Machine is ingelogd als een apparaat van je eigen Telegram-account, net als Telegram Desktop. Bij het koppelen leest hij de berichten van de afgelopen 7 dagen en daarna nieuwe berichten. Een nieuw bericht komt binnen ongeveer 15 seconden aan op je Machine.

In de [Inbox](inbox.md) betekent één vinkje dat Telegram het bericht heeft. Twee vinkjes betekenen dat iemand het heeft gelezen. In een groep kan dat elk ander lid zijn. Telegram toont geen aparte ontvangstbevestiging.

The Machine leest nooit kanalen, bots, Opgeslagen berichten of serviceberichten van Telegram zelf. Chats met gedempte meldingen en gearchiveerde chats worden ook overgeslagen.

Je leesstatus en online status blijven ongemoeid: er wordt niets als gelezen gemarkeerd en je telefoon toont nieuwe berichten nog steeds als nieuw.

Dit staat los van [Telegram](telegram.md), waar je eigen bot je to-do's stuurt.

## Wat er kan worden verstuurd

Een tekstbericht naar een bestaande chat, alleen nadat je het op de to-do hebt goedgekeurd. Berichten worden één voor één verstuurd, met telkens een korte pauze ertussen.

Als een to-do via e-mail binnenkomt, maar je met die persoon op Telegram praat, zeg dat dan in de chat van de to-do. The Machine zoekt de bestaande chat met die persoon en zet het concept om naar Telegram, zodat je het kunt controleren en versturen. Er wordt nooit een nieuwe chat gestart.

Beweeg de muis over een bericht of houd het ingedrukt om met je gekoppelde Telegram-account een reactie te plaatsen. Kies dezelfde emoji opnieuw om de reactie te verwijderen, of kies een andere om de reactie te vervangen. De chat kan beperken welke emoji's zijn toegestaan.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **Chat**, en kies Telegram-chats.
2. Kies **Een QR-code scannen met Telegram op een ander apparaat**.
3. Open Telegram op je telefoon, ga naar Instellingen, Apparaten, kies **Een desktopapparaat koppelen** en scan de code.
4. Voer het cloudwachtwoord van je account in als daarom wordt gevraagd. Het wordt naar Telegram gestuurd en nergens opgeslagen.

Op een telefoon begint het formulier met **Een code voor je telefoonnummer aanvragen**, omdat je vanaf hetzelfde scherm geen QR-code kunt scannen. Je ziet waar Telegram de code naartoe heeft gestuurd: je Telegram-app op een ander apparaat, een sms of je e-mailadres voor inloggen. Geen code ontvangen? Druk op **Code opnieuw versturen**.

Op je eigen computer heb je ook een eigen Telegram-app-ID nodig. Maak er een aan via [my.telegram.org](https://my.telegram.org), onder API development tools, en vul de api_id en api_hash in het formulier in.

Of voer `assistant connect telegram` uit in een terminal en scan de code die daar verschijnt.

## Als de verbinding wegvalt

- **Uitgelogd bij Telegram**: Telegram heeft de login op dit apparaat beëindigd, of je hebt het apparaat op je telefoon uitgelogd. Druk op **Opnieuw koppelen** bij **Koppelingen**.
- **Telegram accepteert de app-ID niet meer**: Telegram accepteert de app-ID die deze Machine gebruikt niet meer. Er wordt niets gelezen of verstuurd totdat je op **Opnieuw koppelen** drukt en een eigen app-ID toevoegt.

Telegram kan logins van apps zoals The Machine beperken of beëindigen.

## Profielfoto's

The Machine vraagt Telegram om de profielfoto's van mensen in je Graph die er geen hebben, maximaal 50 per dag. Dit gebeurt via dezelfde login waarmee hij je chats leest, en alleen voor mensen in chats die hij leest. Er wordt niets naar hen verstuurd. Wie zijn of haar foto voor jou verbergt, blijft zonder profielfoto.

## Ontkoppelen

Open **Koppelingen**, open Telegram-chats, kies **Details** en daarna **Ontkoppelen**. Je Machine logt zichzelf uit bij Telegram en verwijdert wat hij voor Telegram heeft opgeslagen.

Je kunt de sessie ook op je telefoon beëindigen: open Telegram, ga naar Instellingen, Apparaten, tik op The Machine en beëindig de sessie.
