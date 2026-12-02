---
title: Notifiche
area: settings
summary: Cosa ti arriva, dove e quando: solo ciò che non può aspettare ti avvisa, il resto è nel riepilogo del mattino.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: fd48d09a53f28be6
---
Vuoi meno notifiche o notifiche diverse? In **Impostazioni**, **Notifiche**, scegli dove ricevere ogni tipo:

- **Nuove attività**: solo ciò che non può aspettare, per esempio un’attività in scadenza oggi o urgente.
- **Risultati e domande**: una risposta pronta da inviare, un’attività che richiede l’accesso o una domanda di Fleet.
- **Promemoria**: le attività posticipate e le risposte che stai aspettando, quando tornano.
- **Riepilogo del mattino**: un breve riepilogo della giornata. Vedi sotto.
- **Riepilogo della sera**: cosa hai fatto oggi e cosa è in programma per domani. Vedi sotto.

Per ogni tipo puoi attivare o disattivare **Telefono** (l’app per il telefono o le notifiche nel browser del telefono), **Computer** (l’app desktop o le notifiche nel browser del computer), **Telegram** una volta configurato ed **Email** su una Machine ospitata o su una Machine nella The Machine Network. Sono tutte attive, tranne i riepiloghi su Telegram. Le impostazioni iniziali di Telefono e Computer corrispondono a quelle della vecchia opzione **Push**.

Se una colonna non ha ancora dispositivi, mostra **Ancora nessuno** e le relative opzioni restano inattive finché non viene attivata una notifica per almeno un dispositivo. Sotto la tabella, ogni dispositivo è indicato come telefono o computer.

Nella stessa scheda trovi anche il tuo **Orario di lavoro**: i giorni lavorativi, quando possono arrivare le notifiche, quando tornano le attività posticipate, gli orari dei riepiloghi e il fuso orario. Vedi [Orario di lavoro](work-hours.md).

## Solo ciò che non può aspettare

Ricevi una notifica push, un avviso su Telegram o un’email solo per:

- un’attività in scadenza oggi o contrassegnata come urgente;
- una risposta che qualcuno sta aspettando, pronta da inviare;
- un’attività per cui devi accedere;
- un’attività posticipata che torna all’ora scelta.

Tutto il resto compare senza avvisi sulla dashboard (e senza suoni su Telegram) e aspetta il riepilogo del mattino. Nei giorni liberi ricevi un avviso solo per ciò che è urgente o in scadenza oggi. Al massimo 8 notifiche push al giorno. Se non apri la dashboard per 3 giorni, ricevi solo il riepilogo del mattino, finché non torni.

## Quando arrivano le notifiche

Il sistema controlla se stai usando davvero la dashboard, non solo se è aperta:

- Se la stai usando (è in primo piano e negli ultimi 10 minuti hai fatto clic, digitato o scorso la pagina), non ricevi avvisi. Su Telegram le notifiche arrivano senza suono. Aprire o ricaricare la dashboard, da solo, non conta.
- Se non ci sei (la dashboard è in background, chiusa o inattiva da 10 minuti), una notifica push arriva un minuto dopo che te ne sei andato, a meno che tu non sia tornato e l’abbia vista. Arriva sul telefono, sul computer o su entrambi, come indicato nella riga del tipo di notifica.
- Se dopo 15 minuti non hai ricevuto nulla e la notifica non può aspettare, ricevi un’email, al massimo una all’ora. Ciò che hai visto o gestito viene escluso e ogni attività compare una sola volta, nella versione più recente. Nella maggior parte dei giorni, il riepilogo del mattino è l’unica email.
- Una notifica si considera ricevuta quando compare sul telefono o nel browser, oppure quando Telegram accetta il messaggio. Un telefono spento, senza connessione o con le notifiche disattivate non conta. Telegram non conta quando stai usando la dashboard. Se la notifica compare solo sul computer, ciò che è urgente o in scadenza oggi viene comunque inviato per email: potresti non essere al computer.
- Se non hai l’app per il telefono, le notifiche del browser o Telegram, ricevi un’email per tutto quanto sopra.
- Se Telegram non è raggiungibile, la notifica push viene comunque inviata una volta e Telegram viene riprovato automaticamente.
- Se un compagno di squadra ti assegna un’attività e la tua Machine non può raggiungerti né sul telefono né su Telegram, ricevi un’email con il titolo e un link dopo 15 minuti, se non l’hai ancora vista. Disattiva **Email** per **Risultati e domande** per non riceverla.
- Se l’accesso a Claude scade entro 3 giorni o è già scaduto, ricevi un’email con **Accedi di nuovo**, una volta per ogni accesso. Disattiva **Email** per **Risultati e domande** per non riceverla.
- Fuori dall’orario di lavoro non ricevi nulla. L’avviso compare nel riepilogo del mattino.
- Una nuova attività di lavoro in un giorno libero aspetta l’orario del riepilogo del tuo prossimo giorno lavorativo. L’attività indica quando ti verrà inviata, per esempio: «Notifica lun 2 nov · 08:30».

Gli aggiornamenti sui progressi e le modifiche non generano notifiche. Se arriva un nuovo risultato per un’attività che non hai ancora visto, l’attività si aggiorna senza una nuova notifica. Se arrivano più notifiche in rapida successione, ne ricevi una sola. L’icona dell’app mostra quante attività richiedono la tua attenzione.

## Pulsanti nelle notifiche

Ogni notifica ha pulsanti per il passaggio successivo. Nell’app per il telefono:

- Nuova attività: **Fallo**, **Posticipa**, **Segna come fatto**.
- Bozza pronta: **Apri bozza**, **Posticipa**, **Segna come fatto**.
- Risultato pronto: **Apri**, **Segna come fatto**, **Posticipa**.
- Serve una risposta, c’è un problema o devi accedere: **Rispondi**, **Apri** o **Accedi**, poi **Posticipa** e **Segna come fatto**.
- Promemoria: **Segna come fatto**, **Posticipa**, **Apri**.
- Riepilogo del mattino: toccalo per aprirlo.

Il browser e Telegram ne mostrano due. Per le domande di Fleet trovi anche **Rispondi** e **Rifiuta**.

Non si invia, paga o inoltra nulla da una notifica. Una bozza si apre sempre prima, così puoi vederla prima che venga inviata. **Apri bozza** mostra l’attività nella tua lista con la bozza completa. **Fallo** avvia il lavoro solo per una nuova attività.

Nell’app per il telefono, **Posticipa** e **Segna come fatto** ti chiedono prima di sbloccare il telefono. Nel browser aprono la dashboard, dove l’azione viene eseguita e puoi annullarla. **Posticipa** fa tornare l’attività tra due ore o, per un promemoria, domani mattina.

Le email hanno link **Apri** e, per ciò che stai aspettando, anche **Posticipa**. Aprono solo la dashboard.

Toccando una notifica, oppure **Apri** in un’email o su Telegram, vedrai l’attività evidenziata nella tua lista, ovunque si trovi in quel momento: **Appena fatto**, **Fatto**, **Torna più tardi** o un’altra vista. La chat non si apre mai. Se la pagina non era ancora aggiornata, seguirà l’attività non appena lo sarà.

## Il riepilogo del mattino

Arriva nei giorni lavorativi all’ora del **Riepilogo del mattino**, a meno che non ci sia nulla da segnalare. Se quell’ora è precedente a **I posticipi arrivano alle**, aspetta fino a 5 minuti dopo, così include le attività che tornano quella mattina. **Anteprima** lo mostra senza inviarlo. Per impostazione predefinita, arriva come notifica push e via email. È breve e si legge in un attimo:

- un saluto con le informazioni importanti della giornata, per esempio «Buongiorno Sam, 2 risposte sono pronte da inviare» oppure, per una sola attività, «Buongiorno Sam, serve la tua approvazione: invia il modulo d’ordine». Sono considerate pronte solo le attività con una bozza o un risultato da approvare; non quelle che prima richiedono una tua risposta;
- le attività conteggiate nel saluto, ciascuna con un link **Apri**, e quelle in scadenza oggi; se non ce ne sono, al massimo tre cose da fare;
- fino a cinque attività che hai aggiunto tu e che aspettano un tuo intervento, indipendentemente da quelle conteggiate nel saluto;
- quante altre attività possono aspettare e quanto tempo ci vorrà al tuo ritmo, per esempio «12 altre possono aspettare, ci vorranno circa 5 min». Le attività in attesa di una tua risposta non rientrano in questo tempo. Un’attività in scadenza oggi ma posticipata a più tardi, o su cui The Machine sta ancora lavorando, non viene conteggiata finché non richiede il tuo intervento. Il conteggio corrisponde alle attività in attesa nella tua lista;
- le riunioni, in una sola riga.

**Apri** mostra l’attività evidenziata nella tua lista, anche se è stata completata o posticipata. Una promessa apre la sua attività o, se non ne ha ancora una, la sua pagina.

La notifica push riporta le stesse informazioni, senza link. Tocca la notifica o il link in fondo all’email per rileggere il riepilogo in **Attività**.

## Il riepilogo della sera

Arriva una volta nei giorni lavorativi, all’ora impostata in **Orario di lavoro**, 15 minuti prima di **Fino alle** per impostazione predefinita, e con i metodi scelti nella relativa riga qui sopra. Arriva solo nei giorni in cui eri presente: hai usato la dashboard o hai scelto cosa fare per un’attività sulla dashboard, su Telegram, in chat o con la voce. Se non hai completato attività né partecipato a riunioni, non ne ricevi uno.

Inizia con un conteggio della giornata, per esempio «Buonasera Sam, oggi hai completato 4 attività», poi una sezione **Lavoro** e una **Personale**. Le sezioni vuote non compaiono. Gli avvisi sulla tua Machine non sono inclusi in nessuna delle due. Ogni sezione contiene:

- **Fatto oggi**: fino a tre attività completate da te o dalla tua Machine, poi «+12 altre» e le riunioni della giornata, per esempio «+3 riunioni: chiamata sui prezzi e altre 2»;
- **Aperto per domani** (o per il prossimo giorno lavorativo, se è venerdì): le prime riunioni e le attività in scadenza.

Il riepilogo termina con il numero di attività che richiedono ancora la tua attenzione. Tocca la notifica push o il link in fondo all’email per rileggerlo, con **Copia Lavoro** e **Copia Personale**. Per interromperlo, disattiva la relativa riga.

## Privacy

Le notifiche push vengono inviate direttamente dalla tua Machine al tuo dispositivo, con crittografia. Le email passano dal server di posta di The Machine e dal tuo provider di posta. Quando [Prudente](security-levels.md) nasconde il testo delle attività nelle notifiche, le email mostrano solo i conteggi. Disattiva **Email** per un tipo di notifica per escluderlo dalle email.

Attiva le notifiche push per un dispositivo in **Questo dispositivo** oppure consulta [Installa l’app](phone-app.md). L’[app mobile](mobile-app.md) invia una riga senza dettagli tramite Apple o Google, poi chiede alla tua Machine il titolo e il passaggio successivo.
