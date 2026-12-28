---
title: Übergaben
area: fleet
summary: Teile eine Aufgabe mit einem Teammitglied oder übergib sie an dessen Machine. Nutze dazu **Übergeben…** bei der Aufgabe. Frag später nach oder nimm sie zurück.
covers: handoffs
code: machine/fleet/requests.py, dashboard.html
order: 3
translated: efc4d69a7602820e
---
## Eine Aufgabe übergeben

1. Öffne bei der Aufgabe **…**, dann **Übergeben…**, und wähle **Ein Teammitglied**.
2. Wähle eine Person aus, prüfe, was mitgeschickt wird (× lässt einen Teil weg), und füge eine Notiz hinzu. Inhalte aus einem persönlichen Konto oder einem anderen Unternehmen werden nicht mitgeschickt.
3. Sende die Aufgabe ab. Die Machine zeigt sie der Person als Aufgabe an.

Die Machine benachrichtigt die Person auf ihrem Handy oder in Telegram. Ist beides nicht eingerichtet, schickt sie einmalig eine E-Mail mit dem Namen der übergebenden Person, dem Titel der Aufgabe und einem Link. Weitere Infos findest du unter [Benachrichtigungen](notifications.md).

Eine Intercom-Konversation wird ebenfalls mitgeschickt. Liest die Machine der Person denselben Intercom-Arbeitsbereich, öffnet **Nachricht lesen** die Konversation, und die Antwort geht in Intercom zurück. Andernfalls enthält die Aufgabe einen Link dorthin.

Solange du wartest, steht in der Aufgabe, worum du gebeten hast und wann („Pat am Di., 3. Nov. gefragt: …“), aber nur, wenn dadurch etwas zum Titel hinzukommt. Die Aufgabe steht unter **Kommt später zurück** mit dem Hinweis „Bei Pat · wartet“ und einem Datum zum Nachfragen. **Jetzt nachhaken** erstellt einen kurzen Nachfass-Entwurf an Pat, den du senden kannst. Mit **Uhrzeit ändern** verschiebst du die Nachfrage.

Kann Pats Machine Pat nicht benachrichtigen, steht in der Aufgabe: „Pat wird nicht benachrichtigt. Sag Pat Bescheid.“ Informiere Pat selbst. Der Hinweis verschwindet, sobald Pat Benachrichtigungen aktiviert.

Die Aufgabe wird nur dann wieder oben angezeigt, wenn etwas zu entscheiden ist: Pat hat geantwortet, abgelehnt oder die Aufgabe erledigt, die Übergabe ist fehlgeschlagen oder eine Frist ist erreicht. Der Zeitpunkt der Nachfrage richtet sich nach dem Fälligkeitsdatum: bei heute in ein paar Stunden, bei bald am vorherigen Arbeitstag, bei dringend am nächsten Morgen und sonst in 3 Arbeitstagen.

Wenn die Aufgabe zum Nachfragen zurückkommt, steht dort „Noch bei Pat“. **Jetzt nachhaken** erstellt bei der Aufgabe einen kurzen Nachfass-Entwurf an Pat dort, wo du gefragt hast (Slack, WhatsApp, Telegram oder per E-Mail). Es wird nichts gesendet, bis du **Senden** auswählst. Danach wartet die Aufgabe wieder auf Pat. Wenn über keine deiner verbundenen Apps eine Nachricht an Pat gesendet werden kann, öffnet sich der Chat mit einem entsprechenden Hinweis. **Zurücknehmen** und **An jemand anderen übergeben** findest du unter **…**, dann **Übergeben…**.

Im Chat der Aufgabe siehst du, wann sie übergeben wurde („An Pats Machine übergeben · 14:02“) und was zurückkam: angenommen, abgelehnt (mit Notiz) oder erledigt. Solange keine Antwort vorliegt, werden **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** angeboten. Um Pat zu erinnern oder die Aufgabe zurückzunehmen, sag es im Chat.

Wenn die Übergabe nicht gesendet wurde, steht das bei der Aufgabe und im Chat. Dort findest du auch **Erneut versuchen**.

## Was die andere Person sieht

Nur diese Aufgabe: deine Bitte, deine Notiz, das Fälligkeitsdatum und den Kontakt sowie Kopien der mitgeschickten Nachrichten (bis zu drei, ohne Anhänge). Nicht dein Postfach und auch keine anderen Aufgaben. Die Person wählt **Annehmen** oder **Ablehnen**.

Sobald die Person annimmt, gehört die Aufgabe ihr. Deine Aufgabe ist erledigt oder wartet auf das Ergebnis, wenn sie ein **Fertig, wenn** enthält. Ihr arbeitet nicht beide an derselben Aufgabe. Wenn jemand sie sich ansehen soll, die Aufgabe aber deine bleiben soll, nutze [Um Review bitten](ask-to-review.md).

## An jemand anderen übergeben

Solange ein Teammitglied die Aufgabe hat, steht das in einer Zeile („Bei Pat · wartet“). Unter **…**, dann **Übergeben…**, findest du **Zurücknehmen** und **An jemand anderen übergeben**. Mit **Zurücknehmen** gehört die Aufgabe wieder dir. Pats Machine wird benachrichtigt, und Pats Antwort ändert die Aufgabe nicht mehr.

**An jemand anderen übergeben** öffnet das Übergabeformular. Du kannst es auch im Chat der Aufgabe sagen („Das sollte an Kim gehen“). Dann steht dort: „Noch bei Pat, bis du die Aufgabe an Kim sendest“, mit **Übergabe prüfen an** Kim.

Eine Aufgabe wird jedem Teammitglied nur einmal übergeben. Solange Pat sie hat, ist die erneute Auswahl von Pat im Übergabeformular eine Nachfrage. **Nachfragen** erstellt denselben Nachfass-Entwurf, bei Bedarf mit einer zusätzlichen Zeile von dir.

**Von Pat zurücknehmen** ist standardmäßig aktiviert. Schalte die Option aus, wenn beide die Aufgabe haben sollen. Es wird nichts gesendet, bis du **Übergeben** auswählst. Pats Machine wird benachrichtigt, und Pats Kopie der Aufgabe wird entfernt.

## Wenn die andere Person ablehnt

Die Person kann einen Grund angeben: Die Aufgabe gehört nicht ihr, sie ist bereits erledigt oder diese Woche ist keine Zeit dafür. Wähle dann **Selbst machen**, **Zurückstellen** oder **Als erledigt markieren** oder gehe unter **…** auf **An jemand anderen übergeben**. Dasselbe gilt, wenn die Person nicht rechtzeitig antwortet. Mit **Selbst machen** wird die Aufgabe wieder zu deiner eigenen Aufgabe unter **Für dich**.

Die Aufgabe kommt auch zu dir zurück, wenn die Person sie angenommen hat und später **Nicht nötig** auswählt. Nachrichten, die nachts eingehen, werden dir zu Beginn deines Tages angezeigt.

## Jemand außerhalb des Network

Wähle **Per E-Mail**. Deine Machine erstellt einen E-Mail-Entwurf, den du senden kannst. Während du tippst, schlägt sie zuerst deine Fleet und dann Personen aus deinem Unternehmen vor. Füge eine Aufgabenseite hinzu, damit die Person mit einem Tippen antworten kann. Weitere Infos findest du unter [Aufgabenseiten](task-pages.md).

Nur für Work-Aufgaben. Wähle aus, was mitgeschickt wird: ein paar Zeilen zur Aufgabe, ihr Entwurf, Links und Dateien. Persönliche Inhalte und Inhalte, die nur für dich bestimmt sind, werden nicht mitgeschickt. Mit **E-Mail vorbereiten** wird die E-Mail an die Aufgabe angehängt. Lies sie durch und sende sie dann aus deinem eigenen Postfach. Es gibt keine Nachverfolgung.

Eine Aufgabe aus Intercom oder Slack hat kein eigenes Postfach. Deshalb wird die E-Mail aus deinem Work-Postfach gesendet.

Die Aufgabe verfolgt sie dann als Versprechen, bis die Person antwortet, dass sie erledigt ist, oder du sie als erledigt markierst. Am Ende der E-Mail steht „Übernimm das in deiner eigenen Machine“. Meldet sich die Person darüber an, kann sie deiner Fleet beitreten, und die Aufgabe wird an ihre Machine übergeben. Du kannst diesen Satz unter **Einstellungen** im Bereich Fleet ausschalten.
