---
title: Uitgelogd bij een site
area: troubleshooting
summary: LinkedIn of X heeft je Machine uitgelogd. Log opnieuw in, eenmalig of blijvend.
covers:
code: machine/setup/browser_login.py, machine/setup/login_import.py, dashboard.html, dashboard/connections-signin.js, dashboard/connections-logins.js, dashboard/connections-login-import.js
order: 2
translated: 2ba766b04ed62988
---
Sites zoals LinkedIn en X worden gelezen in de eigen browser van je Machine. Soms logt een site je Machine uit.

## Opnieuw inloggen

Bij **Koppelingen** en bovenaan je to-do's staat dat je bent uitgelogd. Klik op **Log hier in** om in een klein venster op het dashboard in te loggen.

Vink **Bewaren voor de volgende keer** aan om de volgende keer met één tik opnieuw in te loggen. Het wachtwoord blijft versleuteld op je Machine en de AI ziet het nooit. Gebruik je meerdere accounts op één site? Met **Opslaan als** geef je dit account een naam (Werk, Privé). Als in de to-do niet staat welk account je moet gebruiken, vraagt het dialoogvenster dat aan je.

## Wachtwoorden en codes

Voer wachtwoorden zelf in. Tweestapscodes moet je ook zelf invoeren.

Opgeslagen logins staan onder **Koppelingen** en **Logins**. Met **Vergeten** verwijder je een login. **Importeren** haalt logins binnen vanuit een wachtwoordmanager, via de eigen exportpagina in de browser van je Machine of via een exportbestand.

## Als de site inloggen weigert of een robotcheck vraagt

LinkedIn, X en sites met een Cloudflare-controle weigeren vaak inloggen via een browser in de cloud. Op een gehoste Machine verschijnt dan **Inloggen via je thuisverbinding**. Hiermee open je je installatiepagina. Daar kan de browser van je Machine via Tailscale je thuisinternet gebruiken, of je eigen proxy. Log daarna opnieuw in.

Op je eigen computer heb je dit niet nodig: de browser gebruikt daar al je thuisverbinding.
