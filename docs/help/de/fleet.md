---
title: Fleets
area: fleet
summary: Eine Work Fleet für dein Team, eine Family Fleet für Zuhause. Machines, die sich gegenseitig helfen, nach deinen Regeln fürs Teilen.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 5fd397e948d97541
---
Mit einer Fleet kann deine Machine über The Machine Network mit den Machines deines Teams, deiner Familie oder deiner Freunde zusammenarbeiten. Was sie einander mitteilen, ist Ende-zu-Ende-verschlüsselt, und deine Machine antwortet nur nach deinen Regeln.

Mit Version 2 des Nachrichtenformats von The Machine Network verwenden Machines einen hybriden postquanten-sicheren Schlüsselaustausch (X25519 + ML-KEM-768). So sind neue Nachrichten geschützt, falls jemand sie speichert, um sie später zu entschlüsseln. Ältere Machines können weiterhin Nachrichten mit Version 1 empfangen, die nur X25519 verwendet.

## Fleet-Arten

- **Work Fleet**: dein Team. Übergib Aufgaben, frag, wer jemanden kennt, lass Kontakte herstellen und erhalte ein Team-Briefing.
- **Family Fleet**: bis zu 6 Personen. Wenn alle Zeit haben: geteilte Aufgaben und Pläne sowie Fragen an die Machine der anderen. Kostenlos; gehostete Machines darin haben einen Familientarif. Mehr dazu unter [Familie](family.md).
- **Freunde**: einzelne Personen auf The Machine. Kostenlos. Mehr dazu unter [Freunde](friends.md).

## Der Fleet-Tab

Er wird angezeigt, sobald du einer Fleet beigetreten bist. Für jede Fleet gibt es einen Bereich, danach folgen Freunde, Network, Teilen und Aktivität. Inhaber und Admins sehen außerdem **Verwalten**. Bei einer Work Fleet, die ihren Graph teilt, gibt es auch **Was geteilt wird**.

## Kosten, eine Fleet verlassen und eine Fleet starten

Unter dem Namen jeder Fleet zeigt **Was sie kostet** die Anzahl der Plätze, wer für deine Machine zahlt und für den Inhaber die Karte und Rechnungen der Fleet. Mit **Diese Fleet verlassen** verlässt du sie. Der Inhaber muss sie zuerst an jemand anderen übergeben. Mit **Weitere Fleet starten** startest du eine neue Fleet.

Jeder dieser Einträge öffnet den entsprechenden Schritt in deinem Konto. Wenn sich der Preis ändert, wird dir der Betrag zuerst zur Bestätigung angezeigt. Auf einer selbst gehosteten Machine öffnen sie dein Konto in einem neuen Tab, in dem du dich anmeldest.

Wenn du eine Work Fleet verlässt, entfernt deine Machine die Arbeitsdaten des Unternehmens und alles, was sie daraus gelernt hat. Erkenntnisse, die nur beschreiben, wie du arbeitest, und das Unternehmen nicht nennen, bleiben unter **Aus einem Job, den du verlassen hast** in „Lernen“ 7 Tage lang erhalten. Du kannst sie behalten oder entfernen. Unsichere Erkenntnisse werden zusammen mit dem Rest gelöscht.

## Deine Fleet fragen

Frag im Fleet-Tab „Wer kennt jemanden bei Acme?“ oder wähle bei einer Organisation im [Graph](graph.md) **Fleet fragen**. Die Machine jedes Teammitglieds antwortet nach den eigenen Regeln fürs Teilen und fragt die Person zuerst, wenn die Regel das vorsieht.

Für alles andere kannst du im Bereich deiner Work Fleet **Frag irgendwas** verwenden. Jedes Teammitglied erhält einen Antwortentwurf aus den eigenen Arbeitskonten. Nichts wird zurückgeschickt, bevor die Person es sendet. Der Entwurf berücksichtigt nur, was sie geschrieben oder besprochen hat. Eingegangene E-Mails, zu denen sie nichts beigetragen hat, etwa ein Newsletter oder eine E-Mail in CC, werden zwar gefunden, aber nicht in den Entwurf aufgenommen.

## Automatische Antworten in einer Work Fleet

In einer Standard-Work-Fleet beantwortet deine Machine drei Arten von Fragen von Teammitgliedern automatisch: **wer jemanden kennt**, **Meeting-Kontext** („Wer ist dieser Gast?“) und **wer geteilte E-Mails bearbeitet**. Sie verwendet nur Informationen aus dem [Team Graph](team-graph.md), die bereits mit deinem Team geteilt werden, niemals private, persönliche oder sensible Unterhaltungen. Jede Antwort wird im Fleet-Tab unter **Aktivität** angezeigt.

Um eine dieser Antworten zu stoppen, stell sie unter **Teilen** auf **Nie**. Eine Regel mit der Einstellung **Erst mich fragen** funktioniert wie **Immer**, außer nach einer Wiederherstellung, die du ohne ein vertrauenswürdiges Journal gestartet hast. In diesem Fall bleibt sie auf **Erst mich fragen**, bis du sie unter **Sicherung** **Behalten** oder **Zurücklegen** wählst. Wenn das Teilen über den Team Graph deaktiviert ist, fragt dich deine Machine zuerst, wer jemanden kennt und welcher Meeting-Kontext relevant ist.

In vorsichtigen Work Fleets, Friends und Family fragt deine Machine weiterhin zuerst. Für Kontaktvermittlungen, Übergaben und kostenlose Fragen gelten weiterhin die jeweiligen Regeln.

## Erkenntnisse des Teams

Deine Machine hält fest, wie dein Team arbeitet. Dafür nutzt sie Kundenunterhaltungen, die bereits über den Team Graph geteilt werden, und erstellt höchstens einmal täglich eine Erkenntnis. Zum Beispiel: „Rückerstattungsanfragen werden über den Support-Posteingang mit der Rückerstattungsvorlage beantwortet.“ Die Erkenntnisse werden für alle in der Fleet im Bereich deiner Work Fleet unter **Erkenntnisse des Teams** angezeigt und jeweils unter **Aktivität** protokolliert. Niemand wird vorher gefragt.

- Nur Unterhaltungen, an denen jemand aus deinem Team beteiligt war. Niemals private, persönliche oder sensible Unterhaltungen.
- Nur Erkenntnisse, die für mehrere Kunden gelten: etwa ein Ablauf, ein Tool, ein Schreibstil oder wer für was zuständig ist. Niemals etwas über einzelne Kunden, Feedback zu deinem eigenen Produkt oder Namen, Adressen, Zahlen und Zitate.
- Unsichere Erkenntnisse werden verworfen.

Deine Machine nutzt passende Erkenntnisse, wenn sie eine Arbeitsaufgabe für dieses Unternehmen vorbereitet. Deine eigenen Fakten, Regeln und Skills haben Vorrang. Für persönliche Aufgaben werden die Erkenntnisse nicht verwendet. Bei einer Aufgabe, für die eine Erkenntnis genutzt wurde, steht das dabei, zum Beispiel: „Team-Erkenntnis verwendet: Rückerstattungen werden über den Support-Posteingang verschickt.“ Tippe dort auf **Entfernen**, um sie für die gesamte Fleet zu löschen.

Alle in der Fleet können eine Erkenntnis über **Entfernen** löschen. Sie ist dann für alle weg und wird nicht neu erstellt. Um das zu verhindern, deaktiviere unter Einstellungen > Sicherheit **Anbieten, Erkenntnisse zu teilen**. In vorsichtigen Work Fleets gibt es keine solchen Erkenntnisse.

## Team-Briefing

Wähle im Fleet-Tab unter **Teilen** für **Team-Briefing** die Option **Täglich** oder **Wöchentlich**. Deine Machine fragt dann die Machines deiner Teammitglieder nach Zahlen und Daten. Was deine Aufmerksamkeit braucht, erscheint unter Arbeit in „Aufgaben“: etwa ein Kunde, der auf ein Teammitglied wartet, ein Unternehmen, bei dem seit mindestens zwei Wochen nichts passiert ist, zwei Personen aus deinem Team, die dieselben Leute anschreiben, oder ein gemeinsames Meeting.

- Eine Aufgabe nennt, auf wen sie wartet, seit wann, worum die Person gebeten hat und was auf dem Spiel steht, zum Beispiel ein laufendes Projekt. Gibt es nichts Konkretes zu berichten, bleibt der Punkt im Briefing und wird nicht zur Aufgabe.
- Unternehmen und Teammitglieder sind mit ihren Seiten verknüpft. **Details** zeigt, was sie geschrieben haben (tippe darauf, um es zu lesen), was auf dem Spiel steht, wer aus dem Team Kontakt hat und welche Unterhaltungen zuletzt stattgefunden haben. Angezeigt werden nur Informationen, die der [Team Graph](team-graph.md) teilt.
- Wenn das Geschriebene nur in den E-Mails eines Teammitglieds steht, nennt die Aufgabe, wen du fragen kannst.
- Mit **Das Team fragen** wird eine vorausgefüllte Frage dazu gesendet. Die Antworten erscheinen in der Aufgabe.
- **Nicht nötig** schließt die Aufgabe und hilft dem Briefing dazuzulernen. Sie kommt nur wieder, wenn etwas Neues passiert.
- Wenn jemand antwortet oder die Aufgabe übernimmt, wird sie automatisch geschlossen. Eine Aufgabe zu einem Unternehmen, für das du bereits eine Aufgabe hast, wird dieser hinzugefügt.

## Anfragen fürs Briefing

Ein Teammitglied mit aktiviertem Team-Briefing fragt deine Machine jeden Morgen nach Zahlen und Daten. In einer Work Fleet antwortet deine Machine automatisch, ausschließlich mit Informationen, die der [Team Graph](team-graph.md) bereits teilt. Solange das Teilen über den Team Graph deaktiviert ist, antwortet sie nicht. Jede Antwort wird im Fleet-Tab unter **Aktivität** angezeigt, niemals als Aufgabe oder Benachrichtigung.

Um das zu stoppen, deaktiviere im Fleet-Tab unter **Teilen** die Option **Meine Kurzfakten mit dem Team teilen**. Im Briefing steht dann, dass du nicht geantwortet hast.

In einer vorsichtigen Fleet findest du Anfragen im Fleet-Tab unter **Briefing-Anfragen**. Wähle **Einmal teilen**, **Immer teilen**, **Ablehnen** oder **Nie**. Es wird nichts geteilt, bevor du eine Auswahl triffst. Nicht beantwortete Anfragen laufen ab.

## Team Graph

In einer Work Fleet wird die Kundenarbeit mit deinem Team geteilt, nachdem du sie geprüft hast. Mehr dazu unter [Team Graph](team-graph.md).

## Geteilte Verbindungen

Ein Inhaber oder Admin kann Stripe oder Intercom einmal verbinden und die Verbindung im Fleet-Tab über **Geteilte Verbindungen** mit dem Team teilen. Teammitglieder können die Verbindung lesen, aber nicht ändern, und sehen, wer sie geteilt hat. Nur Admins können sie ändern oder das Teilen beenden. Mehr dazu unter [Stripe](stripe.md) und [Intercom](intercom.md).

## Was deine Machine beantwortet

Lege die Regeln für jede Fleet einzeln im Bereich „Teilen“ fest. Mehr dazu unter [Teilregeln](sharing-rules.md). Unter **Einstellungen** findest du eine Verknüpfung: **Fleet-Regeln**.

## Anmeldung mit dem Unternehmenskonto

Teammitglieder können mit ihrem Unternehmenskonto beitreten. In einer gehosteten Work Fleet kann ein Inhaber oder Admin, der mit Google Workspace oder Microsoft 365 angemeldet ist, auf der Kontoseite **Anmeldung mit dem Unternehmenskonto** aktivieren.

Teammitglieder, die sich mit der Unternehmensdomain anmelden, sehen **Beitritt anfragen**. Ein Inhaber oder Admin muss jede Anfrage **Freigeben**. Private Gmail- und Outlook.com-Konten zählen nicht.

Wenn du jemanden aus der Fleet entfernst, wird die Person überall abgemeldet.

Informationen zum Beitreten zu einer Fleet, zum Starten einer Fleet oder zum Koppeln einer Machine auf deinem eigenen Computer findest du unter [Tarife und Abrechnung](plans-and-billing.md) und [Freunde und das Network](friends.md).

## Für Inhaber und Admins

Unter **Verwalten** im Fleet-Tab werden alle Fleets angezeigt, die du verwaltest, einschließlich ihrer Mitglieder, Rollen und Einladungen. Auf einer gehosteten Machine kannst du dort Personen einladen, Rollen ändern, Personen entfernen und Beitrittsanfragen beantworten. Wenn sich dadurch der Preis ändert, wird zuerst dein Konto geöffnet, damit du den Betrag bestätigen kannst. Auf einer selbst gehosteten Machine siehst du, wer zur Fleet gehört, sowie einen Link zu den Fleet-Einstellungen in deinem Konto. Dort verwaltest du Mitglieder und Einladungen.

**Fleet-Einstellungen** öffnet die Einstellungen der Fleet in deinem Konto. Du findest den Eintrag im Bereich der Fleet unter ihrem Namen und unter „Verwalten“. Dort kannst du geteilte Verbindungen, Sicherheit, die Anmeldung mit dem Unternehmenskonto und die Antworten deiner Machine einstellen. Außerdem gibt es diese beiden Bereiche:

- **Kürzlich entfernt**: alle Personen, die entfernt wurden oder die Fleet verlassen haben. „Entfernt, bestätigt“ bedeutet, dass ihre Machine die Arbeitsdaten gelöscht hat und die Person überall abgemeldet ist. Bis dahin wird **Ausstehend** angezeigt, zusammen mit dem Grund.
- **Aktivität**: wer was wann getan hat, darunter Einladungen, Beitritte, Entfernungen, Rollen, gehostete Machines, Abrechnung, geteilte Verbindungen und Freigaben. Hier wird auch jedes Mal aufgezeichnet, wenn unser Supportteam den Bericht oder die Protokolle einer Machine eines Mitglieds gelesen hat. Nachrichteninhalte werden nie erfasst. Mit **CSV herunterladen** exportierst du die Daten. Sie werden 12 Monate lang aufbewahrt.

**Vor dem Starten der Machine eines Mitglieds fragen**, für den Inhaber: Ist die Option aktiviert, wartet die Machine eines neuen Mitglieds auf deine Zustimmung, auch in einer kostenlosen Fleet. Ist sie deaktiviert, startet die Machine in einer kostenlosen Fleet sofort, und du wirst darüber informiert. Bei einer kostenpflichtigen Machine musst du den Betrag immer bestätigen.

Nach **Nicht mehr teilen** wird bei einer geteilten Verbindung „Entfernt, bestätigt“ angezeigt, sobald alle Machines keinen Zugriff mehr darauf haben.
