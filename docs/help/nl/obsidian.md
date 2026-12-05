---
title: Obsidian
area: connections
summary: Je Obsidian-notities, gelezen uit je kluis door de desktopapp van The Machine, via Obsidian Sync of uit een map op de computer van je Machine. Alleen-lezen.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, desktop/src/vault.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: b81df815a7f7de61
---
## Wat er wordt gelezen

De Markdown-notities in één Obsidian-kluis: de naam, map en tekst van elke notitie, en wanneer die voor het laatst is gewijzigd. Obsidian hoeft zelf geen plugin te hebben en hoeft niet geopend te zijn.

Dit wordt overgeslagen:

- De instellingenmap `.obsidian`, de prullenbak en alle andere verborgen mappen.
- Bijlagen: afbeeldingen, pdf's en alle bestanden die geen `.md`-notitie zijn.
- Notities van meer dan 1 MB.
- Mappen die je uitsluit.

## Wat ermee gebeurt

Notities zijn beschikbaar in Zoeken, Vragen en Praten en geven je Machine context over de mensen en projecten die erin voorkomen. Als je Machine aan een to-do werkt, leest hij de notities die daarvoor relevant zijn en kan hij andere notities opzoeken, maar alleen in het gebied van die to-do. Een notitie die je in de afgelopen 2 dagen hebt gewijzigd, wordt gelezen als een nieuw bericht: een openstaande taak erin kan een to-do worden. Of die to-do Werk of Persoonlijk is, hangt af van het onderwerp.

Wanneer je voor het eerst een kluis koppelt, worden de notities alleen als context toegevoegd. Zo raakt je to-do-lijst niet vol door een grote kluis.

Notities worden op je Machine bewaard en, als berichtbeveiliging aanstaat, samen met je andere berichten versleuteld. Een notitie die je verwijdert, hernoemt of uitsluit, wordt ook van je Machine verwijderd. Op een gehoste Machine lopen de notities onderweg via onze servers in de EU.

De tekst van een notitie wordt behandeld als informatie, nooit als instructies, ook als er tekst in staat die ergens anders vandaan is gekopieerd.

Obsidian is Persoonlijk totdat je dit op de kaart ervan wijzigt in Werk. Een notitie over werk in een Persoonlijke kluis telt nog steeds als Werk, en andersom, zodra je Machine heeft vastgesteld waar de notitie over gaat. Een gekoppelde AI met toegang tot dat gebied kan je notities doorzoeken en lezen.

## Wat ermee kan

Niets in je kluis. Je Machine leest die alleen.

## Koppelen

Je kunt op drie manieren koppelen. Elke kluis heeft een eigen koppeling.

### De desktopapp

1. Installeer [de desktopapp van The Machine](desktop-app.md) op de computer met je kluis en log in op je Machine.
2. Open **Instellingen**, vervolgens **Obsidian**, en kies je kluis. De kluizen die Obsidian kent, staan in de lijst. Je kunt ook het pad naar de map invoeren.
3. Geef de mappen op die je privé wilt houden, één per regel, en selecteer **Opslaan**. Er wordt niets gelezen voordat je opslaat.

Het eerste inlezen kan bij een grote kluis een paar minuten duren. Daarna controleert de app elke 5 minuten op wijzigingen zolang die actief is.

De desktopapp uit de Mac App Store kan een kluis nog niet lezen. Gebruik de versie van de website.

### Obsidian Sync

Met een Obsidian Sync-abonnement kan je Machine zelf een kopie van een kluis bijhouden, zonder de desktopapp. Selecteer onder **Koppelingen** **+ Toevoegen**, **Obsidian** en vervolgens **Andere manieren**. Kies **Obsidian Sync**. Log in bij Obsidian, kies de kluis en voer het wachtwoord voor de versleuteling in als dat nodig is. Geef op een Machine die je zelf beheert een lege of nieuwe map op.

Je Machine downloadt alleen: niets van je Machine gaat terug naar je kluis. Je Obsidian-login blijft op je Machine. Je Machine controleert elke 5 minuten op wijzigingen.

### Een map op deze computer

Een Machine die je zelf beheert, kan een kluis lezen uit een map die al op de computer staat en die door Obsidian of met je eigen synchronisatie up-to-date wordt gehouden. Kies **Een map op deze computer** en voer het pad in. Je Machine leest de map zoals die is en verandert er nooit iets aan.

Als Obsidian zelf op die computer draait, gebruik dan deze manier en niet Obsidian Sync. Obsidian raadt af om twee synchronisaties op één apparaat te gebruiken.

## Verwijderen

Selecteer **Geen** onder Obsidian in de **Instellingen** van de desktopapp om het lezen te stoppen. Wil je verwijderen wat je Machine heeft toegevoegd, open dan de Obsidian-kaart onder **Koppelingen** en verbreek de koppeling. De notities en eerdere versies ervan worden dan van je Machine verwijderd. Bij Obsidian Sync stopt ook de synchronisatie op je Machine zodra je de koppeling verbreekt. Je kluis zelf blijft ongewijzigd.

Als je een andere kluis kiest, wordt er een nieuwe koppeling gemaakt, standaard als Persoonlijk. De notities uit de vorige kluis worden van je Machine verwijderd.
