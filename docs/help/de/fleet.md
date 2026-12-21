---
title: Fleets
area: fleet
summary: Eine Work Fleet für dein Team, eine Family Fleet für Zuhause. Machines, die sich nach euren Freigaberegeln gegenseitig helfen.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: e602f9cacfacffbb
---
Mit einer Fleet kann deine Machine über The Machine Network mit den Machines deines Teams, deiner Familie oder deiner Freunde zusammenarbeiten. Was sie einander mitteilen, ist Ende-zu-Ende-verschlüsselt. Deine Machine antwortet nur nach deinen Regeln.

Mit Version 2 des Nachrichtenformats von Network nutzen Machines einen hybriden postquanten Schlüsselaustausch (X25519 + ML-KEM-768), um neue Nachrichten zu schützen, falls jemand sie speichert, um sie später zu entschlüsseln. Ältere Machines können weiterhin Nachrichten mit Version 1 empfangen, die nur X25519 verwendet.

## Fleet-Arten

- **Work Fleet**: dein Team. Übergib Aufgaben, frag, wer jemanden kennt, lass Kontakte vermitteln und erhalte ein Team-Briefing.
- **Family Fleet**: bis zu 6 Personen. Gemeinsame Aufgaben und Pläne, wenn alle Zeit haben, und Fragen an die Machine der anderen. Kostenlos. Für gehostete Machines darin gilt ein Familienpreis. Siehe [Familie](family.md).
- **Freunde**: einzelne Personen auf The Machine. Kostenlos. Siehe [Freunde](friends.md).

## Der Fleet-Tab

Er wird angezeigt, sobald du einer Fleet beigetreten bist. Für jede Fleet gibt es einen Bereich, danach folgen Freunde, Network, Teilen und Aktivität. Inhaber und Admins sehen außerdem **Verwalten**. Bei einer Work Fleet, die ihren Graph teilt, wird auch **Was geteilt wird** angezeigt.

## Kosten, eine Fleet verlassen und eine Fleet starten

Unter dem Namen jeder Fleet zeigt **Was sie kostet** die Kosten für die Machine jeder Person und die Gesamtkosten, wer für deine Machine bezahlt und, für den Inhaber, die Abrechnungsdetails der Fleet. Mit **Diese Fleet verlassen** verlässt du die Fleet. Der Inhaber muss sie zuerst an eine andere Person übergeben. Mit **Weitere Fleet starten** startest du eine neue Fleet.

Bei einer gehosteten Machine öffnen sich die Seiten direkt in der App. Alles, was ändert, was jemand bezahlt (selbst zu zahlen beginnen, selbst für deine Machine bezahlen, die Karte, Rechnungen, kündigen oder eine Fleet verlassen, die für deine Machine bezahlt), öffnet den entsprechenden Schritt in deinem Konto. Dort wird dir der Betrag zuerst zur Bestätigung angezeigt. Bei einer selbst gehosteten Machine öffnet sich dein Konto in einem neuen Tab, in dem du dich anmeldest.

Wenn du eine Work Fleet verlässt, entfernt deine Machine die Arbeitsdaten dieses Unternehmens und die Erkenntnisse daraus. Erkenntnisse, die nur beschreiben, wie du arbeitest, ohne das Unternehmen zu nennen, bleiben 7 Tage lang unter **Aus einem Job, den du verlassen hast** in Erkenntnisse. Du kannst sie behalten oder entfernen. Unsichere Erkenntnisse werden zusammen mit dem Rest gelöscht.

## Deine Fleet fragen

Frag über den Fleet-Tab „wer kennt jemanden bei Acme?“ oder nutze **Frag die Fleet** bei einer Organisation im [Graph](graph.md). Die Machine jedes Teammitglieds antwortet nach den eigenen Freigaberegeln und fragt die Person zuerst, wenn es die Regel vorgibt.

Für alles andere nutzt du **Frag irgendwas** im Bereich deiner Work Fleet. Jedes Teammitglied erhält einen Entwurf für eine Antwort aus den eigenen Arbeitskonten. Es wird nichts zurückgesendet, bevor die Person die Antwort abschickt. Der Entwurf berücksichtigt nur, worüber die Person geschrieben oder woran sie teilgenommen hat. Eingegangene Mails, die die Person nicht selbst geschrieben hat, etwa Newsletter oder CC-Mails, werden zwar gefunden, aber nicht in einen Entwurf aufgenommen.

## Automatische Antworten in einer Work Fleet

In einer Standard-Work-Fleet beantwortet deine Machine drei Arten von Fragen deiner Teammitglieder automatisch: **wer jemanden kennt**, **Meeting-Kontext** („wer ist dieser Gast?“) und **wer geteilte E-Mails bearbeitet**. Sie verwendet nur Informationen, die der [Team Graph](team-graph.md) bereits mit deinem Team teilt, niemals private, persönliche oder vertrauliche Unterhaltungen. Jede Antwort erscheint im Fleet-Tab unter **Aktivität**.

Um eine Antwortart zu deaktivieren, setze sie unter **Teilen** auf **Nie**. Eine gespeicherte Regel **Erst mich fragen** gilt wie **Immer**. Ausnahme: Nach einer Wiederherstellung, die du ohne ein Journal ausgeführt hast, dem deine Machine vertrauen kann, bleibt sie auf **Erst mich fragen**, bis du sie unter **Sicherung** **Behalten** oder **Zurücklegen** wählst. Solange das Teilen über Team Graph deaktiviert ist, fragt deine Machine dich zuerst, wer jemanden kennt und welchen Meeting-Kontext es gibt.

Vorsichtige Work Fleets, Friends und Family fragen dich weiterhin zuerst. Für warme Kontaktvermittlungen, Übergaben und kostenlose Fragen gelten weiterhin ihre eigenen Regeln.

## Erkenntnisse des Teams

Deine Machine hält fest, wie dein Team arbeitet. Dafür nutzt sie Kundenunterhaltungen, die der Team Graph bereits teilt, höchstens einmal am Tag. Zum Beispiel: „Rückerstattungsanfragen werden über den Support-Posteingang mit der Rückerstattungsvorlage beantwortet.“ Die Erkenntnisse erscheinen im Bereich deiner Work Fleet unter **Erkenntnisse des Teams** und sind für alle in der Fleet sichtbar. Jede Erkenntnis wird außerdem unter **Aktivität** protokolliert. Niemand wird vorher gefragt.

- Nur Unterhaltungen, an denen jemand aus deinem Team mitgeschrieben hat. Niemals private, persönliche oder vertrauliche Unterhaltungen.
- Nur Erkenntnisse, die für mehrere Kunden gelten: zu einem Ablauf, einem Tool, einem Schreibstil oder dazu, wer was bearbeitet. Niemals etwas über einen einzelnen Kunden, Feedback zu deinem eigenen Produkt oder Namen, Adressen, Zahlen und Zitate.
- Erkenntnisse, bei denen deine Machine unsicher ist, werden verworfen.

Deine Machine berücksichtigt passende Erkenntnisse, wenn sie eine Arbeitsaufgabe für dieses Unternehmen vorbereitet. Deine eigenen Fakten, Regeln und Skills haben Vorrang. Für persönliche Aufgaben werden die Erkenntnisse nie verwendet. Wenn eine Aufgabe eine Erkenntnis verwendet hat, steht das dabei, zum Beispiel: „Team-Erkenntnis verwendet: Rückerstattungen werden über den Support-Posteingang verschickt.“ Tippe dort auf **Entfernen**, um sie aus der gesamten Fleet zu entfernen.

Jede Person in der Fleet kann eine Erkenntnis **Entfernen**. Sie verschwindet dann für alle und wird nicht erneut erstellt. Um das zu verhindern, deaktiviere **Anbieten, Erkenntnisse zu teilen** unter Einstellungen, Sicherheit. Vorsichtige Work Fleets erhalten keine Erkenntnisse.

## Team-Briefing

Wähle im Fleet-Tab unter **Teilen** für **Team-Briefing** **Täglich** oder **Wöchentlich**. Deine Machine fragt dann die Machines deiner Teammitglieder nach Zahlen und Datumsangaben. Was deine Aufmerksamkeit braucht, erscheint unter Arbeit in Aufgaben: ein Kunde wartet auf ein Teammitglied, ein Unternehmen hat seit mindestens zwei Wochen nichts von euch gehört, zwei von euch schreiben denselben Personen oder es gibt ein gemeinsames Meeting.

- Eine Aufgabe nennt, auf wen sie wartet, seit wann, worum die Person gebeten hat und was auf dem Spiel steht, etwa ein offenes Projekt. Gibt es nichts Konkretes zu sagen, bleibt der Punkt im Briefing und wird nicht zur Aufgabe.
- Das Unternehmen und die Teammitglieder sind mit ihren Seiten verknüpft. **Details** zeigt, worüber sie geschrieben haben (tippe darauf, um es zu lesen), was auf dem Spiel steht, wer aus dem Team Kontakt hat und welche Unterhaltungen zuletzt stattgefunden haben. Es werden nur Informationen geteilt, die der [Team Graph](team-graph.md) freigibt.
- Wenn das, worüber die Person geschrieben hat, nur in ihrer Mail zu finden ist, nennt die Aufgabe, wen du fragen kannst.
- Mit **Das Team fragen** wird eine vorausgefüllte Frage dazu an das Team gesendet. Die Antworten erscheinen in der Aufgabe.
- **Nicht nötig** schließt die Aufgabe ab und das Briefing lernt daraus. Sie kommt nur dann wieder, wenn es etwas Neues gibt.
- Wenn jemand antwortet oder die Aufgabe übernimmt, wird sie automatisch geschlossen. Eine Aufgabe zu einem Unternehmen, für das du bereits eine Aufgabe hast, wird dieser Aufgabe hinzugefügt.

## Briefing-Anfragen

Jeden Morgen fragt ein Teammitglied mit aktiviertem Team-Briefing deine Machine nach Zahlen und Datumsangaben. In einer Work Fleet antwortet deine Machine automatisch und verwendet dabei nur Informationen, die der [Team Graph](team-graph.md) bereits teilt. Wenn das Teilen über Team Graph deaktiviert ist, antwortet sie nicht. Jede Antwort erscheint im Fleet-Tab unter **Aktivität**, niemals als Aufgabe oder Mitteilung.

Um das zu deaktivieren, deaktiviere im Fleet-Tab unter **Teilen** die Option **Meine Kurzfakten mit dem Team teilen**. Im Briefing des Teammitglieds wirst du dann als nicht beantwortend aufgeführt.

In einer vorsichtigen Fleet findest du Anfragen im Fleet-Tab unter **Briefing-Anfragen**. Wähle **Einmal teilen**, **Immer teilen**, **Ablehnen** oder **Nie**. Es wird nichts geteilt, bevor du dich entscheidest. Nicht beantwortete Anfragen laufen ab.

## Team Graph

In einer Work Fleet werden Kundenarbeiten mit deinem Team geteilt, nachdem du sie überprüft hast. Siehe [Team Graph](team-graph.md).

## Geteilte Verbindungen

Inhaber und Admins einer Fleet richten Stripe und Intercom im Fleet-Tab unter **Geteilte Verbindungen** ein und verwalten sie dort. Empfänger haben schreibgeschützten Zugriff und sehen, wer ihn erteilt hat. Eine Anleitung zum Einrichten und Entfernen findest du unter [Stripe](stripe.md) und [Intercom](intercom.md).

Prüfe beim Auswählen von Empfängern die E-Mail-Adressen der Konten. Die Abzeichen **Admin** und **Inhaber** entsprechen der Personenliste.

## Was deine Machine beantwortet

Lege das für jede Fleet einzeln im Bereich „Teilen“ fest. Siehe [Sharing-Regeln](sharing-rules.md). Unter **Einstellungen** findest du eine Verknüpfung: **Fleet-Regeln**.

## Anmeldung mit dem Unternehmenskonto

Erlaube Teammitgliedern, mit ihrem Unternehmenskonto beizutreten. In einer gehosteten Work Fleet kann ein Inhaber oder Admin, der mit Google Workspace oder Microsoft 365 angemeldet ist, **Anmeldung mit dem Unternehmenskonto** unter **Verwalten** im Fleet-Tab oder auf der Kontoseite aktivieren.

Teammitglieder, die sich mit der Domain des Unternehmens anmelden, sehen oben im Fleet-Tab **Beitritt anfragen**. Ein Inhaber oder Admin muss jede Anfrage **Freigeben**. Mit **Nicht jetzt** wird die Option vorübergehend ausgeblendet. Private Gmail- und Outlook.com-Konten zählen nie.

Wenn du jemanden aus der Fleet entfernst, wird die Person überall abgemeldet.

Wie du einer Fleet beitrittst, eine startest oder eine Machine auf deinem eigenen Computer koppelst, erfährst du unter [Tarife und Abrechnung](plans-and-billing.md) und [Freunde und das Network](friends.md).

## Für Inhaber und Admins

Unter **Verwalten** im Fleet-Tab werden alle Fleets angezeigt, die du verwaltest, mit den Personen, ihren Rollen und den Einladungen. Bei einer gehosteten Machine kannst du Personen direkt einladen, ihre Rollen ändern, sie entfernen und Beitrittsanfragen beantworten. Wenn sich dadurch der Preis ändert, wird dein Konto geöffnet, damit du die Änderung zuerst bestätigen kannst. Bei einer selbst gehosteten Machine siehst du, wer dazugehört, und einen Link zu den Einstellungen dieser Fleet in deinem Konto. Dort verwaltest du Personen und Einladungen.

Bei einer gehosteten Machine findest du unter „Verwalten“ auch die Einstellungen jeder Fleet mit einem Schalter für jede Option:

- **Vorsichtige Sicherheit**: Siehe [Sicherheitsstufen](security-levels.md). Wenn du die Option aktivierst, wirst du zuerst gefragt.
- **Vor dem Starten der Machine eines Mitglieds fragen**, für den Inhaber: Ist die Option aktiviert, wartet die Machine eines neuen Mitglieds auf deine Freigabe, auch in einer kostenlosen Fleet. Ist sie deaktiviert, startet die Machine in einer kostenlosen Fleet sofort und du wirst benachrichtigt. Eine kostenpflichtige Machine wartet immer auf deine Bestätigung des Betrags.
- **Anmeldung mit dem Unternehmenskonto**: siehe oben.

Darunter findest du:

- **Kürzlich entfernt**: alle Personen, die entfernt wurden oder die Fleet verlassen haben. „Bestätigt“ bedeutet, dass ihre Machine die Arbeitsdaten gelöscht hat und sie überall abgemeldet sind. Bis dahin wird **Ausstehend** und der Grund angezeigt.
- **Aktivität**: wer was wann getan hat: Einladungen, Beitritte, Entfernungen, Rollen, gehostete Machines, Abrechnung, geteilte Verbindungen und Freigaben. Außerdem jedes Mal, wenn unser Supportteam den Bericht oder die Protokolle einer Machine eines Mitglieds gelesen hat. Niemals Nachrichteninhalte. Mit **CSV herunterladen** exportierst du die Daten. Sie werden 12 Monate lang aufbewahrt.

Wenn du eine gehostete und eine selbst gehostete Machine hast, legst du mit **Deine Machine darin** im Bereich der jeweiligen Fleet fest, welche Machine dort für dich antwortet. Wenn dadurch die Network-Kosten einer selbst gehosteten Machine anfallen, wird dein Konto geöffnet, damit du sie zuerst bestätigen kannst.

Mit **Fleet-Einstellungen** unter dem Namen jeder Fleet in ihrem Bereich und unter „Verwalten“ öffnest du die Einstellungen der Fleet in deinem Konto: geteilte Verbindungen und bei einer selbst gehosteten Machine auch die oben genannten Einstellungen.

Wenn du **Nicht mehr teilen** auswählst, wird bei einer geteilten Verbindung „Entfernt, bestätigt“ angezeigt, sobald alle Machines den Zugriff darauf verloren haben.
