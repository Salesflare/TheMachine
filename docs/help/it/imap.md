---
title: Altra email (IMAP)
area: connections
summary: Email di qualsiasi provider con IMAP, come iCloud, Yahoo, Fastmail, Telenet o il tuo dominio.
covers: connector:imap
code: machine/sources/imap_mail.py, machine/sending/smtp_mail.py, machine/sources/imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 317aed59bd1697b4
---
## Cosa legge

La posta in arrivo e la cartella Posta inviata: gli ultimi 7 giorni quando colleghi l’account, poi tutte le nuove email. Le nuove email arrivano sulla tua Machine entro pochi secondi se il provider lo supporta (quasi tutti lo fanno), altrimenti entro 5 minuti. Vengono conteggiate anche le email che invii, così impara come scrivi e quali promesse hai fatto. Le altre cartelle non vengono lette.

Nella tua casella di posta non viene modificato nulla, a parte una copia di ciò che invia The Machine nella cartella Posta inviata. Le email non vengono contrassegnate come lette.

Conserva anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle email, come conoscenza, mai come attività. Vedi [File nelle tue email](gmail.md#files-in-your-email).

## Cosa può fare

Invia email solo con la tua approvazione, tramite il server di posta del tuo provider (SMTP) e usando la stessa password. Ne salva una copia nella cartella Posta inviata. Le risposte restano nella stessa conversazione e la firma è quella nelle **Impostazioni**, oppure, se non c’è, quella che trovi alla fine delle email che hai inviato.

Una reazione emoji di Gmail può comparire sulla relativa email. IMAP non può inviare reazioni alle email.

## Collegalo

1. Nella dashboard, apri **Connessioni**, poi **Email** e scegli **Altra email**.
2. Inserisci il tuo indirizzo email e la password.
3. Premi **Collega**.

Molti provider richiedono una password per le app di posta, diversa dalla password che usi normalmente. Creane una nelle impostazioni dell’account del provider:

- iCloud: crea una password specifica per le app su account.apple.com.
- Yahoo: Sicurezza dell’account, Genera password per le app.
- Fastmail: Impostazioni, Privacy e sicurezza, Password per le app.
- Telenet: usa la normale password di posta Telenet.
- Zoho Mail con autenticazione a due fattori: crea una password specifica per le app nel tuo account Zoho, alla voce Sicurezza.
- Proton Mail: avvia Proton Mail Bridge sullo stesso computer e usa la password mostrata da Bridge. Funziona solo se usi The Machine sullo stesso computer. The Machine mostra l’impronta digitale del certificato di Bridge e si fida solo di quel certificato.

Le impostazioni del server vengono compilate automaticamente per la maggior parte dei provider. Non trovi il tuo? Apri **Impostazioni del server** e inserisci i dati che il provider indica per le app di posta: i server IMAP e SMTP, le porte e il tipo di sicurezza (SSL/TLS o STARTTLS). The Machine si connette solo tramite TLS.

Usi Gmail o la posta Microsoft, anche con il tuo dominio? Scegli **Gmail** o **Outlook**. Puoi accedere senza password. Anche se inserisci i loro server in Impostazioni del server, arrivi a questo accesso: Microsoft non accetta più password dalle app di posta.

Hai inserito un indirizzo Microsoft 365? Il modulo te lo segnala e al posto della password mostra **Accedi con Microsoft**. Si apre la schermata di accesso di Outlook. Se l’indirizzo non viene riconosciuto entro pochi secondi, il modulo della password resta disponibile.

## Se smette di funzionare

- **Il server di posta ha rifiutato la password**: l’hai cambiata oppure la password per l’app è stata rimossa. Collega di nuovo l’account con la nuova password.
- **Il server di posta ha rifiutato la password per l’invio**: non è stata inviata nessuna email. Collega di nuovo l’account; se il rifiuto continua, controlla il server SMTP in Impostazioni del server. Nel frattempo, l’account può solo leggere le email.
- Se un invio non va a buon fine, viene indicato un indirizzo: il server di posta lo ha rifiutato, quindi non è stata inviata nessuna email a nessuno. Correggi o rimuovi quell’indirizzo, poi invia di nuovo.
- **Il server di posta non accetta email in questo momento**: ha provato per un’ora e non è stata inviata nessuna email. Tocca **Invia di nuovo** più tardi.
- **Il server di posta non è raggiungibile**: riproverà automaticamente. Se il problema continua, controlla il nome del server in Impostazioni del server.
- **Il certificato del server di posta è per** un altro nome: con l’hosting condiviso capita spesso che il server risponda con il proprio nome. Inserisci il nome mostrato in Impostazioni del server. The Machine controlla sempre il certificato.

## Rimuovilo

Apri **Connessioni**, seleziona l’account, tocca **Dettagli**, poi **Disconnetti**. L’account smette di leggere le email, ma quelle già importate restano. Rimuovi anche la password per l’app dal tuo provider.
