---
title: Notifiche
area: settings
summary: Cosa ti arriva, dove e quando: solo ciò che non può aspettare ti avvisa subito. Il resto è in un unico riepilogo del mattino.
covers: settings:notify
code: machine/notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 981a8611f5e02b17
---
Vuoi meno notifiche o notifiche diverse? In **Impostazioni**, **Notifiche**, scegli dove ricevere ogni tipo:

- **Nuove attività**: solo ciò che non può aspettare, per esempio qualcosa con scadenza oggi o urgente.
- **Risultati e domande**: una risposta pronta da inviare, un accesso necessario per un’attività o una domanda di Fleet.
- **Promemoria**: attività posticipate e risposte che stai aspettando, quando tornano.
- **Riepilogo del mattino**: un breve riepilogo della giornata. Vedi sotto.
- **Riepilogo della sera**: cosa hai fatto oggi e cosa è in sospeso per domani. Vedi sotto.

Per ogni tipo puoi attivare o disattivare **Telefono** (l’app per telefono o le notifiche nel browser del telefono), **Computer** (l’app per computer o le notifiche nel browser del computer), **Telegram** dopo averlo configurato e **Email** su una Machine ospitata o su una Machine nella The Machine Network. Sono tutte attive, tranne i riepiloghi su Telegram. Le impostazioni iniziali di Telefono e Computer corrispondono a quelle del vecchio interruttore **Push**.

Se non hai ancora un dispositivo per una colonna, vedi **Ancora nessuno**. I relativi interruttori resteranno in attesa finché non attivi le notifiche su un dispositivo. Sotto la tabella, ogni dispositivo è indicato come telefono o computer.

Nella stessa scheda trovi anche il tuo **Orario di lavoro**: i giorni lavorativi, gli orari in cui possono arrivare le notifiche, quando arrivano le attività posticipate, gli orari dei riepiloghi e il fuso orario. Vedi [Orario di lavoro](work-hours.md).

## Solo ciò che non può aspettare

Una notifica push, un avviso su Telegram o un’email arrivano solo per:

- un’attività con scadenza oggi o contrassegnata come urgente;
- una risposta che qualcuno sta aspettando, preparata e pronta da inviare;
- un’attività per cui devi accedere;
- un’attività posticipata che torna all’ora scelta.

Tutto il resto arriva senza avvisi nella dashboard (e senza notifiche su Telegram) e aspetta il riepilogo del mattino. Nei giorni di riposo, ricevi un avviso solo per ciò che è urgente o ha scadenza oggi. Al massimo 8 notifiche push al giorno. Dopo 3 giorni senza aprire la dashboard, ricevi solo il riepilogo del mattino, finché non torni.

## Quando ricevi una notifica

Il sistema controlla se stai davvero usando la dashboard, non solo se è aperta:

- Se la stai usando (è in primo piano e negli ultimi 10 minuti hai cliccato, digitato o scorso la pagina): non ricevi avvisi. Su Telegram i messaggi arrivano senza notifica. Aprire o ricaricare la pagina non basta.
- Se non ci sei (la dashboard è in background, chiusa o inattiva da 10 minuti): ricevi una notifica push un minuto dopo averla lasciata, a meno che tu non sia tornato e l’abbia vista. Arriva sul telefono, sul computer o su entrambi, in base alle impostazioni della riga per quel tipo.
- Se dopo 15 minuti non ti è arrivato nulla e non può aspettare, ricevi un’email, al massimo una all’ora. Gli elementi che hai già visto o gestito non vengono inclusi. Ogni attività compare una sola volta, con il suo stato attuale. Nella maggior parte dei giorni, l’unica email è il riepilogo del mattino.
- Un avviso è considerato arrivato se viene mostrato sul telefono o nel browser, oppure se Telegram riceve il messaggio. Un telefono spento, non connesso o con le notifiche disattivate non conta. Non conta nemmeno Telegram mentre usi la dashboard. Se l’avviso è stato mostrato solo sul computer, ciò che è urgente o ha scadenza oggi viene comunque inviato via email: potresti non essere al computer.
- Se non hai l’app per telefono, le notifiche del browser o Telegram, ricevi un’email per tutti i casi elencati sopra.
- Se Telegram non è raggiungibile, la notifica push viene comunque inviata una volta e Telegram viene contattato di nuovo automaticamente.
- Se un membro del team ti assegna un’attività e la tua Machine non ha un telefono o Telegram per avvisarti, ricevi un’email con il titolo e un link dopo 15 minuti, se non l’hai ancora vista. Disattiva **Email** per **Risultati e domande** per non riceverla.
- Se la sessione di accesso alla tua IA termina, durante l’orario di lavoro ricevi un avviso sui canali scelti per **Risultati e domande**. La notifica push indica cosa viene sospeso. Se la tua Machine ha una pagina di configurazione o un link alla dashboard, l’email include il pulsante **Accedi di nuovo**. Se è nota la data di scadenza della sessione di Claude, la relativa email può arrivare fino a 3 giorni prima.
- Fuori dal tuo orario di lavoro non ricevi nulla. L’informazione sarà nel riepilogo del mattino.
- Una nuova attività di lavoro in un giorno di riposo aspetta l’ora del riepilogo del tuo prossimo giorno lavorativo. L’attività indica quando ti verrà segnalata, per esempio: Notifica lun 2 nov · 08:30.

Gli aggiornamenti sullo stato e le modifiche non generano notifiche. Se arriva un nuovo risultato per un’attività che non hai ancora visto, l’attività si aggiorna senza una nuova notifica. Se arrivano più avvisi insieme, ne ricevi uno solo. L’icona dell’app mostra quante attività richiedono la tua attenzione.

## Pulsanti nelle notifiche

Ogni notifica include pulsanti per il passo successivo. Nell’app per telefono:

- Nuova attività: **Fallo**, **Posticipa**, **Segna come fatto**.
- Bozza pronta: **Apri bozza**, **Posticipa**, **Segna come fatto**.
- Risultato pronto: **Apri**, **Segna come fatto**, **Posticipa**.
- Serve una risposta, c’è un problema o devi accedere: **Rispondi**, **Apri** o **Accedi**, poi **Posticipa** e **Segna come fatto**.
- Promemoria: **Segna come fatto**, **Posticipa**, **Apri**.
- Qualcuno non ha ancora risposto: **Scrivi un sollecito**, **Posticipa**, **Segna come fatto**. Su iPhone, il primo pulsante è **Fallo**.
- Riepilogo del mattino: toccalo per aprirlo.

Nel browser e su Telegram vengono mostrati due pulsanti. Per le domande di Fleet restano disponibili **Rispondi una volta** e **Rifiuta**.

Dalle notifiche non viene inviato, pagato o inoltrato nulla. Una bozza si apre sempre prima, così puoi controllarla prima dell’invio. **Apri bozza** mostra l’attività nell’elenco con la bozza completa. **Fallo** avvia il lavoro solo per una nuova attività, mentre **Scrivi un sollecito** crea solo una bozza.

Nell’app per telefono, **Posticipa** e **Segna come fatto** ti chiedono prima di sbloccare il telefono. Nel browser, i pulsanti aprono la dashboard, dove puoi completare l’azione. **Posticipa** fa tornare l’attività dopo due ore, oppure la mattina dopo se si tratta di un promemoria.

Le email includono link **Apri** (e **Posticipa** per gli elementi in attesa). Aprono solo la dashboard.

Toccando una notifica o selezionando **Apri** in un’email o su Telegram, l’attività viene mostrata nell’elenco e messa in evidenza, ovunque si trovi: **Appena fatto**, **Fatto**, **Torna più tardi** o un’altra vista. La chat non si apre mai. Se la pagina non è ancora aggiornata, l’attività viene aperta appena lo è.

## Il riepilogo del mattino

Arriva nei giorni lavorativi all’ora impostata per **Riepilogo del mattino**, a meno che non ci sia nulla da segnalare. Se quell’ora è precedente a **I posticipi arrivano alle**, il riepilogo aspetta fino a 5 minuti dopo, così include le attività che tornano quella mattina. **Anteprima** lo mostra senza inviarlo.

Se non riesce a raggiungerti, per esempio perché il computer non è ancora online, ci riprova ogni 5 minuti per un massimo di 3 ore, sempre durante l’orario di lavoro. Anche il riepilogo della sera segue la stessa regola.

Per impostazione predefinita arriva come notifica push e via email, ed è abbastanza breve da leggere al volo:

- un saluto con le informazioni importanti della giornata, per esempio «Buongiorno Sam, ci sono 2 risposte pronte da inviare» oppure, per una sola attività, «Buongiorno Sam, attende la tua conferma: Invia il modulo d’ordine». Vengono contate come pronte solo le attività con una bozza o un risultato da approvare. Quelle che richiedono prima una tua risposta non contano;
- le attività conteggiate nel saluto, ciascuna con un link **Apri**, e quelle con scadenza oggi; altrimenti, al massimo tre cose da fare;
- fino a cinque attività che hai aggiunto tu e che aspettano un tuo intervento, indipendentemente da quelle conteggiate nel saluto;
- quante altre attività possono aspettare e quanto tempo ti servirà al tuo ritmo, per esempio «Altre 12 possono aspettare, ci vorranno circa 5 min». Le attività in attesa di una tua risposta non rientrano nel tempo. Un’attività con scadenza oggi ma posticipata a più tardi, o su cui la Machine sta ancora lavorando, non viene conteggiata finché non richiede il tuo intervento. Il numero corrisponde alle attività in attesa nel tuo elenco;
- i tuoi appuntamenti, in una sola riga.

**Apri** mostra l’attività nell’elenco e la mette in evidenza, anche se è stata completata o posticipata. Una promessa apre la relativa attività oppure, se non esiste ancora, la sua pagina.

La notifica push riporta le stesse informazioni, senza link. Tocca la notifica o il link in fondo all’email per rileggere il riepilogo in **Attività**.

## Il riepilogo della sera

Arriva una volta nei giorni lavorativi, all’ora indicata in **Orario di lavoro**. Per impostazione predefinita, arriva 15 minuti prima di **Fino alle**, nei modi selezionati nella relativa riga qui sopra. Lo ricevi solo nei giorni in cui eri presente: hai usato la dashboard o hai scelto cosa fare per un’attività lì, su Telegram, in chat o a voce. Se non hai completato attività né partecipato a riunioni, non ricevi il riepilogo.

Inizia con il riepilogo della giornata, per esempio «Buonasera Sam, oggi hai completato 4 attività», poi include una sezione **Lavoro** e una **Personale**. Le sezioni vuote non vengono mostrate. Gli avvisi sulla tua Machine non compaiono in nessuna delle due. Ogni sezione include:

- **Fatto oggi**: fino a tre attività completate da te o dalla tua Machine, poi «altre 12» e le riunioni della giornata, per esempio «altre 3 riunioni: chiamata sui prezzi e altre 2»;
- **Aperto per domani** (o per il prossimo giorno lavorativo, se è venerdì): le prime riunioni e le attività in scadenza.

Il riepilogo termina indicando quante attività richiedono ancora la tua attenzione. Tocca la notifica push o il link in fondo all’email per rileggerlo, con **Copia Lavoro** e **Copia Personale**. Per non riceverlo più, disattiva la relativa riga.

## Privacy

Le notifiche push vengono inviate dalla tua Machine direttamente al dispositivo, in forma crittografata. Le email passano dal server di posta di The Machine e dal tuo provider di posta. Quando [Prudente](security-levels.md) nasconde il testo delle attività nelle notifiche, le email mostrano solo i conteggi. Per non ricevere email per un tipo di notifica, disattiva **Email** per quel tipo.

Attiva le notifiche push per un dispositivo in **Questo dispositivo** oppure consulta [Installa l’app](phone-app.md). L’[app mobile](mobile-app.md) riceve una notifica con una riga di testo tramite Apple o Google, poi chiede alla tua Machine il titolo e il passo successivo.
