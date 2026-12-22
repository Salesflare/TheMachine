---
title: Team Graph
area: fleet
summary: Experimentell. Teile Kundenarbeit mit deiner Work Fleet, wie in einem CRM. Was geteilt wird, was nie geteilt wird und wie du etwas privat hältst.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: 09ca7d67ba09ed54
---
In einer Work Fleet kann deine Machine Kundenarbeit mit den Machines deiner Teammitglieder teilen, wie in einem gemeinsamen CRM. Die Funktion ist **Experimentell** und zunächst ausgeschaltet.

## Aktivieren

Ein Admin aktiviert **Den Graph in dieser Fleet teilen** unter **Was geteilt wird** und bestätigt, dass das Unternehmen diese E-Mails teilen darf und seine Mitarbeitenden darüber informiert hat. Alle sehen, ob die Funktion aktiviert ist.

Wenn die Fleet die Arbeits-E-Mail oder den Arbeitskalender aller verlangt, wird die Funktion ebenfalls aktiviert. Jede Person wählt dann unter **Deine Verbindungen** aus, was sonst noch geteilt wird. Die erste Freigabe eines neuen Teammitglieds erfolgt erst nach einer Stunde, damit die Person vorher etwas privat halten kann.

## Deine Verbindungen

Unter **Was geteilt wird** listet **Deine Verbindungen** jede Verbindung mit einem Schalter auf. Arbeitsverbindungen mit der Domain deiner Fleet sind standardmäßig aktiviert. Verbindungen mit der Domain eines anderen Unternehmens sind standardmäßig deaktiviert und mit „Anderes Unternehmen, nicht geteilt“ gekennzeichnet. Das gilt auch für Verbindungen mit der Domain deines eigenen Unternehmens, wenn die Fleet einem Kunden gehört. Persönliche Verbindungen werden nie geteilt. Wenn du eine Verbindung deaktivierst, werden die damit geteilten Inhalte zurückgenommen.

Der Kalender einer anderen Person, den du über deine eigene Anmeldung liest, wird unter seinem eigenen Namen als persönlicher Kalender angezeigt.

Auch bei aktivierter Verbindung wird jeder Thread weiterhin eingeordnet. Der Slack deines Unternehmens zählt nur als Kommunikation mit Kolleginnen und Kollegen. Nur ein Slack-Connect-Chat mit einem anderen Unternehmen kann Kundenarbeit sein. Persönliche, nur für Kolleginnen und Kollegen bestimmte, sensible und automatisierte Threads werden nicht geteilt, es sei denn, du teilst einen davon selbst.

## Von der Fleet verlangt

Ein Admin kann unter **Von der Fleet verlangt** für alle die **Arbeits-E-Mail** und den **Arbeitskalender** mit der Domain der Fleet verlangen, nachdem er bestätigt hat, dass das Unternehmen seine Mitarbeitenden informiert hat. Arbeits-E-Mails gehören wie in jedem CRM dem Unternehmen. Verbindungen, die verpflichtend sind, sind mit **Von der Fleet verlangt** gekennzeichnet und lassen sich nicht deaktivieren. Threads, die du privat hältst, bleiben privat.

## Was mit dem Team geteilt wird

- Kunden-Threads: Arbeits-E-Mails mit Personen außerhalb deines Unternehmens, einschließlich Anhängen. Wenn dein Postfach keine Anhänge bereitstellen kann, wird der Thread ohne sie geteilt und mit „nicht verfügbar“ gekennzeichnet.
- Besprechungen mit Kunden: ein kurzer Eintrag im **Verlauf**, nicht die Besprechung selbst.
- Berufliche Kontakte, Unternehmen und Projekte mit einem kurzen Verlauf. Unter **Verlauf** zeigt **Meine** deine Kopien. **Team** zeigt zusätzlich, was Teammitglieder mit dir geteilt haben. Kopien derselben Nachricht werden nur einmal gezählt, und deine Kopie behält ihre Aktionen. Bewege den Mauszeiger über **über … +3** oder tippe darauf, um alle Teammitglieder zu sehen, die die Nachricht geteilt haben.
- Eine kleine Kopie des Logos eines Unternehmens und des beruflichen Fotos einer Person: aus einer Suche, Slack, LinkedIn, X, Salesflare oder Microsoft. Niemals ein Bild aus Google Kontakte, WhatsApp, Telegram oder Facebook und auch kein Bild, das du geändert oder entfernt hast.
- Auf einem Team-Board: Besprechungen, Zoom-Notizen, Intercom-Konversationen und Chats eines Projekts. Sensible Inhalte wie Geschäfte und Chats, die nur für Kolleginnen und Kollegen bestimmt sind, werden nicht geteilt.
- Anzahl und Datum der [Team-Briefings](fleet.md#brief-requests) eines Teammitglieds.
- Antworten, wenn ein Teammitglied fragt, wer jemanden kennt, oder Kontext zu einer Besprechung braucht. Siehe [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Team-Erkenntnisse](fleet.md#team-learnings): wie das Team arbeitet, ohne Namen oder Kundendetails.

## Nicht automatisch geteilt

- Sensible Threads: über den Kauf oder Verkauf eines Unternehmens, Investitionen, Verhandlungen, Personal und Einstellungen, rechtliche Themen, Gesundheit, Geld und Sicherheit. Nicht einmal, dass sie existieren.
- Automatisierte E-Mails: Quittungen, Rechnungen, Benachrichtigungen, Newsletter und Lieferantenrechnungen.
- Threads, die nur Kolleginnen und Kollegen betreffen, persönliche E-Mails und alles von einem persönlichen Konto. Persönliche Inhalte werden nie geteilt, auch nicht, wenn du auf „Team“ tippst.
- Alles, was du mit **Privat halten** markiert hast, sowie Boards und Projekte, die auf **Nur du** gesetzt sind.
- Personen, die für dich persönlich sind, wie deine Familie oder Freunde, und ihre E-Mails. Ein Projekt, an dem sie beteiligt sind, wird weiterhin mit seinem Board geteilt, aber ohne sie.

Jeder Thread wird danach beurteilt, worum es darin geht. Dabei kann die Einschätzung falsch sein. Prüfe, was geteilt würde, und korrigiere es mit „Privat halten“. Wenn du einen Thread selbst mit dem Team oder bestimmten Personen teilst, wird eine Kennzeichnung als sensibel übergangen. Prüfe also, wer Zugriff erhält.

## Board mit bestimmten Personen teilen

Tippe im Menü **⋯** eines Boards auf **Board teilen…** und wähle Teammitglieder aus. Nur sie erhalten die zugehörigen Projekte mit vollständigem Verlauf: E-Mails, Besprechungen und Zoom-Notizen, Intercom-Konversationen, Chats, Aufgaben und Verschiebungen. Auch sensible Inhalte wie Geschäfte werden geteilt.

Persönliche und nur für Kolleginnen und Kollegen bestimmte Threads bleiben außen vor. Das gilt auch für deine Familie und Freunde, automatisierte E-Mails und Verbindungen, die du nicht ausgewählt hast.

- Ein später zum Board hinzugefügtes Projekt wird ebenfalls geteilt. Wird ein Projekt vom Board entfernt, wird die Freigabe zurückgenommen.
- Entfernst du jemanden oder wählst niemanden aus, wird die Freigabe von der Machine der Person zurückgenommen.
- Um einen einzelnen Thread mit bestimmten Personen zu teilen, tippe auf seine Kennzeichnung und dann auf **Teilen mit…**. Das kann sensible oder automatisierte Arbeits-E-Mails einschließen, aber niemals persönliche oder nur für Kolleginnen und Kollegen bestimmte Threads.

## Nicht sicher? Dann wartet der Thread

Wenn deine Machine unsicher ist, teilt sie den Thread nicht. Solche Threads warten unter **Diese teilen?**. Sie sind nach Art gruppiert, zum Beispiel „Austausch mit Partnern und zu Inseraten“, und für jede Gruppe gibt es einen Vorschlag:

- **Mit Team teilen**: mit allen in der Fleet.
- **Teilen mit…**: nur mit den Teammitgliedern, die du auswählst, zum Beispiel mit einem Board-Mitglied bei Gesprächen mit Investorinnen und Investoren.
- **Privat halten**: Der Thread bleibt bei dir.

Mit einem Tippen entscheidest du über eine ganze Gruppe. Öffne eine Gruppe, um einzelne Threads abzuwählen und sie separat zu entscheiden.

Gespräche über den Kauf, Verkauf oder die Investition in ein Unternehmen sowie Board-Angelegenheiten sind sensibel und warten deshalb nicht hier. Die alltägliche Arbeit mit einem Partnerunternehmen zählt als Kundenarbeit.

## Vor der ersten Freigabe

Deine erste Freigabe erfolgt automatisch eine Stunde, nachdem deine Machine dich informiert hat. Öffne in dieser Stunde **Fleet** und dann **Was geteilt wird**, um die Kunden-Threads zu sehen, die nach Unternehmen sortiert geteilt würden. Tippe bei einem Thread auf **Privat halten** oder auf **Jetzt teilen**, um ihn sofort zu teilen. Admins sehen, wer noch nichts geteilt hat.

## Was geteilt wird

Solange das Teilen aktiviert ist, zeigt **Fleet** › **Was geteilt wird** alles an: die Anzahl je Art, jeden geteilten Thread und den Grund für die Freigabe, die Threads unter **Diese teilen?** und alles, was du privat hältst. Tippe auf einen Betreff, um den Thread zu lesen. Auch **Einstellungen** und die Kennzeichnung jedes Threads führen hierher.

Ein neuer Kunden-Thread wartet eine Stunde, bevor er geteilt wird. So hast du Zeit, deine Meinung zu ändern. Danach wird er innerhalb einer halben Stunde geteilt. Das Zurücknehmen einer Freigabe und **Privat halten** werden deinem Team innerhalb von 5 Minuten angezeigt.

## Freigabe zurücknehmen

Tippe bei einem Thread auf die Kennzeichnung **Team** und dann auf **Nicht mehr teilen**. Die Machine jedes Teammitglieds löscht den Thread, seine Anhänge und seine Verlaufseinträge. Ist sie offline, löscht sie diese, sobald sie wieder online ist. Jemand könnte den Thread bereits gelesen haben.

Wenn du bei einer Person, einem Unternehmen oder einem Projekt **Privat halten** auswählst, wird die Freigabe aller zugehörigen Inhalte zurückgenommen.

Wenn du zwei Threads mit demselben Unternehmen privat hältst, fragt deine Machine einmal, ob du dieses Unternehmen immer privat halten möchtest.

## Wer kann die Inhalte sehen?

Nur die Machines deiner Teammitglieder. Die Daten sind Ende-zu-Ende-verschlüsselt. Das Machine Network leitet sie weiter, kann sie aber nicht lesen.

## Beitreten und neue Geräte

Ein Admin lässt jede Person einmalig zu. Die Anfrage erscheint bei allen Admins unter **Aufgaben**. Die erste Antwort zählt. Danach sind für das Teilen keine weiteren Zustimmungen nötig.

Bis dahin zeigen der Graph und die Fleet der neuen Person an, auf welche Admins sie warten. **Meine** und **Team** werden wenige Sekunden nach der Zustimmung angezeigt, ohne dass du neu laden musst.

Eine neue Machine einer Person, die bereits dabei ist, erhält den Team-Graph nach 24 Stunden. Bis dahin können Admins auf **Nicht von der Person** tippen, damit er nicht geteilt wird.

## Wenn jemand das Team verlässt

Ab diesem Zeitpunkt erhält die Person nichts Neues mehr. Was sie geteilt hat, bleibt beim Team. Ein Admin kann die Person auch **Herausnehmen** und später **Erneut teilen**.

## Teilen für alle ausschalten

Ein Admin deaktiviert **Den Graph in dieser Fleet teilen** unter **Was geteilt wird**. Es werden keine neuen Inhalte geteilt, und die Seite zeigt das an.

**Ausschalten** lässt die Inhalte bestehen, die Teammitglieder bereits haben. Mit **Ausschalten und geteilte Daten entfernen** werden sie von jeder Machine gelöscht. Wenn das Teilen wieder aktiviert wird, prüft jede Person die Inhalte zuerst erneut.

## Eigene Arbeit nicht mehr teilen

Deaktiviere deine Verbindungen unter **Deine Verbindungen**, sofern die Fleet sie nicht verlangt. Die darüber geteilten Inhalte werden zurückgenommen.

Siehe auch [Fleets](fleet.md) und [Sicherheit und Datenschutz](security-and-privacy.md).
