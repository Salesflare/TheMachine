---
title: App installieren und Benachrichtigungen einschalten
area: getting-started
summary: Installiere The Machine auf deinem Handy oder Computer und lass dich bei jeder Aufgabe benachrichtigen. Telegram ist optional.
covers: phone-app
code: manifest.webmanifest, sw.js, dashboard.html
order: 3
translated: 0d3f06ae64fccf77
---
Installiere The Machine als App auf deinem Handy oder Computer, damit du während deiner [Arbeitszeiten](work-hours.md) bei jeder Aufgabe, jedem Ergebnis und jeder Erinnerung benachrichtigt wirst. Wähle unter [Benachrichtigungen](notifications.md) aus, was gesendet wird.

Die Aufgabe **Hol mehr aus The Machine heraus** ganz oben unter Aufgaben enthält jeweils eine Zeile für **Hol dir die App fürs Handy** (siehe [Die mobile App](mobile-app.md)), **Desktop-App herunterladen** (siehe [Die Desktop-App](desktop-app.md)), **Benachrichtigungen einschalten** und **Auf diesem Computer installieren**. Angezeigt werden nur Optionen, die auf dem jeweiligen Gerät noch nicht eingerichtet sind. Über das × in einer Zeile kannst du sie schließen. Dieselben Optionen findest du unter **Einstellungen**, **Allgemein**, **Dieses Gerät**.

**Auf diesem Computer installieren** wird nur auf einem Computer ohne Desktop-App angezeigt, zum Beispiel auf einem Chromebook.

In der Handy-App erscheint bei ausgeschalteten Benachrichtigungen der Hinweis **Lass dich benachrichtigen, wenn etwas deine Aufmerksamkeit braucht.** Über **Einschalten** kannst du die Anfrage des Handys öffnen oder direkt zu den Einstellungen wechseln. Mit **×** wird der Hinweis 7 Tage lang ausgeblendet.

Die Handy-App fragt nicht selbst nach der Erlaubnis für Benachrichtigungen. Sobald deine ersten Aufgaben angezeigt werden, erscheint ein kurzer Hinweis **Verpasse nichts, was deine Aufmerksamkeit braucht** mit den Optionen **Einschalten** und **Nicht jetzt**. Nach **Nicht jetzt** erscheint der Hinweis zunächst nach 1 Tag, dann nach 3 Tagen und danach nach einer Woche wieder, höchstens 5 Mal. Wenn du die Anfrage des Handys einmal abgelehnt hast, bietet die App nur noch **Einstellungen öffnen** an.

## Auf einem Computer (Chrome oder Edge)

1. Öffne dein Dashboard und klicke unter **Einstellungen**, **Allgemein**, **Dieses Gerät** auf **App installieren**. Auf einem Chromebook kannst du stattdessen in der entsprechenden Aufgabe auf **Installieren** klicken.
2. The Machine wird in einem eigenen Fenster geöffnet. Heft sie an die Taskleiste oder das Dock.
3. Klicke in der entsprechenden Zeile auf **Einschalten** und erlaube Benachrichtigungen. Eine Testbenachrichtigung wird sofort angezeigt.

## Auf einem Mac (Safari)

1. Wähle in der Menüleiste von Safari „Ablage“ und dann „Zum Dock hinzufügen“.
2. Öffne The Machine über das Dock und klicke auf **Einschalten**.

## In Firefox

Firefox kann die App nicht installieren. Benachrichtigungen funktionieren im Tab: Klicke in der entsprechenden Zeile auf **Einschalten** oder in den Einstellungen neben **Benachrichtigungen** auf die Glocke.

## Auf einem iPhone oder iPad

1. Öffne dein Dashboard in Safari. Du brauchst iOS 16.4 oder neuer.
2. Tippe auf „Teilen“ und dann auf „Zum Home-Bildschirm“.
3. Öffne The Machine über den Home-Bildschirm und tippe auf **Einschalten**.

Benachrichtigungen funktionieren nur über die App auf dem Home-Bildschirm, nicht in einem Safari-Tab.

## Auf Android

1. Öffne dein Dashboard in Chrome, öffne das Menü und tippe auf **App installieren**.
2. Öffne die App über den Startbildschirm und tippe auf **Einschalten**.

## Prüfen oder ändern

Unter **Einstellungen**, **Allgemein**, **Dieses Gerät** kannst du über die Glocke neben **Benachrichtigungen** die Benachrichtigungen nur für dieses Gerät ein- oder ausschalten. Mit **Test senden** wird eine Testbenachrichtigung an das Gerät geschickt.

Blockiert? Klicke auf einem Computer links neben der Adressleiste auf das Symbol und erlaube Benachrichtigungen. Öffne auf einem iPhone die App „Einstellungen“ und gehe zu „Mitteilungen“ und dann zu „The Machine“.

## Schnell öffnen

Die App zeigt sofort deine zuletzt angezeigten Aufgaben und aktualisiert sie anschließend. Diese Kopie bleibt höchstens 7 Tage lang verschlüsselt auf dem Gerät gespeichert und wird beim Abmelden gelöscht.

## Ohne Internet und bei schlechtem WLAN

Im Flugzeug oder Zug funktioniert das Dashboard weiter. Oben wird eine Leiste mit dem Status **Offline** und dem Zeitpunkt der letzten Aktualisierung angezeigt. Deine Aufgaben, ihre Chats, der Kalender und die Graph-Listen lassen sich auf dem Gerät öffnen.

- **Zurückstellen**, **Nicht nötig**, **Als erledigt markieren**, **Wieder öffnen** und Chat-Nachrichten an The Machine werden mit der Option **Abbrechen** auf dem Gerät vorgemerkt. Sobald du wieder online bist, werden sie automatisch gesendet.
- Nachrichten an andere Personen werden nicht vorgemerkt. Sende sie erneut, sobald du wieder online bist.
- Texte, die du in einen Chat eingibst, bleiben bis zum Senden auf dem Gerät gespeichert, auch wenn du die Seite neu lädst.
- Die App versucht es automatisch weiter. Mit **Jetzt versuchen** wird es sofort erneut versucht.
- Deine eigene Machine erreichst du über Tailscale. Auf einem Handy kann Tailscale im Hintergrund ausgeschaltet werden. Wenn deine Machine darüber nicht erreichbar ist, steht in der Leiste **Tailscale ist auf diesem Gerät möglicherweise ausgeschaltet**. Auf einem Handy öffnet **Tailscale öffnen** Tailscale oder die Store-Seite, damit du es wieder einschalten kannst.
- Eine ausgelastete Machine braucht möglicherweise etwas länger für eine Antwort. Dann zeigt die App **Deine Machine antwortet langsam** an und behält die angezeigten Inhalte bei. Das bedeutet nicht, dass du offline bist.

## Weitere Geräte

Melde dich auf jedem Gerät auf dieselbe Weise an. Bei einer gehosteten Machine kannst du dich schneller anmelden, wenn du für jedes Gerät einen Passkey einrichtest: Gehe zu **Einstellungen** › **Konto** und klicke neben „Anmeldung“ auf **Verwalten**. Dort kannst du auch einen Passkey umbenennen oder entfernen, dich auf einem Gerät von der App abmelden und ein Handy entfernen, das Benachrichtigungen bekommt.

Informationen dazu, wie du die Benachrichtigungen deines Android-Handys als Quelle verwendest, findest du unter [Android-Benachrichtigungen](android.md).
