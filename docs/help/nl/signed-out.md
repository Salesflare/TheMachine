---
title: Uitgelogd bij een site
area: troubleshooting
summary: LinkedIn of X heeft je Machine uitgelogd. Log opnieuw in, eenmalig of blijvend.
covers:
code: browser_login.py, machine/setup/login_import.py, dashboard.html, dashboard/connections-signin.js, dashboard/connections-logins.js, dashboard/connections-login-import.js
order: 2
translated: 3b7fe95c562e7017
---
Je Machine leest sites zoals LinkedIn en X in zijn eigen browser. Soms logt een site je uit.

## Opnieuw inloggen

Bij **Koppelingen** en bovenaan je to-do's zie je dat je bent uitgelogd. Klik op **Log hier in** en log in via een klein venster op het dashboard.

Selecteer **Bewaren voor de volgende keer** om de volgende keer met één tik weer in te loggen. Het wachtwoord blijft versleuteld op je Machine en de AI ziet het nooit. Gebruik je meerdere accounts op één site, dan geef je deze login met **Opslaan als** een naam (Werk, Privé). Als niet in de to-do staat welk account je moet gebruiken, vraagt het venster dat aan je.

## Wachtwoorden en codes

Vul wachtwoorden zelf in. Ook codes voor tweestapsverificatie moet je zelf invoeren.

Opgeslagen logins staan onder **Koppelingen**, **Logins**. Met **Vergeten** verwijder je er een. Met **Importeren** haal je ze binnen vanuit een wachtwoordmanager, via de eigen exportpagina daarvan in de browser van je Machine of via een exportbestand.

## Als de site inloggen weigert of een robotcontrole vraagt

LinkedIn, X en sites met een Cloudflare-controle weigeren vaak inloggen via een browser in de cloud. Op een gehoste Machine zie je dan **Inloggen via je thuisverbinding**. Daarmee open je je installatiepagina. Via Tailscale of je eigen proxy kan de browser van je Machine dan verbinding maken via je thuisinternet. Log daarna opnieuw in.

Op je eigen computer heb je dit niet nodig: de browser is al thuis.
