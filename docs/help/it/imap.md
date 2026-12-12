---
title: Altra email (IMAP)
area: connections
summary: Email di qualsiasi provider con IMAP, come iCloud, Yahoo, Fastmail, Telenet o un tuo dominio.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 94d50e5b6f908354
---
## Cosa legge

La posta in arrivo e la cartella Posta inviata: gli ultimi 7 giorni al momento della connessione, poi tutti i nuovi messaggi. La nuova posta arriva sulla tua Machine in pochi secondi se il provider lo supporta (quasi tutti lo fanno), altrimenti entro 5 minuti. Anche le email che invii vengono considerate, così impara come scrivi e cosa hai promesso. Le altre cartelle non vengono lette.

La tua casella di posta non viene modificata, a parte l’aggiunta di una copia dei messaggi inviati da The Machine nella cartella Posta inviata. Le email non vengono contrassegnate come lette.

## Cosa può fare

Invia email solo dopo che premi **Invia**, usando il server di posta del tuo provider (SMTP) e la stessa password. Una copia viene salvata nella cartella Posta inviata. Le risposte restano nella stessa conversazione e la tua firma è quella impostata in **Impostazioni**, oppure, se non c’è, quella che compare alla fine dei messaggi che invii.

Una reazione emoji di Gmail può comparire nella relativa email. IMAP non può inviare reazioni alle email.

## Connettila

1. Nella dashboard, apri **Connessioni**, poi **Email** e scegli **Altra email**.
2. Inserisci il tuo indirizzo email e la password.
3. Premi **Collega**.

Molti provider richiedono una password per le app di posta, non la tua password abituale. Creane una nelle impostazioni dell’account del provider:

- iCloud: una password specifica per le app su account.apple.com.
- Yahoo: Account security, Generate app password.
- Fastmail: Settings, Privacy and security, App passwords.
- Telenet: la tua normale password di posta Telenet.
- Zoho Mail con l’autenticazione a due fattori: una password specifica per le applicazioni nel tuo account Zoho, sezione Security.
- Proton Mail: avvia Proton Mail Bridge sullo stesso computer e usa la password mostrata da Bridge. Funziona solo se The Machine è sullo stesso computer. The Machine mostra l’impronta digitale del certificato di Bridge e si fida solo di quel certificato.

Le impostazioni del server sono già compilate per la maggior parte dei provider. Non trovi il tuo? Apri **Impostazioni del server** e inserisci i dati per le app di posta forniti dal tuo provider: i server IMAP e SMTP, le relative porte e il tipo di sicurezza (SSL/TLS o STARTTLS). The Machine non si connette mai senza TLS.

Usi Gmail o la posta Microsoft, anche con un tuo dominio? Scegli **Gmail** o **Outlook**. L’accesso avviene senza password. Se inserisci i server nelle **Impostazioni del server**, vengono usati anche per questi servizi: Microsoft non accetta più le password delle app di posta.

Hai inserito un indirizzo Microsoft 365? Il modulo lo riconosce e mostra **Accedi con Microsoft** al posto del campo della password. Si apre la schermata di accesso di Outlook. Se l’indirizzo non viene riconosciuto entro pochi secondi, il modulo della password resta disponibile.

## Quando smette di funzionare

- **Il server di posta ha rifiutato la password**: l’hai cambiata oppure la password per l’app è stata rimossa. Connetti di nuovo l’account usando la nuova password.
- **Il server di posta ha rifiutato la password per l’invio**: non è stato inviato nulla. Connetti di nuovo l’account; se il server continua a rifiutare la password, controlla il server SMTP nelle **Impostazioni del server**. Nel frattempo, l’account può solo leggere la posta.
- **Il server di posta non è raggiungibile**: l’app riprova automaticamente. Se il problema continua, controlla il nome del server nelle **Impostazioni del server**.
- **Il certificato del server di posta è valido per** un altro nome: spesso, nell’hosting condiviso, il server risponde con il proprio nome. Inserisci il nome mostrato nelle **Impostazioni del server**. The Machine non ignora mai il controllo del certificato.

## Rimuovila

Apri **Connessioni**, seleziona l’account, poi **Dettagli** e **Disconnetti**. Smette di leggere la posta, ma quella già importata resta. Rimuovi anche la password per l’app dal tuo provider.
