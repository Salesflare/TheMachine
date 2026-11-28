---
title: Sicherheitsstufen
area: security
summary: Mit einem Schalter wählst du Standard oder Vorsichtig. Damit legst du deine Sicherheits- und Datenschutzeinstellungen fest. Der Admin einer Work Fleet wählt eine Stufe für die Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: 9e607c8503623763
---
## Zwei Stufen

Öffne **Einstellungen** und dann **Sicherheit**.

- **Standard**: die heutigen Standardeinstellungen. Es ändert sich nichts.
- **Vorsichtig**: strengere Einstellungen, wenn du weniger auf deinem Handy und weniger gespeichert haben möchtest.

Eine Stufe ist ein Ausgangspunkt. Änderst du danach eine Einstellung, wird als Stufe **Eigene** angezeigt. Wählst du erneut eine Stufe aus, werden die Einstellungen zurückgesetzt.

## Was sich durch Vorsichtig für dich ändert

- **Text in Benachrichtigungen** ist aus: Eine Benachrichtigung sagt „Neue Aufgabe“ oder „Bereit“, aber nicht, was in der Aufgabe steht.
- **Speichern von Anmeldungen anbieten** ist aus. Gespeicherte Anmeldungen für Websites bleiben erhalten, bis du auf **Alle gespeicherten Anmeldungen vergessen** tippst.
- **Arbeitskontakte nachschlagen**, **Anbieten, Erkenntnisse zu teilen** und **Fragen an die Hilfe teilen** sind aus.
- **Prüfen, welche meiner Kontakte eine Machine haben** und **Leute, die meine E-Mail-Adresse haben, dürfen mich finden** sind aus.
- **Details zu „Ausführen“ beibehalten** ist aus: Sie werden 30 Tage lang gespeichert, nicht bis du sie löschst.
- **Was andere Machines meine Machine fragen dürfen** ist auf **Aus** gestellt: Es ist keine Terminplanung mit anderen Machines möglich. Weitere Infos findest du unter [Freunde und das Network](friends.md#scheduling-with-other-machines).
- In einer Familie musst du der Freigabe deiner freien und belegten Zeiten erst zustimmen. Bei Friends wird der Kontext von Terminen abgelehnt.

## Die Stufe einer Work Fleet

Der Inhaber oder ein Admin der Fleet wählt die Stufe in den Fleet-Einstellungen aus: Öffne **Einstellungen** › **Konto** und tippe auf **Fleet**. Alle in der Fleet sehen die Stufe. Bei Vorsichtig gilt:

- Antworten an Teammitglieder warten auf deine Zustimmung, enthalten keine Namen und beziehen sich nur auf Personen aus deinen Arbeitskonten.
- Auch Vorstellungen und Übergaben warten auf deine Zustimmung.
- Der Team Graph teilt E-Mail-Adressen von Kunden, aber keine Anhänge.
- Benachrichtigungen zu Aufgaben bei der Arbeit enthalten keinen Text.
- Arbeitskontakte werden nicht nachgeschlagen.
- Deine Machine prüft deine Kontakte im Network nicht und macht dich nicht über deine E-Mail-Adresse auffindbar, es sei denn, du hast das selbst aktiviert.
- Alle müssen sich alle 7 Tage erneut anmelden.
- Ein Einladungslink funktioniert nur für die E-Mail-Adresse, an die er gesendet wurde.

Mitglieder können strengere Einstellungen als die Fleet wählen, aber keine weniger strengen. Ihre eigenen Einstellungen bleiben erhalten und werden wieder aktiviert, wenn die Fleet zu Standard zurückkehrt.

## In beiden Stufen gleich

Nichts wird ohne deine Zustimmung gesendet: Du siehst jeden Entwurf und tippst auf **Senden**. **Ausführen** und Coding-Agenten funktionieren genauso. Für die Anmeldung brauchst du immer einen Authenticator-Code oder einen Passkey.
