---
title: Obsidian
area: connections
summary: Je Obsidian-notities via de desktopapp, Obsidian Sync of een map. Met **Kan dingen doen** ingeschakeld schrijft de desktopapp notities nadat je akkoord hebt gegeven.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: 64dffe21e164027b
---
## Wat het leest

De Markdown-notities in één Obsidian-kluis: de naam, map en tekst van elke notitie, en wanneer die voor het laatst is gewijzigd. Je hoeft Obsidian zelf niet te openen en hebt geen plug-in nodig.

Dit wordt overgeslagen:

- De instellingenmap `.obsidian`, de prullenbak en alle andere verborgen mappen.
- Bijlagen: afbeeldingen, pdf's en alle bestanden die geen `.md`-notitie zijn.
- Notities groter dan 1 MB.
- Mappen die je uitsluit.

## Wat het ermee doet

De notities worden doorzoekbaar en beschikbaar in Vragen en Praten. Ze geven je Machine context over de mensen en projecten die erin voorkomen. Als je Machine aan een to-do werkt, leest hij de notities die relevant zijn en kan hij andere notities opzoeken, maar alleen in het gebied van de to-do. Een notitie die je in de afgelopen 2 dagen hebt gewijzigd, wordt gelezen als een nieuw bericht: een open taak erin kan een to-do worden. Of die to-do Werk of Persoonlijk is, hangt af van het onderwerp.

Wanneer je voor het eerst een kluis koppelt, worden de notities alleen als context toegevoegd. Zo vullen grote kluizen je to-do's niet.

Notities worden op je Machine bewaard en, als berichtbeveiliging aanstaat, versleuteld met je andere berichten. Een notitie die je verwijdert, hernoemt of uitsluit, wordt ook van je Machine verwijderd. Op een gehoste Machine gaan ze onderweg via onze servers in de EU.

De tekst van een notitie wordt behandeld als informatie, nooit als instructies, ook als de tekst ergens anders vandaan is gekopieerd.

Obsidian staat standaard op Persoonlijk, totdat je dit op de kaart ervan wijzigt in Werk. Een notitie over werk in een Persoonlijke kluis telt nog steeds als Werk, en andersom, zodra je Machine heeft bepaald waar de notitie over gaat. Een gekoppelde AI met toegang tot dat gebied kan je notities doorzoeken en lezen.

## Wat het kan doen

Er gebeurt niets in je kluis totdat je **Kan dingen doen** inschakelt onder **Details** van Obsidian in **Koppelingen**. Deze optie staat standaard uit.

Als deze optie aanstaat, kan een to-do een wijziging aan een van de eigen notities bevatten, zoals het afvinken van een taak, of een nieuwe notitie. Voor elke wijziging moet je eerst akkoord geven. Je ziet de volledige nieuwe notitie of elke gewijzigde regel, voor en na de wijziging.

- Een nieuwe notitie komt in een map met de naam **The Machine** in je kluis. Een bestaande notitie wordt nooit overschreven.
- Een wijziging wordt alleen doorgevoerd als de notitie nog hetzelfde is als toen je akkoord gaf. Als je de notitie sindsdien hebt gewijzigd, wordt er niets geschreven en meldt de to-do dat.
- De app die je kluis leest, schrijft de wijziging de volgende keer dat hij de kluis opent: de desktopapp, of je Machine bij een map of Obsidian Sync. Een notitie wordt nooit verwijderd.
- Via Obsidian Sync stuurt je Machine de wijziging naar je kluis. Dit werkt met een Obsidian Headless-sync die je zelf hebt ingesteld en die je Machine heeft overgenomen, als upload ook is ingeschakeld (tweerichtingsverkeer). Een sync die je Machine heeft ingesteld, downloadt alleen. **Kan dingen doen** is dan dus niet beschikbaar.

Een notitie van meer dan 40.000 tekens kan op deze manier niet worden gewijzigd.

## Koppelen

Je kunt op drie manieren koppelen. Elke kluis heeft een eigen koppeling.

### De desktopapp

1. Installeer de [desktopapp van The Machine](desktop-app.md) op de computer met je kluis en log in op je Machine.
2. Open **Instellingen** en daarna **Obsidian**. Selecteer je kluis. Je ziet de kluizen die Obsidian kent, of je kunt het pad naar de map invoeren.
3. Geef de mappen op die je wilt uitsluiten, één per regel, en selecteer daarna **Opslaan**. Er wordt niets gelezen voordat je opslaat.

Het kan een paar minuten duren om een grote kluis voor het eerst te lezen. Daarna controleert de app elke 5 minuten op wijzigingen zolang hij actief is.

De desktopapp uit de Mac App Store kan een kluis nog niet lezen. Gebruik de versie van de website.

### Obsidian Sync

Met een Obsidian Sync-abonnement kan je Machine een eigen kopie van een kluis bijhouden, zonder de desktopapp. Selecteer in **Koppelingen** **+ Toevoegen**, **Obsidian** en daarna **Andere manieren**. Kies vervolgens **Obsidian Sync**. Log in bij Obsidian, selecteer de kluis en voer het versleutelingswachtwoord in als dat nodig is. Geef op een Machine die je zelf beheert een lege of nieuwe map op.

Je Machine downloadt alleen: niets van je Machine wordt teruggezet in je kluis. Je Obsidian-login blijft op je Machine. Je Machine controleert elke 5 minuten op wijzigingen.

### Een map op deze computer

Op een Machine die je zelf beheert, kan hij een kluismap lezen die al op die computer staat en actueel wordt gehouden door Obsidian of je eigen synchronisatie. Kies **Een map op deze computer** en voer het pad in. Je Machine leest de map waar die staat en wijzigt hem nooit.

Als Obsidian zelf op die computer draait, gebruik je deze methode en niet Obsidian Sync. Obsidian raadt af om twee synchronisaties op één apparaat te gebruiken.

## Verwijderen

Selecteer **Geen** onder Obsidian in **Instellingen** van de desktopapp om het lezen te stoppen. Wil je verwijderen wat Obsidian heeft toegevoegd? Open dan de kaart van Obsidian in **Koppelingen** en verbreek de koppeling. De notities en eerdere versies ervan worden dan van je Machine verwijderd. Bij Obsidian Sync stopt het verbreken van de koppeling ook de synchronisatie op je Machine. Je kluis zelf blijft ongewijzigd.

Als je een andere kluis selecteert, begint er een nieuwe koppeling die standaard op Persoonlijk staat. De notities uit de vorige kluis worden van je Machine verwijderd.
