---
title: Notifiche
area: settings
summary: Cosa ti raggiunge, dove e quando: solo ciò che non può aspettare ti avvisa. Il resto arriva in un unico riepilogo mattutino.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 265fe75dbec57f0d
---
Vuoi meno notifiche o notifiche diverse? In **Impostazioni**, **Notifiche**, scegli dove ricevere ogni tipo:

- **Nuove attività**: solo ciò che non può aspettare, come un’attività in scadenza oggi o urgente.
- **Risultati e domande**: una risposta pronta da inviare, un accesso necessario per un’attività o una domanda di Fleet.
- **Promemoria**: attività posticipate e risposte che aspetti e che tornano a farsi sentire.
- **Riepilogo del mattino**: un breve riepilogo della giornata. Vedi sotto.
- **Riepilogo della sera**: cosa hai completato oggi e cosa resta aperto per domani. Vedi sotto.

Per ogni tipo puoi attivare o disattivare **Telefono** (l’app per telefono o le notifiche nel browser del telefono), **Computer** (l’app per computer o le notifiche nel browser del computer), **Telegram** dopo averlo configurato ed **Email** su una Machine ospitata o su una Machine nella The Machine Network. Sono tutte attive, tranne i riepiloghi su Telegram. Le opzioni Telefono e Computer riprendono lo stato del precedente interruttore **Push**.

Se per una colonna non hai ancora un dispositivo, appare **Ancora nessuno** e gli interruttori restano in attesa finché non attivi le notifiche per un dispositivo. Sotto la tabella, ogni dispositivo è indicato come telefono o computer.

Nella stessa scheda trovi anche il tuo **Orario di lavoro**: i giorni lavorativi, quando possono arrivare le notifiche, quando arrivano le attività posticipate, gli orari dei riepiloghi e il fuso orario. Vedi [Orario di lavoro](work-hours.md).

## Solo ciò che non può aspettare

Ricevi una notifica push, un avviso su Telegram o un’email solo per:

- un’attività in scadenza oggi o contrassegnata come urgente;
- una risposta che qualcuno aspetta, preparata e pronta da inviare;
- un’attività per cui devi accedere;
- un’attività posticipata che torna all’ora scelta.

Tutto il resto compare senza avvisi nella dashboard (e in silenzio su Telegram) e aspetta il riepilogo del mattino. Nei giorni liberi ti avvisiamo solo per ciò che è urgente o in scadenza oggi. Puoi ricevere al massimo 8 notifiche push al giorno. Se non apri la dashboard per 3 giorni, ricevi solo il riepilogo del mattino, finché non torni.

## Quando arrivano le notifiche

Il sistema controlla se stai usando davvero la dashboard, non solo se è aperta:

- Se la stai usando (è in primo piano e hai fatto clic, scritto o scorso la pagina negli ultimi 10 minuti), non ricevi avvisi. I messaggi su Telegram arrivano in silenzio. Aprire o ricaricare la dashboard, da solo, non conta.
- Se non ci sei (la dashboard è in background, chiusa o inattiva da 10 minuti), ricevi una notifica push un minuto dopo averla lasciata, a meno che tu non sia tornato e l’abbia vista. La ricevi sul telefono, sul computer o su entrambi, in base alla riga del tipo di notifica.
- Se dopo 15 minuti non hai ricevuto nulla e non può aspettare, ricevi un’email. Al massimo una ogni ora. Le cose che hai visto o gestito non vengono incluse e ogni attività compare una sola volta, nello stato attuale. Nella maggior parte dei giorni, l’unica email è il riepilogo del mattino.
- Per «ricevuta» si intende una notifica mostrata sul telefono o nel browser, oppure un messaggio accettato da Telegram. Un telefono spento, offline o con le notifiche disattivate non conta. Non conta nemmeno Telegram mentre usi la dashboard. Se la notifica è comparsa solo sul computer, ricevi comunque un’email per ciò che è urgente o in scadenza oggi: potresti non essere al computer.
- Se non hai l’app per telefono, le notifiche del browser o Telegram, ricevi un’email per tutto quanto indicato sopra.
- Se Telegram non è raggiungibile, la notifica push parte comunque, una sola volta. Il sistema riprova poi con Telegram.
- Se una persona del team ti assegna un’attività e la tua Machine non ha un telefono o Telegram per raggiungerti, dopo 15 minuti ricevi un’email con il titolo dell’attività e un link, se non l’hai ancora vista. Disattiva **Email** per **Risultati e domande** per non riceverla.
- Se la sessione di accesso alla tua IA termina, durante l’orario di lavoro ricevi un avviso sui canali scelti per **Risultati e domande**. La notifica push indica cosa viene messo in pausa. Se la tua Machine ha una pagina di configurazione o un link alla dashboard, l’email include il pulsante **Accedi di nuovo**. Se è nota la data di fine della sessione di accesso a Claude, l’email può arrivare fino a 3 giorni prima.
- Fuori dal tuo orario di lavoro non ricevi nulla. L’avviso compare nel riepilogo del mattino.
- Una nuova attività di lavoro in un giorno libero aspetta l’orario del riepilogo del prossimo giorno lavorativo. L’attività indica quando ti raggiungerà, per esempio: Notifica lun 2 nov · 08:30.

Gli aggiornamenti sullo stato di avanzamento e le modifiche non generano notifiche. Se arriva un nuovo risultato per un’attività che non hai ancora visto, l’attività si aggiorna senza una nuova notifica. Più notifiche ravvicinate generano un solo avviso. L’icona dell’app mostra quante attività richiedono la tua attenzione.

## Pulsanti delle notifiche

Ogni notifica ha pulsanti per il passaggio successivo. Nell’app per telefono:

- Nuova attività: **Fallo**, **Posticipa**, **Segna come fatto**.
- Bozza pronta: **Apri bozza**, **Posticipa**, **Segna come fatto**.
- Risultato pronto: **Apri**, **Segna come fatto**, **Posticipa**.
- Se serve una risposta, qualcosa è bloccato o devi accedere: **Rispondi**, **Apri** o **Accedi**, poi **Posticipa** e **Segna come fatto**.
- Promemoria: **Segna come fatto**, **Posticipa**, **Apri**.
- Riepilogo del mattino: tocca la notifica per aprirlo.

Nel browser e su Telegram ne compaiono due. Per le domande di Fleet puoi sempre scegliere **Rispondi** o **Rifiuta**.

Dalle notifiche non viene inviato, pagato o inoltrato nulla. Una bozza si apre sempre prima, così puoi controllarla prima dell’invio. **Apri bozza** mostra l’attività nell’elenco, con la bozza completa. **Fallo** avvia il lavoro solo per una nuova attività.

Nell’app per telefono, **Posticipa** e **Segna come fatto** richiedono prima lo sblocco. Nel browser si apre la dashboard, che esegue l’azione e mostra **Annulla**. **Posticipa** fa riapparire l’attività tra due ore, oppure la mattina dopo se si tratta di un promemoria.

Le email hanno link **Apri** (e **Posticipa** per le cose in attesa). Aprono solo la dashboard.

Tocca una notifica, oppure **Apri** in un’email o su Telegram, per visualizzare l’attività nell’elenco, evidenziata e nella sua posizione attuale: **Appena fatto**, **Fatto**, **Torna più tardi** o un’altra vista. La chat non si apre mai. Se la pagina non è ancora aggiornata, seguirà l’attività non appena lo sarà.

## Il riepilogo del mattino

Arriva nei giorni lavorativi all’ora impostata per **Riepilogo del mattino**, a meno che non ci sia nulla da segnalare. Se quell’ora è precedente a **I posticipi arrivano alle**, aspetta fino a 5 minuti dopo, così include le attività che tornano quella mattina. **Anteprima** lo mostra senza inviarlo. Per impostazione predefinita arriva come notifica push e via email, in un formato breve da leggere al volo:

- un saluto con ciò che conta oggi, per esempio «Buongiorno Sam, ci sono 2 risposte pronte da inviare» oppure, per una sola attività, «Buongiorno Sam, pronta per il tuo OK: inviare il modulo d’ordine». Contano come pronte solo le attività con una bozza o un risultato da approvare. Non conta un’attività per cui devi prima rispondere;
- le attività conteggiate nel saluto, ognuna con un link **Apri**, e le attività in scadenza oggi. Se non ce ne sono, al massimo tre cose da fare;
- fino a cinque attività che hai aggiunto tu e che aspettano un tuo intervento, indipendentemente da quelle conteggiate nel saluto;
- quante altre attività possono aspettare e quanto tempo richiedono al tuo ritmo, per esempio «Altre 12 possono aspettare, ci vogliono circa 5 min per completarle». Le attività in attesa di una tua risposta non rientrano nel tempo. Un’attività in scadenza oggi ma posticipata a più tardi, o su cui The Machine sta ancora lavorando, non viene conteggiata finché non aspetta un tuo intervento. Il totale corrisponde alle attività in attesa nel tuo elenco;
- i tuoi incontri, in una sola riga.

**Apri** mostra l’attività nell’elenco, evidenziata, anche se è stata completata o posticipata. Una promessa apre la sua attività o, se non ne ha ancora una, la sua pagina.

La notifica push riporta le stesse informazioni senza link. Tocca la notifica o il link alla fine dell’email per rileggere il riepilogo in **Attività**.

## Il riepilogo della sera

Arriva una volta nei giorni lavorativi, all’ora impostata in **Orario di lavoro**. Per impostazione predefinita, 15 minuti prima di **Fino alle**, usando i canali scelti nella relativa riga qui sopra. Arriva solo nei giorni in cui eri presente: hai usato la dashboard o hai fatto una scelta su un’attività, su Telegram, in chat o con la voce. Se non hai completato attività né tenuto incontri, non lo ricevi.

Si apre con il riepilogo della giornata, per esempio «Buonasera Sam, oggi hai completato 4 attività», seguito da una sezione **Lavoro** e una **Personale**. Le sezioni vuote non vengono mostrate. Gli avvisi sulla tua Machine non sono inclusi in nessuna delle due. Ogni sezione include:

- **Fatto oggi**: fino a tre attività completate da te o dalla tua Machine, poi «+12 altre» e gli incontri della giornata, per esempio «+3 incontri: chiamata sui prezzi e altri 2»;
- **Aperto per domani** (il prossimo giorno lavorativo, se è venerdì): i primi incontri e le attività in scadenza.

Il riepilogo termina indicando quante attività richiedono ancora la tua attenzione. Tocca la notifica push o il link alla fine dell’email per rileggerlo, con **Copia Lavoro** e **Copia Personale**. Per interromperlo, disattiva la relativa riga.

## Privacy

Le notifiche push vengono inviate dalla tua Machine direttamente al tuo dispositivo e criptate per quel dispositivo. Le email passano dal server di posta di The Machine e dal tuo provider di posta. Quando [Attenzione](security-levels.md) nasconde il testo delle attività nelle notifiche, le email mostrano solo i totali. Disattiva **Email** per un tipo di notifica per escluderlo dalle email.

Attiva le notifiche push per un dispositivo in **Questo dispositivo**, oppure consulta [Installa l’app](phone-app.md). L’[app per dispositivi mobili](mobile-app.md) invia una riga di testo semplice tramite Apple o Google, poi chiede alla tua Machine il titolo e il passaggio successivo.
