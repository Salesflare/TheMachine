---
title: Team Graph
area: fleet
summary: Experimentell. Teile Kundenarbeit mit deiner Work Fleet, wie in einem CRM. Was geteilt wird, was nicht und wie du etwas privat hältst.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: c7a14ee99dea7de4
---
In einer Work Fleet kann deine Machine Kundenarbeit mit den Machines deiner Teammitglieder teilen, ähnlich wie in einem gemeinsamen CRM. Die Funktion ist **Experimentell** und standardmäßig ausgeschaltet.

## Aktivieren

Ein Admin aktiviert **Den Graph in dieser Fleet teilen** unter **Was geteilt wird** und bestätigt, dass das Unternehmen diese E-Mails teilen darf und seine Mitarbeitenden informiert hat. Alle sehen, ob die Funktion eingeschaltet ist.

Wenn die Fleet die Arbeits-E-Mail oder den Arbeitskalender aller verlangt, wird die Funktion ebenfalls aktiviert. Anschließend wählt jede Person unter **Deine Verbindungen** aus, was sonst noch geteilt wird. Der erste Beitrag eines neuen Teammitglieds wird eine Stunde lang zurückgehalten, damit die Person ihn vorher privat halten kann.

## Deine Verbindungen

Unter **Was geteilt wird** listet **Deine Verbindungen** jede Verbindung mit einem Schalter auf. Arbeitsverbindungen mit der Domain deiner Fleet sind standardmäßig eingeschaltet. Verbindungen mit der Domain eines anderen Unternehmens sind standardmäßig ausgeschaltet und mit „Anderes Unternehmen, nicht geteilt“ gekennzeichnet. Das gilt auch für die Domain deines eigenen Unternehmens, wenn die Fleet einem Kunden gehört. Persönliche Verbindungen werden nie geteilt. Wenn du eine Verbindung ausschaltest, wird alles zurückgenommen, was darüber geteilt wurde.

Der Kalender einer anderen Person, den du über deine eigene Anmeldung liest, wird unter seinem eigenen Namen als persönlich angezeigt.

Auch innerhalb einer eingeschalteten Verbindung wird jeder Thread weiterhin eingeordnet. Der Slack deiner Firma zählt nur als Kommunikation mit Kolleginnen und Kollegen. Nur ein Slack-Connect-Chat mit einem anderen Unternehmen kann Kundenarbeit sein. Persönliche, nur für Kolleginnen und Kollegen bestimmte, vertrauliche und automatisierte Threads werden nicht geteilt, außer du teilst einen davon selbst.

## Von der Fleet verlangt

Ein Admin kann unter **Von der Fleet verlangt** für alle die **Arbeits-E-Mail** und den **Arbeitskalender** mit der Domain der Fleet verlangen, nachdem bestätigt wurde, dass das Unternehmen seine Mitarbeitenden informiert hat. Arbeits-E-Mails gehören dem Unternehmen, wie bei jedem CRM. Als erforderlich gekennzeichnete Verbindungen zeigen „Von deiner Fleet verlangt“ an und lassen sich nicht ausschalten. Threads, die du privat hältst, bleiben privat.

## Was das Team erhält

- Kunden-Threads: Arbeits-E-Mails mit Personen außerhalb deines Unternehmens, einschließlich Anhängen.
- Besprechungen mit Kunden: eine kurze Zeile im Verlauf, nicht die Besprechung selbst.
- Berufliche Kontakte, Organisationen und Projekte mit einem kurzen Verlauf. Unter **Verlauf** zeigt **Meine** deine Kopien. **Team** ergänzt, was Teammitglieder mit dir geteilt haben. Kopien derselben Nachricht werden nur einmal gezählt, und deine Kopie behält ihre Aktionen. Bewege den Mauszeiger darüber oder tippe auf **über … +3**, um alle Teammitglieder zu sehen, die die Nachricht geteilt haben.
- Eine kleine Kopie des Logos einer Organisation und des beruflichen Fotos einer Person, von einer Suche, Slack, LinkedIn, X, Salesflare oder Microsoft. Nie ein Bild aus Google-Kontakten, WhatsApp, Telegram oder Facebook und nie ein Bild, das du geändert oder entfernt hast.
- Auf einem Team-Board: die Besprechungen eines Projekts, Zoom-Notizen, Intercom-Unterhaltungen und Chats. Vertrauliche Inhalte wie Geschäfte und Chats, die nur für Kolleginnen und Kollegen bestimmt sind, werden nicht geteilt.
- Anzahl und Datum der [Team-Briefings](fleet.md#brief-requests) eines Teammitglieds.
- Antworten, wenn ein Teammitglied fragt, wer jemanden kennt oder Kontext zu einer Besprechung braucht. Weitere Infos findest du unter [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Erkenntnisse fürs Team](fleet.md#team-learnings): wie das Team arbeitet, ohne Namen oder Kundendetails.

## Nicht automatisch geteilt

- Vertrauliche Threads: Kauf oder Verkauf eines Unternehmens, Investitionen, Verhandlungen, Personalangelegenheiten und Einstellungen, Rechtliches, Gesundheit, Finanzen und Sicherheit. Nicht einmal, dass es sie gibt.
- Automatisierte E-Mails: Belege, Rechnungen, Benachrichtigungen, Newsletter und Lieferantenrechnungen.
- Threads nur mit Kolleginnen und Kollegen, persönliche E-Mails und alles von einem persönlichen Konto. Persönliches wird nie geteilt, auch nicht, wenn du auf „Team“ tippst.
- Alles, was du mit **Privat halten** markiert hast, sowie Boards und Projekte, die auf „Nur du“ eingestellt sind.
- Personen, die für dich persönlich sind, wie deine Familie oder Freunde, und ihre E-Mails. Ein Projekt, an dem sie beteiligt sind, wird trotzdem mit dem Board geteilt, aber ohne sie.

Jeder Thread wird danach beurteilt, worum es darin geht. Dabei kann es zu Fehlern kommen. Prüfe, was geteilt würde, und korrigiere es mit „Privat halten“. Wenn du einen Thread selbst mit dem Team oder bestimmten Personen teilst, hat das Vorrang vor einer Kennzeichnung als vertraulich. Prüfe also, wer ihn erhält.

## Board mit ausgewählten Personen teilen

Tippe im Menü **⋯** eines Boards auf **Board teilen…** und wähle Teammitglieder aus. Nur sie erhalten die Projekte des Boards mit ihrem vollständigen Verlauf: E-Mails, Besprechungen und Zoom-Notizen, Intercom-Unterhaltungen, Chats, Aufgaben und Änderungen. Auch vertrauliche Inhalte wie Geschäfte werden geteilt.

Persönliche Threads und Threads nur mit Kolleginnen und Kollegen bleiben außen vor, ebenso deine Familie und Freunde, automatisierte E-Mails und Verbindungen, die du nicht ausgewählt hast.

- Ein später zum Board hinzugefügtes Projekt wird ebenfalls geteilt. Wird ein Projekt vom Board entfernt, wird es zurückgenommen.
- Entferne eine Person oder wähle niemanden aus, und das Board wird von der Machine dieser Person zurückgenommen.
- Um einen einzelnen Thread mit ausgewählten Personen zu teilen, tippe auf seine Kennzeichnung und dann auf **Teilen mit…**. Das kann vertrauliche oder automatisierte Arbeits-E-Mails einschließen, aber niemals persönliche Threads oder Threads nur mit Kolleginnen und Kollegen.

## Unsicher? Erst mal zurückhalten

Wenn deine Machine unsicher ist, teilt sie den Thread nicht. Er bleibt unter **Diese teilen?** zurückgehalten. Die Threads sind nach Art gruppiert, zum Beispiel „Partner- und Angebotsaustausch“, und für jede Gruppe gibt es einen Vorschlag:

- **Mit Team teilen**: mit allen in der Fleet.
- **Teilen mit…**: nur mit den Teammitgliedern, die du auswählst, zum Beispiel einem Board-Mitglied für Gespräche mit Investorinnen und Investoren.
- **Privat halten**: der Thread bleibt bei dir.

Mit einem Tippen entscheidest du für eine ganze Gruppe. Öffne eine Gruppe, um Threads abzuwählen, über die du einzeln entscheiden möchtest.

Gespräche über den Kauf, Verkauf oder die Investition in ein Unternehmen sowie Angelegenheiten des Boards sind vertraulich. Sie werden hier also nicht zurückgehalten. Die alltägliche Arbeit mit einem Partnerunternehmen zählt als Kundenarbeit.

## Vor dem ersten Teilen

Eine Stunde nachdem deine Machine dich informiert hat, wird dein erster Beitrag automatisch geteilt. Öffne in dieser Stunde **Fleet** und dann **Was geteilt wird**, um die Kunden-Threads zu sehen, die nach Organisation sortiert geteilt würden. Tippe bei einem davon auf **Privat halten** oder auf **Jetzt teilen**, um ihn sofort zu teilen. Admins sehen, wer noch nichts geteilt hat.

## Was geteilt wird

Unter **Fleet** › **Was geteilt wird** siehst du alles: die Anzahl pro Art, jeden geteilten Thread und warum er geteilt wurde, die Threads unter **Diese teilen?** sowie alles, was du privat hältst. Tippe auf einen Betreff, um ihn zu lesen. Auch **Einstellungen** und die Kennzeichnung jedes Threads führen hierher.

Ein neuer Kunden-Thread wird eine Stunde lang zurückgehalten, bevor er geteilt wird. So hast du Zeit, es dir anders zu überlegen. Danach wird er innerhalb einer halben Stunde geteilt. Das Zurücknehmen und **Privat halten** wird deinem Team innerhalb von 5 Minuten angezeigt.

## Teilen beenden

Tippe bei einem Thread auf die Kennzeichnung **Team** und dann auf **Nicht mehr teilen**. Die Machine jedes Teammitglieds löscht den Thread, seine Anhänge und seine Verlaufszeilen. Ist die Machine gerade offline, werden die Inhalte gelöscht, sobald sie wieder online ist. Jemand könnte den Thread bereits gelesen haben.

Mit **Privat halten** bei einer Person, Organisation oder einem Projekt wird alles davon nicht mehr geteilt.

Wenn du zwei Threads mit demselben Unternehmen privat hältst, fragt dich deine Machine einmal, ob du dieses Unternehmen immer privat halten möchtest.

## Wer sieht die Inhalte?

Nur die Machines deiner Teammitglieder. Die Inhalte sind Ende-zu-Ende-verschlüsselt. The Machine Network leitet sie weiter, kann sie aber nicht lesen.

## Beitritt und neue Geräte

Ein Admin lässt jede Person einmalig zu. Die Anfrage wird unter **Aufgaben** für alle Admins angezeigt. Die erste Antwort zählt. Danach ist für das Teilen keine weitere Zustimmung nötig.

Bis dahin zeigen der Graph und die Fleet der neuen Person an, auf welche Admins sie wartet. **Meine** und **Team** werden wenige Sekunden nach der Zustimmung angezeigt, ohne dass die Seite neu geladen werden muss.

Die neue Machine einer Person, die bereits dabei ist, erhält den Graph des Teams nach 24 Stunden. Bis dahin können Admins auf **Nicht von der Person** tippen, damit er nicht hinzugefügt wird.

## Wenn jemand das Team verlässt

Ab diesem Zeitpunkt erhält die Person nichts Neues mehr. Was sie geteilt hat, bleibt beim Team. Ein Admin kann die Person auch **Herausnehmen** und später wieder **Erneut teilen**.

## Teilen für alle ausschalten

Ein Admin schaltet **Den Graph in dieser Fleet teilen** unter **Was geteilt wird** aus. Danach wird nichts Neues geteilt.

**Ausschalten** lässt die bereits geteilten Inhalte bei den Teammitgliedern. **Ausschalten und geteilte Daten entfernen** lässt sie von jeder Machine löschen. Wird das Teilen wieder eingeschaltet, prüft es zuerst jede Person erneut.

## Eigene Arbeit nicht mehr teilen

Schalte deine Verbindungen unter **Deine Verbindungen** aus, sofern die Fleet sie nicht verlangt. Bereits geteilte Inhalte werden zurückgenommen.

Siehe auch [Fleets](fleet.md) und [Sicherheit und Datenschutz](security-and-privacy.md).
