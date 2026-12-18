---
title: Altra email (IMAP)
area: connections
summary: Email da qualsiasi provider che supporti IMAP, come iCloud, Yahoo, Fastmail, Telenet o il tuo dominio.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: f2c704a3ee11c221
---
## Cosa legge

La posta in arrivo e la cartella Inviati: gli ultimi 7 giorni al momento della connessione, poi tutte le nuove email. Le nuove email arrivano sulla tua Machine entro pochi secondi se il provider lo supporta (quasi tutti lo fanno), altrimenti entro 5 minuti. Conta anche la posta che invii, così impara come scrivi e quali promesse hai fatto. Le altre cartelle non vengono lette.

La tua casella non viene modificata, a parte la copia dei messaggi che invia The Machine nella cartella Inviati. Le email non vengono contrassegnate come lette.

Anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle email viene conservato come conoscenza, mai come attività. Vedi [File nelle tue email](gmail.md#files-in-your-email).

## Cosa può fare

Invia email solo con la tua approvazione, tramite il server di posta del tuo provider (SMTP) e usando la stessa password. Una copia viene salvata nella cartella Inviati. Le risposte restano nella stessa conversazione e la firma è quella impostata in **Impostazioni**, oppure quella che compare alla fine delle email che invii.

Una reazione emoji di Gmail può comparire sulla relativa email. IMAP non può inviare reazioni alle email.

## Connettila

1. Nella dashboard, apri **Connessioni**, poi **Email** e scegli **Altra email**.
2. Inserisci il tuo indirizzo email e la password.
3. Premi **Collega**.

Molti provider richiedono una password per le app di posta, non la tua password abituale. Creane una nelle impostazioni dell’account del provider:

- iCloud: una password specifica per le app su account.apple.com.
- Yahoo: Sicurezza dell’account, Genera password per le app.
- Fastmail: Impostazioni, Privacy e sicurezza, Password per le app.
- Telenet: la tua normale password di posta Telenet.
- Zoho Mail con autenticazione a due fattori: una password specifica per le applicazioni nell’account Zoho, alla voce Sicurezza.
- Proton Mail: avvia Proton Mail Bridge sullo stesso computer e usa la password indicata da Bridge. Funziona solo se The Machine è sullo stesso computer. The Machine mostra l’impronta digitale del certificato di Bridge e si fida solo di quel certificato.

Per la maggior parte dei provider, le impostazioni del server vengono compilate automaticamente. Non trovi il tuo provider? Apri **Impostazioni del server** e inserisci i dati per le app di posta forniti dal provider: i server IMAP e SMTP, le porte e il tipo di sicurezza (SSL/TLS o STARTTLS). The Machine non si connette mai senza TLS.

Usi Gmail o la posta Microsoft, anche con un tuo dominio? Scegli **Gmail** o **Outlook**. Puoi accedere senza password. Anche se inserisci i server nelle impostazioni del server, la posta Microsoft viene gestita da lì: Microsoft non accetta più le password delle app di posta.

Hai inserito un indirizzo Microsoft 365? Il modulo lo rileva e al posto della password mostra **Accedi con Microsoft**. Si apre la schermata di accesso di Outlook. Se non lo rileva entro pochi secondi, resta disponibile il modulo della password.

## Quando smette di funzionare

- **Il server di posta ha rifiutato la password**: l’hai cambiata oppure la password per l’app è stata rimossa. Riconnetti l’account usando la nuova password.
- **Il server di posta ha rifiutato la password per l’invio**: non è stato inviato nulla. Riconnetti l’account. Se il problema persiste, controlla il server SMTP in **Impostazioni del server**. Fino ad allora, l’account può solo leggere le email.
- **Il server di posta non è raggiungibile**: la connessione viene riprovata automaticamente. Se continua a non funzionare, controlla il nome del server in **Impostazioni del server**.
- **Il certificato del server di posta è per** un altro nome: con l’hosting condiviso, spesso il server risponde con il proprio nome. Inserisci il nome indicato in **Impostazioni del server**. The Machine non ignora mai il controllo del certificato.

## Rimuovila

Apri **Connessioni**, seleziona l’account, poi **Dettagli** e **Disconnetti**. Smetterà di leggere le email e quelle già importate resteranno. Rimuovi anche la password per l’app dal tuo provider.
