---
title: Team Graph
area: fleet
summary: Experimentell. Teile Kundenarbeit wie in einem CRM mit deiner Work Fleet. Erfahre, was geteilt wird, was privat bleibt und wie du etwas für dich behältst.
covers: team-graph
code: shared_graph.py, fleet_trust.py, dashboard.html
order: 2
translated: d47f3e35290a3617
---
In einer Work Fleet kann deine Machine Kundenarbeit wie in einem gemeinsamen CRM mit den Machines deiner Teammitglieder teilen. Die Funktion ist **Experimentell** und anfangs ausgeschaltet.

## Einschalten

Ein Admin schaltet **Den Graph in dieser Fleet teilen** unter **Was geteilt wird** ein und bestätigt, dass das Unternehmen diese E-Mail teilen darf und seine Mitarbeitenden darüber informiert hat. Alle sehen, ob die Funktion eingeschaltet ist.

Wenn die Arbeits-E-Mail oder der Arbeitskalender aller Personen erforderlich ist, wird die Funktion ebenfalls eingeschaltet. Danach wählt jede Person unter **Deine Verbindungen** aus, was zusätzlich geteilt wird. Der erste Share eines neuen Teammitglieds wartet eine Stunde, damit die Person zuerst etwas privat halten kann.

## Deine Verbindungen

Unter **Was geteilt wird** listet **Deine Verbindungen** jede Verbindung mit einem Schalter auf. Arbeitsverbindungen mit der Domain deiner Fleet sind standardmäßig eingeschaltet. Verbindungen mit der Domain eines anderen Unternehmens sind standardmäßig ausgeschaltet und mit „Anderes Unternehmen, nicht geteilt“ gekennzeichnet. Persönliche Verbindungen werden nie geteilt. Wenn du eine Verbindung ausschaltest, werden die darüber geteilten Inhalte zurückgenommen.

Der Kalender einer anderen Person, den du über deine eigene Anmeldung liest, wird unter seinem eigenen Namen als persönlich angezeigt.

Auch innerhalb einer eingeschalteten Verbindung werden einzelne Threads weiterhin kategorisiert. Der eigene Slack deines Unternehmens zählt nur als Kommunikation mit Kolleginnen und Kollegen. Nur ein Slack-Connect-Chat mit einem anderen Unternehmen kann Kundenarbeit sein. Persönliche Threads, reine Kollegengespräche, sensible und automatisierte Threads bleiben außen vor, sofern du sie nicht selbst teilst.

## Von der Fleet verlangt

Ein Admin kann unter **Von der Fleet verlangt** die **Arbeits-E-Mail** und den **Arbeitskalender** aller Personen mit der Domain der Fleet verlangen, nachdem er bestätigt hat, dass das Unternehmen seine Mitarbeitenden darüber informiert hat. Arbeits-E-Mails gehören dem Unternehmen, wie in jedem CRM. Bei erforderlichen Verbindungen steht „Von deiner Fleet verlangt“, und sie lassen sich nicht ausschalten. Threads, die du privat hältst, bleiben privat.

## Was mit dem Team geteilt wird

- Kunden-Threads: Arbeits-E-Mails mit Personen außerhalb deines Unternehmens, einschließlich Anhängen.
- Meetings mit Kunden: ein kurzer Eintrag im Verlauf, nicht das Meeting selbst.
- Geschäftskontakte, Unternehmen und Projekte mit einem kurzen Verlauf. Unter **Verlauf** auf einer Seite zeigt **Team** jedes Ereignis einmal an, in deiner Sprache, wenn die Machine eines Teammitglieds es so verfasst hat, und mit allen Personen, von denen es stammt: „über Sam, Kim und Lee“.
- Eine kleine Kopie des Logos eines Unternehmens und des Arbeitsfotos einer Person, übernommen aus einer Suche, Slack, LinkedIn, X, Salesflare oder Microsoft. Nie ein Bild aus Google-Kontakten, WhatsApp, Telegram oder Facebook und nie ein Bild, das du geändert oder entfernt hast.
- Auf einem Team-Board werden die Meetings, Zoom-Notizen, Intercom-Unterhaltungen und Chats eines Projekts geteilt. Sensible Inhalte, etwa zu Geschäften, und reine Kollegengespräche bleiben außen vor.
- Die Anzahl und die Daten des [Team-Briefings](fleet.md#brief-requests) eines Teammitglieds.
- Antworten, wenn ein Teammitglied fragt, wer jemanden kennt oder Kontext zu einem Meeting braucht. Siehe [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Erkenntnisse des Teams](fleet.md#team-learnings): wie das Team arbeitet, ohne Namen oder Kundendetails.

## Nicht automatisch geteilt

- Sensible Threads: über den Kauf oder Verkauf eines Unternehmens, Investitionen, Geschäftsverhandlungen, Personal und Einstellungen, Rechtliches, Gesundheit, Geld und Sicherheit. Nicht einmal, dass es sie gibt.
- Automatisierte E-Mails: Quittungen, Rechnungen, Benachrichtigungen, Newsletter und Lieferantenrechnungen.
- Reine Kollegengespräche, persönliche E-Mails und alles von einem persönlichen Konto. Persönliche Inhalte werden nie geteilt, auch nicht, wenn du auf Team tippst.
- Alles, was du mit **Privat halten** markiert hast, sowie Boards und Projekte, die auf „Nur du“ eingestellt sind.
- Personen, die für dich persönlich sind, etwa deine Familie oder Freunde, und ihre E-Mails. Ein Projekt, an dem sie beteiligt sind, wird trotzdem mit seinem Board geteilt, aber ohne sie.

Jeder Thread wird nach seinem Inhalt beurteilt, und dabei kann es zu Fehlern kommen. Prüfe, was geteilt würde, und korrigiere es mit „Privat halten“. Wenn du einen Thread selbst mit dem Team oder bestimmten Personen teilst, wird eine Kennzeichnung als sensibel übergangen. Prüfe also, wer Zugriff erhält.

## Ein Board mit ausgewählten Personen teilen

Tippe im Menü **⋯** eines Boards auf **Board teilen…** und wähle Teammitglieder aus. Nur sie erhalten die zugehörigen Projekte mit vollständigem Verlauf: E-Mails, Meetings und Zoom-Notizen, Intercom-Unterhaltungen, Chats, Aufgaben und Änderungen. Auch sensible Inhalte, etwa zu Geschäften, werden geteilt.

Persönliche Inhalte und reine Kollegengespräche bleiben außen vor, ebenso deine Familie und Freunde, automatisierte E-Mails und nicht ausgewählte Verbindungen.

- Ein später zum Board hinzugefügtes Projekt wird ebenfalls geteilt. Wird ein Projekt vom Board entfernt, wird es zurückgenommen.
- Entferne eine Person oder wähle niemanden aus, und die Inhalte werden von der Machine der Person zurückgenommen.
- Um einen einzelnen Thread mit bestimmten Personen zu teilen, tippe auf seine Kennzeichnung und dann auf **Teilen mit…**. Das kann sensible oder automatisierte Arbeits-E-Mails einschließen, aber nie persönliche Inhalte oder reine Kollegengespräche.

## Nicht sicher? Dann wartet es

Wenn deine Machine unsicher ist, teilt sie nichts. Diese Threads warten unter **Diese teilen?** und sind nach Art gruppiert, zum Beispiel „Austausch mit Partnern und Inseraten“. Für jede Gruppe gibt es einen Vorschlag:

- **Mit Team teilen**: mit allen in der Fleet.
- **Teilen mit…**: nur mit den Teammitgliedern, die du auswählst, etwa einem Board-Mitglied für Gespräche mit Investoren.
- **Privat halten**: Der Inhalt bleibt bei dir.

Mit einem Tippen entscheidest du über eine ganze Gruppe. Öffne eine Gruppe, um Threads abzuwählen, über die du einzeln entscheiden möchtest.

Gespräche über den Kauf, Verkauf oder die Investition in ein Unternehmen sowie Board-Angelegenheiten sind sensibel und warten deshalb nicht hier. Die tägliche Arbeit mit einem Partnerunternehmen zählt als Kundenarbeit.

## Vor dem ersten Teilen

Dein erster Share wird eine Stunde, nachdem deine Machine dich darüber informiert hat, automatisch geteilt. Öffne in dieser Stunde **Fleet** und dann **Was geteilt wird**, um die Kunden-Threads zu sehen, die nach Unternehmen geteilt würden. Tippe bei einem Thread auf **Privat halten** oder auf **Jetzt teilen**, um ihn sofort zu teilen. Admins sehen, wer noch nichts geteilt hat.

## Was geteilt wird

Unter **Fleet** › **Was geteilt wird** siehst du alles: die Anzahl pro Art, jeden geteilten Thread und den Grund für das Teilen, die Threads unter **Diese teilen?** und alles, was du privat hältst. Tippe auf einen Betreff, um ihn zu lesen. Auch **Einstellungen** und die Kennzeichnung jedes Threads führen hierher.

Ein neuer Kunden-Thread wartet eine Stunde, bevor er geteilt wird. So hast du Zeit, es dir anders zu überlegen. Danach wird er innerhalb einer halben Stunde geteilt. Das Zurücknehmen des Teilens und **Privat halten** werden innerhalb von 5 Minuten für dein Team wirksam.

## Teilen beenden

Tippe bei einem Thread auf die Kennzeichnung **Team** und dann auf **Nicht mehr teilen**. Die Machine jedes Teammitglieds löscht den Thread, seine Anhänge und die zugehörigen Verlaufseinträge. Ist sie gerade offline, löscht sie sie, sobald sie wieder online ist. Vielleicht hat jemand den Thread bereits gelesen.

Mit **Privat halten** bei einer Person, einem Unternehmen oder einem Projekt wird alles davon nicht mehr geteilt.

Wenn du zwei Threads mit demselben Unternehmen privat hältst, fragt deine Machine einmal, ob du dieses Unternehmen immer privat halten möchtest.

## Wer sieht die Inhalte?

Nur die Machines deiner Teammitglieder. Die Daten sind Ende-zu-Ende-verschlüsselt. The Machine Network leitet sie weiter, kann sie aber nicht lesen.

## Beitritt und neue Geräte

Ein Admin lässt jede Person einmalig zu. Die Anfrage wird bei allen Admins unter **Aufgaben** angezeigt. Die erste Antwort zählt. Danach braucht das Teilen keine weitere Zustimmung.

Bis dahin zeigen der Graph und die Fleet der neuen Person an, auf welche Admins sie warten. **Meine** und **Team** werden wenige Sekunden nach der Zustimmung angezeigt, ohne dass die Seite neu geladen werden muss.

Eine neue Machine einer bereits beigetretenen Person erhält den Graph des Teams nach 24 Stunden. Bis dahin können Admins auf **Nicht von der Person** tippen, damit er nicht geteilt wird.

## Wenn jemand das Team verlässt

Ab dann erhält die Person keine neuen Inhalte. Was sie geteilt hat, bleibt beim Team. Ein Admin kann die Person außerdem **Herausnehmen** und später **Erneut teilen**.

## Teilen für alle ausschalten

Ein Admin schaltet **Den Graph in dieser Fleet teilen** unter **Was geteilt wird** aus. Es werden keine neuen Inhalte geteilt.

**Ausschalten** lässt die Inhalte bestehen, die Teammitglieder bereits haben. **Ausschalten und geteilte Daten entfernen** sorgt dafür, dass sie von jeder Machine gelöscht werden. Wird das Teilen wieder eingeschaltet, prüft jede Person die Inhalte zuerst erneut.

## Eigene Arbeit nicht mehr teilen

Schalte deine Verbindungen unter **Deine Verbindungen** aus, sofern die Fleet sie nicht verlangt. Die darüber geteilten Inhalte werden zurückgenommen.

Siehe auch [Fleets](fleet.md) und [Sicherheit und Datenschutz](security-and-privacy.md).
