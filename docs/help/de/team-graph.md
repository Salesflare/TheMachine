---
title: Team Graph
area: fleet
summary: Experimentell. Teile Kundenarbeit mit deiner Work Fleet, wie in einem CRM. Was geteilt wird, was nicht geteilt wird und wie du etwas privat hältst.
covers: team-graph
code: machine/shared_graph/core.py, machine/fleet/trust.py, machine/app/teammate_line.py, dashboard.html
order: 2
translated: 578b076d925bf7b5
---
In einer Work Fleet kann deine Machine Kundenarbeit mit den Machines deiner Teammitglieder teilen, ähnlich wie ein gemeinsames CRM. Die Funktion ist **Experimentell** und zunächst ausgeschaltet.

## Aktivieren

Ein Admin aktiviert **Den Graph in dieser Fleet teilen** unter **Was geteilt wird** und bestätigt, dass das Unternehmen diese E-Mails teilen darf und seine Mitarbeitenden informiert hat. Alle sehen, ob die Funktion aktiviert ist.

Wenn die Fleet die Arbeits-E-Mail oder den Arbeitskalender aller verlangt, wird die Funktion ebenfalls aktiviert. Jede Person wählt dann unter **Deine Verbindungen** aus, was sonst noch geteilt wird. Der erste Beitrag eines neuen Teammitglieds wird eine Stunde zurückgehalten, damit die Person vorher noch etwas privat halten kann.

## Deine Verbindungen

Unter **Was geteilt wird** listet **Deine Verbindungen** jede Verbindung mit einem Schalter auf. Arbeitsverbindungen mit der Domain deiner Fleet sind standardmäßig aktiviert. Verbindungen mit der Domain eines anderen Unternehmens sind standardmäßig deaktiviert und mit „Anderes Unternehmen, nicht geteilt“ gekennzeichnet. Das gilt auch für Verbindungen deines eigenen Unternehmens, wenn die Fleet einem Kunden gehört. Persönliche Verbindungen werden nie geteilt. Wenn du eine Verbindung deaktivierst, wird die Freigabe ihrer Inhalte zurückgenommen.

Ein Kalender, den du über deine eigene Anmeldung liest, wird unter seinem eigenen Namen als persönlich angezeigt.

Auch innerhalb einer aktivierten Verbindung wird jeder Thread weiterhin eingeordnet. Der Slack-Account deines Unternehmens zählt nur für den Austausch mit Kolleginnen und Kollegen. Nur ein Slack-Connect-Chat mit einem anderen Unternehmen kann Kundenarbeit sein. Persönliche, nur für Kolleginnen und Kollegen bestimmte, sensible und automatisierte Threads werden nicht geteilt, außer du teilst einen selbst.

## Von der Fleet verlangt

Ein Admin kann unter **Von der Fleet verlangt** die **Arbeits-E-Mail** und den **Arbeitskalender** aller Personen für die Domain der Fleet verlangen, nachdem bestätigt wurde, dass das Unternehmen seine Mitarbeitenden informiert hat. Arbeits-E-Mails gehören dem Unternehmen, wie in jedem CRM. Erforderliche Verbindungen sind mit „Von deiner Fleet verlangt“ gekennzeichnet und können nicht deaktiviert werden. Threads, die du privat hältst, bleiben privat.

## Was mit dem Team geteilt wird

- Kunden-Threads: geschäftliche E-Mails mit Personen außerhalb deines Unternehmens, einschließlich Anhängen. Wenn dein Postfach einen Anhang nicht bereitstellen kann, wird der Thread ohne ihn geteilt und mit „nicht verfügbar“ gekennzeichnet.
- Besprechungen mit Kunden: ein kurzer Eintrag im Verlauf, nicht die Besprechung selbst.
- Geschäftliche Kontakte, Organisationen und Projekte mit einem kurzen Verlauf. Unter **Verlauf** zeigt **Meine** deine Kopien. **Team** ergänzt Inhalte, die Teammitglieder mit dir geteilt haben. Kopien derselben Nachricht zählen nur einmal, und deine Kopie behält ihre Aktionen. Fahre mit der Maus darüber oder tippe auf **über … +3**, um alle Teammitglieder zu sehen, die die Nachricht geteilt haben.
- Eine kleine Kopie des Organisationslogos und des Arbeitsfotos einer Person, jeweils aus einer Suche, Slack, LinkedIn, X, Salesflare oder Microsoft. Nie ein Bild aus Google Kontakte, WhatsApp, Telegram oder Facebook und auch kein Bild, das du geändert oder entfernt hast.
- Auf einem Team-Board: die Besprechungen, Zoom-Notizen, Intercom-Unterhaltungen und Chats eines Projekts. Sensible Inhalte, etwa zu Geschäften, und Chats nur für Kolleginnen und Kollegen werden nicht geteilt.
- Anzahl und Termine des [Team-Briefings](fleet.md#brief-requests) eines Teammitglieds.
- Antworten, wenn ein Teammitglied fragt, wer jemanden kennt, oder Kontext zu einer Besprechung sucht. Siehe [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Erkenntnisse des Teams](fleet.md#team-learnings): wie das Team arbeitet, ohne Namen oder Kundendetails.

## Bevor du jemandem schreibst

Wenn du einer Kundin oder einem Kunden schreibst, mit der oder dem ein Teammitglied gerade Kontakt hatte, erscheint über dem Nachrichtenfeld ein unaufdringlicher Hinweis, zum Beispiel „Ada hat gestern eine E-Mail an die Person geschrieben“. Der Hinweis erscheint bei einer Antwort in deinem [Posteingang](inbox.md), im Entwurf einer Aufgabe und bei einer [neuen E-Mail](email-composer.md). Tippe darauf, um zu lesen, was geteilt wurde. Er hält dich nie davon ab, deine Nachricht zu senden.

Der Hinweis erscheint, wenn ein Teammitglied als Letztes von euch in den vergangenen 7 Tagen eine E-Mail geschrieben oder die Person getroffen hat und du nicht an der Unterhaltung beteiligt bist. Sobald du der Person geschrieben oder sie getroffen hast, verschwindet der Hinweis.

Eine Besprechung zählt nur, wenn das ganze Team die Besprechung selbst lesen kann, zum Beispiel bei einer Besprechung auf einem geteilten Board, und dein Teammitglied eingeladen war.

Der Hinweis nutzt nur Informationen, die das ganze Team bereits über Arbeitskonten des Unternehmens der Fleet erhält. Bei einer Unterhaltung, die du zu „Persönlich“ verschoben hast, erscheint kein Hinweis. Wenn zwei Fleets dieselbe E-Mail-Domain verwenden, erscheint der Hinweis nur bei Konten, die du dem Unternehmen dieser Fleet zugeordnet hast. Bei einem privaten, persönlichen oder sensiblen Thread oder einem Thread, den du namentlich geteilt hast, erscheint kein Hinweis. Auch bei Teammitgliedern, die gegangen sind oder nicht mehr teilen, und bei Fleets, in denen das Teilen deaktiviert ist, erscheint kein Hinweis.

## Nicht automatisch geteilt

- Sensible Threads: Kauf oder Verkauf eines Unternehmens, Investitionen, Verhandlungen zu Geschäften, Personal und Einstellungen, Rechtliches, Gesundheit, Geld und Sicherheit. Nicht einmal, dass sie existieren.
- Automatisierte E-Mails: Belege, Rechnungen, Benachrichtigungen, Newsletter und Lieferantenrechnungen.
- Threads nur für Kolleginnen und Kollegen, persönliche E-Mails und Inhalte aus persönlichen Konten. Persönliche Inhalte werden nie geteilt, auch nicht, wenn du auf „Team“ tippst.
- Alles, was du mit **Privat halten** markiert hast, sowie Boards und Projekte, die auf „Nur du“ gesetzt sind.
- Personen, die für dich persönlich sind, etwa deine Familie oder Freunde, und ihre E-Mails. Ein Projekt, an dem sie beteiligt sind, wird trotzdem zusammen mit seinem Board geteilt, aber ohne sie.

Jeder Thread wird danach beurteilt, worum es darin geht. Die Einschätzung kann falsch sein. Prüfe, was geteilt würde, und nutze „Privat halten“, um die Auswahl zu korrigieren. Wenn du einen Thread selbst mit dem Team oder mit bestimmten Personen teilst, wird eine sensible Kennzeichnung übergangen. Prüfe deshalb, wer Zugriff erhält.

## Ein Board mit ausgewählten Personen teilen

Tippe im Menü **⋯** eines Boards auf **Board teilen…** und wähle Teammitglieder aus. Nur sie erhalten die Projekte mit vollständigem Verlauf: E-Mails, Besprechungen und Zoom-Notizen, Intercom-Unterhaltungen, Chats, Aufgaben und Änderungen. Auch sensible Inhalte, etwa zu Geschäften, werden geteilt.

Persönliche Threads und Threads nur für Kolleginnen und Kollegen bleiben außen vor, ebenso deine Familie und Freunde, automatisierte E-Mails und Verbindungen, die du nicht ausgewählt hast.

- Ein später zum Board hinzugefügtes Projekt wird ebenfalls geteilt. Wird ein Projekt vom Board entfernt, wird die Freigabe zurückgenommen.
- Wenn du jemanden entfernst oder niemanden auswählst, wird der Inhalt von der Machine der betreffenden Person entfernt.
- Um einen einzelnen Thread mit ausgewählten Personen zu teilen, tippe auf seine Kennzeichnung und dann auf **Teilen mit…**. Das kann sensible oder automatisierte geschäftliche E-Mails einschließen, aber nie persönliche Threads oder Threads nur für Kolleginnen und Kollegen.

## Nicht sicher? Dann wartet der Thread

Wenn deine Machine unsicher ist, teilt sie den Thread nicht. Solche Threads warten unter **Diese teilen?**. Sie sind nach Themen gruppiert, zum Beispiel „Austausch mit Partnern und zu Inseraten“, und für jede Gruppe gibt es einen Vorschlag:

- **Mit Team teilen**: mit allen in der Fleet.
- **Teilen mit…**: nur mit den Teammitgliedern, die du auswählst, zum Beispiel mit einem Board-Mitglied für Gespräche mit Investoren.
- **Privat halten**: der Thread bleibt bei dir.

Mit einem Tippen entscheidest du für eine ganze Gruppe. Öffne eine Gruppe, um Threads abzuwählen, über die du einzeln entscheiden möchtest.

Gespräche über den Kauf, Verkauf oder die Finanzierung eines Unternehmens sowie Angelegenheiten des Boards gelten als sensibel und warten deshalb nicht hier. Die tägliche Zusammenarbeit mit einem Partnerunternehmen zählt als Kundenarbeit.

## Vor dem ersten Teilen

Deine erste Freigabe erfolgt automatisch eine Stunde, nachdem deine Machine dich benachrichtigt hat. Öffne in dieser Stunde **Fleet** und dann **Was geteilt wird**, um die Kunden-Threads zu sehen, die geteilt würden, gruppiert nach Organisation. Tippe bei einem Thread auf **Privat halten** oder auf **Jetzt teilen**, um ihn sofort zu teilen. Admins sehen, wer noch nichts geteilt hat.

## Was geteilt wird

Solange das Teilen aktiviert ist, zeigt **Fleet** › **Was geteilt wird** alles an: die Anzahl je Art, jeden geteilten Thread und den Grund für die Freigabe, die Threads unter **Diese teilen?** und alles, was du privat hältst. Tippe auf einen Betreff, um den Thread zu lesen. **Einstellungen** und die Kennzeichnung jedes Threads führen ebenfalls hierher.

Ein neuer Kunden-Thread wird eine Stunde zurückgehalten, bevor er geteilt wird. So hast du Zeit, es dir anders zu überlegen. Danach wird er innerhalb einer halben Stunde geteilt. Das Zurücknehmen einer Freigabe und **Privat halten** werden deinem Team innerhalb von 5 Minuten angezeigt.

## Freigabe zurücknehmen

Tippe auf einem Thread auf die Kennzeichnung **Team** und dann auf **Nicht mehr teilen**. Die Machine jedes Teammitglieds löscht den Thread, seine Anhänge und seine Verlaufseinträge, sobald sie wieder online ist. Es kann sein, dass jemand den Thread bereits gelesen hat.

Wenn du bei einer Person, Organisation oder einem Projekt auf **Privat halten** tippst, wird alles davon nicht mehr geteilt.

Wenn du zwei Threads mit demselben Unternehmen privat hältst, fragt deine Machine einmal nach, ob du Inhalte dieses Unternehmens immer privat halten möchtest.

## Wer kann die Inhalte sehen?

Nur die Machines deiner Teammitglieder. Die Inhalte sind Ende-zu-Ende-verschlüsselt. The Machine Network leitet sie weiter, kann sie aber nicht lesen.

## Neue Teammitglieder und Geräte

Ein Admin lässt jede Person einmal zu. Die Anfrage erscheint bei allen Admins unter **Aufgaben**. Die erste Antwort zählt. Danach ist für das Teilen keine weitere Zustimmung nötig.

Bis dahin zeigen Graph und Fleet der neuen Person an, auf welche Admins sie wartet. **Meine** und **Team** werden einige Sekunden nach der Zustimmung angezeigt, ohne dass die Seite neu geladen werden muss.

Eine neue Machine von jemandem, der bereits Mitglied ist, erhält den Graph des Teams nach 24 Stunden. Bis dahin können Admins auf **Nicht von der Person** tippen, damit der Graph nicht geteilt wird.

## Wenn jemand das Team verlässt

Ab diesem Zeitpunkt erhält die Person keine neuen Inhalte mehr. Bereits von ihr geteilte Inhalte bleiben beim Team. Ein Admin kann die Person auch **Herausnehmen** und später **Erneut teilen**.

## Teilen für alle ausschalten

Ein Admin deaktiviert **Den Graph in dieser Fleet teilen** unter **Was geteilt wird**. Es werden keine neuen Inhalte mehr geteilt, und die Seite weist darauf hin.

**Ausschalten** lässt die Inhalte bestehen, die Teammitglieder bereits erhalten haben. **Ausschalten und geteilte Daten entfernen** löscht sie auf jeder Machine. Wird das Teilen wieder aktiviert, prüft jede Person die Inhalte zuerst erneut.

## Eigene Inhalte nicht mehr teilen

Deaktiviere deine Verbindungen unter **Deine Verbindungen**, sofern die Fleet sie nicht verlangt. Die darüber geteilten Inhalte werden entfernt.

Siehe auch [Fleets](fleet.md) und [Sicherheit und Datenschutz](security-and-privacy.md).
