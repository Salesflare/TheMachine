---
title: Altra email (IMAP)
area: connections
summary: Email di qualsiasi provider con IMAP, come iCloud, Yahoo, Fastmail, Telenet o il tuo dominio.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: f1b7e47f23568b5a
---
## Cosa legge

La posta in arrivo e la cartella Posta inviata: gli ultimi 7 giorni al momento della connessione, poi tutti i nuovi messaggi. I nuovi messaggi arrivano sulla tua Machine in pochi secondi se il provider supporta questa funzione (la maggior parte lo fa), altrimenti entro 5 minuti. Conta anche la posta che invii, così impara come scrivi e cosa hai promesso. Le altre cartelle non vengono lette.

La tua casella di posta non viene modificata, a parte la copia dei messaggi che invia The Machine nella cartella Posta inviata. I messaggi non vengono contrassegnati come letti.

Vengono conservati anche i testi dei file PDF, Word, Excel e PowerPoint allegati alle email, come conoscenza e mai come attività. Scopri di più in [File nelle email](gmail.md#files-in-your-email).

## Cosa può fare

Invia email solo dopo che premi **Invia**, tramite il server di posta del tuo provider (SMTP) e con la stessa password. Una copia viene salvata nella cartella Posta inviata. Le risposte restano nella stessa conversazione e la firma è quella in **Impostazioni**, oppure quella che compare alla fine delle email che hai inviato.

Sulle email può comparire una reazione emoji di Gmail. IMAP non può inviare reazioni alle email.

## Collega l’account

1. Nella dashboard, apri **Connessioni**, poi **Email** e scegli **Altra email**.
2. Inserisci il tuo indirizzo email e la password.
3. Premi **Collega**.

Molti provider richiedono una password per le app di posta, diversa dalla password che usi di solito. Creala nelle impostazioni del tuo account presso il provider:

- iCloud: una password specifica per le app su account.apple.com.
- Yahoo: Account security, Generate app password.
- Fastmail: Settings, Privacy and security, App passwords.
- Telenet: la tua normale password per la posta Telenet.
- Zoho Mail con l’autenticazione a due fattori: una password specifica per le applicazioni nel tuo account Zoho, alla voce Security.
- Proton Mail: avvia Proton Mail Bridge sullo stesso computer e usa la password mostrata da Bridge. Funziona solo se The Machine è sullo stesso computer. The Machine mostra l’impronta digitale del certificato di Bridge e si fida solo di quel certificato.

Per la maggior parte dei provider, le impostazioni del server vengono compilate automaticamente. Non trovi il tuo provider? Apri **Impostazioni del server** e inserisci i dati forniti dal provider per le app di posta: i server IMAP e SMTP, le porte e il tipo di sicurezza (SSL/TLS o STARTTLS). The Machine non si connette mai senza TLS.

Usi Gmail o la posta Microsoft, anche con il tuo dominio? Scegli **Gmail** o **Outlook**. L’accesso avviene senza password. Anche se inserisci i server in **Impostazioni del server**, verrai reindirizzato a questa procedura: Microsoft non accetta più le password dalle app di posta.

Hai inserito un indirizzo Microsoft 365? Il modulo te lo segnala e al posto della password mostra **Accedi con Microsoft**. Si apre la schermata di accesso di Outlook. Se non viene riconosciuto entro pochi secondi, resta disponibile il modulo della password.

## Quando smette di funzionare

- **Il server di posta ha rifiutato la password**: la password è stata modificata o la password per l’app è stata rimossa. Ricollega l’account con la nuova password.
- **Il server di posta ha rifiutato la password** per l’invio: non è stato inviato nulla. Ricollega l’account; se il problema persiste, controlla il server SMTP in **Impostazioni del server**. Nel frattempo, l’account può solo leggere la posta.
- **Il server di posta non è raggiungibile**: il tentativo viene ripetuto automaticamente. Se il problema persiste, controlla il nome del server in **Impostazioni del server**.
- **Il certificato del server di posta è per** un altro nome: con l’hosting condiviso, spesso il server risponde con il proprio nome. Inserisci il nome indicato in **Impostazioni del server**. The Machine non ignora mai il controllo del certificato.

## Rimuovi l’account

Apri **Connessioni**, seleziona l’account, tocca **Dettagli** e poi **Disconnetti**. L’account smette di leggere la posta e i messaggi già importati restano. Rimuovi anche la password per l’app dal tuo provider.
