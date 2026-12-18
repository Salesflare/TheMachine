---
title: Fleets
area: fleet
summary: Eine Work Fleet für dein Team, eine Family Fleet für Zuhause. Machines, die sich nach deinen Freigaberegeln gegenseitig helfen.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: fb342153e5bf35f5
---
Mit einer Fleet kann deine Machine über The Machine Network mit den Machines deines Teams, deiner Familie oder deiner Freunde zusammenarbeiten. Was sie einander mitteilen, ist Ende-zu-Ende-verschlüsselt. Deine Machine antwortet nur nach deinen Regeln.

Mit Version 2 des Nachrichtenformats von Network nutzen Machines einen hybriden postquanten-sicheren Schlüsselaustausch (X25519 + ML-KEM-768), um neue Nachrichten zu schützen, falls jemand sie speichert, um sie später zu entschlüsseln. Ältere Machines können weiterhin Nachrichten mit Version 1 empfangen, bei der nur X25519 zum Einsatz kommt.

## Fleet-Arten

- **Work Fleet**: dein Team. Übergib Aufgaben, frag, **wer jemanden kennt**, lass Kontakte vermitteln und erhalte ein Team-Briefing.
- **Family Fleet**: bis zu 6 Personen. Gemeinsame Aufgaben und Pläne, wenn alle Zeit haben, und Fragen an die Machine der anderen. Kostenlos. Für gehostete Machines darin gilt ein Familientarif. Siehe [Familie](family.md).
- **Freunde**: einzeln mit beliebigen Personen auf The Machine. Kostenlos. Siehe [Freunde](friends.md).

## Der Fleet-Tab

Er wird angezeigt, sobald du einer Fleet beigetreten bist. Für jede Fleet gibt es einen eigenen Bereich, danach folgen Freunde, Network, Teilen und Aktivität. Inhaber und Admins sehen außerdem **Verwalten**. Bei einer Work Fleet, die ihren Graph teilt, wird auch **Was geteilt wird** angezeigt.

## Kosten, Fleet verlassen und starten

Unter dem Namen jeder Fleet zeigt **Was sie kostet**, wie viel die Machine jedes Mitglieds kostet, die Gesamtkosten, wer für deine Machine zahlt und für den Inhaber die Abrechnungsdetails der Fleet. Mit **Diese Fleet verlassen** verlässt du die Fleet. Ein Inhaber muss sie zuerst jemand anderem übergeben. Mit **Weitere Fleet starten** startest du eine neue Fleet.

Auf einer gehosteten Machine öffnen sich diese Seiten direkt in der App. Alles, was beeinflusst, was jemand zahlt (zum Beispiel selbst für deine Machine zu zahlen, die Karte, Rechnungen, eine Kündigung oder das Verlassen einer Fleet, die für deine Machine zahlt), öffnet den entsprechenden Schritt in deinem Konto. Dort wird dir zuerst der Betrag zur Bestätigung angezeigt. Auf einer selbst gehosteten Machine öffnet sich dein Konto in einem neuen Tab, in dem du dich anmeldest.

Wenn du eine Work Fleet verlässt, entfernt deine Machine die Arbeitsdaten dieses Unternehmens und die daraus gewonnenen Erkenntnisse. Erkenntnisse, die nur beschreiben, wie du arbeitest, und keinen Namen des Unternehmens nennen, bleiben 7 Tage lang unter **Aus einem Job, den du verlassen hast** in „Erkenntnisse“ verfügbar. Du kannst sie behalten oder entfernen. Unsichere Erkenntnisse werden mit dem Rest gelöscht.

## Deine Fleet fragen

Frag im Fleet-Tab „wer jemanden bei Acme kennt“ oder wähle bei einer Organisation im [Graph](graph.md) **Fleet fragen**. Die Machine jedes Teammitglieds antwortet nach den jeweiligen Freigaberegeln und fragt vorher nach, wenn die Regel das vorsieht.

Für alles andere kannst du in deinem Work-Fleet-Bereich **Frag irgendwas** verwenden. Jedes Teammitglied erhält einen Antwortentwurf aus den eigenen Arbeitskonten. Nichts wird zurückgesendet, bis die Person es abschickt. Der Entwurf berücksichtigt nur, was sie geschrieben oder besprochen hat. Eingegangene Mails, die sie nicht selbst verfasst hat, zum Beispiel Newsletter oder CC-Mails, werden zwar als Treffer angezeigt, fließen aber nicht in den Entwurf ein.

## Automatische Antworten in einer Work Fleet

In einer Standard-Work-Fleet beantwortet deine Machine drei Arten von Fragen anderer Teammitglieder automatisch: **wer jemanden kennt**, **Meeting-Kontext** („Wer ist dieser Gast?“) und **wer geteilte E-Mails bearbeitet**. Sie nutzt nur Informationen, die der [Team Graph](team-graph.md) bereits mit deinem Team teilt, niemals private, persönliche oder sensible Unterhaltungen. Jede Antwort wird im Fleet-Tab unter **Aktivität** angezeigt.

Um eine Antwortart zu deaktivieren, stell sie unter **Teilen** auf **Nie**. Eine gespeicherte Regel mit **Erst mich fragen** funktioniert wie **Immer**, außer nach einer Wiederherstellung, die du ohne ein vertrauenswürdiges Protokoll gestartet hast. In diesem Fall bleibt sie auf **Erst mich fragen**, bis du sie unter **Sicherung** **Behalten** oder **Zurücklegen** kannst. Solange das Teilen über Team Graph deaktiviert ist, fragt die Machine bei Fragen dazu, wer jemanden kennt, und bei Meeting-Kontext zuerst dich.

Bei vorsichtigen Work Fleets, bei Freunden und in Family Fleets fragt die Machine weiterhin zuerst dich. Für Kontaktvermittlungen, Übergaben und kostenlose Fragen gelten weiterhin die jeweiligen Regeln.

## Erkenntnisse des Teams

Deine Machine hält höchstens einmal am Tag fest, wie dein Team arbeitet. Dafür nutzt sie Kundenunterhaltungen, die der Team Graph bereits teilt. Ein Beispiel: „Rückerstattungen werden über den Support-Posteingang mit der Rückerstattungsvorlage beantwortet.“ Die Erkenntnisse werden im Bereich deiner Work Fleet unter **Erkenntnisse des Teams** angezeigt, wo alle Fleet-Mitglieder sie sehen können. Jede Erkenntnis wird außerdem unter **Aktivität** protokolliert. Niemand wird vorher gefragt.

- Nur Unterhaltungen, zu denen jemand aus deinem Team etwas beigetragen hat. Niemals private, persönliche oder sensible Unterhaltungen.
- Nur Erkenntnisse, die auf mehrere Kunden zutreffen: etwa zu einem Prozess, einem Tool, einem Schreibstil oder dazu, wer was bearbeitet. Niemals etwas über einen einzelnen Kunden, Feedback zu deinem eigenen Produkt oder Namen, Adressen, Zahlen und Zitate.
- Unsichere Erkenntnisse werden verworfen.

Deine Machine nutzt passende Erkenntnisse, wenn sie eine Work-Aufgabe für dieses Unternehmen vorbereitet. Deine eigenen Fakten, Regeln und Skills haben Vorrang. Für persönliche Aufgaben werden diese Erkenntnisse nie verwendet. Bei einer Aufgabe, für die eine Erkenntnis verwendet wurde, steht das dabei, zum Beispiel: „Team-Erkenntnis verwendet: Rückerstattungen werden über den Support-Posteingang verschickt.“ Tippe dort auf **Entfernen**, um die Erkenntnis für die gesamte Fleet zu entfernen.

Jedes Mitglied der Fleet kann eine Erkenntnis **Entfernen**. Sie verschwindet dann für alle und wird nicht erneut erstellt. Deaktiviere **Anbieten, Erkenntnisse zu teilen** unter „Einstellungen“ > „Sicherheit“, um das zu verhindern. Vorsichtige Work Fleets erhalten keine Erkenntnisse.

## Team-Briefing

Wähle im Fleet-Tab unter **Teilen** **Täglich** oder **Wöchentlich** für das **Team-Briefing**. Deine Machine fragt dann die Machines deiner Teammitglieder nach Zahlen und Daten. Was deine Aufmerksamkeit braucht, erscheint unter „Aufgaben“ im Bereich „Arbeit“: etwa ein Kunde, der auf ein Teammitglied wartet, ein Unternehmen, von dem seit mindestens zwei Wochen nichts zu hören war, zwei von euch, die denselben Personen schreiben, oder ein gemeinsames Meeting.

- Eine Aufgabe nennt, auf wen sie wartet, seit wann, was die Person angefragt hat und worum es geht, zum Beispiel ein offenes Projekt. Wenn es nichts Konkretes zu sagen gibt, bleibt der Punkt im Briefing und wird nicht zur Aufgabe.
- Unternehmen und Teammitglieder sind mit ihren Seiten verknüpft. **Details** zeigt, was sie geschrieben haben (tippe darauf, um es zu lesen), worum es geht, wer aus dem Team Kontakt hält und welche Unterhaltungen zuletzt stattgefunden haben. Angezeigt wird nur, was der [Team Graph](team-graph.md) teilt.
- Wenn das, was sie geschrieben haben, nur in der Mail eines Teammitglieds steht, nennt die Aufgabe, wen du fragen kannst.
- Mit **Das Team fragen** wird eine vorausgefüllte Frage dazu gesendet. Die Antworten werden in der Aufgabe angezeigt.
- **Nicht nötig** schließt die Aufgabe ab und das Briefing merkt sich deine Rückmeldung. Sie erscheint erst wieder, wenn es etwas Neues gibt.
- Wenn jemand antwortet oder die Aufgabe übernimmt, wird sie automatisch geschlossen. Eine Aufgabe zu einem Unternehmen, für das du bereits eine Aufgabe hast, wird dieser Aufgabe hinzugefügt.

## Briefing-Anfragen

Jeden Morgen fragt ein Teammitglied mit aktiviertem Team-Briefing deine Machine nach Zahlen und Daten. In einer Work Fleet antwortet deine Machine automatisch und nutzt nur Informationen, die der [Team Graph](team-graph.md) bereits teilt. Bei deaktiviertem Teilen über Team Graph antwortet sie nicht. Jede Antwort wird im Fleet-Tab unter **Aktivität** angezeigt, niemals als Aufgabe oder Benachrichtigung.

Deaktiviere **Meine Kurzfakten mit dem Team teilen** im Fleet-Tab unter **Teilen**, um das zu verhindern. Im Briefing steht dann, dass du nicht geantwortet hast.

In einer vorsichtigen Fleet findest du Anfragen im Fleet-Tab unter **Briefing-Anfragen**. Wähle **Einmal teilen**, **Immer teilen**, **Ablehnen** oder **Nie**. Es wird nichts geteilt, bevor du dich entscheidest. Nicht beantwortete Anfragen laufen ab.

## Team Graph

In einer Work Fleet werden Kundeninformationen nach deiner Prüfung mit deinem Team geteilt. Siehe [Team Graph](team-graph.md).

## Geteilte Verbindungen

Inhaber und Admins einer Fleet richten Stripe und Intercom im Fleet-Tab unter **Geteilte Verbindungen** ein und verwalten sie dort. Empfänger haben Lesezugriff und können sehen, wer ihn gewährt hat. Informationen zum Einrichten und Entfernen findest du unter [Stripe](stripe.md) und [Intercom](intercom.md).

Prüfe die E-Mail-Adressen der Konten, wenn du Empfänger auswählst. Die Badges **Admin** und **Inhaber** entsprechen der Personenliste.

## Was deine Machine beantwortet

Leg das für jede Fleet im Bereich „Teilen“ fest. Siehe [Teilregeln](sharing-rules.md). Unter **Einstellungen** gibt es eine Verknüpfung: **Fleet-Regeln**.

## Anmeldung mit dem Unternehmenskonto

Erlaube Teammitgliedern, ihrem Unternehmenskonto beizutreten. In einer gehosteten Work Fleet kann ein Inhaber oder Admin, der mit Google Workspace oder Microsoft 365 angemeldet ist, **Anmeldung mit dem Unternehmenskonto** unter **Verwalten** im Fleet-Tab oder auf der Kontoseite aktivieren.

Teammitglieder, die sich mit der Domain dieses Unternehmens anmelden, sehen oben im Fleet-Tab **Beitritt anfragen**. Ein Inhaber oder Admin muss jede Anfrage **Freigeben**. **Nicht jetzt** blendet die Anfrage vorübergehend aus. Private Gmail- und Outlook.com-Konten zählen nie.

Wenn du jemanden aus der Fleet entfernst, wird die Person überall abgemeldet.

Informationen dazu, wie du einer Fleet beitrittst, eine startest oder eine Machine auf deinem eigenen Computer koppelst, findest du unter [Tarife und Abrechnung](plans-and-billing.md) und [Freunde und das Network](friends.md).

## Für Inhaber und Admins

Unter **Verwalten** im Fleet-Tab findest du alle Fleets, die du verwaltest, sowie ihre Mitglieder, Rollen und Einladungen. Auf einer gehosteten Machine kannst du dort Personen einladen, Rollen ändern, Personen entfernen und Beitrittsanfragen beantworten. Bei einer Änderung, die sich auf den Preis auswirkt, öffnet sich dein Konto. Bestätige sie dort zuerst. Auf einer selbst gehosteten Machine siehst du, wer dazugehört, sowie einen Link zu den Einstellungen der Fleet in deinem Konto. Dort verwaltest du ihre Mitglieder und Einladungen.

Auf einer gehosteten Machine findest du unter „Verwalten“ auch die Einstellungen für jede Fleet. Für jede Einstellung gibt es einen Schalter:

- **Vorsichtige Sicherheit**: Siehe [Sicherheitsstufen](security-levels.md). Wenn du sie aktivierst, wirst du vorher gefragt.
- **Vor dem Start der Machine eines Mitglieds fragen**, für den Inhaber: Ist die Option aktiviert, wartet die Machine eines neuen Mitglieds auf deine Zustimmung, auch in einer kostenlosen Fleet. Ist sie deaktiviert, startet die Machine in einer kostenlosen Fleet sofort und du wirst informiert. Eine kostenpflichtige Machine wartet immer darauf, dass du den Betrag bestätigst.
- **Anmeldung mit dem Unternehmenskonto**: siehe oben.

Darunter findest du:

- **Kürzlich entfernt**: alle Personen, die entfernt wurden oder die Fleet verlassen haben. „Bestätigt“ bedeutet, dass ihre Machine die Arbeitsdaten gelöscht hat und sie überall abgemeldet sind. Bis dahin steht dort **Ausstehend** mit einer Begründung.
- **Aktivität**: wer was und wann getan hat: Einladungen, Beitritte, Entfernungen, Rollen, gehostete Machines, Abrechnung, geteilte Verbindungen und Freigaben. Hier wird auch jedes Mal protokolliert, wenn unser Supportteam den Machine-Bericht oder die Protokolle eines Mitglieds liest. Nachrichteninhalte werden nie protokolliert. Mit **CSV herunterladen** kannst du die Daten exportieren. Sie werden 12 Monate lang aufbewahrt.

Wenn du eine gehostete und eine selbst gehostete Machine hast, kannst du unter **Deine Machine darin** im Bereich jeder Fleet auswählen, welche Machine dort für dich antwortet. Wenn dadurch Network-Kosten für eine selbst gehostete Machine entstehen, öffnet sich dein Konto, damit du sie zuerst bestätigen kannst.

**Fleet-Einstellungen** unter dem Namen jeder Fleet im jeweiligen Bereich und unter „Verwalten“ öffnet die Fleet-Einstellungen in deinem Konto. Dort findest du geteilte Verbindungen und bei einer selbst gehosteten Machine auch die oben genannten Einstellungen.

Nach **Nicht mehr teilen** wird für eine geteilte Verbindung „Entfernt, bestätigt“ angezeigt, sobald keine Machine mehr darauf zugreifen kann.
