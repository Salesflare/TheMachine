---
title: Sicherheitsstufen
area: security
summary: Ein Schalter für Standard oder Vorsichtig legt deine Sicherheits- und Datenschutzeinstellungen fest. Für eine Work Fleet wählt der Admin eine Stufe für die gesamte Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: 6b5ff7d5803b6c7b
---
## Zwei Stufen

Öffne **Einstellungen** und dann **Sicherheit**.

- **Standard**: die aktuellen Standardeinstellungen. Es ändert sich nichts.
- **Vorsichtig**: strengere Einstellungen, wenn du weniger auf deinem Handy und weniger geteilt haben möchtest.

Eine Stufe ist ein Ausgangspunkt. Änderst du danach eine Einstellung, wird die Stufe als **Eigene** angezeigt. Wähle erneut eine Stufe aus, um die Einstellungen zurückzusetzen.

## Was sich mit Vorsichtig für dich ändert

- **Text in Benachrichtigungen** ist ausgeschaltet: In einer Benachrichtigung steht „Neue Aufgabe“ oder „Bereit“, nicht, worum es in der Aufgabe geht.
- **Speichern von Anmeldungen anbieten** ist ausgeschaltet. Gespeicherte Anmeldungen für Websites bleiben erhalten, bis du auf **Alle gespeicherten Anmeldungen vergessen** tippst.
- **Arbeitskontakte nachschlagen**, **Anbieten, Erkenntnisse zu teilen** und **Fragen an die Hilfe teilen** sind ausgeschaltet.
- **Prüfen, welche meiner Kontakte eine Machine haben** und **Leute, die meine E-Mail-Adresse haben, dürfen mich finden** sind ausgeschaltet.
- **Was andere Machines meine Machine fragen dürfen** ist auf **Aus** gesetzt: Es gibt keine Terminplanung mit anderen Machines. Weitere Informationen findest du unter [Freunde und das Network](friends.md#scheduling-with-other-machines).
- In einer Family Fleet wird bei Abfragen deiner freien und belegten Zeiten zuerst deine Zustimmung eingeholt. Bei Freunden wird der Kontext des Treffens nicht geteilt.

Vorsichtig bewahrt deinen Verlauf genauso wie **Standard**: Wie deine Machine ihre Arbeit erledigt hat, bleibt gespeichert, bis du löschst, worum es dabei geht. Der Verlauf ist auf dem Datenträger genauso geschützt.

## Die Stufe einer Work Fleet

Der Inhaber der Fleet oder ein Admin wählt die Stufe in den Fleet-Einstellungen aus: Öffne **Einstellungen** › **Konto** und tippe auf **Fleet**. Alle Mitglieder der Fleet sehen die Stufe. Bei **Vorsichtig** gilt Folgendes:

- Antworten an Teammitglieder warten auf deine Zustimmung, enthalten keine Namen und beziehen sich nur auf Personen aus deinen Arbeitskonten.
- Vorstellungen und Übergaben warten ebenfalls auf deine Zustimmung.
- Der Team Graph teilt E-Mail-Adressen von Kundinnen und Kunden, aber keine Anhänge.
- Benachrichtigungen zu Aufgaben für die Arbeit enthalten keinen Text.
- Arbeitskontakte werden nicht nachgeschlagen.
- Deine Machine prüft weder deine Kontakte im Network noch macht sie dich über deine E-Mail-Adresse auffindbar, außer du hast das selbst aktiviert.
- Alle müssen sich alle 7 Tage erneut anmelden.
- Ein Einladungslink funktioniert nur mit der E-Mail-Adresse, an die er gesendet wurde.

Mitglieder können strengere Einstellungen als die Fleet wählen, aber keine weniger strengen. Ihre eigenen Einstellungen bleiben gespeichert und gelten wieder, wenn die Fleet zu **Standard** zurückkehrt.

## In beiden Stufen gleich

Ohne deine Zustimmung wird nichts gesendet: Du siehst jeden Entwurf und tippst auf **Senden**. **Ausführen** und Coding-Agenten funktionieren in beiden Stufen gleich. Für die Anmeldung brauchst du immer einen Authenticator-Code oder einen Passkey.
