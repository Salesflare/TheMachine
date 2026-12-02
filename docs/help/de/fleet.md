---
title: Fleet
area: fleet
summary: Eine Work Fleet für dein Team, eine Family Fleet für Zuhause. Machines, die sich gegenseitig helfen, nach deinen Freigaberegeln.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c4daf06cbaa88e9d
---
Mit einer Fleet kann deine Machine über The Machine Network mit den Machines deines Teams, deiner Familie oder deiner Freunde zusammenarbeiten. Alles, was sie einander mitteilen, ist Ende-zu-Ende-verschlüsselt. Deine Machine antwortet nur nach deinen Regeln.

## Arten von Fleet

- **Work Fleet**: dein Team. Übergib Aufgaben, frag, **wer jemanden kennt**, erhalte Vorstellungen und ein Team-Briefing.
- **Family Fleet**: bis zu 6 Personen. Wenn alle Zeit haben, könnt ihr gemeinsame Aufgaben und Pläne verwalten und die Machine der anderen fragen. Kostenlos. Für gehostete Machines darin gilt ein Familienpreis. Siehe [Familie](family.md).
- **Freunde**: beliebige Personen auf The Machine, einzeln. Kostenlos. Siehe [Freunde](friends.md).

## Der Fleet-Tab

Er wird angezeigt, sobald du einer Fleet beigetreten bist. Für jede Fleet gibt es einen Bereich, danach folgen Freunde, Network, Teilen und Aktivität. Inhaber und Admins sehen außerdem **Verwalten**. Bei einer Work Fleet, die ihren Graph teilt, wird auch **Was geteilt wird** angezeigt.

## Kosten, Fleet verlassen und eine Fleet starten

Unter dem Namen jeder Fleet zeigt **Was sie kostet** die Plätze, wer für deine Machine zahlt und, für den Inhaber, die Karte und Rechnungen der Fleet. Über **Diese Fleet verlassen** kannst du die Fleet verlassen. Als Inhaber musst du sie zuerst an jemand anderen übergeben. Mit **Weitere Fleet starten** startest du eine neue Fleet.

Jede Option öffnet den entsprechenden Bereich deines Kontos. Wenn sich der Preis ändert, wird der Betrag angezeigt, den du zuerst bestätigen musst. Auf einer selbst gehosteten Machine öffnen sie dein Konto in einem neuen Tab, wo du dich anmeldest.

Wenn du eine Work Fleet verlässt, entfernt deine Machine die Arbeitsdaten des Unternehmens und alles, was sie daraus gelernt hat. Erkenntnisse, die nur deine Arbeitsweise betreffen und nichts über das Unternehmen preisgeben, bleiben 7 Tage lang unter **Aus einem Job, den du verlassen hast** in den Erkenntnissen. Du kannst sie behalten oder entfernen. Unsichere Erkenntnisse werden mit dem Rest gelöscht.

## Frag deine Fleet

Frag im Fleet-Tab „wer jemanden bei Acme kennt“ oder wähle bei einer Organisation im [Graph](graph.md) **Frag die Fleet**. Die Machine jeder Person im Team antwortet nach deren eigenen Freigaberegeln und fragt sie zuerst, wenn die Regel das vorsieht.

Für alles andere verwendest du **Frag irgendwas** im Bereich deiner Work Fleet. Jede Person im Team erhält einen Antwortentwurf aus den eigenen Arbeitskonten. Nichts wird zurückgeschickt, bevor sie es sendet. Der Entwurf berücksichtigt nur, was die Person geschrieben oder worüber sie gesprochen hat. Eingegangene Mails, etwa ein Newsletter oder eine CC, werden zwar als Fund angezeigt, aber es wird kein Entwurf erstellt.

## Automatische Antworten in einer Work Fleet

In einer Standard-Work-Fleet beantwortet deine Machine drei Arten von Fragen aus dem Team selbst: **wer jemanden kennt**, **Meeting-Kontext** („Wer ist dieser Gast?“) und **wer geteilte E-Mails bearbeitet**. Sie verwendet nur Informationen, die der [Team Graph](team-graph.md) bereits mit deinem Team teilt, niemals private, persönliche oder sensible Threads. Jede Antwort wird im Fleet-Tab unter **Aktivität** angezeigt.

Um eine dieser Antworten zu deaktivieren, stell sie unter **Teilen** auf **Nie**. Eine gespeicherte Regel **Erst mich fragen** funktioniert wie **Immer**, außer nach einer Wiederherstellung, die du ohne ein vertrauenswürdiges Journal gestartet hast. Dann bleibt sie auf **Erst mich fragen**, bis du sie unter **Sicherung** **Behalten** oder **Zurücklegen** wählst. Solange die Freigabe des Team Graph deaktiviert ist, fragt deine Machine dich zuerst, wenn es darum geht, wer jemanden kennt oder um Meeting-Kontext.

Work Fleets mit vorsichtigen Freigaben, Friends und Family fragen dich weiterhin zuerst. Für persönliche Vorstellungen, Übergaben und kostenlose Fragen gelten weiterhin die jeweiligen Regeln.

## Erkenntnisse des Teams

Deine Machine hält fest, wie dein Team arbeitet, und nutzt dafür Kunden-Threads, die der Team Graph bereits teilt. Das geschieht höchstens einmal am Tag. Zum Beispiel: „Anfragen zu Rückerstattungen werden mit der Rückerstattungsvorlage aus dem Support-Postfach beantwortet.“ Die Erkenntnisse werden im Bereich deiner Work Fleet unter **Erkenntnisse des Teams** angezeigt, für alle in der Fleet. Jede wird außerdem unter **Aktivität** protokolliert. Niemand wird vorher gefragt.

- Nur Threads, zu denen jemand aus deinem Team etwas beigetragen hat. Niemals private, persönliche oder sensible Threads.
- Nur Erkenntnisse, die für mehrere Kunden gelten: ein Ablauf, ein Tool, ein Schreibstil oder wer wofür zuständig ist. Niemals etwas über einen einzelnen Kunden, niemals Feedback zu deinem eigenen Produkt und niemals Namen, Adressen, Zahlen oder Zitate.
- Unsichere Erkenntnisse werden verworfen.

Deine Machine nutzt passende Erkenntnisse, wenn sie eine Aufgabe für dieses Unternehmen vorbereitet. Deine eigenen Fakten, Regeln und Skills haben Vorrang. Für persönliche Aufgaben werden die Erkenntnisse nie verwendet. Bei einer Aufgabe, für die eine Erkenntnis verwendet wurde, steht das dabei, zum Beispiel: „Eine Erkenntnis des Teams wurde verwendet: Rückerstattungen werden über das Support-Postfach verschickt.“ Tippe dort auf **Entfernen**, um sie aus der gesamten Fleet zu entfernen.

Jede Person in der Fleet kann eine Erkenntnis **Entfernen**. Sie ist dann für alle gelöscht und wird nicht erneut erstellt. Um das zu verhindern, deaktiviere unter Einstellungen, Sicherheit **Anbieten, Erkenntnisse zu teilen**. In Work Fleets mit vorsichtigen Freigaben gibt es keine Erkenntnisse.

## Team-Briefing

Wähle im Fleet-Tab unter **Teilen** für **Team-Briefing** **Täglich** oder **Wöchentlich**. Deine Machine fragt dann die Machines deiner Teammitglieder nach Zahlen und Daten. Was deine Aufmerksamkeit braucht, erscheint unter Arbeit bei den Aufgaben: ein Kunde wartet auf ein Teammitglied, ein Unternehmen war mindestens zwei Wochen lang still, zwei von euch schreiben denselben Personen oder es gibt ein gemeinsames Meeting.

- Bei einer Aufgabe steht, auf wen sie wartet, seit wann, worum die Person gebeten hat und was auf dem Spiel steht, etwa ein offenes Projekt. Gibt es nichts Konkretes zu sagen, bleibt es eine Zeile im Briefing und wird nicht zur Aufgabe.
- Das Unternehmen und die Teammitglieder verlinken auf ihre Seiten. **Details** zeigt, was sie geschrieben haben (tippe darauf, um es zu lesen), was auf dem Spiel steht, wer aus dem Team Kontakt hat und welche Threads zuletzt liefen. Angezeigt wird nur, was der [Team Graph](team-graph.md) teilt.
- Wenn das Geschriebene nur in den Mails eines Teammitglieds steht, nennt die Aufgabe, wen du fragen kannst.
- **Das Team fragen** schickt den Teammitgliedern dazu eine vorausgefüllte Frage. Ihre Antworten werden in der Aufgabe angezeigt.
- **Nicht nötig** schließt die Aufgabe. Das Briefing lernt daraus. Sie erscheint nur dann wieder, wenn es etwas Neues gibt.
- Wenn jemand antwortet oder die Aufgabe übernimmt, wird sie automatisch geschlossen. Eine Aufgabe zu einem Unternehmen, für das du bereits eine Aufgabe hast, wird dieser hinzugefügt.

## Briefing-Anfragen

Jeden Morgen fragt die Machine eines Teammitglieds, für das das Team-Briefing aktiviert ist, deine Machine nach Zahlen und Daten. In einer Work Fleet antwortet deine Machine automatisch und verwendet dabei nur Informationen, die der [Team Graph](team-graph.md) bereits teilt. Bei deaktivierter Freigabe des Team Graph antwortet sie nicht. Jede Antwort wird im Fleet-Tab unter **Aktivität** angezeigt, niemals als Aufgabe oder Benachrichtigung.

Um das zu deaktivieren, schalte im Fleet-Tab unter **Teilen** **Meine Kurzfakten mit dem Team teilen** aus. Im Briefing der anderen Person wird dann angezeigt, dass du nicht geantwortet hast.

In einer Fleet mit vorsichtigen Freigaben warten Anfragen im Fleet-Tab unter **Briefing-Anfragen** auf dich. Wähle **Einmal teilen**, **Immer teilen**, **Ablehnen** oder **Nie**. Es wird nichts geteilt, bevor du eine Option auswählst. Nicht beantwortete Anfragen laufen ab.

## Team Graph

In einer Work Fleet werden Kundeninformationen mit deinem Team geteilt, nachdem du sie geprüft hast. Siehe [Team Graph](team-graph.md).

## Geteilte Verbindungen

Ein Inhaber oder Admin kann Stripe oder Intercom einmal verbinden und über **Geteilte Verbindungen** im Fleet-Tab mit dem Team teilen. Teammitglieder können die Verbindung lesen, aber nicht ändern. Sie sehen auch, wer sie geteilt hat. Nur Admins können sie ändern oder beenden. Siehe [Stripe](stripe.md) und [Intercom](intercom.md).

## Was deine Machine beantwortet

Lege die Regeln für jede Fleet im Bereich Teilen fest. Siehe [Teilregeln](sharing-rules.md). Unter **Einstellungen** gibt es eine Verknüpfung: **Fleet-Regeln**.

## Anmeldung mit einem Unternehmenskonto

Erlaube Teammitgliedern, mit ihrem Unternehmenskonto beizutreten. In einer gehosteten Work Fleet kann ein Inhaber oder Admin, der mit Google Workspace oder Microsoft 365 angemeldet ist, auf der Kontoseite **Anmeldung mit Unternehmenskonto** aktivieren.

Teammitglieder, die sich mit der Unternehmensdomain anmelden, sehen **Beitritt anfragen**. Ein Inhaber oder Admin muss jede Anfrage **Freigeben**. Persönliche Gmail- und Outlook.com-Konten zählen niemals.

Wenn du jemanden aus der Fleet entfernst, wird die Person überall abgemeldet.

Wie du einer Fleet beitrittst, eine startest oder eine Machine auf deinem eigenen Computer koppelst, erfährst du unter [Tarife und Abrechnung](plans-and-billing.md) und [Freunde und das Network](friends.md).

## Für Inhaber und Admins

Unter **Verwalten** im Fleet-Tab werden alle Fleets angezeigt, die du verwaltest: die Personen darin, ihre Rollen und die Einladungen. Auf einer gehosteten Machine kannst du dort Personen einladen, Rollen ändern, Personen entfernen und Beitrittsanfragen beantworten. Wenn sich dadurch der Preis ändert, wird dein Konto geöffnet, damit du die Änderung zuerst bestätigen kannst. Auf einer selbst gehosteten Machine siehst du, wer dazugehört, und einen Link zu den Einstellungen dieser Fleet in deinem Konto. Dort verwaltest du Personen und Einladungen.

**Fleet-Einstellungen** unter dem Namen jeder Fleet in ihrem Bereich und unter „Verwalten“ öffnet die Einstellungen dieser Fleet in deinem Konto. Dort findest du geteilte Verbindungen, Sicherheit, die Anmeldung mit einem Unternehmenskonto, die Einstellungen dafür, welche Machine antwortet, und diese beiden Bereiche:

- **Kürzlich entfernt**: alle Personen, die entfernt wurden oder die Fleet verlassen haben. „Entfernt, bestätigt“ bedeutet, dass ihre Machine die Arbeitsdaten gelöscht hat und die Person überall abgemeldet ist. Bis dahin steht dort **Ausstehend** mit einer Erklärung.
- **Aktivität**: wer was wann getan hat: Einladungen, Beitritte, Entfernungen, Rollen, gehostete Machines, Abrechnung, geteilte Verbindungen und Freigaben. Außerdem jedes Mal, wenn unser Supportteam den Bericht oder die Protokolle einer Machine eines Mitglieds gelesen hat. Niemals Nachrichteninhalte. Mit **CSV herunterladen** exportierst du die Daten. Sie werden 12 Monate lang aufbewahrt.

**Vor dem Starten der Machine eines Mitglieds fragen**, für den Inhaber: Ist die Option aktiviert, wartet die Machine eines neuen Mitglieds auf deine Zustimmung, auch in einer kostenlosen Fleet. Ist sie deaktiviert, startet die Machine in einer kostenlosen Fleet sofort und du wirst benachrichtigt. Eine kostenpflichtige Machine wartet immer auf deine Bestätigung des Betrags.

Nach **Nicht mehr teilen** wird bei einer geteilten Verbindung „Entfernt, bestätigt“ angezeigt, sobald alle Machines den Zugriff darauf verloren haben.
