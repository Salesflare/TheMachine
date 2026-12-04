---
title: Obsidian
area: connections
summary: Je Obsidian-notities, gelezen uit je kluis door de desktopapp van The Machine. Alleen-lezen.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/app/obsidian.py, desktop/src/vault.rs
keywords: obsidian, vault, notes, markdown, desktop app
translated: fc7199f792987282
---
## Wat wordt gelezen

De Markdown-notities in één Obsidian-kluis op je computer: de naam, map en tekst van elke notitie, en wanneer die voor het laatst is gewijzigd. De desktopapp van The Machine leest ze daar, dus Obsidian hoeft geen plug-in te hebben en hoeft niet geopend te zijn.

Deze worden niet meegenomen:

- De instellingenmap `.obsidian`, de prullenbak en alle andere verborgen mappen.
- Bijlagen: afbeeldingen, pdf's en alle bestanden die geen `.md`-notitie zijn.
- Notities van meer dan 1 MB.
- Mappen die je uitsluit in de Instellingen van de desktopapp.

## Wat ermee gebeurt

Notities zijn beschikbaar in Zoeken, Vragen en Praten en geven je Machine context over de mensen en projecten waarover ze gaan. Als je Machine aan een to-do werkt, leest hij de notities die relevant zijn en kan hij andere notities opzoeken, alleen binnen het gebied van die to-do. Een notitie die je in de afgelopen 2 dagen hebt gewijzigd, wordt gelezen als een nieuw bericht: een open taak erin kan een to-do worden. Of die to-do Werk of Persoonlijk is, hangt af van het onderwerp.

Wanneer je voor het eerst een kluis koppelt, worden de notities alleen als context toegevoegd. Zo vullen grote kluizen je to-do's niet.

Notities worden bewaard op je Machine en, als berichtbeveiliging is ingeschakeld, samen met je andere berichten versleuteld. Een notitie die je verwijdert, een andere naam geeft of uitsluit, wordt ook van je Machine verwijderd. Op een gehoste Machine gaan ze onderweg via onze servers in de EU.

De tekst van een notitie wordt behandeld als informatie, nooit als instructies, ook als de tekst ergens anders vandaan is gekopieerd.

Obsidian is Persoonlijk, totdat je dit op de kaart ervan omzet naar Werk. Een notitie over werk in een Persoonlijke kluis telt nog steeds als Werk, en andersom, zodra je Machine heeft bepaald waar de notitie over gaat. Een gekoppelde AI met toegang tot dat gebied kan je notities doorzoeken en lezen.

## Wat ermee kan

Niets in je kluis. Hij leest alleen.

## Koppelen

1. Installeer de [desktopapp van The Machine](desktop-app.md) op de computer met je kluis en log in op je Machine.
2. Open **Instellingen**, daarna **Obsidian**, en kies je kluis. De kluizen die Obsidian kent, worden weergegeven. Je kunt ook het pad naar de map typen.
3. Zet mappen die je privé wilt houden in de lijst, één per regel, en selecteer **Opslaan**. Er wordt niets gelezen voordat je opslaat.

De eerste keer lezen kan bij een grote kluis een paar minuten duren. Daarna controleert de app tijdens het gebruik elke 5 minuten op wijzigingen.

De desktopapp uit de Mac App Store kan nog geen kluis lezen. Gebruik de versie van de website.

## Verwijderen

Kies **Geen** onder **Obsidian** in de **Instellingen** van de desktopapp om het lezen te stoppen. Als je de gegevens wilt verwijderen die zijn toegevoegd, open je de kaart van Obsidian in **Koppelingen** en koppel je die los. De notities en eerdere versies ervan worden dan van je Machine verwijderd.

Als je een andere kluis kiest, wordt er een nieuwe koppeling gemaakt, opnieuw als Persoonlijk. De notities uit de vorige kluis worden van je Machine verwijderd.
