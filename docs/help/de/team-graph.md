---
title: Team Graph
area: fleet
summary: Experimentell. Teile Kundenarbeit mit deiner Work Fleet, ähnlich wie in einem CRM. Was geteilt wird, was immer privat bleibt und wie du Inhalte privat hältst.
covers: team-graph
code: shared_graph.py, fleet_trust.py, dashboard.html
order: 2
translated: e2d66f14a5d59c2c
---
In einer Work Fleet kann deine Machine Kundenarbeit mit den Machines deiner Teammitglieder teilen, ähnlich wie in einem gemeinsamen CRM. Die Funktion ist **Experimentell** und standardmäßig ausgeschaltet.

## Einschalten

Ein Admin schaltet **Den Graph in dieser Fleet teilen** unter **Was geteilt wird** ein und bestätigt, dass das Unternehmen diese E-Mail teilen darf und seine Mitarbeitenden darüber informiert hat. Alle sehen, ob die Funktion eingeschaltet ist.

Wenn die Work-E-Mail oder der Arbeitskalender aller Personen erforderlich ist, wird die Funktion ebenfalls eingeschaltet. Danach wählt jede Person unter **Deine Verbindungen** aus, was sonst noch geteilt wird. Die erste Freigabe eines neuen Teammitglieds erfolgt erst nach einer Stunde. So bleibt Zeit, Inhalte vorher privat zu halten.

## Deine Verbindungen

Unter **Was geteilt wird** listet **Deine Verbindungen** alle Verbindungen mit einem Schalter auf. Arbeitsverbindungen mit der Domain deiner Fleet sind standardmäßig eingeschaltet. Verbindungen mit der Domain eines anderen Unternehmens sind standardmäßig ausgeschaltet und mit „Anderes Unternehmen, nicht geteilt“ gekennzeichnet. Persönliche Verbindungen werden nie geteilt. Wenn du eine Verbindung ausschaltest, werden die darüber geteilten Inhalte zurückgenommen.

Der Kalender einer anderen Person, den du über deine eigene Anmeldung liest, wird unter seinem eigenen Namen als persönlich angezeigt.

Auch innerhalb einer eingeschalteten Verbindung wird jeder Thread einzeln eingeordnet. Der eigene Slack deines Unternehmens zählt nur als Austausch mit Kolleginnen und Kollegen. Nur ein Slack-Connect-Chat mit einem anderen Unternehmen kann Kundenarbeit sein. Persönliche, nur für Kolleginnen und Kollegen bestimmte, sensible und automatisierte Threads bleiben außen vor, es sei denn, du teilst sie selbst.

## Von der Fleet verlangt

Ein Admin kann unter **Von der Fleet verlangt** die **Arbeits-E-Mail** und den **Arbeitskalender** aller Personen mit der Domain der Fleet verlangen, nachdem bestätigt wurde, dass das Unternehmen seine Mitarbeitenden informiert hat. Arbeits-E-Mails gehören dem Unternehmen, wie in jedem CRM. Erforderliche Verbindungen sind mit „Von deiner Fleet verlangt“ gekennzeichnet und können nicht ausgeschaltet werden. Threads, die du privat hältst, bleiben privat.

## Was mit dem Team geteilt wird

- Kunden-Threads: geschäftliche E-Mails mit Personen außerhalb deines Unternehmens, einschließlich Anhängen.
- Kundentermine: eine kurze Zeile im **Verlauf**, nicht der Termin selbst.
- Geschäftliche Kontakte, Organisationen und Projekte mit einem kurzen Verlauf. Unter **Verlauf** zeigt **Meine** deine Kopien. **Team** zeigt zusätzlich, was Teammitglieder mit dir geteilt haben. Kopien derselben Nachricht zählen nur einmal, und deine Kopie behält ihre Aktionen. Zeige mit der Maus darauf oder tippe auf **via … +3**, um alle Teammitglieder zu sehen, die die Nachricht geteilt haben.
- Eine kleine Kopie des Organisationslogos und des geschäftlichen Fotos einer Person, übernommen aus einer Suche, Slack, LinkedIn, X, Salesflare oder Microsoft. Niemals ein Bild aus Google-Kontakten, WhatsApp, Telegram oder Facebook oder ein Bild, das du geändert oder entfernt hast.
- Auf einem Team-Board: die Termine, Zoom-Notizen, Intercom-Unterhaltungen und Chats eines Projekts. Sensible Inhalte, etwa zu Deals, und Chats nur für Kolleginnen und Kollegen bleiben außen vor.
- Anzahl und Daten der [Team-Briefings](fleet.md#brief-requests) eines Teammitglieds.
- Antworten, wenn ein Teammitglied fragt, wer jemanden kennt oder Kontext zu einem Termin möchte. Siehe [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Team-Erkenntnisse](fleet.md#team-learnings): wie das Team arbeitet, ohne Namen oder Kundendetails.

## Nicht automatisch geteilt

- Sensible Threads: Kauf oder Verkauf eines Unternehmens, Investitionen, Deal-Gespräche, Personalwesen und Einstellungen, Rechtliches, Gesundheit, Geld und Sicherheit. Nicht einmal die Tatsache, dass es sie gibt.
- Automatisierte E-Mails: Belege, Rechnungen, Benachrichtigungen, Newsletter und Lieferantenrechnungen.
- Threads nur für Kolleginnen und Kollegen, persönliche E-Mails und alles von einem persönlichen Konto. Persönliche Inhalte werden nie geteilt, auch nicht, wenn du auf Team tippst.
- Alles, was du mit **Privat halten** markiert hast, sowie Boards und Projekte, die auf „Nur für dich“ gesetzt sind.
- Personen, die für dich persönlich sind, etwa deine Familie oder Freunde, und ihre E-Mails. Ein Projekt, an dem sie beteiligt sind, wird weiterhin mit seinem Board geteilt, nur ohne sie.

Jeder Thread wird danach beurteilt, worum es darin geht. Das kann auch falsch sein. Prüfe, was geteilt würde, und korrigiere die Auswahl mit „Privat halten“. Wenn du einen Thread selbst mit dem Team oder bestimmten Personen teilst, hat das Vorrang vor einer Kennzeichnung als sensibel. Prüfe also, wer Zugriff erhält.

## Ein Board mit ausgewählten Personen teilen

Tippe im Menü **⋯** eines Boards auf **Board teilen…** und wähle Teammitglieder aus. Nur sie erhalten die Projekte mit vollständigem Verlauf: E-Mails, Termine und Zoom-Notizen, Intercom-Unterhaltungen, Chats, Aufgaben und Änderungen. Auch sensible Inhalte, etwa zu Deals, werden geteilt.

Persönliche Threads und Threads nur für Kolleginnen und Kollegen bleiben außen vor, ebenso deine Familie und Freunde, automatisierte E-Mails und Verbindungen, die du nicht ausgewählt hast.

- Ein Projekt, das später zum Board hinzugefügt wird, wird ebenfalls geteilt. Wird es vom Board entfernt, wird es zurückgenommen.
- Wenn du jemanden entfernst oder niemanden auswählst, wird das Board von der Machine der Person zurückgenommen.
- Um einen einzelnen Thread mit ausgewählten Personen zu teilen, tippe auf seine Kennzeichnung und dann auf **Teilen mit…**. Das kann sensible oder automatisierte geschäftliche E-Mails umfassen, aber niemals persönliche Threads oder Threads nur für Kolleginnen und Kollegen.

## Nicht sicher? Dann wird erst einmal nichts geteilt

Wenn deine Machine unsicher ist, teilt sie den Thread nicht. Solche Threads warten unter **Diese teilen?** und sind nach Themen gruppiert, zum Beispiel „Austausch mit Partnern und zu Angeboten“. Für jede Gruppe gibt es einen Vorschlag:

- **Mit Team teilen**: mit allen in der Fleet.
- **Teilen mit…**: nur mit den Teammitgliedern, die du auswählst, zum Beispiel mit einem Board-Mitglied für Gespräche mit Investoren.
- **Privat halten**: Der Inhalt bleibt bei dir.

Mit einem Tippen entscheidest du über eine ganze Gruppe. Öffne eine Gruppe, um Threads abzuwählen und einzeln zu entscheiden.

Gespräche über den Kauf, Verkauf oder die Finanzierung eines Unternehmens sowie Board-Angelegenheiten sind sensibel und warten deshalb nicht hier. Alltägliche geschäftliche Zusammenarbeit mit einem Partnerunternehmen zählt als Kundenarbeit.

## Vor der ersten Freigabe

Deine erste Freigabe erfolgt automatisch eine Stunde, nachdem deine Machine dich informiert hat. Öffne in dieser Stunde **Fleet** und dann **Was geteilt wird**, um die Kunden-Threads zu sehen, die nach Organisation sortiert geteilt würden. Tippe bei einem Thread auf **Privat halten** oder auf **Jetzt teilen**, um ihn sofort freizugeben. Admins sehen, wer noch nichts geteilt hat.

## Was geteilt wird

Unter **Fleet** › **Was geteilt wird** siehst du alles: die Anzahl pro Kategorie, jeden geteilten Thread und den Grund für die Freigabe, die Threads unter **Diese teilen?** und alles, was du privat hältst. Tippe auf einen Betreff, um ihn zu lesen. Auch **Einstellungen** und die Kennzeichnung jedes Threads führen hierher.

Ein neuer Kunden-Thread wartet eine Stunde, bevor er geteilt wird. So hast du Zeit, deine Entscheidung zu ändern. Danach wird er innerhalb einer halben Stunde geteilt. Das Zurücknehmen einer Freigabe und **Privat halten** werden deinem Team innerhalb von 5 Minuten angezeigt.

## Freigabe aufheben

Tippe bei einem Thread auf die Kennzeichnung **Team** und dann auf **Nicht mehr teilen**. Die Machine jedes Teammitglieds löscht den Thread, seine Anhänge und seine Verlaufseinträge. Ist sie gerade offline, löscht sie sie, sobald sie wieder online ist. Jemand könnte den Inhalt bereits gelesen haben.

Mit **Privat halten** bei einer Person, Organisation oder einem Projekt nimmst du alle zugehörigen Inhalte zurück.

Wenn du zwei Threads mit demselben Unternehmen privat hältst, fragt dich deine Machine einmal, ob du dieses Unternehmen immer privat halten möchtest.

## Wer kann die Inhalte sehen?

Nur die Machines deiner Teammitglieder. Die Daten sind Ende-zu-Ende-verschlüsselt. The Machine Network leitet sie weiter, kann sie aber nicht lesen.

## Beitritt und neue Geräte

Ein Admin lässt jede Person einmalig zu. Die Anfrage erscheint unter **Aufgaben** bei allen Admins, und die erste Antwort zählt. Danach sind keine weiteren Bestätigungen für das Teilen nötig.

Bis dahin zeigen der Graph und die Fleet der neuen Person, auf welche Admins sie wartet. **Meine** und **Team** werden wenige Sekunden nach der Bestätigung angezeigt, ohne dass du die Seite neu laden musst.

Eine neue Machine einer Person, die bereits dabei ist, erhält den Team-Graph nach 24 Stunden. Bis dahin können Admins auf **Nicht von der Person** tippen, damit er nicht geteilt wird.

## Wenn jemand das Team verlässt

Ab diesem Zeitpunkt erhält die Person keine neuen Inhalte. Bereits geteilte Inhalte bleiben beim Team. Ein Admin kann eine Person auch **Herausnehmen** und später **Erneut teilen**.

## Für alle ausschalten

Ein Admin schaltet **Den Graph in dieser Fleet teilen** unter **Was geteilt wird** aus. Es werden keine neuen Inhalte geteilt.

**Ausschalten** lässt bereits geteilte Inhalte bei den Teammitgliedern. Mit **Ausschalten und geteilte Daten entfernen** werden sie von jeder Machine gelöscht. Wird das Teilen wieder eingeschaltet, prüft jede Person die Inhalte zuerst erneut.

## Eigene Arbeit nicht mehr teilen

Schalte deine Verbindungen unter **Deine Verbindungen** aus, sofern die Fleet sie nicht verlangt. Bereits geteilte Inhalte werden zurückgenommen.

Siehe auch [Fleets](fleet.md) und [Sicherheit und Datenschutz](security-and-privacy.md).
