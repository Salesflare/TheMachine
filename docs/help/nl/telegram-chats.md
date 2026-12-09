---
title: Telegram-chats
area: connections
summary: Je Telegram-chats en kleine groepen lezen als apparaat van je eigen account. Berichten worden pas verstuurd nadat je ze hebt goedgekeurd.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 2ef46f47031fad61
---
## Wat wordt gelezen

Je privéchats en groepen met maximaal 50 mensen, als ingelogd apparaat van je eigen Telegram-account, net als Telegram Desktop. Bij het koppelen worden de laatste 7 dagen gelezen en daarna nieuwe berichten. Een nieuw bericht staat binnen ongeveer 15 seconden op je Machine.

Kanalen, bots, Opgeslagen berichten en serviceberichten van Telegram worden nooit gelezen. Chats met meldingen uit en gearchiveerde chats worden ook overgeslagen.

Je leesstatus en onlinestatus blijven ongewijzigd: niets wordt als gelezen gemarkeerd en je telefoon toont nieuwe berichten nog steeds als nieuw.

Dit staat los van [Telegram](telegram.md), waar je eigen bot je to-do's stuurt.

## Wat kan worden verstuurd

Een tekstbericht in een bestaande chat, maar alleen nadat je het op de to-do hebt goedgekeurd. Berichten worden één voor één verstuurd, met een pauze ertussen.

Kwam een to-do per e-mail binnen, maar praat je met die persoon via Telegram? Laat dat dan weten in de chat van de to-do. The Machine zoekt je bestaande chat met die persoon en zet het concept om naar Telegram, zodat je het kunt bekijken en versturen. Er wordt nooit een nieuwe chat gestart.

## Koppelen

1. Open in het dashboard **Koppelingen**, dan **Chat**, en kies Telegram-chats.
2. Kies **Een QR-code scannen met Telegram op een ander apparaat**.
3. Open op je telefoon Telegram en ga naar Instellingen, Apparaten, **Desktopapparaat koppelen**. Scan daarna de code.
4. Heeft je account een cloudwachtwoord? Vul het dan in wanneer daarom wordt gevraagd. Het wordt naar Telegram gestuurd en nooit opgeslagen.

Op een telefoon staat **Een code voor je telefoonnummer aanvragen** bovenaan het formulier, omdat je vanaf hetzelfde scherm geen QR-code kunt scannen. Je ziet waar Telegram de code naartoe heeft gestuurd: de Telegram-app op een ander apparaat, een sms of je e-mailadres voor logins. Geen code ontvangen? Druk op **Code opnieuw versturen**.

Op je eigen computer heb je ook een eigen Telegram-app-ID nodig. Maak er een aan op [my.telegram.org](https://my.telegram.org), onder API development tools, en vul de api_id en api_hash in het formulier in.

Of voer `assistant connect telegram` uit in een terminal en scan de code die daar wordt getoond.

## Als de verbinding wegvalt

- **Uitgelogd bij Telegram**: Telegram heeft de login van dit apparaat beëindigd, of je hebt het apparaat uitgelogd op je telefoon. Druk in **Koppelingen** op **Opnieuw koppelen**.
- **Telegram accepteert de app-ID niet meer**: Telegram accepteert de app-ID die deze Machine gebruikt niet meer. Er wordt niets gelezen of verstuurd totdat je op **Opnieuw koppelen** drukt en een eigen app-ID toevoegt.

Telegram kan logins vanuit apps zoals The Machine beperken of beëindigen.

## Profielfoto's

The Machine vraagt Telegram om profielfoto's van mensen in je Graph die er nog geen hebben, maximaal 50 per dag. Dat gebeurt via dezelfde login waarmee je chats worden gelezen, en alleen voor mensen in chats die worden gelezen. Er wordt niets naar hen verstuurd. Wie de foto voor jou verbergt, blijft zonder foto.

## Verwijderen

Ga naar **Koppelingen**, open Telegram-chats en kies **Details**. Druk daarna op **Ontkoppelen**. Je Machine logt zichzelf uit bij Telegram en verwijdert de gegevens die voor Telegram zijn bewaard.

Je kunt de sessie ook op je telefoon beëindigen: open Telegram, ga naar Instellingen, Apparaten, tik op The Machine en beëindig de sessie.
