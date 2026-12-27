---
title: Die Internetverbindung bei dir zu Hause
area: troubleshooting
summary: Lass den Browser deiner gehosteten Machine über deinen Internetanschluss zu Hause ins Internet gehen, damit Websites deine Anmeldungen akzeptieren.
code: machine/setup/browser_login.py
site: Tailscale, Sign in to Tailscale, Use this exit node, Open it in Tailscale, Test it, Sign in again, Stop using it, Sign it out of Tailscale too
keywords: tailscale, exit node, home internet, ip address, cloudflare, linkedin
order: 4
translated: edc4c314a1a9e72f
---
Manche Websites wie LinkedIn, X und Websites mit einer Cloudflare-Prüfung lehnen Anmeldungen über einen Browser in der Cloud ab. Auf deiner Einrichtungsseite kannst du den Browser deiner gehosteten Machine stattdessen über deinen Internetanschluss zu Hause ins Internet schicken, und zwar mit Tailscale. Das ist kostenlos, dauert etwa 10 Minuten und läuft größtenteils automatisch.

## Einrichtung

1. Wähle auf deiner Einrichtungsseite unter dem Browser deiner Machine **Tailscale** aus und klicke auf **Bei Tailscale anmelden**. Melde dich an oder erstelle dort ein kostenloses Konto.
2. Installiere Tailscale auf einem Computer bei dir zu Hause, der eingeschaltet bleibt, und melde dich dort mit demselben Konto an. Nicht auf einem Handy: Es geht in den Ruhemodus.
3. Richte diesen Computer als Exit-Node ein. Auf der Einrichtungsseite wird das Menü für sein Betriebssystem angezeigt. Führe unter Linux `sudo tailscale set --advertise-exit-node` aus.
4. Klicke auf **In Tailscale öffnen** und erlaube den Zugriff: Machine-Einstellungen, Routeneinstellungen bearbeiten, Als Exit-Node verwenden, Speichern. Wähle im selben Menü **Schlüsselablauf deaktivieren** aus.

Die Einrichtungsseite hakt jeden Schritt automatisch ab. Wenn es nur einen Exit-Node gibt, verwendet dein Browser ihn sofort. Gibt es mehrere, wähle einen aus und klicke auf **Diesen Exit-Node verwenden**.

## Überprüfen

Klicke auf **Testen**. Die Seite zeigt dir, von wo aus dein Browser im Internet zu kommen scheint: deine Stadt und deinen Internetanbieter.

## Wenn dein Computer zu Hause ausgeschaltet ist

Dann geht dein Browser direkt über deine Machine ins Internet und wieder über deinen Internetanschluss zu Hause, sobald der Computer wieder eingeschaltet ist. Bei Tailscale abgemeldet? Klicke auf **Erneut anmelden**. Tailscale meldet Geräte nach 6 Monaten ab, sofern der Schlüsselablauf nicht deaktiviert ist. Auf der Einrichtungsseite wird das Datum angezeigt.

## Nicht mehr verwenden

Klicke auf **Nicht mehr verwenden**, damit dein Browser wieder direkt ins Internet geht. Mit **Auch bei Tailscale abmelden** meldest du auch den Browser deiner Machine bei Tailscale ab. In der Admin-Konsole von Tailscale wird er dann als „Expired“ aufgeführt. Dort kannst du ihn entfernen.
