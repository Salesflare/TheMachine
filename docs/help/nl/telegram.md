---
title: Telegram
area: connections
summary: Ontvang je to-do's op Telegram, met dezelfde knoppen als op het dashboard. Stel alles in via een eigen bot en stel The Machine daar al je vragen. Optioneel.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: d51225b1e54e4973
---
## Wat het doet

Ontvang je to-do's op Telegram via een eigen bot, tijdens je [werkuren](work-hours.md). Bij elke to-do staan de knoppen van het dashboard: **Doe het**, **Snoozen**, **Wijzigingen vragen**, **Als gedaan markeren**, **Niet nodig** en **Versturen** voor een klaargezet bericht. Wil je dat The Machine je Telegram-chats leest? Bekijk dan [Telegram-chats](telegram-chats.md).

Dit is optioneel: de telefoonapp stuurt dezelfde to-do's als meldingen.

## Wat het kan versturen

Alleen berichten aan jou, via je eigen bot. Voor een bericht aan iemand anders heb je nog steeds je goedkeuring nodig bij de to-do.

## Koppelen

Op een gehoste Machine:

1. Stuur in Telegram een bericht naar @BotFather en stuur /newbot. Kopieer de token die je krijgt.
2. Open op je installatiepagina onder **Altijd meer toevoegen** Telegram, plak de token en druk op **Mijn bot toevoegen**.

Je kunt dit op elk moment doen.

Op je eigen computer vraagt het installatieprogramma om de token. Je kunt ook `assistant telegram on` uitvoeren met je Telegram-gebruikers-ID.

## Geef je to-do's een eigen bot

Zodra Telegram is ingesteld, kan The Machine een bot krijgen die alleen hij gebruikt. De knoppen werken dan altijd en je kunt ook met een spraakbericht reageren op **Wijzigingen vragen**.

1. Stuur in Telegram een bericht naar @BotFather en stuur /newbot. Kopieer de token die je krijgt.
2. Ga naar **Instellingen** en **Meldingen**. Druk naast Telegram op **Instellen**, plak de token en druk op **Koppelen**.
3. Druk op **Telegram openen** en daarna op Start in de nieuwe bot. Alleen jij kunt dit doen: de bot antwoordt niemand anders.

Vanaf dan komen nieuwe to-do's, herinneringen en vragen daar binnen. Bij de nieuwste berichten in de oude bot worden de knoppen vervangen door een link naar het dashboard. Je hoeft verder niets te veranderen bij @BotFather.

## Stel de bot al je vragen

Typ of spreek in die bot wat je wilt weten, bijvoorbeeld: ‘Wat heb ik Sam beloofd?’ De bot doorzoekt je berichten, meetings, contacten en to-do's.

- Werk wordt meteen een to-do: ‘Schrijf Sam dat vrijdag goed uitkomt.’ Je krijgt het resultaat terug in Telegram. Er wordt niets verstuurd zonder jouw akkoord.
- Foto's en bestanden: stuur er een mee met je vraag, of stuur een bericht door en zeg wat je ermee wilt doen.
- Als je Machine opnieuw opstart of Telegram niet werkt, krijg je het antwoord zodra ze weer werken.
- Typ gewoon een bericht om verder te gaan. De bot onthoudt de laatste berichten een week lang. Stuur /new om opnieuw te beginnen.

Met **Ontkoppelen** op dezelfde plek ga je terug naar de oude bot en wordt de token van je Machine verwijderd.

## Verwijderen

- Op een gehoste Machine: druk op **Telegram ontkoppelen** op je installatiepagina. Je bot en de token worden van je Machine verwijderd.
- Op je eigen computer: `assistant telegram off`. Voeg `--remove-bot` toe om de bot ook te vergeten.

## De bot verwijderen in Telegram

Stuur @BotFather een bericht, stuur /deletebot en kies je bot.
