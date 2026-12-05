---
title: Obsidian
area: connections
summary: Je Obsidian-notities via de desktop-app, Obsidian Sync of een map. Als Notities bewerken die je goedkeurt is ingeschakeld, schrijft de desktop-app notities nadat je akkoord hebt gegeven.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: c14d45d853df0b2e
---
## Wat er wordt gelezen

De Markdown-notities in één Obsidian-vault: de naam, map en tekst van elke notitie, en wanneer die voor het laatst is gewijzigd. Obsidian hoeft zelf geen plug-in te hebben en hoeft niet geopend te zijn.

Deze gegevens worden niet gelezen:

- De instellingenmap `.obsidian`, de prullenbak en alle andere verborgen mappen.
- Bijlagen: afbeeldingen, pdf’s en alle bestanden die geen `.md`-notitie zijn.
- Notities van meer dan 1 MB.
- Mappen die je uitsluit.

## Wat ermee gebeurt

De notities worden doorzoekbaar en beschikbaar in Vragen en Praten. Ze geven je Machine context over de mensen en projecten die erin worden genoemd. Als je Machine aan een to-do werkt, leest hij de notities die daarvoor relevant zijn en kan hij andere notities opzoeken, maar alleen in de omgeving van die to-do. Een notitie die je in de afgelopen 2 dagen hebt gewijzigd, wordt behandeld als een nieuw bericht: een open taak erin kan een to-do worden. Of die to-do Werk of Persoonlijk is, hangt af van het onderwerp.

Wanneer je voor het eerst een vault koppelt, worden de notities alleen als context toegevoegd. Zo komen je to-do’s niet vol te staan met notities uit een grote vault.

Notities worden op je Machine bewaard en versleuteld met je andere berichten als berichtbeveiliging is ingeschakeld. Een notitie die je verwijdert, hernoemt of uitsluit, wordt ook van je Machine verwijderd. Op een gehoste Machine gaan de notities onderweg via onze servers in de EU.

De tekst van een notitie wordt behandeld als informatie, nooit als instructies. Dat geldt ook voor tekst die ergens anders vandaan is gekopieerd.

Obsidian is Persoonlijk totdat je het op de kaart wijzigt in Werk. Een notitie over werk in een Persoonlijke vault telt nog steeds als Werk, en andersom, zodra je Machine heeft bepaald waar de notitie over gaat. Een gekoppelde AI met toegang tot die omgeving kan je notities doorzoeken en lezen.

## Wat ermee kan

Er gebeurt niets in je vault totdat je **Notities bewerken die je goedkeurt** inschakelt onder **Details** van Obsidian in **Koppelingen**. Deze optie staat standaard uit.

Als de optie is ingeschakeld, kan een to-do een wijziging aan een van de bijbehorende notities bevatten, bijvoorbeeld een taak afvinken, of een nieuwe notitie bevatten. Je moet elke wijziging goedkeuren. Je ziet de volledige nieuwe notitie, of elke gewijzigde regel met de tekst ervoor en erna.

- Een nieuwe notitie wordt in een map met de naam **The Machine** in je vault geplaatst, nooit over een bestaande notitie heen.
- Een wijziging wordt alleen toegepast als de notitie nog hetzelfde is als toen je de wijziging goedkeurde. Als je de notitie sindsdien hebt gewijzigd, wordt er niets opgeslagen en meldt de to-do dat.
- De app of je Machine schrijft de wijziging wanneer die de vault de volgende keer leest. Dat kan de desktop-app zijn, of je Machine als je een map of Obsidian Sync gebruikt. Er wordt nooit een notitie verwijderd.
- Via Obsidian Sync stuurt je Machine de wijziging terug naar je vault. Dat werkt met een Obsidian Headless-sync die je zelf hebt ingesteld en die je Machine heeft overgenomen, als die ook is ingesteld om wijzigingen te uploaden (bidirectioneel). Een sync die je Machine zelf heeft ingesteld, downloadt alleen. Daarom heeft die geen optie **Notities bewerken die je goedkeurt**.

Een notitie van meer dan 40.000 tekens kan op deze manier niet worden gewijzigd.

## Koppelen

Selecteer **+ Toevoegen** in **Koppelingen** en daarna **Obsidian**. Op de pagina zie je alle manieren om te koppelen: **Obsidian Sync**, de **Desktop-app** en, op een Machine die je zelf beheert, **Een map op deze computer**. Elke vault is een aparte koppeling.

### De desktop-app

1. Installeer [de desktop-app van The Machine](desktop-app.md) op de computer met je vault en log in op je Machine.
2. Open **Instellingen**, daarna **Obsidian**, en kies je vault. De app toont de vaults die Obsidian kent. Je kunt ook het pad naar de map invoeren.
3. Zet de mappen die je privé wilt houden op de uitsluitlijst, één per regel, en selecteer **Opslaan**. Er wordt niets gelezen voordat je opslaat.

Het eerste inlezen kan bij een grote vault een paar minuten duren. Daarna zoekt de app elke 5 minuten naar wijzigingen zolang die actief is.

De desktop-app uit de Mac App Store kan een vault nog niet lezen. Gebruik de versie van de website.

### Obsidian Sync

Met een Obsidian Sync-abonnement kan je Machine een eigen kopie van een vault bijhouden, zonder de desktop-app. Selecteer **Instellen** onder **Obsidian Sync**. Log in bij Obsidian, kies de vault en voer het wachtwoord voor versleuteling in als dat nodig is. Geef op een Machine die je zelf beheert een lege of nieuwe map op.

Je Machine downloadt alleen: niets van wat hij heeft, wordt teruggestuurd naar je vault. Een notitie die uit je vault is verwijderd, kan nog op je Machine staan totdat die de vault opnieuw leest. Je Obsidian-login blijft op je Machine. Een nieuwe koppeling synchroniseert elke minuut, vanaf het moment dat je Machine start, en probeert het na een fout vanzelf opnieuw. Op de Obsidian-kaart zie je wat er misging.

Synchroniseer je al een vault met Obsidian Headless op die computer? Dan vult je Machine die map aan en neemt hij die sync over zoals die is ingesteld, ook als die uploads uitvoert. Tijdens het instellen zie je welke sync volgens de app van jou is. Je moet die zelf stoppen en uitschakelen, zodat er nooit meer dan één sync op de map actief is.

Je Machine controleert of je oude sync is gestopt, maar je moet ook alles uitschakelen waardoor die opnieuw kan starten.

Je Machine neemt nooit een map over die geen notities bevat, of die in de map van een andere sync staat of zo’n map bevat. Als die sync uploads uitvoert, start je Machine de sync niet zolang bestanden die je oude sync had, ontbreken in de map, bijvoorbeeld na een gedeeltelijk herstel. Later stopt je Machine de sync als er ineens veel bestanden ontbreken. Je ziet dat op de kaart. Je Machine stelt die vault nooit opnieuw in een andere map in.

### Een map op deze computer

Op een Machine die je zelf beheert, kan hij een vault-map lezen die al op de computer staat en actueel wordt gehouden door Obsidian of je eigen sync. Selecteer **Instellen** onder **Een map op deze computer** en voer het pad in. De map wordt op de huidige locatie gelezen en alleen gewijzigd als **Notities bewerken die je goedkeurt** is ingeschakeld.

Als Obsidian zelf op die computer draait, gebruik dan deze optie en niet Obsidian Sync. Obsidian raadt af om twee syncs op één apparaat te gebruiken.

## Verwijderen

Kies **Geen** onder Obsidian in **Instellingen** van de desktop-app om het lezen te stoppen. Wil je verwijderen wat er is ingelezen? Open dan de Obsidian-kaart in **Koppelingen** en verbreek de koppeling. De notities en eerdere versies ervan worden van je Machine verwijderd. Bij Obsidian Sync wordt ook de sync op je Machine beëindigd. Je vault zelf blijft ongewijzigd.

Als je een andere vault kiest, wordt een nieuwe koppeling gemaakt die weer op Persoonlijk staat. De notities uit de vorige vault worden van je Machine verwijderd.
