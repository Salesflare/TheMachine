---
title: Altra email (IMAP)
area: connections
summary: La posta di qualsiasi provider che supporta IMAP, come iCloud, Yahoo, Fastmail, Telenet o il tuo dominio.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 6236ae213c0f5607
---
## Cosa legge

La posta in arrivo e la cartella Inviati: gli ultimi 7 giorni al momento della connessione, poi tutti i nuovi messaggi. I nuovi messaggi arrivano sulla tua Machine in pochi secondi se il provider lo supporta, come fa la maggior parte, altrimenti entro 5 minuti. Vengono conteggiati anche i messaggi che invii, così impara come scrivi e cosa hai promesso. Le altre cartelle non vengono lette.

La tua casella di posta non viene modificata, a parte l’aggiunta di una copia dei messaggi inviati da The Machine nella cartella Inviati. I messaggi non vengono contrassegnati come letti.

Conserva anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle email, come conoscenza, mai come attività. Vedi [File nelle email](gmail.md#files-in-your-email).

## Cosa può fare

Invia email solo con la tua approvazione, tramite il server di posta del tuo provider (SMTP) e con la stessa password. Una copia viene salvata nella cartella Inviati. Le risposte restano nella stessa conversazione e la firma è quella delle Impostazioni, oppure quella in fondo ai messaggi che invii.

Una reazione emoji di Gmail può comparire sulla relativa email. IMAP non può inviare reazioni alle email.

## Collegalo

1. Nella dashboard, apri **Connessioni**, poi **Email** e scegli **Altra email**.
2. Inserisci il tuo indirizzo email e la password.
3. Premi **Collega**.

Molti provider richiedono una password per le app di posta, non la password che usi normalmente. Creala nelle impostazioni dell’account del provider:

- iCloud: una password specifica per le app su account.apple.com.
- Yahoo: Sicurezza dell’account, Genera password per le app.
- Fastmail: Impostazioni, Privacy e sicurezza, Password per le app.
- Telenet: la tua normale password per la posta Telenet.
- Zoho Mail con l’autenticazione a due fattori: una password specifica per le applicazioni nelle impostazioni di sicurezza del tuo account Zoho.
- Proton Mail: avvia Proton Mail Bridge sullo stesso computer e usa la password mostrata da Bridge. Funziona solo con The Machine sullo stesso computer. The Machine mostra l’impronta digitale del certificato di Bridge e considera attendibile solo quello.

Le impostazioni del server sono già compilate per la maggior parte dei provider. Non trovi il tuo? Apri **Impostazioni del server** e inserisci i dati che il provider fornisce per le app di posta: i server IMAP e SMTP, le porte e il tipo di sicurezza (SSL/TLS o STARTTLS). The Machine non si connette mai senza TLS.

Usi Gmail o la posta Microsoft, anche con un tuo dominio? Scegli **Gmail** o **Outlook**. Puoi accedere senza password. Anche i server che inserisci in Impostazioni del server appartengono a questi servizi: Microsoft non accetta più le password dalle app di posta.

Hai inserito un indirizzo Microsoft 365? Il modulo te lo segnala e al posto del campo della password mostra **Accedi con Microsoft**. Si apre la schermata di accesso di Outlook. Se non viene rilevato entro pochi secondi, il modulo della password resta disponibile.

## Se smette di funzionare

- **Il server di posta ha rifiutato la password**: l’hai cambiata oppure la password per l’app è stata rimossa. Ricollega l’account con la nuova password.
- **Il server di posta ha rifiutato la password per l’invio**: non è stato inviato nulla. Ricollega l’account. Se il rifiuto continua, controlla il server SMTP nelle Impostazioni del server. Nel frattempo, la posta viene solo letta.
- Se un invio non riesce e viene indicato un indirizzo, il server di posta l’ha rifiutato e non è stato inviato nulla a nessuno. Correggi o rimuovi l’indirizzo, poi invia di nuovo.
- **Il server di posta non accetta il messaggio in questo momento**: ha provato per un’ora, ma non è stato inviato nulla. Tocca **Invia di nuovo** più tardi.
- **Il server di posta non è raggiungibile**: riprova automaticamente. Se il problema continua, controlla il nome del server nelle Impostazioni del server.
- **Il certificato del server di posta è intestato a** un altro nome: con l’hosting condiviso, spesso il server risponde con il proprio nome. Inserisci il nome indicato nelle Impostazioni del server. The Machine non ignora mai il controllo del certificato.

## Rimuovilo

Apri **Connessioni**, seleziona l’account, poi **Dettagli** e **Disconnetti**. La tua Machine smette di leggere la posta e i messaggi già importati restano. Rimuovi anche la password per l’app dal tuo provider.
