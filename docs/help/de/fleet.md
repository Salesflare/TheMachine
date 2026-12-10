---
title: Fleets
area: fleet
summary: Eine Work Fleet für dein Team, eine Family Fleet für dein Zuhause. Machines, die sich gegenseitig helfen, nach deinen Freigaberegeln.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: b61213d6b571b27d
---
Mit einer Fleet kann deine Machine über The Machine Network mit den Machines deines Teams, deiner Familie oder deiner Freunde zusammenarbeiten. Alles, was sie einander mitteilen, ist Ende-zu-Ende-verschlüsselt. Deine Machine antwortet nur nach deinen Regeln.

Mit Version 2 des Nachrichtenformats von Network verwenden Machines einen hybriden Post-Quanten-Schlüsselaustausch (X25519 + ML-KEM-768), um neue Nachrichten zu schützen, falls jemand sie speichert, um sie später zu entschlüsseln. Ältere Machines können weiterhin Nachrichten mit Version 1 empfangen, die nur X25519 verwendet.

## Fleet-Arten

- **Work Fleet**: für dein Team. Übergib Arbeit, frag, **wer jemanden kennt**, lass Kontakte vermitteln und erhalte ein Team-Briefing.
- **Family Fleet**: für bis zu 6 Personen. Wenn alle Zeit haben, könnt ihr Aufgaben und Pläne teilen und die Machine der anderen fragen. Kostenlos; für gehostete Machines gilt darin ein Familienpreis. Mehr dazu unter [Familie](family.md).
- **Freunde**: einzelne Personen auf The Machine. Kostenlos. Mehr dazu unter [Freunde](friends.md).

## Der Fleet-Tab

Er wird angezeigt, sobald du einer Fleet beigetreten bist. Für jede Fleet gibt es einen Bereich, gefolgt von Freunde, Network, Teilen und Aktivität. Inhaber und Admins sehen außerdem **Verwalten**. Bei einer Work Fleet, die ihren Graph teilt, wird auch **Was geteilt wird** angezeigt.

## Kosten, Fleet verlassen und eine Fleet starten

Unter dem Namen jeder Fleet zeigt **Was sie kostet** die Plätze, wer für deine Machine bezahlt und, wenn du Inhaber bist, die Karte und Rechnungen der Fleet. Mit **Diese Fleet verlassen** trittst du aus. Als Inhaber musst du die Fleet zuerst an jemand anderen übergeben. Mit **Weitere Fleet starten** startest du eine neue Fleet.

Jede dieser Optionen öffnet den entsprechenden Schritt in deinem Konto. Wenn sich der Preis ändert, wird dir der Betrag zuerst zur Bestätigung angezeigt. Auf einer selbst gehosteten Machine öffnet sich dein Konto in einem neuen Tab, wo du dich anmeldest.

Wenn du eine Work Fleet verlässt, entfernt deine Machine die Arbeitsdaten des Unternehmens und alles, was sie daraus gelernt hat. Erkenntnisse, die nur beschreiben, wie du arbeitest, und das Unternehmen nicht nennen, bleiben 7 Tage lang unter **Aus einem Job, den du verlassen hast** bei den Erkenntnissen. Du kannst sie behalten oder entfernen. Nicht eindeutige Erkenntnisse werden mit den übrigen gelöscht.

## Deine Fleet fragen

Frag im Fleet-Tab „Wer kennt jemanden bei Acme?“ oder wähle bei einer Organisation im [Graph](graph.md) die Option **Fleet fragen**. Die Machine jedes Teammitglieds antwortet nach den eigenen Freigaberegeln und fragt zuerst nach, wenn die Regel das vorsieht.

Für alles andere kannst du in deiner Work Fleet **Frag irgendwas** verwenden. Jedes Teammitglied erhält einen Antwortentwurf aus den eigenen Arbeitskonten. Nichts wird zurückgegeben, bis die Person den Entwurf abschickt. Dabei werden nur Inhalte berücksichtigt, die sie selbst geschrieben oder besprochen hat. Eingegangene E-Mails, etwa ein Newsletter oder eine CC-Mail, werden zwar als Treffer angezeigt, aber nicht für Entwürfe verwendet.

## Automatische Antworten in einer Work Fleet

In einer Standard-Work-Fleet beantwortet deine Machine drei Arten von Fragen von Teammitgliedern automatisch: **wer jemanden kennt**, **Meeting-Kontext** („Wer ist dieser Gast?“) und **wer geteilte E-Mails bearbeitet**. Dafür verwendet sie nur, was der [Team Graph](team-graph.md) bereits mit deinem Team teilt, niemals private, persönliche oder sensible Unterhaltungen. Jede Antwort wird im Fleet-Tab unter **Aktivität** angezeigt.

Damit eine Antwort nicht mehr automatisch erfolgt, stelle sie unter **Teilen** auf **Nie**. Eine gespeicherte Regel **Erst mich fragen** gilt wie **Immer**. Ausnahme: Nach einer Wiederherstellung, die du ohne ein vertrauenswürdiges Journal gestartet hast, bleibt sie auf **Erst mich fragen**, bis du sie unter **Sicherung** **Behalten** oder **Zurücklegen** auswählst. Solange die Freigabe des Team Graph deaktiviert ist, fragt deine Machine dich zuerst, wer jemanden kennt und welcher Meeting-Kontext vorliegt.

Work Fleets mit vorsichtiger Freigabe, Friends und Family fragen dich weiterhin zuerst. Für persönliche Vorstellungen, Übergaben und kostenlose Fragen gelten weiterhin die jeweiligen eigenen Regeln.

## Erkenntnisse des Teams

Deine Machine hält höchstens einmal täglich fest, wie dein Team arbeitet. Dafür verwendet sie Kundenunterhaltungen, die der Team Graph bereits teilt. Zum Beispiel: „Rückerstattungsanfragen werden über den Support-Posteingang mit der Rückerstattungsvorlage beantwortet.“ Die Erkenntnisse werden im Bereich deiner Work Fleet unter **Erkenntnisse des Teams** angezeigt und sind für alle in der Fleet sichtbar. Jede wird außerdem unter **Aktivität** protokolliert. Niemand wird vorher gefragt.

- Nur Unterhaltungen, an denen jemand aus deinem Team beteiligt war. Niemals private, persönliche oder sensible Unterhaltungen.
- Nur Erkenntnisse, die für mehrere Kunden gelten: etwa ein Ablauf, ein Tool, ein Schreibstil oder wer wofür zuständig ist. Niemals etwas über einen einzelnen Kunden, Feedback zu deinem eigenen Produkt oder Namen, Adressen, Nummern und Zitate.
- Bei Unsicherheit werden Erkenntnisse verworfen.

Wenn deine Machine eine Aufgabe für dieses Unternehmen vorbereitet, berücksichtigt sie passende Erkenntnisse. Deine eigenen Fakten, Regeln und Skills haben Vorrang. Für persönliche Aufgaben werden die Erkenntnisse nie verwendet. In der Aufgabe steht, wenn eine Erkenntnis eingeflossen ist, zum Beispiel: „Eine Erkenntnis des Teams wurde verwendet: Rückerstattungen gehen über den Support-Posteingang raus.“ Tippe dort auf **Entfernen**, um sie für die ganze Fleet zu löschen.

Alle in der Fleet können eine Erkenntnis **Entfernen**. Sie wird dann für alle gelöscht und nicht erneut erstellt. Um das zu verhindern, deaktiviere in den Einstellungen unter Sicherheit **Anbieten, Erkenntnisse zu teilen**. Work Fleets mit vorsichtiger Freigabe erhalten keine Erkenntnisse.

## Team-Briefing

Wähle im Fleet-Tab unter **Teilen** für das **Team-Briefing** die Option **Täglich** oder **Wöchentlich**. Deine Machine fragt dann die Machines deiner Teammitglieder nach Zahlen und Daten. Was deine Aufmerksamkeit braucht, erscheint unter Arbeit bei den Aufgaben: etwa ein Kunde, der auf ein Teammitglied wartet, ein Unternehmen ohne Aktivität seit mindestens zwei Wochen, zwei Personen aus deinem Team, die denselben Leuten schreiben, oder ein geteiltes Meeting.

- In einer Aufgabe steht, auf wen gewartet wird, seit wann, worum die Person gebeten hat und was auf dem Spiel steht, etwa ein offenes Projekt. Gibt es nichts Konkretes zu berichten, bleibt der Punkt im Briefing und wird nicht zu einer Aufgabe.
- Das Unternehmen und die Teammitglieder sind mit ihren Seiten verknüpft. Unter **Details** siehst du, was sie geschrieben haben (tippe darauf, um es zu lesen), was auf dem Spiel steht, wer aus dem Team Kontakt hat und welche Unterhaltungen zuletzt stattgefunden haben. Angezeigt werden nur Inhalte, die der [Team Graph](team-graph.md) teilt.
- Steht das Geschriebene nur in den E-Mails eines Teammitglieds, nennt die Aufgabe die Person, die du fragen kannst.
- Mit **Das Team fragen** wird eine vorausgefüllte Frage dazu verschickt. Die Antworten erscheinen in der Aufgabe.
- **Nicht nötig** schließt die Aufgabe und das Briefing lernt daraus. Sie erscheint erst wieder, wenn es etwas Neues gibt.
- Wenn jemand antwortet oder die Aufgabe übernimmt, wird sie automatisch geschlossen. Eine Aufgabe zu einem Unternehmen, für das es bereits eine Aufgabe gibt, wird dieser hinzugefügt.

## Briefing-Anfragen

Jeden Morgen fragt ein Teammitglied mit aktiviertem Team-Briefing deine Machine nach Zahlen und Daten. In einer Work Fleet antwortet deine Machine automatisch. Sie verwendet nur Inhalte, die der [Team Graph](team-graph.md) bereits teilt, und antwortet nicht, solange die Freigabe des Team Graph deaktiviert ist. Jede Antwort erscheint im Fleet-Tab unter **Aktivität**, niemals als Aufgabe oder Benachrichtigung.

Um das zu beenden, deaktiviere im Fleet-Tab unter **Teilen** die Option **Meine Kurzfakten mit dem Team teilen**. Im Briefing der anderen Person wird dann angezeigt, dass du nicht geantwortet hast.

In einer Fleet mit vorsichtiger Freigabe findest du Anfragen im Fleet-Tab unter **Briefing-Anfragen**. Wähle **Einmal teilen**, **Immer teilen**, **Ablehnen** oder **Nie**. Es wird nichts geteilt, bevor du eine Auswahl triffst. Nicht beantwortete Anfragen laufen ab.

## Team Graph

In einer Work Fleet werden Kundenarbeiten mit deinem Team geteilt, nachdem du sie geprüft hast. Mehr dazu unter [Team Graph](team-graph.md).

## Geteilte Verbindungen

Inhaber und Admins einer Fleet richten Stripe und Intercom ein und verwalten sie im Fleet-Tab unter **Geteilte Verbindungen**. Empfänger haben nur Lesezugriff und können sehen, wer den Zugriff erteilt hat. Eine Anleitung zum Einrichten und Entfernen findest du unter [Stripe](stripe.md) und [Intercom](intercom.md).

Prüfe beim Auswählen der Empfänger die E-Mail-Adressen ihrer Konten. Die Kennzeichnungen **Admin** und **Inhaber** entsprechen der Personenliste.

## Was deine Machine beantwortet

Lege die Regeln für jede Fleet einzeln im Bereich Teilen fest. Mehr dazu unter [Teilregeln](sharing-rules.md). Über **Einstellungen** gelangst du direkt zu **Fleet-Regeln**.

## Anmeldung mit dem Unternehmenskonto

Teammitglieder können mit ihrem Unternehmenskonto beitreten. In einer gehosteten Work Fleet kann ein Inhaber oder Admin, der mit Google Workspace oder Microsoft 365 angemeldet ist, auf der Kontoseite **Anmeldung mit dem Unternehmenskonto** aktivieren.

Teammitglieder, die sich mit der Unternehmensdomain anmelden, sehen **Beitritt anfragen**. Ein Inhaber oder Admin muss jede Anfrage **Freigeben**. Private Gmail- und Outlook.com-Konten zählen nicht.

Wenn du jemanden aus der Fleet entfernst, wird die Person überall abgemeldet.

Wie du einer Fleet beitrittst, eine startest oder eine Machine auf deinem eigenen Computer koppelst, erfährst du unter [Tarife und Abrechnung](plans-and-billing.md) und [Freunde und das Network](friends.md).

## Für Inhaber und Admins

Unter **Verwalten** im Fleet-Tab findest du alle Fleets, die du verwaltest, sowie die Personen, ihre Rollen und die Einladungen. Auf einer gehosteten Machine kannst du dort Personen einladen und entfernen, Rollen ändern und Beitrittsanfragen beantworten. Änderungen, die sich auf den Preis auswirken, öffnen dein Konto zur Bestätigung. Auf einer selbst gehosteten Machine siehst du, wer dazugehört, und einen Link zu den Einstellungen der Fleet in deinem Konto. Dort verwaltest du die Personen und Einladungen.

**Fleet-Einstellungen** findest du unter dem Namen jeder Fleet in ihrem Bereich und unter Verwalten. Damit öffnest du die Einstellungen der Fleet in deinem Konto: geteilte Verbindungen, Sicherheit, Anmeldung mit dem Unternehmenskonto, welche Machine antwortet und diese beiden Bereiche:

- **Kürzlich entfernt**: alle Personen, die entfernt wurden oder die Fleet verlassen haben. „Entfernt, bestätigt“ bedeutet, dass ihre Machine die Arbeitsdaten gelöscht hat und die Person überall abgemeldet ist. Bis dahin steht dort **Ausstehend** mit einer Begründung.
- **Aktivität**: wer was wann getan hat, darunter Einladungen, Beitritte, Entfernungen, Rollen, gehostete Machines, Abrechnung, geteilte Verbindungen und Freigaben. Außerdem wird jedes Mal protokolliert, wenn unser Supportteam den Machine-Bericht oder die Protokolle eines Mitglieds gelesen hat. Nachrichteninhalte werden nie protokolliert. Mit **CSV herunterladen** exportierst du die Daten. Sie werden 12 Monate lang aufbewahrt.

**Vor dem Start einer Machine eines Mitglieds fragen** gilt für den Inhaber: Ist die Option aktiviert, wartet die Machine eines neuen Mitglieds auf deine Zustimmung, auch in einer kostenlosen Fleet. Ist sie deaktiviert, startet die Machine in einer kostenlosen Fleet sofort und du wirst benachrichtigt. Eine kostenpflichtige Machine wartet immer auf deine Bestätigung des Betrags.

Nach **Nicht mehr teilen** wird bei einer geteilten Verbindung „Entfernt, bestätigt“ angezeigt, sobald alle Machines den Zugriff darauf verloren haben.
