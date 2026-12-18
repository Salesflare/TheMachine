---
title: Sicherheitsstufen
area: security
summary: Mit einem Schalter legst du über Standard oder Vorsichtig deine Sicherheits- und Datenschutzeinstellungen fest. Der Admin einer Work Fleet wählt eine Stufe für die Fleet aus.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: df722642c7fc2ef1
---
## Zwei Stufen

Öffne **„Einstellungen“** und dann **Sicherheit**.

- **Standard**: die aktuellen Standardeinstellungen. Es ändert sich nichts.
- **Vorsichtig**: strengere Einstellungen, wenn du weniger auf deinem Handy und weniger geteilt haben möchtest.

Eine Stufe ist ein Ausgangspunkt. Änderst du danach eine Einstellung, wird **Eigene** angezeigt. Wähle erneut eine Stufe aus, um die Einstellungen zurückzusetzen.

## Was sich mit „Vorsichtig“ für dich ändert

- **Text in Benachrichtigungen** ist ausgeschaltet: Eine Benachrichtigung sagt „Neue Aufgabe“ oder „Bereit“, aber nicht, worum es bei der Aufgabe geht.
- **Speichern von Anmeldungen anbieten** ist ausgeschaltet. Gespeicherte Anmeldungen bei Websites bleiben erhalten, bis du auf **Alle gespeicherten Anmeldungen vergessen** tippst.
- **Arbeitskontakte nachschlagen**, **Anbieten, Erkenntnisse zu teilen** und **Fragen an die Hilfe teilen** sind ausgeschaltet.
- **Prüfen, welche meiner Kontakte eine Machine haben** und **Leute, die meine E-Mail-Adresse haben, dürfen mich finden** sind ausgeschaltet.
- **Was andere Machines meine Machine fragen dürfen** ist auf **Aus** eingestellt: Es ist keine Terminplanung mit anderen Machines möglich. Weitere Informationen findest du unter [Freunde und das Network](friends.md#scheduling-with-other-machines).
- In einer Familie werden freie und belegte Zeiten erst nach deiner Zustimmung geteilt. Bei Freunden wird der Kontext des Treffens abgelehnt.

Bei Vorsichtig bleibt dein Verlauf wie bei Standard erhalten: Wie deine Machine ihre Arbeit erledigt hat, bleibt gespeichert, bis du löschst, worauf sich der Verlauf bezieht. Die Daten sind auf der Festplatte genauso geschützt.

## Die Stufe einer Work Fleet

Der Inhaber der Fleet oder ein Admin wählt die Stufe in den Fleet-Einstellungen aus: Öffne **„Einstellungen“** › **Konto** und tippe auf **„Fleet“**. Alle in der Fleet sehen die gewählte Stufe. Bei Vorsichtig gilt:

- Antworten an Teammitglieder warten auf deine Zustimmung, enthalten keine Namen und beziehen sich nur auf Personen aus deinen Arbeitskonten.
- Vorstellungen und Übergaben warten ebenfalls auf deine Zustimmung.
- Der Team Graph teilt E-Mail-Adressen von Kunden ohne deren Anhänge.
- Benachrichtigungen zu Arbeitsaufgaben enthalten keinen Text.
- Arbeitskontakte werden nicht nachgeschlagen.
- Deine Machine prüft deine Kontakte im Network nicht und macht dich nicht über deine E-Mail-Adresse auffindbar, es sei denn, du hast das selbst aktiviert.
- Alle müssen sich alle 7 Tage erneut anmelden.
- Ein Einladungslink funktioniert nur mit der E-Mail-Adresse, an die er gesendet wurde.

Mitglieder können strengere Einstellungen als die Fleet wählen, aber keine weniger strengen. Ihre eigenen Einstellungen bleiben erhalten und gelten wieder, wenn die Fleet zurück zu Standard wechselt.

## In beiden Stufen gleich

Nichts wird ohne deine Zustimmung weitergegeben. **Ausführen** und Coding-Agenten funktionieren genauso. Für die Anmeldung ist immer ein Authenticator-Code oder ein Passkey erforderlich.
