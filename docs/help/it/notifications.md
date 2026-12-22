---
title: Notifiche
area: settings
summary: Cosa ricevi, dove e quando: solo ciò che non può aspettare ti avvisa, il resto arriva in un unico riepilogo mattutino.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 74dfa8bfec3d411e
---
Vuoi meno notifiche o notifiche diverse? In **Impostazioni**, **Notifiche**, scegli dove ricevere ciascun tipo:

- **Nuove attività**: solo quelle che non possono aspettare, per esempio un’attività in scadenza oggi o urgente.
- **Risultati e domande**: una risposta pronta da inviare, un’attività che richiede un accesso o una domanda di Fleet.
- **Promemoria**: attività posticipate e risposte che stai aspettando e che tornano disponibili.
- **Riepilogo del mattino**: un breve riepilogo della giornata. Vedi sotto.
- **Riepilogo della sera**: cosa hai fatto oggi e cosa resta da fare domani. Vedi sotto.

Per ogni tipo puoi attivare o disattivare **Telefono** (l’app per telefono o le notifiche nel browser del telefono), **Computer** (l’app per computer o le notifiche nel browser del computer), **Telegram** una volta configurato ed **Email** su una Machine ospitata o collegata a The Machine Network. Sono tutte attive, tranne i riepiloghi su Telegram. Le impostazioni iniziali di Telefono e Computer corrispondono alla precedente opzione **Push**.

Se non hai ancora un dispositivo, la colonna mostra **Ancora nessuno** e le relative opzioni restano in attesa finché non attivi le notifiche su un dispositivo. Sotto la tabella, ogni dispositivo è indicato come telefono o computer.

Nella stessa scheda trovi anche l’**Orario di lavoro**: giorni lavorativi, orari in cui possono arrivare le notifiche, orari in cui tornano le attività posticipate, orari dei riepiloghi e fuso orario. Vedi [Orario di lavoro](work-hours.md).

## Solo ciò che non può aspettare

Ricevi una notifica push, un avviso su Telegram o un’email solo per:

- un’attività in scadenza oggi o contrassegnata come urgente;
- una risposta che qualcuno sta aspettando, preparata e pronta da inviare;
- un’attività che richiede il tuo accesso;
- un’attività posticipata che torna disponibile all’ora scelta.

Tutto il resto arriva senza avvisi nella dashboard (e senza notifiche su Telegram) e aspetta il riepilogo del mattino. Nei giorni liberi, ricevi avvisi solo per ciò che è urgente o in scadenza oggi. Ricevi al massimo 8 notifiche push al giorno. Se non apri la dashboard per 3 giorni, ricevi solo il riepilogo del mattino, finché non torni.

## Quando arrivano le notifiche

Il sistema controlla se stai davvero usando la dashboard, non solo se è aperta:

- Se la stai usando (è in primo piano e hai fatto clic, digitato o scorrere la pagina negli ultimi 10 minuti), non ricevi avvisi. Su Telegram i messaggi arrivano senza notifiche. Aprire o ricaricare la dashboard, da solo, non conta.
- Se non ci sei (è in secondo piano, chiusa o inattiva da 10 minuti), la notifica push arriva un minuto dopo che te ne sei andato, a meno che tu non sia tornato e l’abbia vista. Arriva sul telefono, sul computer o su entrambi, in base alla riga di quel tipo.
- Se dopo 15 minuti non hai ricevuto nulla e la notifica non può aspettare, ricevi un’email, al massimo una all’ora. Le attività che hai visto o gestito non vengono incluse e ogni attività compare una sola volta, nello stato attuale. Nella maggior parte dei giorni, l’unica email che ricevi è il riepilogo del mattino.
- Una notifica risulta ricevuta se è apparsa sul telefono o nel browser, oppure se Telegram ha ricevuto il messaggio. Un telefono spento, offline o con le notifiche disattivate non conta. Nemmeno Telegram conta quando la dashboard è in uso. Se la notifica è apparsa solo sul computer, ciò che è urgente o in scadenza oggi viene comunque inviato via email: potresti non essere al computer.
- Se non hai l’app per telefono, le notifiche del browser o Telegram, ricevi un’email per tutti i casi descritti sopra.
- Se Telegram non è raggiungibile, la notifica push viene comunque inviata una volta e il sistema riprova a raggiungere Telegram automaticamente.
- Se un collega ti assegna un’attività e la tua Machine non può raggiungerti tramite telefono o Telegram, ricevi un’email con il titolo e un link dopo 15 minuti, se non l’hai ancora vista. Disattiva **Email** per **Risultati e domande** per non riceverla.
- Se la sessione di accesso alla tua IA termina, ricevi una notifica una volta durante l’orario di lavoro, sui canali scelti per **Risultati e domande**. La notifica push indica cosa viene messo in pausa. Se la tua Machine ha una pagina di configurazione o un link alla dashboard, l’email include il pulsante **Accedi di nuovo**. Se la data di scadenza della sessione di Claude è nota, l’email può arrivare fino a 3 giorni prima.
- Fuori dal tuo orario di lavoro non ricevi notifiche. L’informazione viene inclusa nel riepilogo del mattino.
- Una nuova attività di lavoro in un giorno libero aspetta l’orario del riepilogo del tuo prossimo giorno lavorativo. L’attività indica quando riceverai la notifica, per esempio Notifica lun 2 nov · 08:30.

Gli aggiornamenti sullo stato di avanzamento e le modifiche non generano notifiche. Se arriva un nuovo risultato per un’attività che non hai ancora visto, l’attività si aggiorna senza una nuova notifica. Se arrivano più notifiche insieme, ne ricevi una sola. L’icona dell’app mostra quante attività richiedono la tua attenzione.

## Pulsanti nelle notifiche

Ogni notifica include i pulsanti per il passaggio successivo. Nell’app per telefono:

- Nuova attività: **Fallo**, **Posticipa**, **Segna come fatto**.
- Bozza pronta: **Apri bozza**, **Posticipa**, **Segna come fatto**.
- Risultato pronto: **Apri**, **Segna come fatto**, **Posticipa**.
- Serve una risposta, c’è un blocco o devi accedere: **Rispondi**, **Apri** o **Accedi**, poi **Posticipa** e **Segna come fatto**.
- Promemoria: **Segna come fatto**, **Posticipa**, **Apri**.
- Qualcuno non ha ancora risposto: **Sollecita**, **Posticipa**, **Segna come fatto**. Su iPhone il primo pulsante è **Fallo**.
- Riepilogo del mattino: tocca la notifica per aprirlo.

Nel browser e su Telegram ne vengono mostrati due. Per le domande di Fleet, **Rispondi** resta sempre disponibile, insieme a **Rifiuta**.

Dalle notifiche non viene inviato, pagato o inoltrato nulla. Le bozze si aprono sempre prima, così puoi controllarle. **Apri bozza** mostra l’attività nell’elenco con la bozza completa. **Fallo** avvia il lavoro solo per una nuova attività, mentre **Sollecita** prepara solo una bozza.

Nell’app per telefono, per usare **Posticipa** e **Segna come fatto** devi prima sbloccare il telefono. Nel browser, i pulsanti aprono la dashboard, dove puoi completare l’azione. **Posticipa** fa tornare l’attività dopo due ore o, per un promemoria, la mattina seguente.

Le email includono link **Apri** (e **Posticipa** per ciò che è in attesa). Aprono solo la dashboard.

Toccando una notifica, oppure **Apri** in un’email o su Telegram, l’attività viene mostrata nell’elenco, evidenziata e nella vista in cui si trova in quel momento: **Appena fatto**, **Fatto**, **Torna più tardi** o un’altra vista. La chat non si apre mai. Se la pagina non si era ancora aggiornata, l’attività viene mostrata appena è disponibile.

## Il riepilogo del mattino

Arriva nei giorni lavorativi all’ora indicata in **Riepilogo del mattino**, a meno che non ci sia nulla da segnalare. Se quell’ora è precedente a **I posticipi arrivano alle**, aspetta fino a 5 minuti dopo, così include le attività che tornano disponibili quella mattina. **Anteprima** lo mostra senza inviarlo.

Se non riesce a raggiungerti, per esempio perché il computer non è ancora tornato online, riprova ogni 5 minuti per un massimo di 3 ore, sempre durante l’orario di lavoro. Il riepilogo della sera fa lo stesso.

Per impostazione predefinita, arriva come notifica push e via email, in un formato breve da leggere al volo:

- un saluto con le informazioni importanti della giornata, per esempio «Buongiorno Sam, ci sono 2 risposte pronte da inviare» oppure, per una sola attività, «Buongiorno Sam, pronta per la tua approvazione: Invia il modulo d’ordine». Sono considerate pronte solo le attività con una bozza o un risultato da approvare; non quelle che richiedono prima una tua risposta;
- le attività conteggiate nel saluto, ognuna con un link **Apri**, e quelle in scadenza oggi; altrimenti, al massimo tre cose da fare;
- fino a cinque attività che hai aggiunto tu e che sono in attesa di un tuo intervento, indipendentemente da quelle conteggiate nel saluto;
- quante altre attività possono aspettare e quanto tempo serve per gestirle al tuo ritmo, per esempio «Puoi aspettare con altre 12 attività, circa 5 min per smaltirle». Le attività in attesa di una tua risposta non vengono conteggiate in quel tempo. Un’attività in scadenza oggi ma posticipata a più tardi, o su cui la tua Machine sta ancora lavorando, viene conteggiata solo quando richiede il tuo intervento. Il numero corrisponde alle attività in attesa nel tuo elenco;
- una riga con le tue riunioni.

**Apri** mostra l’attività nell’elenco, evidenziata, anche se è stata completata o posticipata. Una promessa apre la relativa attività oppure, se non ne ha ancora una, la sua pagina.

La notifica push contiene lo stesso riepilogo, senza link. Tocca la notifica o il link in fondo all’email per rileggere il riepilogo in **Attività**.

## Il riepilogo della sera

Arriva una volta nei giorni lavorativi, all’ora impostata in **Orario di lavoro**, 15 minuti prima di **Fino alle** per impostazione predefinita, sui canali scelti nella relativa riga qui sopra. Arriva solo nei giorni in cui eri presente: hai usato la dashboard oppure hai scelto cosa fare con un’attività lì, su Telegram, in chat o a voce. Se non hai completato attività o partecipato a riunioni, non ricevi il riepilogo.

Inizia con un conteggio della giornata, per esempio «Buonasera Sam, oggi hai completato 4 attività», poi mostra una sezione **Lavoro** e una **Personale**. Le sezioni vuote non vengono mostrate. Gli avvisi sulla tua Machine non compaiono in nessuna delle due. Ciascuna sezione include:

- **Fatto oggi**: fino a tre attività completate da te o dalla tua Machine, poi «+12 altre» e le riunioni della giornata, per esempio «+3 riunioni: chiamata sui prezzi e altre 2»;
- **Aperto per domani** (o per il prossimo giorno lavorativo, se è venerdì): le prime riunioni e le attività in scadenza.

Il riepilogo termina con il numero di attività che richiedono ancora il tuo intervento. Tocca la notifica push o il link in fondo all’email per rileggerlo, con **Copia Lavoro** e **Copia Personale**. Per disattivarlo, spegni la relativa opzione.

## Privacy

Le notifiche push vengono inviate dalla tua Machine direttamente al dispositivo e sono criptate per quel dispositivo. Le email passano dal server di posta di The Machine e dal tuo provider email. Se [Attenzione](security-levels.md) nasconde il testo delle attività nelle notifiche, le email mostrano solo i conteggi. Disattiva **Email** per un tipo di notifica per escluderlo dalle email.

Attiva le notifiche push per un dispositivo in **Questo dispositivo** oppure consulta [Installa l’app](phone-app.md). L’[app per dispositivi mobili](mobile-app.md) invia una riga di testo semplice tramite Apple o Google, poi chiede alla tua Machine il titolo e il passaggio successivo.
