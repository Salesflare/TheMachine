---
title: Fleets
area: fleet
summary: Eine Work Fleet für dein Team, eine Family Fleet für zu Hause. Machines, die sich gegenseitig helfen, nach deinen Freigaberegeln.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 9c916795c9e6286d
---
Mit einer Fleet kann deine Machine über The Machine Network mit den Machines deines Teams, deiner Familie oder deiner Freunde zusammenarbeiten. Alles, was sie einander mitteilen, ist Ende-zu-Ende-verschlüsselt. Deine Machine antwortet nur nach deinen Regeln.

Mit Version 2 des Nachrichtenformats von Network verwenden Machines einen hybriden Post-Quanten-Schlüsselaustausch (X25519 + ML-KEM-768), um neue Nachrichten zu schützen, falls jemand sie speichert, um sie später zu entschlüsseln. Ältere Machines können weiterhin Nachrichten mit Version 1 empfangen, die nur X25519 verwendet.

## Arten von Fleets

- **Work Fleet**: dein Team. Übergib Aufgaben, frag, wer jemanden kennt, lass dich vorstellen und erhalte ein Team-Briefing.
- **Family Fleet**: bis zu 6 Personen. Wenn alle Zeit haben, könnt ihr gemeinsame Aufgaben und Pläne verwalten und die Machine der anderen etwas fragen. Kostenlos. Für gehostete Machines darin gilt ein Familientarif. Siehe [Familie](family.md).
- **Freunde**: einzelne Personen auf The Machine. Kostenlos. Siehe [Freunde](friends.md).

## Der Fleet-Tab

Er wird angezeigt, sobald du einer Fleet beigetreten bist. Für jede Fleet gibt es einen eigenen Bereich, danach folgen Freunde, Network, Teilen und Aktivität. Inhaber und Admins sehen außerdem **Verwalten**. Bei einer Work Fleet, die ihren Graph teilt, gibt es auch **Was geteilt wird**.

## Kosten, Fleet verlassen und eine Fleet starten

Unter dem Namen jeder Fleet zeigt **Was sie kostet** die Kosten für die Machine jedes Mitglieds und die Gesamtkosten, wer für deine Machine zahlt und, für den Inhaber, die Abrechnungsdetails der Fleet. Mit **Diese Fleet verlassen** verlässt du die Fleet. Der Inhaber muss sie zuerst jemand anderem übergeben. Mit **Weitere Fleet starten** startest du eine neue Fleet.

Auf einer gehosteten Machine werden die Seiten direkt in der App geöffnet. Alles, was sich darauf auswirkt, was jemand bezahlt, etwa selbst zu zahlen anzufangen, selbst für deine Machine zu zahlen, die Karte, Rechnungen, eine Kündigung oder eine Fleet zu verlassen, die für deine Machine zahlt, öffnet den entsprechenden Schritt in deinem Konto. Dort wird dir der Betrag zuerst zur Bestätigung angezeigt. Auf einer selbst gehosteten Machine wird dein Konto in einem neuen Tab geöffnet, wo du dich anmeldest.

Wenn du eine Work Fleet verlässt, entfernt deine Machine die Arbeitsdaten dieses Unternehmens und alles, was sie daraus gelernt hat. Die Konten deiner anderen Unternehmen bleiben erhalten, ebenso Konten, bei denen sie sich nicht sicher ist. In der E-Mail, die du erhältst, werden diese Konten genannt. Erkenntnisse, die sich nur darauf beziehen, wie du arbeitest, und nichts über das Unternehmen verraten, bleiben 7 Tage lang unter **Aus einem Job, den du verlassen hast** in „Erkenntnisse“ erhalten. Behalte oder entferne sie. Bei Unsicherheit werden sie zusammen mit den übrigen Daten gelöscht.

## Deine Fleet fragen

Frag im Fleet-Tab „Wer kennt jemanden bei Acme?“ oder nutze **Fleet fragen** bei einer Organisation im [Graph](graph.md). Die Machine jedes Teammitglieds antwortet nach den eigenen Freigaberegeln und fragt vorher nach, wenn die Regel das vorsieht.

Für alles andere kannst du im Bereich deiner Work Fleet **Frag irgendwas** verwenden. Jedes Teammitglied erhält einen Antwortentwurf aus den eigenen Arbeitskonten. Nichts wird zurückgesendet, bevor die Person es abschickt. Der Entwurf berücksichtigt nur, was sie geschrieben oder besprochen hat. Eingegangene E-Mails, die sie nur erhalten hat, etwa ein Newsletter oder eine CC, werden zwar als gefunden angezeigt, ergeben aber keinen Entwurf.

## Automatische Antworten in einer Work Fleet

In einer Standard Work Fleet beantwortet deine Machine drei Arten von Fragen deiner Teammitglieder automatisch: **wer jemanden kennt**, **Meeting-Kontext** („Wer ist dieser Gast?“) und **wer geteilte E-Mails bearbeitet**. Sie verwendet nur Informationen, die der [Team Graph](team-graph.md) bereits mit deinem Team teilt, niemals private, persönliche oder vertrauliche Unterhaltungen. Jede Antwort wird im Fleet-Tab unter **Aktivität** angezeigt.

Um eine davon zu stoppen, stell sie unter **Teilen** auf **Nie**. Eine gespeicherte Regel **Erst mich fragen** funktioniert wie **Immer**, außer nach einer Wiederherstellung, die du ohne ein vertrauenswürdiges Journal gestartet hast. Dann bleibt sie auf **Erst mich fragen**, bis du sie unter **Sicherung** **Behalten** oder **Zurücklegen** hast. Wenn die Freigabe über Team Graph ausgeschaltet ist, wird bei Fragen dazu, wer jemanden kennt, und zum Meeting-Kontext zuerst nachgefragt.

In Work Fleets mit vorsichtiger Sicherheit, in Friends und in Family Fleets wird immer zuerst nachgefragt. Für warme Vorstellungen, Übergaben und kostenlose Fragen gelten weiterhin die jeweiligen Regeln.

## Erkenntnisse des Teams

Deine Machine hält fest, wie dein Team arbeitet. Dafür nutzt sie Kundenunterhaltungen, die der Team Graph bereits teilt, höchstens einmal am Tag. Zum Beispiel: „Rückerstattungsanfragen werden über den Support-Posteingang mit der Rückerstattungsvorlage beantwortet.“ Die Erkenntnisse werden im Bereich deiner Work Fleet unter **Erkenntnisse des Teams** für alle Mitglieder der Fleet angezeigt. Jede wird außerdem unter **Aktivität** protokolliert. Niemand wird vorher gefragt.

- Nur Unterhaltungen, an denen jemand aus deinem Team mitgeschrieben hat. Niemals private, persönliche oder vertrauliche Unterhaltungen.
- Nur Dinge, die auf mehrere Kunden zutreffen: ein Ablauf, ein Tool, ein Schreibstil oder wer was bearbeitet. Niemals etwas über einen einzelnen Kunden, Rückmeldungen zu deinem eigenen Produkt oder Namen, Adressen, Nummern und Zitate.
- Erkenntnisse, bei denen sie sich nicht sicher ist, werden verworfen.

Deine Machine berücksichtigt passende Erkenntnisse, wenn sie eine Arbeitsaufgabe für dieses Unternehmen erstellt. Deine eigenen Fakten, Regeln und Skills haben Vorrang. Für persönliche Aufgaben werden die Erkenntnisse nie verwendet. Bei einer Aufgabe, für die eine Erkenntnis verwendet wurde, steht das dabei, zum Beispiel: „Team-Erkenntnis verwendet: Rückerstattungen werden über den Support-Posteingang verschickt.“ Tippe dort auf **Entfernen**, um sie für die ganze Fleet zu entfernen.

Jedes Mitglied der Fleet kann eine Erkenntnis **Entfernen**. Sie verschwindet dann für alle und wird nicht erneut erstellt. Um das zu verhindern, schalte unter Einstellungen, Sicherheit die Option **Anbieten, Erkenntnisse zu teilen** aus. In Work Fleets mit vorsichtiger Sicherheit gibt es keine solchen Erkenntnisse.

## Team-Briefing

Wähle im Fleet-Tab unter **Teilen** für **Team-Briefing** die Option **Täglich** oder **Wöchentlich**. Deine Machine fragt dann die Machines deiner Teammitglieder nach Zahlen und Daten. Aufgaben, die deine Aufmerksamkeit brauchen, erscheinen unter „Aufgaben“ bei „Arbeit“: zum Beispiel ein Kunde, der auf ein Teammitglied wartet, ein Unternehmen, bei dem es seit mindestens zwei Wochen ruhig ist, zwei Teammitglieder, die denselben Personen schreiben, oder ein gemeinsames Meeting.

- Eine Aufgabe nennt, auf wen sie wartet, seit wann, wonach gefragt wurde und was auf dem Spiel steht, etwa ein laufendes Projekt. Wenn es nichts Konkretes zu sagen gibt, bleibt der Punkt im Briefing und wird nicht zur Aufgabe.
- Unternehmen und Teammitglieder sind mit ihren Seiten verknüpft. **Details** zeigt, was sie geschrieben haben. Tippe darauf, um es zu lesen. Angezeigt wird auch, was auf dem Spiel steht, wer im Team Kontakt hat und welche Unterhaltungen zuletzt geführt wurden. Es werden nur Inhalte verwendet, die der [Team Graph](team-graph.md) teilt.
- Wenn das, was geschrieben wurde, nur in den E-Mails eines Teammitglieds steht, nennt die Aufgabe die Person, die du fragen kannst.
- Mit **Das Team fragen** schickst du eine vorausgefüllte Frage dazu. Die Antworten werden in der Aufgabe angezeigt.
- **Nicht nötig** schließt die Aufgabe ab, und das Briefing merkt es sich. Sie erscheint nur wieder, wenn es etwas Neues gibt.
- Wenn jemand antwortet oder die Aufgabe übernimmt, wird sie automatisch geschlossen. Eine Aufgabe zu einem Unternehmen, für das du bereits eine Aufgabe hast, wird dieser Aufgabe hinzugefügt.

## Briefing-Anfragen

Ein Teammitglied, das das Team-Briefing aktiviert hat, fragt deine Machine jeden Morgen nach Zahlen und Daten. In einer Work Fleet antwortet deine Machine automatisch, aber nur mit Informationen, die der [Team Graph](team-graph.md) bereits teilt. Wenn die Freigabe über Team Graph ausgeschaltet ist, antwortet sie nicht. Jede Antwort wird im Fleet-Tab unter **Aktivität** angezeigt, nie als Aufgabe oder Benachrichtigung.

Um das zu stoppen, schalte im Fleet-Tab unter **Teilen** die Option **Meine Kurzfakten mit dem Team teilen** aus. Im Briefing wird dann angezeigt, dass du nicht geantwortet hast.

In einer Fleet mit vorsichtiger Sicherheit findest du Anfragen im Fleet-Tab unter **Briefing-Anfragen**. Wähle **Einmal teilen**, **Immer teilen**, **Ablehnen** oder **Nie**. Es wird nichts geteilt, bevor du dich entscheidest. Nicht beantwortete Anfragen laufen ab.

## Team Graph

In einer Work Fleet werden Kundenarbeiten mit deinem Team geteilt, nachdem du sie überprüft hast. Siehe [Team Graph](team-graph.md).

## Geteilte Verbindungen

Inhaber und Admins einer Fleet richten Stripe und Intercom im Fleet-Tab unter **Geteilte Verbindungen** ein und verwalten sie dort. Empfänger haben schreibgeschützten Zugriff und sehen, wer ihn gewährt hat. Informationen zum Einrichten und Entfernen findest du unter [Stripe](stripe.md) und [Intercom](intercom.md).

Prüfe beim Auswählen der Empfänger die E-Mail-Adressen ihrer Konten. Die Kennzeichnungen **Admin** und **Inhaber** entsprechen der Personenliste.

## Was deine Machine beantwortet

Lege das für jede Fleet im Bereich „Teilen“ fest. Siehe [Sharing-Regeln](sharing-rules.md). Unter **Einstellungen** gibt es eine Verknüpfung: **Fleet-Regeln**.

## Anmeldung mit dem Unternehmenskonto

Erlaube Teammitgliedern, mit ihrem Unternehmenskonto beizutreten. In einer gehosteten Work Fleet kann ein Inhaber oder Admin, der mit Google Workspace oder Microsoft 365 angemeldet ist, **Anmeldung mit dem Unternehmenskonto** unter **Verwalten** im Fleet-Tab oder auf der Kontoseite aktivieren.

Teammitglieder, die sich mit der Domain dieses Unternehmens anmelden, sehen oben im Fleet-Tab die Option **Beitritt anfragen**. Ein Inhaber oder Admin muss jede Anfrage **Freigeben**. **Nicht jetzt** blendet die Option vorübergehend aus. Private Gmail- und Outlook.com-Konten zählen nie.

Wenn du jemanden aus der Fleet entfernst, wird die Person überall abgemeldet.

Informationen dazu, wie du einer Fleet beitrittst, eine startest oder eine Machine auf deinem eigenen Computer verbindest, findest du unter [Tarife und Abrechnung](plans-and-billing.md) und [Freunde und das Network](friends.md).

## Für Inhaber und Admins

Unter **Verwalten** im Fleet-Tab findest du alle Fleets, die du verwaltest, sowie ihre Mitglieder, Rollen und Einladungen. Auf einer gehosteten Machine kannst du direkt dort Personen einladen, Rollen ändern, Personen entfernen und Beitrittsanfragen beantworten. Bei einer Änderung, die sich auf den Preis auswirkt, wird dein Konto geöffnet, damit du sie zuerst bestätigen kannst. Auf einer selbst gehosteten Machine siehst du, wer zur Fleet gehört, und findest einen Link zu den Fleet-Einstellungen in deinem Konto. Dort verwaltest du Mitglieder und Einladungen.

Auf einer gehosteten Machine findest du unter „Verwalten“ auch die Einstellungen jeder Fleet mit je einem Schalter:

- **Vorsichtige Sicherheit**: Siehe [Sicherheitsstufen](security-levels.md). Wenn du die Option aktivierst, wird zuerst nachgefragt.
- **Mich fragen, bevor die Machine eines Mitglieds gestartet wird** für den Inhaber: Ist die Option aktiviert, wartet die Machine eines neuen Mitglieds auf deine Bestätigung, auch in einer kostenlosen Fleet. Ist sie deaktiviert, startet sie in einer kostenlosen Fleet sofort und du wirst benachrichtigt. Eine kostenpflichtige Machine wartet immer auf deine Bestätigung des Betrags.
- **Anmeldung mit dem Unternehmenskonto**: Siehe oben.

Darunter findest du:

- **Kürzlich entfernt**: Alle Personen, die entfernt wurden oder die Fleet verlassen haben. „Bestätigt“ bedeutet, dass die Machine der Person die Arbeitsdaten gelöscht hat und sie überall abgemeldet ist. Bis dahin steht dort **Ausstehend** und der Grund.
- **Aktivität**: Wer wann was getan hat: Einladungen, Beitritte, Entfernungen, Rollen, gehostete Machines, Abrechnung, geteilte Verbindungen und Freigaben. Außerdem wird jedes Mal protokolliert, wenn unser Supportteam den Bericht oder die Protokolle der Machine eines Mitglieds gelesen hat. Nachrichteninhalte werden nie erfasst. Mit **CSV herunterladen** kannst du die Daten exportieren. Sie werden 12 Monate lang aufbewahrt.

Wenn du eine gehostete und eine selbst gehostete Machine hast, legst du mit **Deine Machine darin** im Bereich der jeweiligen Fleet fest, welche Machine dort für dich antwortet. Wenn dadurch die Network-Kosten einer selbst gehosteten Machine anfallen, wird dein Konto geöffnet, damit du sie zuerst bestätigen kannst.

Mit **Nächster Inhaber** unter „Verwalten“ kannst du den Inhaber einmalig fragen, wer die Fleet übernehmen soll, falls er oder sie das Konto löscht.

**Fleet-Einstellungen** unter dem Namen der Fleet in ihrem Bereich und unter „Verwalten“ öffnet die Fleet-Einstellungen in deinem Konto: geteilte Verbindungen und, auf einer selbst gehosteten Machine, auch die oben genannten Einstellungen.

Nach **Nicht mehr teilen** wird bei einer geteilten Verbindung „Entfernt, bestätigt“ angezeigt, sobald keine Machine mehr darauf zugreifen kann.
