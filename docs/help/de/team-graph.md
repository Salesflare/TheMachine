---
title: Team Graph
area: fleet
summary: Experimentell. Teile Kundenarbeit wie in einem CRM mit deiner Work Fleet. Was geteilt wird, was privat bleibt und wie du etwas für dich behältst.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, machine/app/teammate_line.py, dashboard.html
order: 2
translated: ace098b382312a56
---
In einer Work Fleet kann deine Machine Kundenarbeit wie in einem gemeinsamen CRM mit den Machines deiner Teammitglieder teilen. Die Funktion ist **Experimentell** und standardmäßig ausgeschaltet.

## Einschalten

Ein Admin schaltet **Den Graph in dieser Fleet teilen** unter **Was geteilt wird** ein und bestätigt, dass das Unternehmen diese E-Mail teilen darf und seine Mitarbeitenden darüber informiert hat. Alle sehen, ob die Freigabe eingeschaltet ist.

Wenn die Fleet die Arbeits-E-Mail oder den Arbeitskalender aller Personen verlangt, wird die Freigabe ebenfalls eingeschaltet. Anschließend wählt jede Person unter **Deine Verbindungen** aus, was sonst noch geteilt wird. Die erste Freigabe eines neuen Teammitglieds erfolgt erst nach einer Stunde. So bleibt Zeit, zuerst etwas privat zu halten.

## Deine Verbindungen

Unter **Was geteilt wird** werden bei **Deine Verbindungen** alle Verbindungen mit einem Schalter aufgeführt. Arbeitsverbindungen mit der Domain deiner Fleet sind standardmäßig eingeschaltet. Verbindungen mit der Domain eines anderen Unternehmens sind ausgeschaltet und mit „Anderes Unternehmen, nicht geteilt“ gekennzeichnet. Das gilt auch für Verbindungen deines eigenen Unternehmens, wenn die Fleet einem Kunden gehört. Persönliche Verbindungen werden nie geteilt. Wenn du eine Verbindung ausschaltest, wird alles zurückgenommen, was darüber geteilt wurde.

Der Kalender einer anderen Person, den du über deine eigene Anmeldung liest, wird unter seinem eigenen Namen als persönlicher Kalender angezeigt.

Auch bei eingeschalteter Verbindung wird jeder Thread einzeln eingeordnet. Der Slack-Account deines Unternehmens zählt nur für den Austausch mit Kolleginnen und Kollegen. Nur ein Slack Connect-Chat mit einem anderen Unternehmen kann Kundenarbeit sein. Persönliche Threads, Threads nur mit Kolleginnen und Kollegen, vertrauliche Threads und automatische Nachrichten werden nicht geteilt, außer du teilst sie selbst.

## Von der Fleet verlangt

Ein Admin kann unter **Von der Fleet verlangt** die **Arbeits-E-Mail** und den **Arbeitskalender** aller Personen mit der Domain der Fleet verlangen, nachdem er bestätigt hat, dass das Unternehmen seine Mitarbeitenden darüber informiert hat. Wie bei jedem CRM gehören geschäftliche E-Mails dem Unternehmen. Erforderliche Verbindungen sind mit „Von der Fleet verlangt“ gekennzeichnet und lassen sich nicht ausschalten. Threads, die du privat hältst, bleiben privat.

## Was mit dem Team geteilt wird

- Kunden-Threads: geschäftliche E-Mails mit Personen außerhalb deines Unternehmens, einschließlich Anhängen. Wenn dein Postfach keine Anhänge bereitstellen kann, wird der Thread ohne sie geteilt und als „nicht verfügbar“ gekennzeichnet.
- Kundentermine: eine kurze Zeile im Verlauf, nicht der Termin selbst.
- Geschäftliche Kontakte, Organisationen und Projekte mit einem kurzen Verlauf. Unter **Verlauf** zeigt **Meine** deine Kopien. **Team** ergänzt die Inhalte, die Teammitglieder mit dir geteilt haben. Doppelte Kopien derselben Nachricht werden nur einmal gezählt, und deine Kopie behält ihre Aktionen. Zeige mit der Maus auf **über … +3** oder tippe darauf, um alle Teammitglieder zu sehen, die die Nachricht geteilt haben.
- Eine kleine Kopie des Logos einer Organisation und des geschäftlichen Profilbilds einer Person, aus einer Suche, aus Slack, LinkedIn, X, Salesflare oder Microsoft. Niemals ein Bild aus Google-Kontakten, WhatsApp, Telegram oder Facebook oder ein Bild, das du geändert oder entfernt hast.
- Auf einem Team-Board: die Termine, Zoom-Notizen, Intercom-Unterhaltungen und Chats eines Projekts. Vertrauliche Inhalte, etwa zu Deals, und Chats nur mit Kolleginnen und Kollegen werden nicht geteilt.
- Anzahl und Datum der [Team-Briefings](fleet.md#brief-requests) eines Teammitglieds.
- Antworten, wenn ein Teammitglied fragt, wer jemanden kennt oder Hintergrund zu einem Termin möchte. Siehe [Fleets](fleet.md#answered-by-itself-in-a-work-fleet).
- [Erkenntnisse des Teams](fleet.md#team-learnings): wie das Team arbeitet, ohne Namen oder Kundendetails.

## Bevor du jemandem schreibst

Wenn du einer Kundin oder einem Kunden schreibst, mit der oder dem ein Teammitglied gerade Kontakt hatte, erscheint über dem Nachrichtenfeld unauffällig ein Hinweis, zum Beispiel „Ada hat ihnen gestern eine E-Mail geschrieben“. Der Hinweis wird bei einer Antwort in deinem [Posteingang](inbox.md), beim Entwurf einer Aufgabe und bei einer [neuen E-Mail](email-composer.md) angezeigt. Tippe darauf, um zu lesen, was geteilt wurde. Deine Nachricht wird dadurch nie aufgehalten.

Der Hinweis erscheint, wenn ein Teammitglied von euch zuletzt in den vergangenen 7 Tagen eine E-Mail an die Person geschrieben oder sie getroffen hat und du nicht an der Unterhaltung beteiligt bist. Sobald du der Person geschrieben oder sie getroffen hast, wird der Hinweis nicht mehr angezeigt.

Ein Termin zählt nur, wenn das ganze Team den Termin selbst lesen kann, zum Beispiel weil er auf einem geteilten Board steht, und dein Teammitglied dazu eingeladen war.

Der Hinweis verwendet nur Inhalte, auf die das ganze Team bereits Zugriff hat, und zwar aus geschäftlichen Konten des Unternehmens der Fleet. Wenn du eine Unterhaltung zu „Persönlich“ verschoben hast, wird kein Hinweis angezeigt. Verwenden zwei Fleets dieselbe E-Mail-Domain, erscheint der Hinweis nur bei Konten, die du dem Unternehmen dieser Fleet zugeordnet hast. Bei privaten, persönlichen, vertraulichen oder namentlich geteilten Threads wird kein Hinweis angezeigt. Das gilt auch für Teammitglieder, die gegangen sind oder nicht mehr teilen, und für Fleets, bei denen das Teilen ausgeschaltet ist.

## Von der automatischen Freigabe ausgeschlossen

- Vertrauliche Threads: über den Kauf oder Verkauf eines Unternehmens, Investitionen, Verhandlungen zu Deals, Personalwesen und Einstellungen, Rechtliches, Gesundheit, Geld und Sicherheit. Nicht einmal, dass es sie gibt.
- Automatische E-Mails: Belege, Rechnungen, Benachrichtigungen, Newsletter und Lieferantenrechnungen.
- Threads nur mit Kolleginnen und Kollegen, persönliche E-Mails und alles aus einem persönlichen Konto. Persönliches wird nie geteilt, auch nicht, wenn du auf „Team“ tippst.
- Alles, was du mit **Privat halten** markiert hast, sowie Boards und Projekte, die auf „Nur du“ eingestellt sind.
- Personen, die für dich persönlich sind, zum Beispiel deine Familie oder Freunde, und ihre E-Mails. Ein Projekt, an dem sie beteiligt sind, wird zusammen mit dem Board geteilt, aber ohne sie.

Jeder Thread wird danach beurteilt, worum es darin geht. Dabei kann es zu Fehlern kommen. Prüfe, was geteilt würde, und korrigiere es mit „Privat halten“. Wenn du einen Thread selbst mit dem Team oder bestimmten Personen teilst, wird eine vertrauliche Kennzeichnung übergangen. Prüfe also, wer Zugriff erhält.

## Board mit ausgewählten Personen teilen

Tippe im Menü **⋯** eines Boards auf **Board teilen…** und wähle Teammitglieder aus. Nur sie erhalten die Projekte mit vollständigem Verlauf: E-Mails, Termine und Zoom-Notizen, Intercom-Unterhaltungen, Chats, Aufgaben und Änderungen. Auch vertrauliche Inhalte, etwa zu Deals, werden geteilt.

Persönliche Threads und Threads nur mit Kolleginnen und Kollegen bleiben ausgeschlossen. Das gilt auch für deine Familie und Freunde, automatische E-Mails und Verbindungen, die du nicht ausgewählt hast.

- Ein später zum Board hinzugefügtes Projekt wird ebenfalls geteilt. Wird ein Projekt vom Board entfernt, wird es zurückgenommen.
- Wenn du jemanden entfernst oder niemanden auswählst, wird das Board von der Machine der Person zurückgenommen.
- Um einen einzelnen Thread mit ausgewählten Personen zu teilen, tippe auf seine Kennzeichnung und dann auf **Teilen mit…**. So können auch vertrauliche oder automatische geschäftliche E-Mails geteilt werden, aber niemals persönliche Threads oder Threads nur mit Kolleginnen und Kollegen.

## Nicht sicher? Erst mal warten

Wenn deine Machine sich nicht sicher ist, teilt sie nichts. Diese Threads warten unter **Diese teilen?**. Sie sind nach Themen gruppiert, zum Beispiel „Austausch mit Partnern und Inseraten“, und für jede Gruppe gibt es einen Vorschlag:

- **Mit Team teilen**: mit allen in der Fleet.
- **Teilen mit…**: nur mit den Teammitgliedern, die du auswählst, zum Beispiel einem Board-Mitglied für Gespräche mit Investoren.
- **Privat halten**: der Thread bleibt bei dir.

Mit einem Tippen entscheidest du für eine ganze Gruppe. Öffne eine Gruppe, um einzelne Threads abzuwählen und separat zu entscheiden.

Gespräche über den Kauf, Verkauf oder die Investition in ein Unternehmen sowie Angelegenheiten des Boards sind vertraulich und warten deshalb nicht hier. Gewöhnliche geschäftliche Zusammenarbeit mit einem Partnerunternehmen zählt als Kundenarbeit.

## Vor der ersten Freigabe

Deine erste Freigabe erfolgt eine Stunde, nachdem deine Machine dich darüber informiert hat. Öffne in dieser Zeit **Fleet** und dann **Was geteilt wird**, um die Kunden-Threads zu sehen, die nach Organisation sortiert geteilt würden. Tippe bei einem Thread auf **Privat halten** oder auf **Jetzt teilen**, um ihn sofort zu teilen. Admins sehen, wer noch nichts geteilt hat.

## Was geteilt wird

Solange das Teilen eingeschaltet ist, findest du unter **Fleet** › **Was geteilt wird** alles im Überblick: die Anzahl der Inhalte pro Art, jeden geteilten Thread und den Grund für die Freigabe, die Threads unter **Diese teilen?** sowie alles, was du privat hältst. Tippe auf einen Betreff, um ihn zu lesen. Auch **Einstellungen** und die Kennzeichnung jedes Threads führen hierher.

Ein neuer Kunden-Thread wartet eine Stunde, bevor er geteilt wird. So bleibt dir Zeit, es dir anders zu überlegen. Danach wird er innerhalb einer halben Stunde geteilt. Das Aufheben einer Freigabe und **Privat halten** werden deinem Team innerhalb von 5 Minuten angezeigt.

## Freigabe aufheben

Tippe bei einem Thread auf die Kennzeichnung **Team** und dann auf **Nicht mehr teilen**. Die Machine jedes Teammitglieds löscht den Thread, seine Anhänge und die zugehörigen Zeilen im Verlauf. Ist eine Machine gerade offline, löscht sie die Inhalte, sobald sie wieder online ist. Jemand könnte sie bereits gelesen haben.

Mit **Privat halten** bei einer Person, Organisation oder einem Projekt wird die Freigabe für alle zugehörigen Inhalte aufgehoben.

Wenn du zwei Threads mit demselben Unternehmen privat hältst, fragt deine Machine dich einmal, ob du dieses Unternehmen immer privat halten möchtest.

## Wer kann die Inhalte sehen?

Nur die Machines deiner Teammitglieder. Die Inhalte sind Ende-zu-Ende-verschlüsselt. The Machine Network leitet sie weiter, kann sie aber nicht lesen.

## Beitritt und neue Geräte

Ein Admin lässt jede Person einmalig beitreten. Die Anfrage erscheint bei allen Admins unter **Aufgaben**. Die erste Antwort zählt. Danach braucht das Teilen keine weiteren Bestätigungen.

Bis dahin zeigen der Graph und die Fleet der neuen Person an, auf welche Admins sie wartet. **Meine** und **Team** erscheinen wenige Sekunden nach der Bestätigung, ohne dass die Seite neu geladen werden muss.

Die neue Machine einer Person, die bereits beigetreten ist, erhält den Graph des Teams nach 24 Stunden. Bis dahin können Admins auf **Nicht von der Person** tippen, um die Machine auszuschließen.

## Wenn jemand das Team verlässt

Ab diesem Zeitpunkt erhält die Person nichts Neues mehr. Bereits von ihr geteilte Inhalte bleiben beim Team. Ein Admin kann die Person auch **Herausnehmen** und später erneut **Erneut teilen**.

## Teilen für alle ausschalten

Ein Admin schaltet **Den Graph in dieser Fleet teilen** unter **Was geteilt wird** aus. Es werden keine neuen Inhalte geteilt, und die Seite zeigt das an.

**Ausschalten** lässt die Inhalte, die Teammitglieder bereits erhalten haben, bestehen. **Ausschalten und geteilte Daten entfernen** lässt sie von allen Machines löschen. Wird das Teilen wieder eingeschaltet, prüft jede Person die Inhalte zuerst erneut.

## Eigene Arbeit nicht mehr teilen

Schalte deine Verbindungen unter **Deine Verbindungen** aus, sofern die Fleet sie nicht verlangt. Die darüber geteilten Inhalte werden zurückgenommen.

Siehe auch [Fleets](fleet.md) und [Sicherheit und Datenschutz](security-and-privacy.md).
