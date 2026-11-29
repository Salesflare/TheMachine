---
title: Fleets
area: fleet
summary: Eine Work Fleet für dein Team, eine Family Fleet für Zuhause. Machines, die sich nach deinen Freigaberegeln gegenseitig unterstützen.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 7e96b4c09dbccb4b
---
Mit einer Fleet kann deine Machine über The Machine Network mit den Machines deines Teams, deiner Familie oder deiner Freunde zusammenarbeiten. Was sie einander mitteilen, ist Ende-zu-Ende-verschlüsselt. Deine Machine antwortet nur nach deinen Regeln.

## Arten von Fleets

- **Work Fleet**: für dein Team. Übergib Arbeit, frag, wer jemanden kennt, lass Kontakte herstellen und erhalte ein Team-Briefing.
- **Family Fleet**: für bis zu 6 Personen. Wenn alle Zeit haben, könnt ihr Aufgaben und Pläne teilen und die Machine der anderen etwas fragen. Kostenlos. Für gehostete Machines gilt ein Familientarif. Siehe [Familie](family.md).
- **Freunde**: einzelne Personen auf The Machine. Kostenlos. Siehe [Freunde](friends.md).

## Der Fleet-Tab

Er wird angezeigt, sobald du einer Fleet beigetreten bist. Für jede Fleet gibt es einen Bereich, gefolgt von Freunde, Network, Teilen und Aktivität. Inhaber und Admins sehen außerdem **Verwalten**. Bei einer Work Fleet, die ihren Graph teilt, gibt es auch **Was geteilt wird**.

## Kosten, Fleet verlassen und eine Fleet starten

Unter dem Namen jeder Fleet zeigt **Was sie kostet** die Plätze, wer für deine Machine bezahlt und für den Inhaber die Karte und Rechnungen der Fleet. Mit **Diese Fleet verlassen** verlässt du die Fleet. Der Inhaber muss sie zuerst jemand anderem übergeben. Mit **Weitere Fleet starten** startest du eine neue Fleet.

Jede dieser Optionen öffnet den entsprechenden Bereich deines Kontos. Wenn sich der Preis ändert, wird dir der Betrag zuerst zur Bestätigung angezeigt. Auf einer selbst gehosteten Machine öffnen sich die Optionen in einem neuen Tab mit deinem Konto, bei dem du dich anmelden musst.

Wenn du eine Work Fleet verlässt, entfernt deine Machine die Arbeitsdaten dieses Unternehmens und die Erkenntnisse, die sie daraus gewonnen hat. Erkenntnisse, die sich nur darauf beziehen, wie du arbeitest, und keinen Bezug zum Unternehmen nennen, werden unter **Aus einem Job, den du verlassen hast** im Bereich Lernen 7 Tage lang aufbewahrt. Du kannst sie behalten oder entfernen. Bei unsicheren Erkenntnissen wird wie bei allen anderen vorgegangen: Sie werden gelöscht.

## Deine Fleet fragen

Frag im Fleet-Tab „Wer kennt jemanden bei Acme?“ oder wähle bei einer Organisation im [Graph](graph.md) **Frag die Fleet**. Die Machine jeder Person im Team antwortet nach den jeweiligen Freigaberegeln und fragt vorher nach, wenn die Regel das vorsieht.

Für alles andere kannst du im Bereich deiner Work Fleet **Frag irgendwas** verwenden. Jede Person im Team erhält einen Antwortentwurf aus den eigenen Arbeitskonten. Die Antwort wird erst geteilt, wenn sie abgeschickt wird. Der Entwurf berücksichtigt nur, worüber die Person geschrieben oder gesprochen hat. Eingegangene Mails, auf die sie nicht geantwortet hat, etwa Newsletter oder CC-Mails, werden zwar gefunden, aber nicht für Entwürfe verwendet.

## Automatische Antworten in einer Work Fleet

In einer Standard-Work-Fleet beantwortet deine Machine drei Arten von Fragen aus dem Team automatisch: **wer jemanden kennt**, **Meeting-Kontext** („Wer ist dieser Gast?“) und **wer geteilte E-Mails bearbeitet**. Sie verwendet nur Informationen, die der [Team Graph](team-graph.md) bereits mit deinem Team teilt, niemals private, persönliche oder sensible Unterhaltungen. Jede Antwort erscheint im Fleet-Tab unter **Aktivität**.

Um eine dieser Antworten zu stoppen, stell sie unter **Teilen** auf **Nie**. Eine gespeicherte Regel mit **Erst mich fragen** gilt wie **Immer**. Solange die Freigabe des Team Graph deaktiviert ist, fragt deine Machine dich zuerst, wenn jemand wissen möchte, wer jemanden kennt oder nach Meeting-Kontext fragt.

In Vorsichtige Work Fleets, Friends und Family Fleets fragt deine Machine weiterhin zuerst nach. Für persönliche Kontakte, Übergaben und kostenlose Fragen gelten weiterhin die jeweiligen Regeln.

## Erkenntnisse des Teams

Deine Machine hält fest, wie dein Team arbeitet. Dafür nutzt sie Kundenunterhaltungen, die der Team Graph bereits teilt, und erstellt höchstens einmal täglich eine Erkenntnis. Zum Beispiel: „Rückerstattungsanfragen werden über den Support-Posteingang mit der Vorlage für Rückerstattungen beantwortet.“ Sie erscheinen im Bereich deiner Work Fleet unter **Erkenntnisse des Teams**, wo sie alle in der Fleet sehen können. Jede Erkenntnis wird außerdem unter **Aktivität** protokolliert. Niemand wird vorher gefragt.

- Nur Unterhaltungen, an denen jemand aus deinem Team beteiligt war. Niemals private, persönliche oder sensible Unterhaltungen.
- Nur Erkenntnisse, die für mehrere Kunden gelten: zu einem Ablauf, einem Tool, einem Schreibstil oder dazu, wer wofür zuständig ist. Niemals etwas über einen einzelnen Kunden, Feedback zu deinem eigenen Produkt oder Namen, Adressen, Zahlen oder Zitate.
- Unsichere Erkenntnisse werden verworfen.

Wenn deine Machine eine Work-Aufgabe für dieses Unternehmen vorbereitet, verwendet sie passende Erkenntnisse. Deine eigenen Fakten, Regeln und Skills haben Vorrang. Persönliche Aufgaben berücksichtigen diese Erkenntnisse nie. Bei einer Aufgabe, für die eine Erkenntnis verwendet wurde, steht das dabei, zum Beispiel: „Eine Erkenntnis des Teams wurde verwendet: Rückerstattungen werden über den Support-Posteingang verschickt.“ Tippe dort auf **Entfernen**, um die Erkenntnis für die ganze Fleet zu löschen.

Jede Person in der Fleet kann eine Erkenntnis mit **Entfernen** löschen. Sie ist dann für alle gelöscht und wird nicht erneut erstellt. Um das zu verhindern, deaktiviere unter Einstellungen und Sicherheit **Anbieten, Erkenntnisse zu teilen**. In Vorsichtige Work Fleets werden keine Erkenntnisse erstellt.

## Team-Briefing

Wähle im Fleet-Tab unter **Teilen** **Täglich** oder **Wöchentlich** für das **Team-Briefing** aus. Deine Machine fragt dann die Machines deiner Teammitglieder nach Zahlen und Daten. Was deine Aufmerksamkeit erfordert, erscheint unter Arbeit bei den Aufgaben: zum Beispiel ein Kunde, der auf ein Teammitglied wartet, ein Unternehmen, von dem es seit zwei Wochen oder länger nichts Neues gibt, zwei Personen aus deinem Team, die dieselben Leute anschreiben, oder ein gemeinsames Meeting.

- Eine Aufgabe nennt, auf wen sie wartet, seit wann, worum die Person gebeten hat und was auf dem Spiel steht, etwa ein laufendes Projekt. Gibt es nichts Konkretes zu berichten, bleibt es eine Zeile im Briefing und wird nicht zur Aufgabe.
- Das Unternehmen und die Teammitglieder sind mit ihren Seiten verknüpft. **Details** zeigt, was sie geschrieben haben. Tippe darauf, um es zu lesen. Außerdem siehst du, worum es geht, wer aus dem Team Kontakt hat und die neuesten Unterhaltungen, aber nur, was der [Team Graph](team-graph.md) teilt.
- Wenn die Nachricht nur in den Mails eines Teammitglieds steht, steht in der Aufgabe, wen du fragen kannst.
- Mit **Das Team fragen** wird eine vorausgefüllte Frage dazu gesendet. Die Antworten erscheinen in der Aufgabe.
- **Nicht nötig** schließt die Aufgabe und das Briefing merkt sich deine Entscheidung. Sie erscheint nur wieder, wenn es etwas Neues gibt.
- Wenn jemand antwortet oder die Aufgabe übernimmt, wird sie automatisch geschlossen. Eine Aufgabe zu einem Unternehmen, für das du bereits eine Aufgabe hast, wird dieser hinzugefügt.

## Briefing-Anfragen

Jeden Morgen fragt die Machine eines Teammitglieds mit aktiviertem Team-Briefing deine Machine nach Zahlen und Daten. In einer Work Fleet antwortet deine Machine automatisch und teilt nur, was der [Team Graph](team-graph.md) bereits freigibt. Bei deaktivierter Freigabe des Team Graph wird nichts geteilt. Jede Antwort erscheint im Fleet-Tab unter **Aktivität**, niemals als Aufgabe oder Benachrichtigung.

Um das zu stoppen, deaktiviere im Fleet-Tab unter **Teilen** die Option **Meine Kurzfakten mit dem Team teilen**. Im Briefing steht dann, dass du nicht geantwortet hast.

In einer Vorsichtigen Fleet warten Anfragen im Fleet-Tab unter **Briefing-Anfragen** auf dich. Wähle **Einmal teilen**, **Immer teilen**, **Ablehnen** oder **Nie**. Es wird nichts geteilt, bevor du dich entscheidest. Nicht beantwortete Anfragen laufen ab.

## Team Graph

In einer Work Fleet werden Kundenprojekte mit deinem Team geteilt, nachdem du sie geprüft hast. Siehe [Team Graph](team-graph.md).

## Geteilte Verbindungen

Ein Inhaber oder Admin kann Stripe oder Intercom einmal verbinden und im Fleet-Tab unter **Geteilte Verbindungen** mit dem Team teilen. Teammitglieder können die Verbindung nutzen, aber nicht ändern, und sehen, wer sie geteilt hat. Nur Admins können sie ändern oder beenden. Siehe [Stripe](stripe.md) und [Intercom](intercom.md).

## Was deine Machine beantwortet

Lege die Regeln für jede Fleet einzeln im Bereich Teilen fest. Siehe [Freigaberegeln](sharing-rules.md). Unter **Einstellungen** gibt es die Verknüpfung **Fleet-Regeln**.

## Anmeldung mit dem Unternehmenskonto

Teammitglieder können mit ihrem Unternehmenskonto beitreten. In einer gehosteten Work Fleet kann ein Inhaber oder Admin, der mit Google Workspace oder Microsoft 365 angemeldet ist, auf der Kontoseite **Anmeldung mit dem Unternehmenskonto** aktivieren.

Teammitglieder, die sich mit der Domain des Unternehmens anmelden, sehen **Beitritt anfragen**. Ein Inhaber oder Admin muss jede Anfrage **Freigeben**. Private Gmail- und Outlook.com-Konten zählen nie.

Wenn du jemanden aus der Fleet entfernst, wird die Person überall abgemeldet.

Wie du einer Fleet beitrittst, eine startest oder eine Machine auf deinem eigenen Computer koppelst, erfährst du unter [Tarife und Abrechnung](plans-and-billing.md) und [Freunde und das Network](friends.md).

## Für Inhaber und Admins

Unter **Verwalten** im Fleet-Tab siehst du alle Fleets, die du verwaltest, mit den Mitgliedern, ihren Rollen und den Einladungen. Auf einer gehosteten Machine kannst du dort Personen einladen, Rollen ändern, Personen entfernen und Beitrittsanfragen beantworten. Wenn sich dadurch der Preis ändert, öffnet sich zuerst dein Konto, damit du die Änderung bestätigen kannst. Auf einer selbst gehosteten Machine siehst du, wer zur Fleet gehört. Ein Link führt zu den Fleet-Einstellungen in deinem Konto, wo du Mitglieder und Einladungen verwaltest.

**Fleet-Einstellungen** findest du unter dem Namen jeder Fleet in ihrem Bereich und unter „Verwalten“. Dort öffnest du die Einstellungen dieser Fleet in deinem Konto: geteilte Verbindungen, Sicherheit, Anmeldung mit dem Unternehmenskonto, welche Machine antwortet und diese beiden Bereiche:

- **Kürzlich entfernt**: alle Personen, die entfernt wurden oder die Fleet verlassen haben. „Entfernt, bestätigt“ bedeutet, dass die Machine der Person die Arbeitsdaten gelöscht hat und sie überall abgemeldet wurde. Bis dahin steht dort **Ausstehend** mit einer Begründung.
- **Aktivität**: wer was wann getan hat, etwa Einladungen, Beitritte, Entfernungen, Rollen, gehostete Machines, Abrechnung, geteilte Verbindungen und Freigaben. Außerdem wird jedes Mal protokolliert, wenn unser Supportteam den Bericht oder die Logs einer Machine eines Mitglieds gelesen hat. Nachrichteninhalte werden nie protokolliert. Mit **CSV herunterladen** kannst du den Bericht exportieren. Die Daten werden 12 Monate lang aufbewahrt.

**Vor dem Starten der Machine eines Mitglieds nachfragen** ist eine Einstellung für den Inhaber: Ist sie aktiviert, wartet die Machine eines neuen Mitglieds auf deine Zustimmung, auch in einer kostenlosen Fleet. Ist sie deaktiviert, startet sie in einer kostenlosen Fleet sofort und du wirst benachrichtigt. Bei einer kostenpflichtigen Machine musst du den Betrag immer zuerst bestätigen.

Nachdem du **Nicht mehr teilen** ausgewählt hast, wird bei einer geteilten Verbindung „Entfernt, bestätigt“ angezeigt, sobald alle Machines den Zugriff darauf verloren haben.
