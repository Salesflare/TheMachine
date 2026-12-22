---
title: Team Graph
area: fleet
summary: Experimentell. Teile Kundenarbeit mit deiner Work Fleet, ähnlich wie in einem CRM. Erfahre, was geteilt wird und was nicht, und wie du Inhalte privat hältst.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: 3820d1429a4f9fa0
---
In einer Work Fleet kann deine Machine Kundenarbeit mit den Machines deiner Teammitglieder teilen, ähnlich wie in einem gemeinsamen CRM. Die Funktion ist **Experimentell** und standardmäßig deaktiviert.

## Aktivieren

Ein Admin aktiviert **Den Graph in dieser Fleet teilen** unter **Was geteilt wird** und bestätigt, dass das Unternehmen diese E-Mail teilen darf und seine Mitarbeitenden darüber informiert hat. Alle sehen, ob die Funktion aktiviert ist.

Wenn die Arbeits-E-Mail oder der Arbeitskalender aller Personen erforderlich ist, wird die Funktion ebenfalls aktiviert. Anschließend wählt jede Person unter **Deine Verbindungen** aus, was sonst noch geteilt wird. Die erste Freigabe eines neuen Teammitglieds wird eine Stunde lang zurückgehalten, damit die Person Inhalte vorher privat halten kann.

## Deine Verbindungen

Unter **Was geteilt wird** listet **Deine Verbindungen** jede Verbindung mit einem Schalter auf. Arbeitsverbindungen mit der Domain deiner Fleet sind standardmäßig aktiviert. Verbindungen mit der Domain eines anderen Unternehmens sind standardmäßig deaktiviert und mit „Anderes Unternehmen, nicht geteilt“ gekennzeichnet. Persönliche Verbindungen werden nie geteilt. Wenn du eine Verbindung deaktivierst, werden die darüber geteilten Inhalte zurückgenommen.

Ein Kalender einer anderen Person, den du über deine eigene Anmeldung liest, wird unter seinem eigenen Namen als persönlich angezeigt.

Auch bei aktivierter Verbindung wird jeder Thread einzeln eingestuft. Der Slack-Workspace deines Unternehmens zählt nur als Kommunikation mit Kolleginnen und Kollegen. Nur ein Slack-Connect-Chat mit einem anderen Unternehmen kann Kundenarbeit sein. Persönliche, nur für Kolleginnen und Kollegen bestimmte, sensible und automatisierte Threads bleiben außen vor, es sei denn, du teilst einen davon selbst.

## Von der Fleet verlangt

Ein Admin kann unter **Von der Fleet verlangt** die **Arbeits-E-Mail** und den **Arbeitskalender** aller Personen mit der Domain der Fleet voraussetzen, nachdem bestätigt wurde, dass das Unternehmen seine Mitarbeitenden informiert hat. Wie bei jedem CRM gehören Arbeits-E-Mails dem Unternehmen. Bei erforderlichen Verbindungen wird „Von der Fleet verlangt“ angezeigt. Sie lassen sich nicht deaktivieren. Threads, die du privat hältst, bleiben privat.

## Was mit dem Team geteilt wird

- Kunden-Threads: geschäftliche E-Mails mit Personen außerhalb deines Unternehmens, einschließlich Anhängen.
- Besprechungen mit Kunden: ein kurzer Eintrag im Verlauf, nicht die Besprechung selbst.
- Geschäftskontakte, Unternehmen und Projekte mit einem kurzen Verlauf. Unter **Verlauf** zeigt **Meine** deine Kopien. **Team** ergänzt die Inhalte, die Teammitglieder mit dir geteilt haben. Kopien derselben Nachricht zählen nur einmal, und deine Kopie behält ihre Aktionen. Zeige auf **über … +3** oder tippe darauf, um alle Teammitglieder zu sehen, die die Nachricht geteilt haben.
- Eine kleine Kopie des Logos eines Unternehmens und des Arbeitsfotos einer Person, wenn sie aus einer Suche, Slack, LinkedIn, X, Salesflare oder Microsoft stammen. Niemals Bilder aus Google-Kontakten, WhatsApp, Telegram oder Facebook oder Bilder, die du geändert oder entfernt hast.
- Auf einem Team-Board: Besprechungen, Zoom-Notizen, Intercom-Unterhaltungen und Chats eines Projekts. Sensible Inhalte, etwa zu Deals, und Chats nur mit Kolleginnen und Kollegen bleiben außen vor.
- Anzahl und Datum der Team-Briefings eines Teammitglieds ([Team-Briefing](fleet.md#brief-requests)).
- Antworten, wenn ein Teammitglied fragt, wer jemanden kennt oder Kontext zu einer Besprechung braucht. Weitere Infos unter [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Erkenntnisse des Teams](fleet.md#team-learnings): wie das Team arbeitet, ohne Namen oder Kundendetails.

## Nicht automatisch geteilte Inhalte

- Sensible Threads: Kauf oder Verkauf eines Unternehmens, Investitionen, Deal-Gespräche, Personal und Einstellungen, Rechtliches, Gesundheit, Geld und Sicherheit. Nicht einmal, dass diese Threads existieren.
- Automatisierte E-Mails: Belege, Rechnungen, Benachrichtigungen, Newsletter und Lieferantenrechnungen.
- Threads nur mit Kolleginnen und Kollegen, persönliche E-Mails und alles von einem persönlichen Konto. Persönliche Inhalte werden nie geteilt, auch nicht, wenn du auf Team tippst.
- Alles, was du mit **Privat halten** markiert hast, sowie Boards und Projekte, die auf „Nur du“ eingestellt sind.
- Personen, die für dich persönlich sind, etwa deine Familie oder Freunde, und ihre E-Mails. Ein Projekt, an dem sie beteiligt sind, wird trotzdem mit seinem Board geteilt, aber ohne sie.

Jeder Thread wird danach beurteilt, worum es darin geht. Dabei kann es zu Fehlern kommen. Prüfe, was geteilt würde, und korrigiere die Einstufung mit „Privat halten“. Wenn du einen Thread selbst mit dem Team oder bestimmten Personen teilst, wird eine Kennzeichnung als sensibel übergangen. Prüfe also, wer ihn erhält.

## Board mit ausgewählten Personen teilen

Tippe im Menü **⋯** eines Boards auf **Board teilen…** und wähle Teammitglieder aus. Nur sie erhalten die zugehörigen Projekte mit vollständigem Verlauf: E-Mails, Besprechungen und Zoom-Notizen, Intercom-Unterhaltungen, Chats, Aufgaben und Änderungen. Auch sensible Inhalte, etwa zu Deals, werden geteilt.

Persönliche und nur für Kolleginnen und Kollegen bestimmte Threads bleiben außen vor. Das gilt auch für deine Familie und Freunde, automatisierte E-Mails und Verbindungen, die du nicht ausgewählt hast.

- Ein später zum Board hinzugefügtes Projekt wird ebenfalls geteilt. Wird ein Projekt vom Board entfernt, wird es zurückgenommen.
- Wenn du eine Person entfernst oder niemanden auswählst, wird der Inhalt von ihrer Machine zurückgenommen.
- Um einen einzelnen Thread mit ausgewählten Personen zu teilen, tippe auf seine Kennzeichnung und dann auf **Teilen mit…**. Dazu können sensible oder automatisierte geschäftliche E-Mails gehören, aber niemals persönliche Threads oder solche, die nur Kolleginnen und Kollegen betreffen.

## Nicht sicher? Dann wird gewartet

Wenn deine Machine unsicher ist, teilt sie den Inhalt nicht. Diese Threads warten unter **Diese teilen?**. Sie sind nach Themen gruppiert, zum Beispiel „Austausch mit Partnern und zu Angeboten“, und für jede Gruppe gibt es einen Vorschlag:

- **Mit Team teilen**: mit allen in der Fleet.
- **Teilen mit…**: nur mit den Teammitgliedern, die du auswählst, zum Beispiel einem Board-Mitglied bei Gesprächen mit Investoren.
- **Privat halten**: Der Inhalt bleibt bei dir.

Mit einem Tippen entscheidest du über eine ganze Gruppe. Öffne eine Gruppe, um einzelne Threads abzuwählen und separat zu entscheiden.

Gespräche über den Kauf, Verkauf oder die Investition in ein Unternehmen sowie Themen des Boards gelten als sensibel und werden hier nicht zurückgehalten. Alltägliche geschäftliche Kommunikation mit einem Partnerunternehmen zählt als Kundenarbeit.

## Vor der ersten Freigabe

Eine Stunde nachdem deine Machine dich informiert hat, wird deine erste Freigabe automatisch geteilt. Öffne in dieser Zeit **Fleet** und dann **Was geteilt wird**, um die Kunden-Threads zu sehen, die nach Unternehmen geordnet geteilt würden. Tippe bei einem Thread auf **Privat halten** oder auf **Jetzt teilen**, um ihn sofort zu teilen. Admins sehen, wer noch nichts geteilt hat.

## Was geteilt wird

Unter **Fleet** › **Was geteilt wird** findest du alles: die Anzahl pro Kategorie, jeden geteilten Thread samt Grund für die Freigabe, die Threads unter **Diese teilen?** und Inhalte, die du privat hältst. Tippe auf einen Betreff, um ihn zu lesen. Auch **Einstellungen** und die Kennzeichnung jedes Threads führen hierher.

Ein neuer Kunden-Thread wird eine Stunde lang zurückgehalten, bevor er geteilt wird. So hast du Zeit, es dir anders zu überlegen. Danach wird er innerhalb einer halben Stunde geteilt. Das Aufheben einer Freigabe und **Privat halten** werden deinem Team innerhalb von 5 Minuten angezeigt.

## Freigabe aufheben

Tippe bei einem Thread auf die Kennzeichnung **Team** und dann auf **Nicht mehr teilen**. Die Machine jedes Teammitglieds löscht den Thread, seine Anhänge und seine Verlaufseinträge. Ist eine Machine offline, geschieht das, sobald sie wieder online ist. Jemand könnte den Inhalt bereits gelesen haben.

Wenn du bei einer Person, einem Unternehmen oder einem Projekt **Privat halten** auswählst, wird die Freigabe aller zugehörigen Inhalte aufgehoben.

Wenn du zwei Threads mit demselben Unternehmen privat hältst, fragt deine Machine einmalig, ob du dieses Unternehmen immer privat halten möchtest.

## Wer kann die Inhalte sehen?

Nur die Machines deiner Teammitglieder. Die Inhalte sind Ende-zu-Ende-verschlüsselt. Das Machine Network leitet sie weiter, kann sie aber nicht lesen.

## Beitritt und neue Geräte

Ein Admin lässt jede Person einmalig zu. Die Anfrage wird bei allen Admins unter **Aufgaben** angezeigt. Die erste Antwort zählt. Danach ist für das Teilen keine weitere Zustimmung erforderlich.

Bis dahin zeigen der Graph und die Fleet der neuen Person an, auf welche Admins sie wartet. **Meine** und **Team** werden wenige Sekunden nach der Zustimmung angezeigt, ohne dass die Seite neu geladen werden muss.

Eine neue Machine von jemandem, der bereits dabei ist, erhält nach 24 Stunden den Graph des Teams. Bis dahin können Admins auf **Nicht von der Person** tippen, um sie außen vor zu lassen.

## Wenn jemand das Team verlässt

Ab diesem Zeitpunkt erhält die Person nichts Neues mehr. Was sie geteilt hat, bleibt beim Team. Ein Admin kann die Person auch **Herausnehmen** und später wieder **Erneut teilen**.

## Teilen für alle ausschalten

Ein Admin deaktiviert **Den Graph in dieser Fleet teilen** unter **Was geteilt wird**. Neue Inhalte werden dann nicht mehr geteilt.

**Ausschalten** behält, was Teammitglieder bereits erhalten haben. Mit **Ausschalten und geteilte Daten entfernen** werden die Inhalte von jeder Machine gelöscht. Wird das Teilen wieder aktiviert, prüft jede Person die Inhalte zuerst erneut.

## Eigene Arbeit nicht mehr teilen

Deaktiviere deine Verbindungen unter **Deine Verbindungen**, sofern die Fleet sie nicht voraussetzt. Bereits geteilte Inhalte werden zurückgenommen.

Siehe auch [Fleets](fleet.md) und [Sicherheit und Datenschutz](security-and-privacy.md).
