---
title: Slack
area: connections
summary: Lies die Slack-Unterhaltungen mit, an denen du beteiligt bist, und sende Nachrichten über den Posteingang in deinem Namen.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 4d64ab169f79744d
---
## Was gelesen wird

Unterhaltungen, an denen du beteiligt bist: Channels, private Channels, Direktnachrichten und Gruppennachrichten. Beim Verbinden werden die letzten 7 Tage eingelesen, danach alle neuen Nachrichten. Die Machine tritt nie selbst einem Channel bei und öffnet auch keine Unterhaltung. In einem ruhigen Channel liest sie etwa einmal täglich mit. Wenn eine Aufgabe die neuesten Nachrichten braucht, liest The Machine sie sofort.

Etwa ein Jahr älterer Nachrichten wird später nach und nach als [Verlauf](history.md) eingelesen.

Slack zeigt nicht an, wenn jemand auf eine ältere Nachricht antwortet. The Machine verfolgt bekannte Threads 30 Tage lang und findet die erste Antwort auf Nachrichten der letzten Woche. Eine spätere Antwort wird nur angezeigt, wenn sie auch an den Channel gesendet wurde.

Bei einer weitergeleiteten Nachricht werden der Name der Person angezeigt, die sie geschrieben hat, bei einem Beitrag einer App der Text und bei einer geteilten Datei ihr Name. Die Datei selbst wird nicht gelesen.

Personen werden mit ihrem Namen angezeigt, Apps mit ihrem Namen, niemals mit einer Slack-ID. Wer kein Slack-Konto mehr hat, wird als ehemaliger Slack-Nutzer angezeigt.

## Was gesendet werden kann

Öffne im [Posteingang](people.md#reply-from-the-timeline) oder in einer Aufgabe eine Slack-Unterhaltung und schreibe in das Feld unten. Dort steht, ob du in einem Thread antwortest (**Im Thread antworten**) oder an alle in der Unterhaltung schreibst (**Nachricht** und der Name der Person oder des Channels).

Antworten in einem Thread erscheinen unter der Nachricht, auf die sie antworten, und sind durch eine Linie mit ihr verbunden. In einem Channel siehst du, wie viele Antworten es gibt, zum Beispiel **3 Antworten**. Wähle die Anzahl aus, um sie dort zu lesen. Eine ältere Nachricht, auf die neu geantwortet wurde, erscheint dort, wo die neue Antwort eingegangen ist. Eine Antwort, die auch an den Channel gesendet wurde, erscheint nur einmal, zusammen mit dem Thread, auf den sie antwortet.

Wenn du eine Antwort in einem Thread öffnest, wird deine Antwort in diesem Thread eingefügt. Von einer Aufgabe aus beginnt eine Antwort in einem Channel oder einer Gruppen-DM immer im Thread der Nachricht. Wähle **×**, um stattdessen in die Unterhaltung zu schreiben.

Um in einem Thread auf eine andere Nachricht zu antworten, fahre mit der Maus darüber und wähle **Im Thread antworten**. Am Handy tippst du auf die Nachricht. Die Nachricht, auf die du antwortest, wird umrandet, und dein Text wird übernommen.

Es wird nichts gesendet, bis du auf **Senden** drückst. In einem Channel oder einer Gruppen-DM fügt Enter eine neue Zeile ein. Wenn du `@name` eingibst, wird die Person nicht benachrichtigt. Bei `@channel`, `@here` oder `@everyone` erscheint vor dem Senden eine Warnung. Wenn deine Verbindung keine Nachrichten senden kann oder du nicht mehr Mitglied bist, kannst du die Unterhaltung nur lesen.

Eine Aufgabe kann weiterhin einen Entwurf für eine Direktnachricht an eine Person erstellen. Eine Antwort auf die Slack-Nachricht, aus der eine Aufgabe entstanden ist, wird in deren Thread eingefügt. Im Entwurf steht **Im Thread**, und er wartet auf deine Freigabe.

Slack-Reaktionen erscheinen auf der Nachricht als die entsprechenden Emojis. Wenn du dich über **Mit Slack anmelden** verbunden hast, kannst du deine eigenen Reaktionen im Dashboard hinzufügen oder zurücknehmen. Sie werden erst gesendet, wenn du darauf drückst. Bei einer Anmeldung, die vor der Einführung von Reaktionen erfolgt ist, gibt es keine Reaktionsschaltfläche. Auf der Slack-Karte steht **Erneut verbinden, um Reaktionen hinzuzufügen**. Verbinde Slack erneut, wenn du Reaktionen nutzen möchtest. Slack kann keine Reaktionen senden, wenn die Nachrichten über einen Maton-API-Schlüssel eingelesen werden.

Eigene Emojis aus deinem Arbeitsbereich, zum Beispiel `:party-blob:`, erscheinen im Chat, im Posteingang und in geöffneten Nachrichten als Bilder, auch als Reaktionen. Wenn du Slack verbindest, werden sie mit übernommen. Bei der Suche und in kopiertem Text wird immer der Name angezeigt.

Wenn du Slack bereits verbunden hast, fragt The Machine beim ersten Öffnen einer Nachricht mit einem eigenen Emoji: **Eigene Emojis aus deinem Arbeitsbereich anzeigen?** Drück auf **Zulassen** und erlaube den Zugriff in Slack. Du kehrst zur Nachricht zurück und siehst die Emojis als Bilder. Die Frage erscheint nur einmal. Wenn du **Nein** auswählst, findest du Slack unter **Verbindungen** weiterhin mit der Option **Emojis erlauben**. Ohne diese Berechtigung siehst du die Namen der Emojis. Alles andere funktioniert wie gewohnt.

## The Machine in Slack

Wo es für dein Team verfügbar ist, erwähne The Machine in Slack oder schreib ihr. Deine Machine antwortet. Unter **Verbindungen** > **Chat** > **The Machine in Slack** siehst du die Workspaces, in denen sie verfügbar ist. Der Inhaber oder ein Admin einer Work Fleet kann dort auf **Zu Slack hinzufügen** und anschließend auf **Zulassen** auf der Slack-Seite drücken. Während der Testphase ist die Funktion für einige Teams verfügbar.

Wenn in der Zeile steht, dass The Machine noch keine Dateien lesen kann, drück auf **Dateizugriff erlauben**. Wenn dort steht, dass sie noch keine Reaktionen sehen kann, drück auf **Reaktionen erlauben**. Alles andere funktioniert auch ohne diese Berechtigungen.

Frag sie, was du The Machine mit Claude oder ChatGPT fragen würdest: welche Aufgaben du hast, was heute ansteht, was jemand geschrieben hat oder ob sie eine Aufgabe zurückstellen, umbenennen oder abschließen soll. Sie verwendet auf deiner Machine dieselben Tools wie diese. Aufgaben, bei denen etwas geschrieben oder gesendet wird, werden als Aufgabe angelegt. Ohne deine Zustimmung wird nichts gesendet. Auf ein Hallo, Danke oder **help** antwortet sie sofort.

In deinen Direktnachrichten mit ihr kann sie auf deine Nachrichten reagieren, statt zu antworten, zum Beispiel mit einem Herz, wenn du dich bedankst. Während der Testphase ist das für einige Personen verfügbar. Wenn dein Team das erlaubt, sieht sie auch, wie du auf ihre Nachrichten an dich reagierst. Ein 👍 kann also deine Antwort sein. Alle anderen Reaktionen ignoriert sie. Mehr dazu: [Mit einem Emoji reagieren](main-chat.md#react-with-an-emoji).

Beispiele und Infos dazu, wie sie in einem Channel antwortet: [The Machine in Slack und Telegram fragen](ask-in-chat.md).

## Was gespeichert wird

Was The Machine liest, bleibt auf deiner Machine, bis du es oder deine Machine löschst. Eine Nachricht aus der letzten Woche, die in Slack gelöscht wird, wird auch hier gelöscht, normalerweise innerhalb eines Tages. Der Hostingdienst speichert weder Kopien deiner Nachrichten noch Slack-Anmeldedaten. Kein KI-Modell wird mit deinen Slack-Daten trainiert. The Machine nutzt KI, die Fehler machen kann. Deshalb wird nichts ohne deine Freigabe gesendet.

Wenn eine Nachricht eintrifft, teilt Slack dem Hostingdienst mit, in welcher Unterhaltung es Neuigkeiten gibt. Der Dienst leitet nur diese Information an deine Machine weiter und speichert nichts.

## Verbinden

1. Öffne **Verbindungen**, **Chat**, **Slack** und dann **Mit Slack anmelden**. Erlaube den Zugriff in Slack. Auf deinem eigenen Computer musst du deine Machine zuerst unter themachine.computer mit deinem Konto koppeln.
2. Neue Nachrichten und Direktnachrichten werden zuerst eingelesen: Eine Unterhaltung mit einer neuen Nachricht wird als Nächstes gelesen, normalerweise innerhalb weniger Minuten. Slack erlaubt Apps, etwa eine Unterhaltung pro Minute zu lesen. Ältere Nachrichten werden deshalb im Laufe einiger Stunden eingelesen.

Eine bestehende Maton-Verbindung funktioniert weiterhin. Öffne sie unter **Verbindungen** und dann **Chat**, und drücke auf **Mit Slack anmelden**. Melde dich im selben Workspace als derselbe Slack-Nutzer an, damit dein Verlauf und deine Einstellungen erhalten bleiben.

## Verbindung entfernen

- Im Dashboard: Öffne unter **Verbindungen** Slack, dann **Details** und anschließend **Trennen**. Bereits eingelesene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** drücken.

## Slack deinstallieren

Wenn du dich über Slack angemeldet hast, öffne in Slack die Seite „Apps verwalten“ deines Workspaces und entferne The Machine. Sie liest sofort nichts mehr und fordert dich auf, dich erneut anzumelden. Bereits eingelesene Inhalte bleiben erhalten. Bei einer Verbindung über Maton entferne die Slack-Verbindung in Maton und lösche den Maton-API-Schlüssel, den du angegeben hast. Ein Slack-Admin kann unter „Apps verwalten“ auch eine der beiden Apps aus dem Workspace entfernen.
