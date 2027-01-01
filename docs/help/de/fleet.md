---
title: Fleets
area: fleet
summary: Eine Work Fleet für dein Team, eine Family Fleet für zu Hause. Machines, die sich gegenseitig helfen, nach deinen Regeln fürs Teilen.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: 95072f762532d382
---
Mit einer Fleet kann deine Machine über The Machine Network mit den Machines deines Teams, deiner Familie oder deiner Freunde zusammenarbeiten. Alles, was sie einander mitteilen, ist Ende-zu-Ende-verschlüsselt. Deine Machine antwortet nur nach deinen Regeln.

Mit Version 2 des Nachrichtenformats von Network verwenden Machines einen hybriden Post-Quanten-Schlüsselaustausch (X25519 + ML-KEM-768), um neue Nachrichten zu schützen, falls jemand sie speichert, um sie später zu entschlüsseln. Ältere Machines können weiterhin Nachrichten mit Version 1 empfangen, die nur X25519 verwendet.

## Arten von Fleets

- **Work Fleet**: dein Team. Übergib Aufgaben, frag, **wer jemanden kennt**, lass Kontakte herstellen und erhalte ein Team-Briefing.
- **Family Fleet**: bis zu 6 Personen. Wenn alle Zeit haben, könnt ihr gemeinsame Aufgaben und Pläne verwalten und die Machine der anderen fragen. Kostenlos; für gehostete Machines darin gilt ein Familientarif. Siehe [Familie](family.md).
- **Freunde**: einzelne Personen auf The Machine. Kostenlos. Siehe [Freunde](friends.md).

## Der Fleet-Tab

Auf einer gehosteten Machine ist der Fleet-Tab immer sichtbar. Auf deinem eigenen Computer wird er angezeigt, sobald du einer Fleet beigetreten bist. Er enthält einen Bereich für jede Fleet sowie **Freunde**, Network, **Teilen** und **Aktivität**. Inhaber und Admins sehen außerdem **Verwalten**. Bei einer Work Fleet, die ihren Graph teilt, gibt es auch **Was geteilt wird**.

## Kosten, Fleet verlassen und eine Fleet starten

Unter dem Namen jeder Fleet findest du **Was sie kostet**. Dort siehst du, was die Machine jedes Mitglieds kostet und wie hoch die Gesamtsumme ist, wer für deine Machine zahlt und, als Inhaber, die Abrechnungsdetails der Fleet. Mit **Diese Fleet verlassen** verlässt du die Fleet. Als Inhaber musst du sie zuerst jemand anderem übertragen. Mit **Weitere Fleet starten** startest du eine neue Fleet. Noch in keiner Fleet? Unter **Freunde** findest du **Fleet starten**.

Auf einer gehosteten Machine werden sie direkt in der App geöffnet. Bei einer neuen Fleet kannst du sofort Personen einladen.

Jeder Schritt, der ändert, was jemand bezahlt (zum Beispiel, wenn jemand anfängt zu zahlen, selbst für deine Machine zahlt, die Karte oder Rechnungen ändert, kündigt oder eine Fleet verlässt, die für deine Machine zahlt), öffnet den entsprechenden Schritt in deinem Konto. Dort wird zuerst der Betrag angezeigt, den du bestätigen musst. Auf einer selbst gehosteten Machine wird dein Konto in einem neuen Tab geöffnet. Dort meldest du dich an.

Wenn du eine Work Fleet verlässt, entfernt deine Machine die Arbeitsdaten dieses Unternehmens und alles, was sie daraus gelernt hat. Die Konten deiner anderen Unternehmen bleiben erhalten, ebenso jedes Konto, bei dem sie sich nicht sicher ist. In der E-Mail, die du erhältst, werden diese Konten genannt.

Auch Daten aus Konten dieses Unternehmens, die du zuvor getrennt hast, werden entfernt, aber nur, wenn deine Machine sicher ist, dass sie vollständig aus diesem Konto stammen. Bei Konten, die du vor Ende Dezember 2026 verbunden hast, kann sie sich nicht sicher sein. Die daraus übernommenen Daten bleiben also erhalten. In der E-Mail werden diese Konten nicht genannt.

Erkenntnisse, die sich nur darauf beziehen, wie du arbeitest, und nichts über das Unternehmen verraten, bleiben 7 Tage unter **Aus einem Job, den du verlassen hast** in Erkenntnisse. Du kannst sie behalten oder entfernen. Unsichere Erkenntnisse werden zusammen mit den übrigen Daten gelöscht.

## Deine Fleet fragen

Frag im Fleet-Tab „wer jemanden bei Acme kennt“ oder wähle bei einer Organisation im [Graph](graph.md) **Fleet fragen**. Die Machine jedes Teammitglieds antwortet nach den eigenen Regeln fürs Teilen und fragt die Person zuerst, wenn die Regel das vorgibt.

Für alles andere verwendest du **Frag irgendwas** im Bereich deiner Work Fleet. Jedes Teammitglied erhält einen Antwortentwurf aus den eigenen Arbeitskonten. Es wird nichts zurückgeschickt, bis die Person es sendet. Im Entwurf werden nur Dinge berücksichtigt, die sie geschrieben oder bei denen sie dabei war. Eingegangene Mails, die sie nicht selbst verfasst hat, etwa Newsletter oder CCs, werden als gefunden angezeigt, aber nicht in den Entwurf aufgenommen.

## Automatische Antworten in einer Work Fleet

In einer Standard-Work-Fleet beantwortet deine Machine drei Arten von Fragen deiner Teammitglieder automatisch: **wer jemanden kennt**, **Meeting-Kontext** („Wer ist dieser Gast?“) und **wer geteilte E-Mails bearbeitet**. Sie verwendet nur Informationen, die der [Team Graph](team-graph.md) bereits mit deinem Team teilt, und niemals private, persönliche oder sensible Unterhaltungen. Jede Antwort wird im Fleet-Tab unter **Aktivität** angezeigt.

Um eine dieser Antworten zu unterbinden, stell sie unter **Teilen** auf **Nie**. Eine als **Erst mich fragen** gespeicherte Regel funktioniert wie **Immer**, außer nach einer Wiederherstellung, die du ohne ein vertrauenswürdiges Journal gestartet hast. Dann bleibt sie auf **Erst mich fragen**, bis du sie unter **Sicherung** **Behalten** oder **Zurücklegen** hast. Wenn das Teilen über Team Graph deaktiviert ist, fragt deine Machine dich zuerst, wer jemanden kennt und welcher Meeting-Kontext relevant ist.

In vorsichtigen Work Fleets, bei Freunden und in Family Fleets fragt die Machine weiterhin zuerst. Für persönliche Kontakte, Übergaben und kostenlose Fragen gelten weiterhin die jeweiligen Regeln.

## Erkenntnisse des Teams

Deine Machine hält fest, wie dein Team arbeitet, und verwendet dafür Kundenunterhaltungen, die der Team Graph bereits teilt, höchstens einmal am Tag. Zum Beispiel: „Erstattungsanfragen werden über den Support-Posteingang mit der Erstattungsvorlage beantwortet.“ Die Erkenntnisse werden im Bereich deiner Work Fleet unter **Erkenntnisse des Teams** für alle in der Fleet angezeigt. Jede wird außerdem unter **Aktivität** protokolliert. Niemand wird vorher gefragt.

- Nur Unterhaltungen, an denen jemand aus deinem Team mitgeschrieben hat. Niemals private, persönliche oder sensible Unterhaltungen.
- Nur Erkenntnisse, die für mehrere Kunden gelten: ein Prozess, ein Tool, ein Schreibstil oder wer was bearbeitet. Niemals etwas über einen einzelnen Kunden, Feedback zu deinem eigenen Produkt oder Namen, Adressen, Zahlen und Zitate.
- Unsichere Erkenntnisse werden verworfen.

Deine Machine berücksichtigt passende Erkenntnisse, wenn sie eine Arbeitsaufgabe für dieses Unternehmen vorbereitet. Deine eigenen Fakten, Regeln und Skills haben Vorrang. Für persönliche Aufgaben werden diese Erkenntnisse nie verwendet. Bei einer Aufgabe, für die eine Erkenntnis verwendet wurde, steht das dabei, etwa: „Eine Erkenntnis des Teams wurde verwendet: Erstattungen werden über den Support-Posteingang abgewickelt.“ Tippe dort auf **Entfernen**, um sie für die ganze Fleet zu löschen.

Jede Person in der Fleet kann eine Erkenntnis **Entfernen**. Sie ist dann für alle gelöscht und wird nicht erneut erstellt. Um das zu verhindern, deaktiviere **The Machine verbessern helfen** unter **Einstellungen** und Sicherheit. In vorsichtigen Work Fleets gibt es keine Erkenntnisse.

## Team-Briefing

Wähle im Fleet-Tab unter **Teilen** für **Team-Briefing** die Option **Täglich** oder **Wöchentlich**. Deine Machine fragt dann die Machines deiner Teammitglieder nach Zahlen und Daten. Dinge, die deine Aufmerksamkeit erfordern, erscheinen unter Arbeit in Aufgaben: ein Kunde wartet auf ein Teammitglied, ein Unternehmen war mindestens zwei Wochen lang ruhig, zwei von euch schreiben denselben Personen oder es gibt ein gemeinsames Meeting.

- Eine Aufgabe nennt, auf wen sie wartet, seit wann, was angefragt wurde und worum es geht, etwa ein offenes Projekt. Wenn es nichts Konkretes zu sagen gibt, bleibt sie eine Zeile im Briefing und wird nicht zu einer Aufgabe.
- Das Unternehmen und die Teammitglieder sind mit ihren Seiten verlinkt. **Details** zeigt, was geschrieben wurde (tippe darauf, um es zu lesen), worum es geht, wer im Team Kontakt hat und die neuesten Unterhaltungen. Angezeigt werden nur Informationen, die der [Team Graph](team-graph.md) teilt.
- Wenn das Geschriebene nur in den Mails eines Teammitglieds steht, nennt die Aufgabe die Person, die du fragen kannst.
- **Das Team fragen** sendet eine vorausgefüllte Frage dazu. Die Antworten werden in der Aufgabe angezeigt.
- **Nicht nötig** schließt die Aufgabe und das Briefing lernt daraus. Sie kommt nur mit neuen Informationen wieder.
- Wenn jemand antwortet oder die Aufgabe übernimmt, wird sie automatisch geschlossen. Eine Aufgabe zu einem Unternehmen, für das du bereits eine Aufgabe hast, wird dieser Aufgabe hinzugefügt.

## Briefing-Anfragen

Ein Teammitglied, das das Team-Briefing aktiviert hat, fragt deine Machine jeden Morgen nach Zahlen und Daten. In einer Work Fleet antwortet deine Machine automatisch und verwendet dabei nur Informationen, die der [Team Graph](team-graph.md) bereits teilt. Solange das Teilen über Team Graph deaktiviert ist, antwortet sie nicht. Jede Antwort wird im Fleet-Tab unter **Aktivität** angezeigt, niemals als Aufgabe oder Benachrichtigung.

Um das zu beenden, deaktiviere im Fleet-Tab unter **Teilen** die Option **Meine Kurzfakten mit dem Team teilen**. Im Briefing wird dann angezeigt, dass du nicht geantwortet hast.

In einer vorsichtigen Fleet warten Anfragen im Fleet-Tab unter **Briefing-Anfragen** auf dich: **Einmal teilen**, **Immer teilen**, **Ablehnen** oder **Nie**. Es wird nichts geteilt, bis du dich entscheidest. Nicht beantwortete Anfragen laufen ab.

## Team Graph

In einer Work Fleet werden die Arbeit mit Kunden und Kundinnen mit deinem Team geteilt, nachdem du sie geprüft hast. Siehe [Team Graph](team-graph.md).

## Geteilte Verbindungen

Inhaber und Admins einer Fleet richten Stripe und Intercom im Fleet-Tab unter **Geteilte Verbindungen** ein und verwalten sie dort. Empfänger haben nur Lesezugriff und können sehen, wer ihnen Zugriff gewährt hat. Informationen zum Einrichten und Entfernen findest du unter [Stripe](stripe.md) und [Intercom](intercom.md).

Prüfe die E-Mail-Adressen der Konten, wenn du Empfänger auswählst. Die Kennzeichnungen **Admin** und **Inhaber** stimmen mit der Personenliste überein.

## Was deine Machine beantwortet

Lege die Regeln für jede Fleet einzeln im Bereich Teilen fest. Siehe [Sharing-Regeln](sharing-rules.md). Unter **Einstellungen** findest du die Verknüpfung **Fleet-Regeln**.

## Anmeldung mit dem Unternehmenskonto

Erlaube Teammitgliedern, mit ihrem Unternehmenskonto beizutreten. In einer gehosteten Work Fleet kann ein Inhaber oder Admin, der mit Google Workspace oder Microsoft 365 angemeldet ist, **Anmeldung mit dem Unternehmenskonto** unter **Verwalten** im Fleet-Tab oder auf der Kontoseite aktivieren.

Teammitglieder, die sich mit der Domain dieses Unternehmens anmelden, sehen oben im Fleet-Tab **Beitritt anfragen**. Ein Inhaber oder Admin muss jede Anfrage **Freigeben**. **Nicht jetzt** blendet die Option eine Weile aus. Private Gmail- und Outlook.com-Konten zählen nie.

Wenn du jemanden aus der Fleet entfernst, wird die Person überall abgemeldet.

Informationen dazu, wie du einer Fleet beitrittst, eine startest oder eine Machine auf deinem eigenen Computer verknüpfst, findest du unter [Tarife und Abrechnung](plans-and-billing.md) und [Freunde und das Network](friends.md).

## Für Inhaber und Admins

Unter **Verwalten** im Fleet-Tab werden alle Fleets aufgeführt, die du verwaltest, einschließlich Personen, Rollen und Einladungen. Auf einer gehosteten Machine kannst du direkt dort Personen einladen, ihre Rollen ändern, sie entfernen und Beitrittsanfragen beantworten. Eine Änderung, die sich auf den Preis auswirkt, öffnet dein Konto, damit du sie zuerst bestätigen kannst. Auf einer selbst gehosteten Machine siehst du, wer dazugehört, und findest einen Link zu den Einstellungen dieser Fleet in deinem Konto. Dort verwaltest du Personen und Einladungen.

Auf einer gehosteten Machine findest du unter Verwalten außerdem die Einstellungen jeder Fleet mit einem Schalter für jede Option:

- **Vorsichtige Sicherheit**: siehe [Sicherheitsstufen](security-levels.md). Wenn du die Option aktivierst, wirst du zuerst gefragt.
- **Mich fragen, bevor die Machine eines Mitglieds gestartet wird**, für den Inhaber: Wenn die Option aktiviert ist, wartet die Machine eines neuen Mitglieds auf deine Zustimmung, auch in einer kostenlosen Fleet. Ist sie deaktiviert, startet die Machine in einer kostenlosen Fleet sofort und du wirst informiert. Bei einer kostenpflichtigen Machine musst du den Betrag immer zuerst bestätigen.
- **Anmeldung mit dem Unternehmenskonto**: siehe oben.

Darunter findest du:

- **Kürzlich entfernt**: alle Personen, die entfernt wurden oder die Fleet verlassen haben. „Bestätigt“ bedeutet, dass ihre Machine die Arbeitsdaten gelöscht hat und die Person überall abgemeldet ist. Bis dahin steht dort **Ausstehend** mit einer Begründung.
- **Aktivität**: wer was und wann getan hat, darunter Einladungen, Beitritte, Entfernungen, Rollen, gehostete Machines, Abrechnung, geteilte Verbindungen und Freigaben. Außerdem wird jedes Mal protokolliert, wenn unser Supportteam den Bericht einer Machine oder deren Logs gelesen hat. Nachrichteninhalte werden nie protokolliert. Mit **CSV herunterladen** exportierst du die Daten. Sie werden 12 Monate lang aufbewahrt.

Wenn du eine gehostete und eine selbst gehostete Machine hast, kannst du unter **Deine Machine darin** im Bereich jeder Fleet auswählen, welche Machine dort für dich antwortet. Wenn dadurch Network-Kosten für eine selbst gehostete Machine entstehen, wird dein Konto geöffnet, damit du sie zuerst bestätigen kannst.

Unter **Verwalten** kannst du mit **Nächster Inhaber** den aktuellen Inhaber einmalig fragen, wer die Fleet übernehmen soll, falls er sein Konto löscht.

Unter dem Namen jeder Fleet im jeweiligen Bereich und unter Verwalten öffnet **Fleet-Einstellungen** für Inhaber und Admins auf einer gehosteten Machine die oben genannten Einstellungen. Für Mitglieder und auf deinem eigenen Computer werden die Einstellungen dieser Fleet in deinem Konto geöffnet.

Nach **Nicht mehr teilen** wird bei einer geteilten Verbindung „Entfernt, bestätigt“ angezeigt, sobald alle Machines keinen Zugriff mehr darauf haben.
