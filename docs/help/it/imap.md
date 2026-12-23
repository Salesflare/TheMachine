---
title: Altra email (IMAP)
area: connections
summary: Email di qualsiasi provider che supporta IMAP, come iCloud, Yahoo, Fastmail, Telenet o il tuo dominio.
covers: connector:imap
code: imap_mail.py, machine/sending/smtp_mail.py, machine/sources/imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 66c4ef3e3147267a
---
## Cosa legge

La posta in arrivo e la cartella Inviati: gli ultimi 7 giorni quando colleghi l’account, poi tutti i nuovi messaggi. Le nuove email arrivano alla tua Machine in pochi secondi se il provider lo supporta (quasi tutti lo fanno), altrimenti entro 5 minuti. Conta anche la posta che invii, così impara come scrivi e quali promesse hai fatto. Le altre cartelle non vengono lette.

La tua casella di posta non viene modificata, a parte la copia dei messaggi che invia The Machine, nella cartella Inviati. Le email non vengono contrassegnate come lette.

Conserva anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle tue email, come conoscenze, mai come attività. Vedi [File nelle tue email](gmail.md#files-in-your-email).

## Cosa può fare

Invia email solo con la tua approvazione, tramite il server di posta del tuo provider (SMTP) e con la stessa password. Una copia viene salvata nella cartella Inviati. Le risposte restano nella stessa conversazione e la firma è quella che hai impostato in Impostazioni, oppure quella che compare alla fine delle email che invii.

Le reazioni emoji di Gmail possono comparire sulle sue email. IMAP non può inviare reazioni alle email.

## Collega l’account

1. Nella dashboard, apri **Connessioni**, poi **Email** e scegli **Altra email**.
2. Inserisci il tuo indirizzo email e la password.
3. Premi **Collega**.

Molti provider richiedono una password per le app di posta, anziché la tua password abituale. Creane una nelle impostazioni del tuo account:

- iCloud: crea una password specifica per le app su account.apple.com.
- Yahoo: Sicurezza dell’account, Genera password per le app.
- Fastmail: Impostazioni, Privacy e sicurezza, Password per le app.
- Telenet: usa la normale password di posta Telenet.
- Zoho Mail con l’autenticazione a due fattori: crea una password specifica per le applicazioni nel tuo account Zoho, alla voce Sicurezza.
- Proton Mail: avvia Proton Mail Bridge sullo stesso computer e usa la password mostrata da Bridge. Funziona solo se The Machine è sullo stesso computer. The Machine mostra l’impronta digitale del certificato di Bridge e si fida solo di quel certificato.

Le impostazioni del server sono già compilate per la maggior parte dei provider. Non trovi il tuo? Apri **Impostazioni del server** e inserisci i dati che il provider indica per le app di posta: i server IMAP e SMTP, le porte e il tipo di sicurezza (SSL/TLS o STARTTLS). The Machine non si connette mai senza TLS.

Usi Gmail o la posta Microsoft, anche con il tuo dominio? Scegli **Gmail** o **Outlook**. Puoi accedere senza password. Anche i server inseriti in Impostazioni del server vengono impostati lì: Microsoft non accetta più password dalle app di posta.

Hai inserito un indirizzo Microsoft 365? Il modulo te lo segnala e mostra **Accedi con Microsoft** al posto del campo password. Si apre la schermata di accesso di Outlook. Se non viene rilevato entro pochi secondi, il modulo della password resta disponibile.

## Quando smette di funzionare

- **Il server di posta ha rifiutato la password**: l’hai cambiata oppure la password per l’app è stata rimossa. Collega di nuovo l’account con la nuova password.
- **Il server di posta ha rifiutato la password per l’invio**: non è stato inviato nulla. Collega di nuovo l’account; se il server continua a rifiutarla, controlla il server SMTP in Impostazioni del server. Nel frattempo, l’account può solo leggere la posta.
- Se un invio non riesce e viene indicato un indirizzo, il server di posta lo ha rifiutato: il messaggio non è stato inviato a nessuno. Correggi o rimuovi l’indirizzo, poi invia di nuovo il messaggio.
- **Il server di posta non accetta richieste al momento**: ha provato per un’ora, ma non ha inviato nulla. Tocca **Invia di nuovo** più tardi.
- **Il server di posta non è raggiungibile**: riprova automaticamente. Se il problema persiste, controlla il nome del server in Impostazioni del server.
- Se il certificato del server è valido per un nome diverso, potrebbe trattarsi di hosting condiviso, che spesso risponde con il nome del proprio server. Inserisci in Impostazioni del server il nome mostrato. The Machine non ignora mai il controllo del certificato.

## Rimuovi l’account

Apri **Connessioni**, seleziona l’account, poi **Dettagli** e **Disconnetti**. L’account smette di leggere la posta e i messaggi già importati restano. Rimuovi anche la password per l’app dal tuo provider.
