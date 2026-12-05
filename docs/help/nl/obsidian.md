---
title: Obsidian
area: connections
summary: Je Obsidian-notities via de desktop-app, Obsidian Sync of een map. Als **Kan dingen doen** is ingeschakeld, schrijft de desktop-app notities nadat je akkoord hebt gegeven.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: dadb696468da9335
---
## Wat wordt gelezen

De Markdown-notities in één Obsidian-kluis: de naam, map en tekst van elke notitie, en wanneer die voor het laatst is gewijzigd. Obsidian zelf hoeft geen plugin te hebben en hoeft niet open te staan.

Dit wordt niet meegenomen:

- De instellingenmap `.obsidian`, de prullenbak en alle andere verborgen mappen.
- Bijlagen: afbeeldingen, pdf's en alle bestanden die geen `.md`-notitie zijn.
- Notities van meer dan 1 MB.
- Mappen die je uitsluit.

## Wat ermee gebeurt

Notities worden meegenomen in Zoeken, Vraag en Praat, en geven je Machine context over de mensen en projecten die erin staan. Als je Machine aan een to-do werkt, leest hij de notities die daarvoor relevant zijn en kan hij andere notities opzoeken, maar alleen in het gebied van de to-do. Een notitie die je in de afgelopen 2 dagen hebt gewijzigd, wordt behandeld als een nieuw bericht: een openstaande taak erin kan een to-do worden. Of die to-do Werk of Persoonlijk is, hangt af van waar die over gaat.

Wanneer je voor het eerst een kluis koppelt, worden de notities alleen als context meegenomen. Zo raakt je lijst met to-do's niet overvol door een grote kluis.

Notities worden op je Machine bewaard en, als berichtbeveiliging aanstaat, net als je andere berichten versleuteld. Een notitie die je verwijdert, hernoemt of uitsluit, wordt ook van je Machine verwijderd. Op een gehoste Machine lopen ze onderweg via onze servers in de EU.

De tekst van een notitie wordt behandeld als informatie, nooit als instructie. Dat geldt ook voor tekst die ergens anders vandaan is gekopieerd.

Obsidian staat standaard op Persoonlijk, totdat je dit op de kaart op Werk zet. Een notitie over werk in een kluis die op Persoonlijk staat, telt nog steeds als Werk, en andersom, zodra je Machine heeft vastgesteld waar de notitie over gaat. Een gekoppelde AI met toegang tot dat gebied kan je notities doorzoeken en lezen.

## Wat ermee kan

Er gebeurt niets in je kluis totdat je **Kan dingen doen** inschakelt onder **Details** van Obsidian in **Koppelingen**. Deze optie staat standaard uit.

Als de optie aanstaat, kan een to-do een wijziging aan een van de eigen notities bevatten, bijvoorbeeld een taak afvinken, of een nieuwe notitie bevatten. Je moet elke wijziging eerst goedkeuren. Je ziet de volledige nieuwe notitie, of elke gewijzigde regel met de oude en nieuwe tekst.

- Een nieuwe notitie komt in een map met de naam **The Machine** in je kluis. Een bestaande notitie wordt nooit overschreven.
- Een wijziging wordt alleen aangebracht als de notitie nog hetzelfde is als toen je de wijziging goedkeurde. Heb je de notitie sindsdien veranderd, dan wordt er niets geschreven en laat de to-do dat weten.
- De app die je kluis uitleest, schrijft de wijziging weg wanneer die de kluis de volgende keer controleert: de desktop-app, of je Machine bij een map of Obsidian Sync. Er wordt nooit een notitie verwijderd.
- Via Obsidian Sync stuurt je Machine de wijziging naar je kluis. Dit werkt met Obsidian Headless Sync die je zelf hebt ingesteld en die je Machine heeft overgenomen, als die ook is ingesteld om wijzigingen te uploaden (bidirectioneel). Een synchronisatie die je Machine heeft ingesteld, downloadt alleen. Daarom is **Kan dingen doen** daarbij niet beschikbaar.

Een notitie van meer dan 40.000 tekens kan niet op deze manier worden gewijzigd.

## Koppelen

Selecteer in **Koppelingen** **+ Toevoegen** en daarna **Obsidian**. Op de pagina staan alle manieren om te koppelen: **Obsidian Sync**, de **Desktop-app** en, op een Machine die je zelf beheert, **Een map op deze computer**. Elke kluis is een aparte koppeling.

### De desktop-app

1. Installeer [de desktop-app van The Machine](desktop-app.md) op de computer met je kluis en log in op je Machine.
2. Open **Instellingen** en daarna **Obsidian**, en kies je kluis. Je ziet de kluizen die Obsidian kent, of je kunt het pad naar de map invoeren.
3. Voer de mappen die je privé wilt houden in, één per regel, en selecteer **Opslaan**. Er wordt niets gelezen voordat je opslaat.

Het eerste inlezen kan bij een grote kluis een paar minuten duren. Daarna controleert de app elke 5 minuten op wijzigingen zolang die actief is.

De desktop-app uit de Mac App Store kan een kluis nog niet lezen. Gebruik de versie van de website.

### Obsidian Sync

Met een Obsidian Sync-abonnement kan je Machine een eigen kopie van een kluis bijhouden, zonder de desktop-app. Selecteer **Instellen** onder **Obsidian Sync**. Log in bij Obsidian, kies de kluis en voer het versleutelingswachtwoord in als dat nodig is. Geef op een Machine die je zelf beheert een lege of nieuwe map op.

Je Machine downloadt alleen: niets wat erop staat, wordt teruggestuurd naar je kluis. Je Obsidian-login blijft op je Machine. Je Machine controleert elke 5 minuten op wijzigingen.

### Een map op deze computer

Op een Machine die je zelf beheert, kan hij een map van een kluis lezen die al op die computer staat en actueel wordt gehouden door Obsidian of door je eigen synchronisatie. Selecteer **Instellen** onder **Een map op deze computer** en voer het pad in. Je Machine leest de map op de huidige locatie en wijzigt die alleen als **Kan dingen doen** aanstaat.

Als Obsidian zelf op die computer draait, gebruik dan deze methode en niet Obsidian Sync. Obsidian raadt af om twee synchronisaties op één apparaat te gebruiken.

## Ontkoppelen

Kies **Geen** onder **Obsidian** in **Instellingen** van de desktop-app om het inlezen te stoppen. Wil je ook verwijderen wat er is ingelezen, open dan de Obsidian-kaart in **Koppelingen** en ontkoppel Obsidian. De notities en eerdere versies ervan worden dan van je Machine verwijderd. Bij Obsidian Sync stopt het ontkoppelen ook de synchronisatie op je Machine. Je kluis zelf blijft ongewijzigd.

Als je een andere kluis kiest, begint er een nieuwe koppeling die weer op Persoonlijk staat. De notities van de vorige kluis worden van je Machine verwijderd.
