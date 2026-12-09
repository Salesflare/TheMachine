---
title: Altra email (IMAP)
area: connections
summary: La posta di qualsiasi provider con IMAP, come iCloud, Yahoo, Fastmail, Telenet o il tuo dominio.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: c79df568c98adee5
---
## Cosa legge

La posta in arrivo e la cartella Inviati: gli ultimi 7 giorni al momento della connessione, poi tutti i nuovi messaggi. La nuova posta arriva sulla tua Machine in pochi secondi se il provider lo supporta, come fanno quasi tutti. Altrimenti arriva entro 5 minuti. Vengono considerate anche le email che invii, così la tua Machine impara come scrivi e cosa hai promesso. Le altre cartelle non vengono lette.

Nella tua casella di posta non cambia nulla, a parte una copia dei messaggi inviati dalla tua Machine nella cartella Inviati. Le email non vengono contrassegnate come lette.

## Cosa può fare

Invia email solo dopo che premi **Invia**, attraverso il server di posta del tuo provider (SMTP) e usando la stessa password. Una copia viene salvata nella cartella Inviati. Le risposte mantengono la conversazione originale e la firma è quella impostata in Impostazioni, oppure quella che compare alla fine delle email inviate.

## Collega la tua email

1. Nella dashboard, apri **Connessioni**, poi **Email** e scegli **Altra email**.
2. Inserisci il tuo indirizzo email e la password.
3. Premi **Collega**.

Molti provider richiedono una password per le app di posta, diversa da quella che usi normalmente. Creala nelle impostazioni dell’account del tuo provider:

- iCloud: una password specifica per le app su account.apple.com.
- Yahoo: Sicurezza dell’account, Genera password per le app.
- Fastmail: Impostazioni, Privacy e sicurezza, Password per le app.
- Telenet: la tua normale password di posta Telenet.
- Zoho Mail con l’autenticazione a due fattori: una password specifica per le app nelle impostazioni di sicurezza del tuo account Zoho.
- Proton Mail: avvia Proton Mail Bridge sullo stesso computer e usa la password mostrata da Bridge. Funziona solo se usi The Machine sullo stesso computer. The Machine mostra l’impronta digitale del certificato di Bridge e si fida solo di quel certificato.

Per la maggior parte dei provider, le impostazioni del server vengono compilate automaticamente. Non trovi il tuo provider? Apri **Impostazioni del server** e inserisci i dati forniti dal provider per le app di posta: i server IMAP e SMTP, le porte e il tipo di sicurezza (SSL/TLS o STARTTLS). The Machine non si connette mai senza TLS.

Usi Gmail o la posta Microsoft, anche con il tuo dominio? Scegli **Gmail** o **Outlook**. L’accesso avviene senza password. Anche i server inseriti in Impostazioni del server portano a queste opzioni: Microsoft non accetta più password dalle app di posta.

Hai inserito un indirizzo Microsoft 365? Il modulo lo riconosce e mostra **Accedi con Microsoft** al posto del campo password. Si apre la schermata di accesso di Outlook. Se l’indirizzo non viene riconosciuto entro pochi secondi, il modulo della password resta disponibile.

## Se smette di funzionare

- **Il server di posta ha rifiutato la password**: l’hai cambiata oppure la password per l’app è stata rimossa. Collega di nuovo l’account con la nuova password.
- **Il server di posta ha rifiutato la password per l’invio**: non è stata inviata nessuna email. Collega di nuovo l’account. Se il rifiuto continua, controlla il server SMTP in Impostazioni del server. Nel frattempo, la tua Machine può solo leggere la posta.
- **Il server di posta non è raggiungibile**: la tua Machine riprova automaticamente. Se il problema continua, controlla il nome del server in Impostazioni del server.
- **Il certificato del server di posta è intestato a** un altro nome: con l’hosting condiviso capita spesso che il server risponda con il proprio nome. Inserisci il nome mostrato in Impostazioni del server. The Machine non ignora mai il controllo del certificato.

## Rimuovi l’account

Apri **Connessioni**, seleziona l’account, poi **Dettagli** e **Disconnetti**. La tua Machine smette di leggere la posta, ma conserva quella già importata. Rimuovi anche la password per l’app dal tuo provider.
