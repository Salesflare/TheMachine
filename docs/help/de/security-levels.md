---
title: Sicherheitsstufen
area: security
summary: Mit einem Schalter legst du fest, ob deine Sicherheits- und Datenschutzeinstellungen auf Standard oder Vorsichtig stehen. Für eine Work Fleet wählt der Admin die Stufe aus.
covers: settings:security
code: machine/security_levels.py, dashboard.html, machine/fleet/core.py
order: 2
translated: a5ed90dccee60108
---
## Zwei Stufen

Öffne **Einstellungen** und dann **Sicherheit**.

- **Standard**: die heutigen Standardeinstellungen. Es ändert sich nichts.
- **Vorsichtig**: strengere Einstellungen, wenn du weniger auf deinem Handy und weniger geteilt haben möchtest.

Eine Stufe ist ein Ausgangspunkt. Wenn du danach eine Einstellung änderst, wird als Stufe **Eigene** angezeigt. Wähle erneut eine Stufe aus, um die Einstellungen zurückzusetzen. Mit „Standard“ werden Erkenntnisse oder Hilfe-Themen für das Team von The Machine nie wieder aktiviert. Das geht nur, wenn du **The Machine verbessern helfen** aktivierst.

## Was sich für dich mit „Vorsichtig“ ändert

- **Text in Benachrichtigungen** ist deaktiviert: Eine Benachrichtigung sagt „Neue Aufgabe“ oder „Bereit“, aber nicht, was in der Aufgabe steht.
- **Speichern von Anmeldungen anbieten** ist deaktiviert. Gespeicherte Anmeldungen für Websites bleiben erhalten, bis du auf **Alle gespeicherten Anmeldungen vergessen** tippst.
- **Arbeitskontakte nachschlagen** ist deaktiviert. Außerdem werden keine Erkenntnisse oder Hilfe-Themen mit dem Team von The Machine geteilt.
- **Prüfen, welche meiner Kontakte eine Machine haben** und **Leute, die meine E-Mail-Adresse haben, dürfen mich finden** sind deaktiviert.
- **Was andere Machines meine Machine fragen dürfen** ist auf **Aus** gestellt: Es findet keine Terminplanung mit anderen Machines statt. Mehr dazu unter [Freunde und das Network](friends.md#scheduling-with-other-machines).
- In einer Familie wirst du zuerst gefragt, bevor deine Verfügbarkeitszeiten geteilt werden. Bei Freunden wird der Besprechungskontext abgelehnt.

Mit „Vorsichtig“ bleibt dein Verlauf genauso wie mit „Standard“ erhalten: So bleibt gespeichert, wie deine Machine ihre Aufgaben erledigt hat, bis du löschst, worauf sich der Verlauf bezieht. Er ist auf der Festplatte auf dieselbe Weise geschützt.

## Die Stufe einer Work Fleet

Der Inhaber der Fleet oder ein Admin wählt die Stufe in den Fleet-Einstellungen aus: Öffne **Einstellungen** › **Konto** und tippe auf **Fleet**. Alle Mitglieder der Fleet sehen die Stufe. Bei „Vorsichtig“ gilt:

- Antworten an Teammitglieder warten auf deine Zustimmung, enthalten keine Namen und beziehen sich nur auf Personen aus deinen Arbeitskonten.
- Auch Kontaktvorstellungen und Übergaben warten auf deine Zustimmung.
- Der Team Graph teilt E-Mail-Adressen von Kunden, aber keine Anhänge.
- Benachrichtigungen zu Arbeitsaufgaben enthalten keinen Text.
- Arbeitskontakte werden nicht nachgeschlagen.
- Deine Machine prüft deine Kontakte im Network nicht und macht dich nicht per E-Mail auffindbar, es sei denn, du hast das selbst aktiviert.
- Alle müssen sich alle 7 Tage erneut anmelden.
- Ein Einladungslink funktioniert nur für die E-Mail-Adresse, an die er gesendet wurde.

Mitglieder können strengere Einstellungen als die Fleet wählen, aber keine weniger strengen. Ihre eigenen Einstellungen bleiben erhalten und gelten wieder, wenn die Fleet zu „Standard“ zurückkehrt.

## In beiden Stufen gleich

Nichts wird ohne deine Zustimmung weitergegeben. Bei „Ausführen“ und bei Coding-Agenten ändert sich nichts. Für die Anmeldung ist immer ein Authenticator-Code oder ein Passkey erforderlich.
