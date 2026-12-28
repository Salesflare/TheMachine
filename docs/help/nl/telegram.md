---
title: Telegram
area: connections
summary: Ontvang je to-do's in Telegram, met dezelfde knoppen als op het dashboard. Stel The Machine daar alles wat je wilt via je eigen bot. Optioneel.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: 2d385d0461f784bd
---
## Wat het doet

Ontvang je to-do's in Telegram, van je eigen bot en binnen je [werkuren](work-hours.md). Bij elke to-do staan de knoppen van het dashboard: **Doe het**, **Snoozen**, **Wijzigingen vragen**, **Als gedaan markeren**, **Niet nodig** en **Versturen** voor een vooraf opgesteld bericht. Wil je dat The Machine in plaats daarvan je Telegram-chats leest? Bekijk dan [Telegram-chats](telegram-chats.md).

Dit is optioneel: de telefoonapp stuurt dezelfde to-do's als meldingen.

## Wat het kan versturen

Alleen berichten van je eigen bot aan jou. Voor een bericht aan iemand anders moet je nog steeds toestemming geven bij de to-do.

## Koppelen

Op een gehoste Machine:

1. Stuur in Telegram een bericht naar @BotFather en stuur /newbot. Kopieer de token die je krijgt.
2. Open op je installatiepagina onder **Altijd meer toevoegen** Telegram, plak de token en druk op **Mijn bot toevoegen**.

Je kunt de bot toevoegen wanneer je wilt.

Op je eigen computer vraagt het installatieprogramma erom, of voer `assistant telegram on` uit met je Telegram-gebruikers-ID.

## Wat dit verandert in je OpenClaw

Alleen op je eigen computer en alleen zolang je to-do's via de bot van OpenClaw binnenkomen. De installer stelt eenmalig twee dingen in OpenClaw in, als je die zelf nog niet had ingesteld, en laat dat weten:

- Voorvertoningen van links uit (`channels.telegram.linkPreview`). Anders opent Telegram zelf de eerste link in een bericht, voordat je erop tikt.
- Een notitie van welk bericht een antwoord kreeg (`logging.audit.messages`), als je [Machine-status](gateway-log.md) hebt gekoppeld. Die blijft op je computer en bevat niet de berichttekst. Zo weet je dat een bericht onbeantwoord is gebleven.

Je kunt dit altijd terugzetten. The Machine stelt deze instellingen dan niet opnieuw in. Met een bot die alleen The Machine gebruikt (hieronder) heeft hij ze niet nodig en stelt hij ze ook niet in.

## Geef je to-do's een eigen bot

Zodra Telegram is ingesteld, kan The Machine een bot hebben die alleen hij gebruikt. De knoppen werken dan altijd en je kunt ook met een spraakbericht reageren op **Wijzigingen vragen**.

1. Stuur in Telegram een bericht naar @BotFather en stuur /newbot. Kopieer de token die je krijgt.
2. Ga naar Instellingen, **Meldingen**. Druk naast Telegram op **Instellen**, plak de token en druk op **Koppelen**.
3. Druk op **Telegram openen** en daarna op Start in de nieuwe bot. Alleen jij kunt dit doen: de bot reageert op niemand anders.

Vanaf dat moment ontvang je nieuwe to-do's, herinneringen en vragen daar. De nieuwste berichten in de oude bot krijgen een link naar het dashboard in plaats van knoppen. Je hoeft verder niets aan te passen in @BotFather.

## Vraag de bot alles

Typ of spreek in die bot wat je wilt weten, bijvoorbeeld: "Wat heb ik Sam beloofd?" De bot zoekt in je berichten, meetings, contacten en to-do's.

- Werk wordt meteen een to-do: "Schrijf Sam dat vrijdag goed is." Het resultaat krijg je terug in Telegram. Er wordt niets verstuurd zonder jouw akkoord.
- Foto's en bestanden: stuur er een mee met je vraag, of stuur een bericht door en zeg wat je ermee wilt doen.
- Als je Machine opnieuw opstart of Telegram niet beschikbaar is, krijg je het antwoord zodra beide weer werken.
- Typ gewoon iets om verder te gaan. De bot onthoudt de laatste berichten een week lang. Stuur /new om opnieuw te beginnen.

Voorbeelden van wat je kunt vragen: [Stel The Machine vragen in Slack en Telegram](ask-in-chat.md).

Met **Ontkoppelen** op dezelfde plek ga je terug naar de oude bot en verwijder je de token van je Machine.

## Verwijderen

- Op een gehoste Machine: druk op **Telegram ontkoppelen** op je installatiepagina. Je bot en de token worden van je Machine verwijderd.
- Op je eigen computer: `assistant telegram off`. Voeg `--remove-bot` toe om de bot ook te vergeten.

## De bot verwijderen in Telegram

Stuur @BotFather een bericht, stuur /deletebot en kies je bot.
