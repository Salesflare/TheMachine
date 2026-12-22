---
title: Sicherheitsstufen
area: security
summary: Mit einem Schalter legst du Standard oder Vorsichtig als Sicherheits- und Datenschutzeinstellung fest. Der Admin einer Work Fleet wählt eine Stufe für die Fleet aus.
covers: settings:security
code: security_levels.py, dashboard.html, machine/fleet/core.py
order: 2
translated: 6010c104c76304f6
---
## Zwei Stufen

Öffne **Einstellungen** und dann **Sicherheit**.

- **Standard**: die heutigen Standardeinstellungen. Es ändert sich nichts.
- **Vorsichtig**: strengere Einstellungen, wenn du weniger auf deinem Handy und weniger geteilt haben möchtest.

Eine Stufe ist ein Ausgangspunkt. Änderst du danach eine Einstellung, wird **Eigene** angezeigt. Wähl erneut eine Stufe aus, um die Einstellungen zurückzusetzen.

## Was sich mit Vorsichtig für dich ändert

- **Text in Benachrichtigungen** ist ausgeschaltet: In einer Benachrichtigung steht „Neue Aufgabe“ oder „Bereit“, nicht der Inhalt der Aufgabe.
- **Speichern von Anmeldungen anbieten** ist ausgeschaltet. Gespeicherte Anmeldungen für angemeldete Websites bleiben erhalten, bis du auf **Alle gespeicherten Anmeldungen vergessen** tippst.
- **Arbeitskontakte nachschlagen**, **Anbieten, Erkenntnisse zu teilen** und **Fragen an die Hilfe teilen** sind ausgeschaltet.
- **Prüfen, welche meiner Kontakte eine Machine haben** und **Leute, die meine E-Mail-Adresse haben, dürfen mich finden** sind ausgeschaltet.
- **Was andere Machines meine Machine fragen dürfen** ist auf **Aus** gesetzt: Es ist keine Terminplanung mit anderen Machines möglich. Weitere Informationen findest du unter [Freunde und das Network](friends.md#scheduling-with-other-machines).
- In einer Familie wirst du zuerst gefragt, bevor freie und belegte Zeiten abgefragt werden. Bei Freunden wird der Kontext des Treffens abgelehnt.

Bei Vorsichtig bleibt dein Verlauf wie bei Standard erhalten: Wie deine Machine gearbeitet hat, bleibt gespeichert, bis du löschst, worauf es sich bezieht. Der Verlauf ist genauso auf dem Datenträger geschützt.

## Die Sicherheitsstufe einer Work Fleet

Der Inhaber der Fleet oder ein Admin wählt die Stufe in den Fleet-Einstellungen aus: Öffne **Einstellungen** › **Konto** und tippe auf **Fleet**. Alle in der Fleet sehen die Einstellung. Bei Vorsichtig gilt:

- Antworten an Teammitglieder werden erst nach deiner Bestätigung versendet, ohne Namen und nur über Personen aus deinen Arbeitskonten.
- Vorstellungen und Übergaben warten ebenfalls auf deine Freigabe.
- Der Team Graph teilt E-Mail-Adressen von Kunden, aber keine Anhänge.
- Benachrichtigungen zu Arbeitsaufgaben enthalten keinen Text.
- Arbeitskontakte werden nicht nachgeschlagen.
- Deine Machine prüft deine Kontakte nicht im Network und macht dich nicht über deine E-Mail-Adresse auffindbar, es sei denn, du hast das selbst aktiviert.
- Alle müssen sich alle 7 Tage neu anmelden.
- Ein Einladungslink funktioniert nur für die E-Mail-Adresse, an die er gesendet wurde.

Mitglieder können strengere Einstellungen als die Fleet wählen, aber keine weniger strengen. Die eigenen Einstellungen bleiben gespeichert und gelten wieder, wenn die Fleet zu Standard zurückkehrt.

## In beiden Stufen gleich

Nichts wird ohne deine Zustimmung weitergegeben. **Ausführen** und Programmieragenten funktionieren wie gewohnt. Für die Anmeldung ist immer ein Authentifizierungscode oder ein Passkey erforderlich.
