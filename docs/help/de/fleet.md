---
title: Fleets
area: fleet
summary: Eine Work Fleet für dein Team, eine Family Fleet für zu Hause. Machines, die sich nach deinen Freigaberegeln gegenseitig helfen.
covers: tab:fleet, network
code: machine/fleet/core.py, machine/fleet/network.py, dashboard.html
site: Company sign-in, Ask to join, Approve, Removed lately, Activity, Download CSV, Ask me before starting a member's Machine
order: 1
translated: c3cd947b14b91a65
---
Mit einer Fleet kann deine Machine über The Machine Network mit den Machines deines Teams, deiner Familie oder deiner Freunde zusammenarbeiten. Was sie einander mitteilen, ist Ende-zu-Ende-verschlüsselt, und deine Machine antwortet nur nach deinen Regeln.

Mit Version 2 des Nachrichtenformats von Network verwenden Machines einen hybriden quantensicheren Schlüsselaustausch (X25519 + ML-KEM-768), um neue Nachrichten zu schützen, falls jemand sie speichert, um sie später zu entschlüsseln. Ältere Machines können weiterhin Nachrichten mit Version 1 empfangen, bei der nur X25519 zum Einsatz kommt.

## Arten von Fleets

- **Work Fleet**: dein Team. Übergib Aufgaben, frag, wer jemanden kennt, lass Kontakte herstellen und erhalte ein Team-Briefing.
- **Family Fleet**: bis zu 6 Personen. Wenn alle Zeit haben, könnt ihr gemeinsame Aufgaben und Pläne nutzen und die Machine der anderen fragen. Kostenlos; gehostete Machines darin haben einen Familientarif. Siehe [Familie](family.md).
- **Freunde**: beliebige Personen auf The Machine, einzeln. Kostenlos. Siehe [Freunde](friends.md).

## Der Fleet-Tab

Er wird angezeigt, sobald du einer Fleet beigetreten bist. Für jede Fleet gibt es einen eigenen Bereich, danach folgen **Freunde**, Network, Teilen und **Aktivität**. Inhaber und Admins sehen außerdem **Verwalten**. Bei einer Work Fleet, die ihren Graph teilt, wird auch **Was geteilt wird** angezeigt.

## Kosten, Fleet verlassen und eine Fleet starten

Unter dem Namen jeder Fleet zeigt **Was sie kostet** die Kosten für die Machine jedes Mitglieds und die Gesamtkosten, wer für deine Machine zahlt und, für den Inhaber, die Abrechnungsdetails der Fleet. Mit **Diese Fleet verlassen** verlässt du die Fleet. Ein Inhaber muss sie zuerst an jemand anderen übergeben. Mit **Weitere Fleet starten** startest du eine neue Fleet.

Auf einer gehosteten Machine öffnen sich diese Seiten direkt in der App. Alles, was die Kosten für jemanden ändert (zum Beispiel, wenn du anfängst zu zahlen, deine Machine selbst bezahlst, die Karte oder Rechnungen änderst, kündigst oder eine Fleet verlässt, die für deine Machine zahlt), öffnet den entsprechenden Schritt in deinem Konto. Dort siehst du zuerst den Betrag, den du bestätigen musst. Auf einer selbst gehosteten Machine öffnet sich dein Konto in einem neuen Tab, in dem du dich anmeldest.

Wenn du eine Work Fleet verlässt, entfernt deine Machine die Arbeitsdaten dieses Unternehmens und alles, was sie daraus gelernt hat. Die Konten deiner anderen Unternehmen bleiben erhalten, ebenso jedes Konto, bei dem sie sich nicht sicher ist. In der E-Mail, die du erhältst, werden diese Konten aufgeführt. Erkenntnisse, die nur beschreiben, wie du arbeitest und nichts über das Unternehmen nennen, bleiben 7 Tage lang unter „Erkenntnisse“ bei **Aus einem Job, den du verlassen hast**. Du kannst sie behalten oder entfernen. Bei allen unklaren Erkenntnissen erfolgt die Löschung zusammen mit den übrigen Daten.

## Deine Fleet fragen

Frag im Fleet-Tab „Wer kennt jemanden bei Acme?“ oder wähl bei einer Organisation im [Graph](graph.md) **Die Fleet fragen**. Die Machine jedes Teammitglieds antwortet nach den eigenen Freigaberegeln und fragt die Person zuerst, wenn die Regel das vorsieht.

Für alles andere kannst du im Bereich deiner Work Fleet **Frag irgendwas** verwenden. Jedes Teammitglied erhält einen Antwortentwurf aus den eigenen Arbeitskonten. Es wird nichts zurückgeschickt, bevor die Person es sendet. Der Entwurf berücksichtigt nur, woran sie mitgeschrieben oder woran sie teilgenommen hat. E-Mails, die nur eingegangen sind, etwa ein Newsletter oder eine CC, werden als gefunden angezeigt, führen aber zu keinem Entwurf.

## Automatische Antworten in einer Work Fleet

In einer Standard-Work-Fleet beantwortet deine Machine drei Arten von Fragen von Teammitgliedern automatisch: **wer jemanden kennt**, **Meeting-Kontext** (»Wer ist dieser Gast?«) und **wer geteilte E-Mails bearbeitet**. Sie verwendet nur Informationen, die der [Team Graph](team-graph.md) bereits mit deinem Team teilt, niemals private, persönliche oder sensible Unterhaltungen. Jede Antwort wird im Fleet-Tab unter **Aktivität** angezeigt.

Um eine davon zu stoppen, stell sie unter **Teilen** auf **Nie**. Eine gespeicherte Regel mit **Erst mich fragen** gilt wie **Immer**, außer nach einer Wiederherstellung, für die du ausgewählt hast, kein vertrauenswürdiges Journal zu verwenden. Dann bleibt sie auf **Erst mich fragen**, bis du sie unter **Sicherung** **Behalten** oder **Zurücklegen** auswählst. Wenn die Freigabe des Team Graph deaktiviert ist, fragt die Machine bei „Wer kennt jemanden?“ und beim Meeting-Kontext zuerst dich.

In Work Fleets mit vorsichtiger Sicherheit sowie in Friends und Family fragt die Machine weiterhin zuerst dich. Für persönliche Kontakteinführungen, Übergaben und kostenlose Fragen gelten jeweils eigene Regeln.

## Erkenntnisse des Teams

Deine Machine hält fest, wie dein Team arbeitet, und nutzt dafür Kundenunterhaltungen, die der Team Graph bereits teilt, höchstens einmal täglich. Zum Beispiel: »Erstattungsanfragen werden mit der Erstattungsvorlage aus dem Support-Postfach beantwortet.« Die Erkenntnisse werden im Bereich deiner Work Fleet unter **Erkenntnisse des Teams** für alle in der Fleet angezeigt. Jede wird außerdem unter **Aktivität** protokolliert. Niemand wird vorher gefragt.

- Nur Unterhaltungen, zu denen jemand aus deinem Team etwas beigetragen hat. Niemals private, persönliche oder sensible Unterhaltungen.
- Nur Dinge, die für mehrere Kunden gelten: ein Prozess, ein Tool, ein Schreibstil oder wer was bearbeitet. Niemals etwas über einen einzelnen Kunden, niemals Feedback zu deinem eigenen Produkt und niemals Namen, Adressen, Zahlen oder Zitate.
- Unsichere Erkenntnisse werden verworfen.

Deine Machine verwendet passende Erkenntnisse, wenn sie eine Work-Aufgabe für dieses Unternehmen vorbereitet. Deine eigenen Fakten, Regeln und Skills haben Vorrang. Für persönliche Aufgaben werden die Erkenntnisse nie verwendet. Bei einer Aufgabe, für die eine Erkenntnis verwendet wurde, steht das dabei, zum Beispiel: »Team-Erkenntnis verwendet: Erstattungen werden über das Support-Postfach abgewickelt.« Tippe dort auf **Entfernen**, um die Erkenntnis aus der gesamten Fleet zu löschen.

Jede Person in der Fleet kann eine Erkenntnis **Entfernen**. Sie ist dann für alle gelöscht und wird nicht erneut erstellt. Um das zu verhindern, deaktiviere unter Einstellungen und Sicherheit **Anbieten, Erkenntnisse zu teilen**. Work Fleets mit vorsichtiger Sicherheit erhalten keine Erkenntnisse.

## Team-Briefing

Wähl im Fleet-Tab unter **Teilen** **Täglich** oder **Wöchentlich** für das **Team-Briefing**. Deine Machine fragt dann die Machines deiner Teammitglieder nach Zahlen und Datumsangaben. Dinge, die deine Aufmerksamkeit brauchen, erscheinen unter Arbeit in Aufgaben: ein Kunde wartet auf ein Teammitglied, ein Unternehmen hat seit mindestens zwei Wochen nichts von euch gehört, zwei von euch schreiben denselben Personen oder es gibt ein gemeinsames Meeting.

- In einer Aufgabe steht, auf wen sie wartet, seit wann, worum die Person gebeten hat und was auf dem Spiel steht, zum Beispiel ein offenes Projekt. Gibt es nichts Konkretes zu sagen, bleibt der Punkt im Briefing und wird nicht zur Aufgabe.
- Das Unternehmen und die Teammitglieder sind mit ihren Seiten verlinkt. **Details** zeigt, was sie geschrieben haben (tippe darauf, um es zu lesen), was auf dem Spiel steht, wer aus dem Team Kontakt hat und die neuesten Unterhaltungen. Angezeigt wird nur, was der [Team Graph](team-graph.md) teilt.
- Wenn das Geschriebene nur in den E-Mails eines Teammitglieds steht, nennt die Aufgabe, wen du fragen kannst.
- **Das Team fragen** sendet dazu eine vorausgefüllte Frage an die Teammitglieder. Ihre Antworten erscheinen in der Aufgabe.
- **Nicht nötig** schließt die Aufgabe ab, und das Briefing lernt daraus. Sie kommt nur zurück, wenn es etwas Neues gibt.
- Wenn jemand antwortet oder die Aufgabe übernimmt, wird sie automatisch geschlossen. Eine Aufgabe zu einem Unternehmen, für das du bereits eine Aufgabe hast, wird dieser zugeordnet.

## Briefing-Anfragen

Ein Teammitglied, das das Team-Briefing aktiviert hat, fragt deine Machine jeden Morgen nach Zahlen und Datumsangaben. In einer Work Fleet antwortet deine Machine automatisch und nutzt dabei nur, was der [Team Graph](team-graph.md) bereits teilt. Wenn die Freigabe des Team Graph deaktiviert ist, antwortet sie nicht. Jede Antwort wird im Fleet-Tab unter **Aktivität** angezeigt, niemals als Aufgabe oder Benachrichtigung.

Um das zu stoppen, deaktiviere im Fleet-Tab unter **Teilen** **Meine Kurzfakten mit dem Team teilen**. Im Briefing steht dann, dass du nicht geantwortet hast.

In einer Fleet mit vorsichtiger Sicherheit warten Anfragen im Fleet-Tab unter **Briefing-Anfragen** auf dich. Wähl **Einmal teilen**, **Immer teilen**, **Ablehnen** oder **Nie**. Es wird nichts geteilt, bevor du dich entscheidest. Nicht beantwortete Anfragen laufen ab.

## Team Graph

In einer Work Fleet werden Kundenarbeiten mit deinem Team geteilt, nachdem du sie geprüft hast. Siehe [Team Graph](team-graph.md).

## Geteilte Verbindungen

Inhaber und Admins einer Fleet richten Stripe und Intercom ein und verwalten sie im Fleet-Tab unter **Geteilte Verbindungen**. Empfänger haben nur Lesezugriff und können sehen, wer ihn gewährt hat. Informationen zur Einrichtung und Entfernung findest du unter [Stripe](stripe.md) und [Intercom](intercom.md).

Prüf die Konto-E-Mail-Adressen, wenn du Empfänger auswählst. Die Kennzeichnungen **Admin** und **Inhaber** entsprechen der Personenliste.

## Was deine Machine beantwortet

Leg die Regeln für jede Fleet einzeln im Bereich Teilen fest. Siehe [Sharing-Regeln](sharing-rules.md). Unter **Einstellungen** findest du eine Verknüpfung zu **Fleet-Regeln**.

## Anmeldung mit dem Unternehmenskonto

Ermögliche Teammitgliedern den Beitritt mit ihrem Unternehmenskonto. In einer gehosteten Work Fleet kann ein Inhaber oder Admin, der mit Google Workspace oder Microsoft 365 angemeldet ist, im Fleet-Tab unter **Verwalten** oder auf der Kontoseite **Anmeldung mit dem Unternehmenskonto** aktivieren.

Teammitglieder, die sich mit der Unternehmensdomain anmelden, sehen oben im Fleet-Tab **Beitritt anfragen**. Ein Inhaber oder Admin muss jede Anfrage **Freigeben**. **Nicht jetzt** blendet die Anfrage vorübergehend aus. Persönliche Gmail- und Outlook.com-Konten werden nie akzeptiert.

Wenn du jemanden aus der Fleet entfernst, wird die Person überall abgemeldet.

Wenn du einer Fleet beitreten, eine starten oder eine Machine auf deinem eigenen Computer koppeln möchtest, lies [Tarife und Abrechnung](plans-and-billing.md) und [Freunde und das Network](friends.md).

## Für Inhaber und Admins

Unter **Verwalten** im Fleet-Tab werden alle Fleets aufgeführt, die du verwaltest, einschließlich ihrer Mitglieder, Rollen und Einladungen. Auf einer gehosteten Machine kannst du dort direkt Personen einladen, ihre Rollen ändern oder sie entfernen sowie Beitrittsanfragen beantworten. Wenn sich eine Änderung auf den Preis auswirkt, wird dein Konto geöffnet, damit du sie zuerst bestätigen kannst. Auf einer selbst gehosteten Machine siehst du, wer dazugehört, sowie einen Link zu den Einstellungen dieser Fleet in deinem Konto. Dort verwaltest du Mitglieder und Einladungen.

Auf einer gehosteten Machine findest du unter „Verwalten“ außerdem die Einstellungen jeder Fleet mit einem Schalter für Folgendes:

- **Vorsichtige Sicherheit**: siehe [Sicherheitsstufen](security-levels.md). Wenn du die Funktion aktivierst, wirst du zuerst gefragt.
- **Mich fragen, bevor die Machine eines Mitglieds gestartet wird**, für den Inhaber: Ist die Funktion aktiviert, wartet die Machine eines neuen Mitglieds auf deine Zustimmung, auch in einer kostenlosen Fleet. Ist sie deaktiviert, startet die Machine in einer kostenlosen Fleet sofort, und du wirst informiert. Bei einer kostenpflichtigen Machine musst du den Betrag immer bestätigen.
- **Anmeldung mit dem Unternehmenskonto**: siehe oben.

Darunter findest du:

- **Kürzlich entfernt**: alle Personen, die entfernt wurden oder die Fleet verlassen haben. »Bestätigt« bedeutet, dass die Machine der Person die Arbeitsdaten gelöscht hat und die Person überall abgemeldet ist. Bis dahin steht dort **Ausstehend** und der Grund.
- **Aktivität**: wer was wann gemacht hat: Einladungen, Beitritte, Entfernungen, Rollen, gehostete Machines, Abrechnung, geteilte Verbindungen und Freigaben. Außerdem wird jedes Mal protokolliert, wenn unser Supportteam den Machine-Bericht oder die Protokolle eines Mitglieds liest. Keine Nachrichteninhalte. Mit **CSV herunterladen** exportierst du die Daten. Sie werden 12 Monate lang aufbewahrt.

Wenn du eine gehostete und eine selbst gehostete Machine hast, legst du mit **Deine Machine darin** im Bereich jeder Fleet fest, welche für dich dort antwortet. Wenn dadurch Netzwerkkosten für eine selbst gehostete Machine entstehen, wird dein Konto geöffnet, damit du sie zuerst bestätigst.

**Fleet-Einstellungen** unter dem Namen jeder Fleet im jeweiligen Bereich und in „Verwalten“ öffnet die Fleet-Einstellungen in deinem Konto. Dort findest du geteilte Verbindungen und, bei einer selbst gehosteten Machine, auch die oben genannten Einstellungen.

Nach **Nicht mehr teilen** wird bei einer geteilten Verbindung »Entfernt, bestätigt« angezeigt, sobald jede Machine den Zugriff darauf verloren hat.
