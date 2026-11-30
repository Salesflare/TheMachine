---
title: Fleets
area: fleet
summary: Eine Work Fleet für dein Team, eine Family Fleet für Zuhause. Machines, die sich gegenseitig helfen, nach deinen Freigaberegeln.
covers: tab:fleet, network
code: fleet.py, network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c8c567c70df23b40
---
Mit einer Fleet kann deine Machine über The Machine Network mit den Machines deines Teams, deiner Familie oder deiner Freunde zusammenarbeiten. Was sie einander mitteilen, ist Ende-zu-Ende-verschlüsselt. Deine Machine antwortet nur nach deinen Regeln.

## Arten von Fleets

- **Work Fleet**: dein Team. Übergib Aufgaben, frag, **wer jemanden kennt**, lass Kontakte herstellen und erhalte ein Team-Briefing.
- **Family Fleet**: bis zu 6 Personen. Wenn alle Zeit haben, könnt ihr Aufgaben und Pläne teilen und die Machine der anderen etwas fragen. Kostenlos. Gehostete Machines darin haben einen Familientarif. Mehr dazu unter [Familie](family.md).
- **Freunde**: einzelne Personen auf The Machine. Kostenlos. Mehr dazu unter [Freunde](friends.md).

## Der Fleet-Tab

Er wird angezeigt, sobald du einer Fleet beigetreten bist. Für jede Fleet gibt es einen Bereich, danach folgen Freunde, Network, Teilen und Aktivität. Inhaber und Admins sehen außerdem **Verwalten**. Bei einer Work Fleet, die ihren Graph teilt, wird auch **Was geteilt wird** angezeigt.

## Kosten, eine Fleet verlassen und eine Fleet starten

Unter dem Namen jeder Fleet zeigt **Was sie kostet** die Plätze, wer für deine Machine bezahlt und, für den Inhaber, die Karte und Rechnungen der Fleet. Mit **Diese Fleet verlassen** verlässt du sie. Der Inhaber muss sie zuerst an jemand anderen übergeben. Mit **Weitere Fleet starten** startest du eine neue Fleet.

Jede Option öffnet den entsprechenden Bereich deines Kontos. Bei einer Preisänderung wird der Betrag zuerst zur Bestätigung angezeigt. Bei einer selbst gehosteten Machine öffnen sich die Optionen in einem neuen Tab in deinem Konto. Dort meldest du dich an.

Wenn du eine Work Fleet verlässt, entfernt deine Machine die Arbeitsdaten des Unternehmens und die Erkenntnisse daraus. Erkenntnisse, die sich nur darauf beziehen, wie du arbeitest, und nichts über das Unternehmen verraten, bleiben 7 Tage lang unter **Aus einem Job, den du verlassen hast** in den Erkenntnissen. Du kannst sie behalten oder entfernen. Nicht eindeutig zuzuordnende Erkenntnisse werden mit den übrigen gelöscht.

## Frag deine Fleet

Frag im Fleet-Tab „Wer kennt jemanden bei Acme?“ oder wähl bei einer Organisation im [Graph](graph.md) die Option **Fleet fragen**. Die Machine jeder Person im Team antwortet nach den eigenen Freigaberegeln und fragt die Person zuerst, wenn es die Regel verlangt.

Für alles andere kannst du **Frag irgendwas** im Bereich deiner Work Fleet nutzen. Jede Person im Team erhält einen Entwurf, der auf den eigenen Arbeitskonten basiert. Die Antwort wird erst geteilt, wenn die Person sie sendet. Der Entwurf berücksichtigt nur, worüber die Person geschrieben oder gesprochen hat. Eingegangene Mails, die die Person nur erhalten hat, etwa ein Newsletter oder eine Mail in CC, werden zwar gefunden, aber nicht für einen Entwurf verwendet.

## Automatische Antworten in einer Work Fleet

In einer Standard-Work-Fleet beantwortet deine Machine drei Arten von Fragen aus dem Team automatisch: **wer jemanden kennt**, **Meeting-Kontext** („Wer ist dieser Gast?“) und **wer geteilte E-Mails bearbeitet**. Sie verwendet nur Informationen, die der [Team Graph](team-graph.md) bereits mit deinem Team teilt, und niemals private, persönliche oder vertrauliche Unterhaltungen. Jede Antwort erscheint im Fleet-Tab unter „**Aktivität**“.

Wenn du eine davon deaktivieren möchtest, stell sie unter „**Teilen**“ auf **Nie**. Eine als **Erst mich fragen** gespeicherte Regel gilt wie **Immer**, außer nach einer Wiederherstellung ohne vertrauenswürdiges Journal. Dann bleibt sie auf **Erst mich fragen**, bis du sie unter „**Sicherung**“ **Behalten** oder **Zurücklegen** wählst. Solange das Teilen über Team Graph deaktiviert ist, fragt deine Machine dich zuerst, wenn jemand wissen möchte, wer jemanden kennt oder nach Meeting-Kontext fragt.

In sorgfältig konfigurierten Work Fleets, bei Freunden und in Family Fleets fragt deine Machine weiterhin zuerst. Kontaktvermittlungen, Übergaben und kostenlose Fragen behalten ihre eigenen Regeln.

## Erkenntnisse des Teams

Deine Machine hält fest, wie dein Team arbeitet. Dafür nutzt sie Kundenunterhaltungen, die der Team Graph bereits teilt, und erstellt höchstens einmal am Tag eine Erkenntnis. Zum Beispiel: „Rückerstattungsanfragen werden über den Support-Posteingang mit der Rückerstattungsvorlage beantwortet.“ Sie erscheinen im Bereich deiner Work Fleet unter **Erkenntnisse des Teams** und sind für alle in der Fleet sichtbar. Jede Erkenntnis wird unter „**Aktivität**“ protokolliert. Niemand wird vorher gefragt.

- Berücksichtigt werden nur Unterhaltungen, an denen jemand aus deinem Team mitgeschrieben hat. Private, persönliche oder vertrauliche Unterhaltungen werden nie verwendet.
- Berücksichtigt wird nur, was für mehrere Kunden gilt: ein Prozess, ein Tool, ein Schreibstil oder wer was bearbeitet. Nie etwas über einen einzelnen Kunden, nie Feedback zu deinem eigenen Produkt und nie Namen, Adressen, Nummern oder Zitate.
- Erkenntnisse, bei denen sich deine Machine nicht sicher ist, werden verworfen.

Deine Machine nutzt passende Erkenntnisse, wenn sie eine Arbeitsaufgabe für dieses Unternehmen vorbereitet. Deine eigenen Fakten, Regeln und Skills haben Vorrang. Persönliche Aufgaben verwenden diese Erkenntnisse nie. Bei einer Aufgabe, für die eine Erkenntnis verwendet wurde, steht das dabei, zum Beispiel: „Eine Erkenntnis des Teams wurde verwendet: Rückerstattungen werden über den Support-Posteingang verschickt.“ Tippe dort auf **Entfernen**, um sie für die gesamte Fleet zu löschen.

Alle in der Fleet können eine Erkenntnis **Entfernen**. Sie ist dann für alle gelöscht und wird nicht erneut erstellt. Um das zu verhindern, deaktiviere in den Einstellungen unter Sicherheit **Anbieten, Erkenntnisse zu teilen**. In sorgfältig konfigurierten Work Fleets werden keine Erkenntnisse geteilt.

## Team-Briefing

Wähl im Fleet-Tab unter „**Teilen**“ für das **Team-Briefing** **Täglich** oder **Wöchentlich**. Deine Machine fragt dann die Machines deines Teams nach Zahlen und Daten. Was deine Aufmerksamkeit braucht, erscheint unter Arbeit in den Aufgaben: ein Kunde wartet auf ein Teammitglied, ein Unternehmen war mindestens zwei Wochen lang still, zwei von euch schreiben denselben Personen oder es gibt ein gemeinsames Meeting.

- Eine Aufgabe enthält, auf wen gewartet wird, seit wann, worum die Person gebeten hat und was auf dem Spiel steht, etwa ein laufendes Projekt. Gibt es nichts Konkretes zu berichten, bleibt der Punkt im Briefing und wird nicht zur Aufgabe.
- Das Unternehmen und die Teammitglieder sind mit ihren Seiten verknüpft. Unter „**Details**“ siehst du, was sie geschrieben haben (tippe darauf, um es zu lesen), was auf dem Spiel steht, wer aus dem Team mit ihnen in Kontakt ist und welche Unterhaltungen zuletzt stattgefunden haben. Angezeigt werden nur Informationen, die der [Team Graph](team-graph.md) teilt.
- Wenn das, was sie geschrieben haben, nur in der Mail eines Teammitglieds steht, nennt die Aufgabe, wen du fragen kannst.
- Mit **Das Team fragen** wird eine vorausgefüllte Frage dazu gesendet. Die Antworten erscheinen in der Aufgabe.
- **Nicht nötig** schließt die Aufgabe ab und das Briefing lernt daraus. Sie erscheint nur wieder, wenn es etwas Neues gibt.
- Wenn jemand antwortet oder die Aufgabe übernimmt, wird sie automatisch geschlossen. Eine Aufgabe zu einem Unternehmen, für das du bereits eine Aufgabe hast, wird dieser hinzugefügt.

## Briefing-Anfragen

Jeden Morgen fragt ein Teammitglied, für das das Team-Briefing aktiviert ist, deine Machine nach Zahlen und Daten. In einer Work Fleet antwortet deine Machine automatisch und verwendet nur Informationen, die der [Team Graph](team-graph.md) bereits teilt. Solange das Teilen über Team Graph deaktiviert ist, antwortet sie nicht. Jede Antwort erscheint im Fleet-Tab unter „**Aktivität**“, nie als Aufgabe oder Benachrichtigung.

Um das zu deaktivieren, deaktiviere im Fleet-Tab unter „**Teilen**“ die Option **Meine Kurzfakten mit dem Team teilen**. Im Briefing der anderen Person wird dann angezeigt, dass du nicht geantwortet hast.

In einer sorgfältig konfigurierten Fleet findest du Anfragen im Fleet-Tab unter **Briefing-Anfragen**. Wähl **Einmal teilen**, **Immer teilen**, **Ablehnen** oder **Nie**. Es wird nichts geteilt, bevor du dich entschieden hast. Nicht beantwortete Anfragen laufen ab.

## Team Graph

In einer Work Fleet werden Arbeitsunterhaltungen mit Kunden mit deinem Team geteilt, nachdem du sie geprüft hast. Mehr dazu unter [Team Graph](team-graph.md).

## Geteilte Verbindungen

Ein Inhaber oder Admin kann Stripe oder Intercom einmal verbinden und die Verbindung über **Geteilte Verbindungen** im Fleet-Tab mit dem Team teilen. Teammitglieder können die Verbindung lesen, aber nicht ändern, und sehen, wer sie geteilt hat. Nur Admins können sie ändern oder beenden. Mehr dazu unter [Stripe](stripe.md) und [Intercom](intercom.md).

## Was deine Machine beantwortet

Leg das für jede Fleet einzeln im Bereich Teilen fest. Mehr dazu unter [Regeln fürs Teilen](sharing-rules.md). Unter **Einstellungen** findest du die Verknüpfung **Fleet-Regeln**.

## Anmeldung mit dem Firmenkonto

Teammitglieder können mit ihrem Firmenkonto beitreten. In einer gehosteten Work Fleet kann ein Inhaber oder Admin, der mit Google Workspace oder Microsoft 365 angemeldet ist, auf der Kontoseite **Anmeldung mit Firmenkonto** aktivieren.

Teammitglieder, die sich mit der Domain des Unternehmens anmelden, sehen **Beitritt anfragen**. Ein Inhaber oder Admin muss jede Anfrage **Freigeben**. Private Gmail- und Outlook.com-Konten zählen nie.

Wenn du jemanden aus der Fleet entfernst, wird die Person überall abgemeldet.

Wie du einer Fleet beitrittst, eine startest oder eine Machine auf deinem eigenen Computer koppelst, erfährst du unter [Tarife und Abrechnung](plans-and-billing.md) und [Freunde und das Network](friends.md).

## Für Inhaber und Admins

Unter **Verwalten** im Fleet-Tab sind alle Fleets aufgelistet, die du verwaltest, mit den jeweiligen Personen, Rollen und Einladungen. Auf einer gehosteten Machine kannst du dort Personen einladen, Rollen ändern, Personen entfernen und Beitrittsanfragen beantworten. Wenn sich dadurch der Preis ändert, wird zuerst dein Konto zur Bestätigung geöffnet. Auf einer selbst gehosteten Machine siehst du, wer zur Fleet gehört, und findest einen Link zu den Einstellungen der Fleet in deinem Konto. Dort verwaltest du Personen und Einladungen.

**Fleet-Einstellungen** findest du unter dem Namen jeder Fleet in ihrem Bereich und unter „**Verwalten**“. Damit öffnest du die Einstellungen der Fleet in deinem Konto: geteilte Verbindungen, Sicherheit, Anmeldung mit Firmenkonto, welche Machine antwortet, und diese beiden Bereiche:

- **Kürzlich entfernt**: alle Personen, die entfernt wurden oder die Fleet verlassen haben. „Entfernt, bestätigt“ bedeutet, dass die Machine der Person die Arbeitsdaten gelöscht hat und die Person überall abgemeldet ist. Bis dahin steht dort **Ausstehend** mit einer Begründung.
- **Aktivität**: wer was und wann getan hat, zum Beispiel Einladungen, Beitritte, Entfernungen, Rollen, gehostete Machines, Abrechnung, geteilte Verbindungen und Freigaben. Außerdem wird jedes Mal protokolliert, wenn unser Supportteam den Bericht oder die Protokolle einer Machine eines Mitglieds gelesen hat. Nachrichteninhalte werden nie protokolliert. Mit **CSV herunterladen** exportierst du das Protokoll. Es wird 12 Monate lang aufbewahrt.

**Mich fragen, bevor die Machine eines Mitglieds gestartet wird**: für den Inhaber. Wenn aktiviert, wartet die Machine eines neuen Mitglieds auf deine Zustimmung, auch in einer kostenlosen Fleet. Wenn deaktiviert, startet sie in einer kostenlosen Fleet sofort und du wirst benachrichtigt. Eine kostenpflichtige Machine wartet immer darauf, dass du den Betrag bestätigst.

Nach **Nicht mehr teilen** wird für eine geteilte Verbindung „Entfernt, bestätigt“ angezeigt, sobald alle Machines den Zugriff darauf verloren haben.
