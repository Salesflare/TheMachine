---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten werden im eigenen Browser deiner Machine gelesen, in dem du angemeldet bist. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: ada624dcd6942f0d
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie gelegentlich während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in archivierten Unterhaltungen und Nachrichtenanfragen werden erfasst. Spam bleibt außen vor.

Im [Posteingang](inbox.md) markiert **Gelesen** die letzte Nachricht, die LinkedIn als gelesen meldet. The Machine verwendet nur Lesebestätigungen, die LinkedIn bei der üblichen Synchronisierung bereitstellt. Wenn LinkedIn keine Bestätigung weitergibt, erscheint keine Markierung **Gelesen**.

## Titel und Unternehmen

Außerdem hält sie die Titel und Unternehmen deiner LinkedIn-Verbindungen aktuell, die bereits in deinem Graph eingetragen sind. Dafür nutzt sie deine Verbindungsliste. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Wenn sich der Titel oder das Unternehmen einer Person ändert, erscheint ein entsprechender Eintrag in ihrem Zeitstrahl, zum Beispiel „Jetzt Head of Sales bei Acme, zuvor Sales Lead bei Acme“.

Der Titel stammt aus der Überschrift des Profils, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, und ist nie ein Slogan. Sie findet Personen anhand ihres Profil-Links oder anhand von Name und Unternehmen. Wenn es kein Unternehmen zum Abgleichen gibt, reicht ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf der Profilseite siehst du auch, seit wann ihr verbunden seid.

Sie liest sehr langsam: eine Seite nach der anderen, mit mehreren Minuten Abstand und nur ein paar Dutzend Seiten pro Tag, ausschließlich tagsüber. Für etwa 3.000 Verbindungen braucht sie ungefähr vier Tage. Wenn LinkedIn den Zugriff einschränkt, wartet sie bis zum nächsten Tag.

## Was sie senden kann

Eine Antwort im [Posteingang](inbox.md), wenn du auf „**Senden**“ tippst, oder eine Nachricht, die du für eine Aufgabe freigibst. Antworten im Posteingang werden der Reihe nach über den angemeldeten Browser deiner Machine gesendet. Dabei können Antworten im Hintergrund einen Tab wiederverwenden, während deine Machine ältere Nachrichten liest. Wenn LinkedIn eine Antwort nicht bestätigt, prüft deine Machine, ob sie angekommen ist, ohne sie erneut zu senden.

Die LinkedIn-Begrüßung unten folgt nach deiner Freigabe der dafür vorgesehenen Abfolge.

LinkedIn bietet dafür keine offizielle Möglichkeit. Das Lesen und gelegentliche Senden einer von dir freigegebenen Nachricht verursacht sehr wahrscheinlich keine Probleme. Massenhaftes oder automatisiertes Senden kann aber dazu führen, dass ein Konto gesperrt wird.

## LinkedIn-Begrüßung

Noch nicht auf jeder Machine verfügbar. Sie begrüßt Personen, die eine deiner Verbindungen hinzufügen, ähnlich wie ein Registrierungsschritt in Zapier: zuerst eine Kontaktanfrage mit Nachricht, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

1. Tippe auf der LinkedIn-Karte unter **Verbindungen** auf **Einrichten**.
2. Verfasse die Nachricht zur Kontaktanfrage und die beiden Nachrichten. Füge in eines der drei Felder geschweifte Klammern um `first_name` ein, damit der Vorname der Person eingesetzt wird. Der Zähler für die Nachricht zur Kontaktanfrage schätzt die Länge anhand eines langen Vornamens.
3. Lege das tägliche Einladungslimit fest. Wähle unter **Fügt Personen hinzu** den Schlüssel aus, mit dem Personen hinzugefügt werden. Wenn du keinen Schlüssel mit Lese- und Bearbeitungszugriff hast, folge unter **Einstellungen** > **Apps** dem Eintrag **Schlüssel hinzufügen**.
4. Tippe auf **Genehmigen und aktivieren**.

Von da an verschickt sie die Nachrichten während deiner Arbeitszeiten selbstständig. Personen, mit denen du bereits verbunden bist oder die du schon eingeladen hast, werden übersprungen. Sobald dir jemand schreibt oder im Profil ein anderer Name steht, stoppt sie für diese Person. Jede Einladung und Nachricht erscheint in der Aktivität.

Wenn du einen Text änderst, wird sie pausiert, bis du ihn erneut freigibst. Auch der Modus „Vorsichtig“ pausiert sie. Dasselbe gilt, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsüberprüfung verlangt. Auf der Karte steht jeweils der Grund. **Pausieren** und **Stoppen** findest du auf der Karte.

Der Schlüssel startet sie für jemanden, der das Tool `start_linkedin_welcome` verwendet und dabei `name` und `linkedin_url` angibt.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn aus.
2. Wähle **Arbeit** (mit zugehörigem Unternehmen) oder **Privat** und tippe auf **Verbinden**.
3. Tippe auf **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Auf einer gehosteten Machine funktioniert auch deine Einrichtungsseite unter app.themachine.computer/setup: Öffne **Weitere Quellen**, wähle LinkedIn aus und melde dich an, wenn du dazu aufgefordert wirst. Tippe anschließend auf **Verbinden**. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe im Terminal.

Ein zweites LinkedIn-Konto erhält einen eigenen Browser. Wenn LinkedIn deine Machine abmeldet, lies den Artikel [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn einen Code verlangt

Wenn sich deine Machine zum ersten Mal anmeldet, schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und tippe auf **Anmelden**. Die Seite bleibt geöffnet, während du den Code eingibst.

Wenn LinkedIn wieder zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und tippe auf **Erneut versuchen**. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle LinkedIn aus und tippe auf **Details** und dann auf **Trennen**. Danach liest sie keine Nachrichten mehr. Bereits übertragene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du LinkedIn auch über **Entfernen** neben dem Eintrag auf deiner Einrichtungsseite entfernen.

## Bei LinkedIn abmelden

Öffne in LinkedIn „Einstellungen“, „Anmelden und Sicherheit“ und „Wo du angemeldet bist“. Melde dort die Sitzung des Browsers deiner Machine ab.
