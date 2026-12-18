---
title: Fleets
area: fleet
summary: Eine Work Fleet für dein Team, eine Family Fleet für zu Hause. Machines, die sich gegenseitig helfen, nach deinen Freigaberegeln.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: dac162cfc8cbd610
---
Mit einer Fleet kann deine Machine über The Machine Network mit den Machines deines Teams, deiner Familie oder deiner Freunde zusammenarbeiten. Was sie einander mitteilen, ist Ende-zu-Ende-verschlüsselt. Deine Machine antwortet nur nach deinen Regeln.

Mit Version 2 des Nachrichtenformats von Network verwenden Machines einen hybriden Post-Quanten-Schlüsselaustausch (X25519 + ML-KEM-768), um neue Nachrichten zu schützen, falls sie jemand speichert, um sie später zu entschlüsseln. Ältere Machines können weiterhin Nachrichten mit Version 1 empfangen, die nur X25519 verwendet.

## Arten von Fleet

- **Work Fleet**: dein Team. Übergib Aufgaben, frag, wer jemanden kennt, lass dich vorstellen und erhalte ein Team-Briefing.
- **Family Fleet**: bis zu 6 Personen. Wenn alle Zeit haben, könnt ihr gemeinsame Aufgaben und Pläne verwalten und die Machine der anderen fragen. Kostenlos; gehostete Machines darin haben einen Familientarif. Siehe [Familie](family.md).
- **Freunde**: beliebige Personen auf The Machine, einzeln. Kostenlos. Siehe [Freunde](friends.md).

## Der Fleet-Tab

Er wird angezeigt, sobald du einer Fleet beigetreten bist. Für jede Fleet gibt es einen Bereich, gefolgt von Freunde, Network, Teilen und Aktivität. Inhaber und Admins sehen außerdem **Verwalten**. Bei einer Work Fleet, die ihren Graph teilt, gibt es auch **Was geteilt wird**.

## Kosten, Fleet verlassen und eine Fleet starten

Unter dem Namen jeder Fleet zeigt **Was sie kostet** die Plätze, wer für deine Machine bezahlt und, für den Inhaber, die Karte und Rechnungen der Fleet. Mit **Diese Fleet verlassen** verlässt du die Fleet. Ein Inhaber muss die Fleet vorher an jemand anderen übergeben. Mit **Weitere Fleet starten** startest du eine neue Fleet.

Jede Option öffnet den entsprechenden Bereich deines Kontos. Bei einer Preisänderung wird der Betrag zuerst zur Bestätigung angezeigt. Auf einer selbst gehosteten Machine wird dein Konto in einem neuen Tab geöffnet, in dem du dich anmelden kannst.

Wenn du eine Work Fleet verlässt, entfernt deine Machine die Arbeitsdaten dieses Unternehmens und alles, was sie daraus gelernt hat. Erkenntnisse, die nur beschreiben, wie du arbeitest, und nichts über das Unternehmen verraten, werden unter **Aus einem Job, den du verlassen hast** in „Erkenntnisse“ 7 Tage lang aufbewahrt. Du kannst sie behalten oder entfernen. Unsichere Erkenntnisse werden zusammen mit den übrigen gelöscht.

## Frag deine Fleet

Frag im Fleet-Tab „Wer kennt jemanden bei Acme?“ oder wähle bei einer Organisation im [Graph](graph.md) **Fleet fragen**. Die Machine jedes Teammitglieds antwortet nach den eigenen Freigaberegeln und fragt die Person zuerst, wenn die Regel das vorsieht.

Für alles andere kannst du im Bereich deiner Work Fleet **Frag irgendwas** verwenden. Jedes Teammitglied erhält einen Antwortentwurf aus den eigenen Arbeitskonten. Nichts wird zurückgesendet, bevor die Person es abschickt. Der Entwurf berücksichtigt nur, was sie selbst geschrieben oder besprochen hat. Eingegangene Mails, die sie nicht selbst verfasst hat, etwa ein Newsletter oder eine CC-Mail, werden zwar gefunden, aber nicht für einen Entwurf verwendet.

## Automatische Antworten in einer Work Fleet

In einer Standard-Work-Fleet beantwortet deine Machine drei Arten von Fragen deiner Teammitglieder automatisch: **wer jemanden kennt**, **Meeting-Kontext** („Wer ist dieser Gast?“) und **wer geteilte E-Mails bearbeitet**. Sie verwendet nur das, was der [Team Graph](team-graph.md) bereits mit deinem Team teilt, niemals private, persönliche oder sensible Nachrichtenverläufe. Jede Antwort wird im Fleet-Tab unter **Aktivität** angezeigt.

Um eine davon zu deaktivieren, stell sie unter **Teilen** auf **Nie**. Eine gespeicherte Regel **Erst mich fragen** funktioniert wie **Immer**, außer nach einer Wiederherstellung, die du ohne ein vertrauenswürdiges Journal ausgeführt hast. Dann bleibt sie auf **Erst mich fragen**, bis du sie unter **Sicherung** **Behalten** oder **Zurücklegen** wählst. Solange das Teilen des Team Graph deaktiviert ist, fragt deine Machine dich zuerst, wer jemanden kennt und welcher Meeting-Kontext vorliegt.

In Vorsichtige Work Fleets, bei Freunde und in Family Fleets fragt deine Machine weiterhin zuerst dich. Für warme Intros, Übergaben und kostenlose Fragen gelten weiterhin die jeweiligen eigenen Regeln.

## Erkenntnisse des Teams

Deine Machine hält fest, wie dein Team arbeitet. Dafür nutzt sie Kundenverläufe, die der Team Graph bereits teilt, und erstellt höchstens einmal am Tag eine Erkenntnis. Zum Beispiel: „Erstattungsanfragen werden über den Support-Posteingang mit der Erstattungsvorlage beantwortet.“ Die Erkenntnisse erscheinen im Bereich deiner Work Fleet unter **Erkenntnisse des Teams** und sind für alle in der Fleet sichtbar. Jede wird unter **Aktivität** protokolliert. Niemand wird vorher gefragt.

- Nur Nachrichtenverläufe, an denen jemand aus deinem Team beteiligt war. Niemals private, persönliche oder sensible Verläufe.
- Nur Erkenntnisse, die für mehrere Kunden gelten: ein Ablauf, ein Tool, ein Schreibstil oder wer was bearbeitet. Niemals etwas über einen einzelnen Kunden, Feedback zu deinem eigenen Produkt oder Namen, Adressen, Nummern oder Zitate.
- Bei Unsicherheit werden Erkenntnisse verworfen.

Deine Machine berücksichtigt passende Erkenntnisse, wenn sie eine Work-Aufgabe für dieses Unternehmen vorbereitet. Deine eigenen Fakten, Regeln und Skills haben Vorrang. Für persönliche Aufgaben werden die Erkenntnisse nie verwendet. Bei einer Aufgabe, für die eine Erkenntnis verwendet wurde, steht das dabei, zum Beispiel: „Team-Erkenntnis verwendet: Erstattungen werden über den Support-Posteingang verschickt.“ Tippe dort auf **Entfernen**, um sie für die gesamte Fleet zu löschen.

Jede Person in der Fleet kann eine Erkenntnis **Entfernen**. Sie wird dann für alle gelöscht und nicht erneut erstellt. Um das zu verhindern, deaktiviere in den Einstellungen unter „Sicherheit“ **Anbieten, Erkenntnisse zu teilen**. Vorsichtige Work Fleets erhalten keine Erkenntnisse.

## Team-Briefing

Wähle im Fleet-Tab unter **Teilen** für das **Team-Briefing** **Täglich** oder **Wöchentlich**. Deine Machine fragt dann die Machines deiner Teammitglieder nach Anzahl und Datum. Was deine Aufmerksamkeit braucht, erscheint unter Arbeit in „Aufgaben“: ein Kunde, der auf ein Teammitglied wartet, ein Unternehmen, von dem es seit zwei Wochen oder länger nichts gab, zwei Personen aus deinem Team, die denselben Leuten schreiben, oder ein gemeinsames Meeting.

- Eine Aufgabe nennt, auf wen sie wartet, seit wann, worum die Person gebeten hat und was auf dem Spiel steht, zum Beispiel ein offenes Projekt. Wenn es nichts Konkretes zu sagen gibt, bleibt der Punkt im Briefing und wird nicht zur Aufgabe.
- Das Unternehmen und die Teammitglieder verlinken auf ihre Seiten. **Details** zeigt, was sie geschrieben haben (tippe darauf, um es zu lesen), worum es geht, wer aus dem Team Kontakt hat und welche Nachrichtenverläufe zuletzt stattgefunden haben. Angezeigt wird nur, was der [Team Graph](team-graph.md) teilt.
- Wenn das Geschriebene nur in den Mails eines Teammitglieds steht, nennt die Aufgabe die Person, die du fragen kannst.
- **Das Team fragen** sendet eine vorausgefüllte Frage dazu. Die Antworten erscheinen bei der Aufgabe.
- **Nicht nötig** schließt die Aufgabe und das Briefing merkt sich deine Auswahl. Sie erscheint nur wieder, wenn es etwas Neues gibt.
- Wenn jemand antwortet oder die Aufgabe übernimmt, wird sie automatisch geschlossen. Eine Aufgabe zu einem Unternehmen, für das du bereits eine Aufgabe hast, wird dieser hinzugefügt.

## Briefing-Anfragen

Jeden Morgen fragt ein Teammitglied, bei dem das Team-Briefing aktiviert ist, deine Machine nach Anzahl und Datum. In einer Work Fleet antwortet deine Machine automatisch, aber nur mit dem, was der [Team Graph](team-graph.md) bereits teilt. Wenn das Teilen des Team Graph deaktiviert ist, antwortet sie nicht. Jede Antwort wird im Fleet-Tab unter **Aktivität** angezeigt, niemals als Aufgabe oder Mitteilung.

Um das zu deaktivieren, schalte im Fleet-Tab unter **Teilen** **Meine Kurzfakten mit dem Team teilen** aus. Im Briefing wird dann angezeigt, dass du nicht geantwortet hast.

In einer Vorsichtigen Fleet warten Anfragen im Fleet-Tab unter **Briefing-Anfragen** auf deine Entscheidung: **Einmal teilen**, **Immer teilen**, **Ablehnen** oder **Nie**. Es wird nichts geteilt, bevor du dich entscheidest. Nicht beantwortete Anfragen laufen ab.

## Team Graph

In einer Work Fleet werden Kundenprojekte mit deinem Team geteilt, nachdem du sie geprüft hast. Siehe [Team Graph](team-graph.md).

## Geteilte Verbindungen

Inhaber und Admins einer Fleet richten Stripe und Intercom im Fleet-Tab unter **Geteilte Verbindungen** ein und verwalten sie dort. Empfänger haben schreibgeschützten Zugriff und sehen, wer ihn gewährt hat. Anleitungen zum Einrichten und Entfernen findest du unter [Stripe](stripe.md) und [Intercom](intercom.md).

Prüfe die E-Mail-Adressen der Konten, wenn du Empfänger auswählst. Die Abzeichen **Admin** und **Inhaber** entsprechen der Personenliste.

## Was deine Machine beantwortet

Lege das für jede Fleet im Bereich Teilen fest. Siehe [Teilregeln](sharing-rules.md). Unter **Einstellungen** findest du eine Verknüpfung: **Fleet-Regeln**.

## Anmeldung mit dem Unternehmenskonto

Erlaube Teammitgliedern, mit ihrem Unternehmenskonto beizutreten. In einer gehosteten Work Fleet kann ein Inhaber oder Admin, der mit Google Workspace oder Microsoft 365 angemeldet ist, **Anmeldung mit dem Unternehmenskonto** unter **Verwalten** im Fleet-Tab oder auf der Kontoseite aktivieren.

Teammitglieder, die sich mit der Unternehmensdomain anmelden, sehen oben im Fleet-Tab **Beitritt anfragen**. Ein Inhaber oder Admin muss jede Anfrage **Freigeben**. Mit **Nicht jetzt** wird die Option eine Weile ausgeblendet. Private Gmail- und Outlook.com-Konten zählen nicht.

Wenn du jemanden aus der Fleet entfernst, wird die Person überall abgemeldet.

Wie du einer Fleet beitrittst, eine startest oder eine Machine auf deinem eigenen Computer koppelst, erfährst du unter [Tarife und Abrechnung](plans-and-billing.md) und [Freunde und das Network](friends.md).

## Für Inhaber und Admins

Unter **Verwalten** im Fleet-Tab werden alle Fleets angezeigt, die du verwaltest, mit den Personen, ihren Rollen und den Einladungen. Auf einer gehosteten Machine kannst du dort Personen einladen, Rollen ändern, Personen entfernen und Beitrittsanfragen beantworten. Bei einer Preisänderung wird zuerst dein Konto zur Bestätigung geöffnet. Auf einer selbst gehosteten Machine siehst du, wer dazugehört, sowie einen Link zu den Einstellungen der Fleet in deinem Konto. Dort verwaltest du Personen und Einladungen.

Auf einer gehosteten Machine findest du unter „Verwalten“ auch die Einstellungen jeder Fleet mit einem Schalter für jede Option:

- **Vorsichtige Sicherheit**: Siehe [Sicherheitsstufen](security-levels.md). Wenn du diese Option aktivierst, wirst du zuerst gefragt.
- **Mich fragen, bevor die Machine eines Mitglieds gestartet wird** (für den Inhaber): Ist die Option aktiviert, wartet die Machine eines neuen Mitglieds auf deine Zustimmung, auch in einer kostenlosen Fleet. Ist sie deaktiviert, startet die Machine in einer kostenlosen Fleet sofort und du wirst informiert. Bei einer kostenpflichtigen Machine musst du den Betrag immer erst bestätigen.
- **Anmeldung mit dem Unternehmenskonto**: siehe oben.

Darunter findest du:

- **Kürzlich entfernt**: alle Personen, die entfernt wurden oder die Fleet verlassen haben. „Bestätigt“ bedeutet, dass ihre Machine die Arbeitsdaten gelöscht hat und die Person überall abgemeldet ist. Bis dahin steht dort **Ausstehend** mit dem Grund.
- **Aktivität**: wer was wann getan hat: Einladungen, Beitritte, Entfernungen, Rollen, gehostete Machines, Abrechnung, geteilte Verbindungen und Freigaben. Außerdem jedes Mal, wenn unser Supportteam den Bericht oder die Protokolle einer Machine eines Mitglieds gelesen hat. Niemals Nachrichteninhalte. Mit **CSV herunterladen** kannst du die Daten exportieren. Sie werden 12 Monate lang aufbewahrt.

Wenn du eine gehostete und eine selbst gehostete Machine hast, legst du unter **Deine Machine darin** im Bereich jeder Fleet fest, welche für dich dort antwortet. Wenn dadurch Netzwerkkosten für eine selbst gehostete Machine entstehen, wird zuerst dein Konto zur Bestätigung geöffnet.

Unter **Fleet-Einstellungen**, das du unter dem Namen jeder Fleet im zugehörigen Bereich und unter „Verwalten“ findest, öffnest du die Einstellungen der Fleet in deinem Konto: geteilte Verbindungen und, auf einer selbst gehosteten Machine, auch die oben genannten Einstellungen.

Nachdem du **Nicht mehr teilen** ausgewählt hast, wird bei einer geteilten Verbindung „Entfernt, bestätigt“ angezeigt, sobald keine Machine mehr darauf zugreifen kann.
