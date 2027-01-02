---
title: Notifiche
area: settings
summary: Cosa ti arriva, dove e quando: solo ciò che non può aspettare ti avvisa, il resto è nel riepilogo del mattino.
covers: settings:notify
code: machine/notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: f07255d7a30493de
---
Vuoi ricevere meno notifiche o notifiche diverse? In **Impostazioni**, **Notifiche**, scegli dove ricevere ogni tipo:

- **Nuove attività**: solo quelle che non possono aspettare, per esempio un’attività in scadenza oggi o urgente.
- **Risultati e domande**: una risposta pronta da inviare, una richiesta di accesso per un compito o una domanda di Fleet.
- **Promemoria**: attività posticipate e risposte che stai aspettando, quando tornano disponibili.
- **Riepilogo del mattino**: un breve riepilogo della giornata. Vedi sotto.
- **Riepilogo della sera**: cosa hai fatto oggi e cosa resta da fare domani. Vedi sotto.

Per ogni tipo puoi attivare le notifiche su **Telefono** (nell’app per telefono o nel browser del telefono), **Computer** (nell’app per computer o nel browser del computer), **Telegram** una volta configurato ed **Email** su una Machine ospitata o su una Machine nella The Machine Network. Sono tutte attive, tranne i riepiloghi su Telegram. Le impostazioni di Telefono e Computer seguono quelle del vecchio interruttore **Push**.

Se una colonna non ha ancora dispositivi, mostra **Ancora nessuno** e i relativi interruttori restano in attesa finché non attivi le notifiche su un dispositivo. Sotto la tabella, ogni dispositivo è indicato come telefono o computer.

Nella stessa scheda trovi anche l’**Orario di lavoro**: giorni lavorativi, orari in cui possono arrivare le notifiche, orari dei posticipi, orari dei riepiloghi e fuso orario. Vedi [Orario di lavoro](work-hours.md).

## Solo ciò che non può aspettare

Ricevi una notifica push, un avviso su Telegram o un’email solo per:

- un’attività in scadenza oggi o contrassegnata come urgente;
- una risposta che qualcuno sta aspettando, preparata e pronta da inviare;
- un compito per cui devi accedere;
- un posticipo che termina all’ora scelta.

Anche la prima attività in assoluto genera una notifica, una sola volta e senza suono, se al primo controllo la tua Machine non ha trovato nulla per te.

Tutto il resto compare senza avvisi nella dashboard (e senza notifiche su Telegram) e aspetta il riepilogo del mattino. Nei giorni di riposo ricevi un avviso solo per ciò che è urgente o in scadenza oggi. Puoi ricevere al massimo 8 notifiche push al giorno. Se non apri la dashboard per 3 giorni, ricevi solo il riepilogo del mattino finché non torni.

## Quando arrivano le notifiche

Il sistema controlla se stai usando davvero la dashboard, non solo se è aperta:

- Se la stai usando (è in primo piano e hai cliccato, digitato o scorso la pagina negli ultimi 10 minuti), non ricevi avvisi. Su Telegram il messaggio arriva senza notifica. Aprire o ricaricare la pagina, da solo, non conta.
- Se non ci sei (la dashboard è in secondo piano, chiusa o inattiva da 10 minuti), la notifica push arriva un minuto dopo che te ne sei andato, a meno che tu non sia tornato e l’abbia vista. Arriva sul telefono, sul computer o su entrambi, a seconda della riga del tipo di notifica.
- Se dopo 15 minuti non hai ricevuto nulla e la notifica non può aspettare, ricevi un’email, al massimo una all’ora. Le attività che hai visto o gestito non vengono incluse e ogni attività compare una sola volta, nello stato attuale. Nella maggior parte dei giorni, l’unica email è il riepilogo del mattino.
- Una notifica è considerata ricevuta se compare sul telefono o nel browser, oppure se Telegram riceve il messaggio. Un telefono spento, offline o con le notifiche disattivate non conta. Non conta neanche Telegram mentre stai usando la dashboard. Se l’avviso è comparso solo sul computer, ciò che è urgente o in scadenza oggi ti viene comunque inviato per email: potresti non esserci.
- Se non hai l’app per telefono, le notifiche del browser o Telegram, ricevi un’email per tutti i casi indicati sopra.
- Se Telegram non è raggiungibile, la notifica push viene comunque inviata una volta e Telegram viene riprovato automaticamente.
- Se un membro del team ti assegna un’attività e la tua Machine non può raggiungerti sul telefono o su Telegram, ricevi un’email con il titolo e un link dopo 15 minuti, se non l’hai ancora vista. Disattiva **Email** per **Risultati e domande** per non riceverla.
- Se termina l’accesso alla tua IA, ricevi un avviso durante l’orario di lavoro sui canali scelti per **Risultati e domande**. La notifica push indica cosa viene sospeso. Se la tua Machine ha una pagina di configurazione o un link alla dashboard, l’email include il pulsante **Accedi di nuovo**. Se è nota la data di scadenza del tuo accesso a Claude, l’unica email può arrivare fino a 3 giorni prima.
- Se una fonte si interrompe finché non accedi di nuovo, o se viene revocato il suo accesso, ricevi un avviso un’ora dopo sugli stessi canali, con l’indicazione di quando hanno smesso di arrivare nuovi contenuti. Dopo tre giorni, ricevi un promemoria. Vedi [Connessioni](connections.md).
- Una sequenza LinkedIn si interrompe automaticamente: ricevi una notifica che apre l’attività corrispondente e un promemoria tre giorni lavorativi dopo. Vedi [LinkedIn](linkedin.md).
- Altro che si interrompe da solo: connessioni LinkedIn o messaggi vecchi non letti da più di due giorni, una skill appresa che si disattiva da sola oppure un telefono o un Mac che riceveva messaggi e non ne riceve da tre giorni. Una notifica in un giorno lavorativo e un promemoria tre giorni lavorativi dopo.
- Una routine il cui ultimo giorno è passato compare su una riga nel riepilogo del mattino successivo.

Se le notifiche di un telefono si interrompono da sole, **Impostazioni**, **Notifiche** lo mantiene nell’elenco e indica da quando sono interrotte e come riattivarle.
- Fuori dall’orario di lavoro: nessuna notifica. Le trovi nel riepilogo del mattino.
- Una nuova attività di lavoro in un giorno di riposo aspetta l’ora del riepilogo del prossimo giorno lavorativo. L’attività indica quando ti verrà inviata, per esempio: Notifica lun 2 nov · 08:30.

Gli aggiornamenti sullo stato di avanzamento e le modifiche non generano notifiche. Se arriva un nuovo risultato per un’attività che non hai ancora visto, la notifica esistente si aggiorna senza crearne una nuova. Una serie di notifiche ravvicinate genera un solo avviso. L’icona dell’app mostra quante attività richiedono la tua attenzione.

## La Machine alza la mano

È in fase di prova e non è ancora disponibile per tutti. Quando il lavoro che hai richiesto è pronto o in attesa di una risposta, il robot sul computer alza la mano al posto della notifica, senza suonare. Accanto compare il risultato o la domanda. Lo fa anche per qualcosa che non hai richiesto, se non può aspettare.

Anche un’attività che hai richiesto e che può aspettare può far alzare la mano, ma solo durante il tuo orario di lavoro. Il lavoro che non ha portato a nulla resta una riga senza avvisi nel tuo elenco. Quello che apri in questo modo non ricompare nel riepilogo del mattino successivo, a meno che non sia in scadenza quel giorno.

**Mostrami** apre [Chat](main-chat.md), dove trovi la risposta e il passaggio successivo. **Più tardi** posticipa l’attività di due ore. Se non fai nulla, la mano si abbassa e l’attività resta nel tuo elenco.

Succede solo sul computer che stai usando, durante il tuo orario di lavoro, e mai mentre sei in una conversazione vocale o usi la dashboard. Se lo schermo è bloccato o a tutto schermo, mentre stai presentando o con l’app chiusa, si applica la modalità abituale. Lo stesso vale per un’attività il cui testo potrebbe non comparire nelle notifiche.

Al massimo tre al giorno; poi arrivano le notifiche abituali. Se ignori tre notifiche di fila, la Machine smette di alzare la mano per una settimana.

## Pulsanti delle notifiche

Ogni notifica ha pulsanti per il passaggio successivo. Nell’app per telefono:

- Nuova attività: **Fallo**, **Posticipa**, **Segna come completata**.
- Bozza pronta: **Apri bozza**, **Posticipa**, **Segna come completata**.
- Risultato pronto: **Apri**, **Segna come completata**, **Posticipa**.
- Serve una risposta, il compito è bloccato o devi accedere: **Rispondi**, **Apri** o **Accedi**, poi **Posticipa** e **Segna come completata**.
- Promemoria: **Segna come completata**, **Posticipa**, **Apri**.
- Qualcuno non ha ancora risposto: **Sollecita**, **Posticipa**, **Segna come completata**. Su iPhone, il primo pulsante è **Fallo**.
- Riepilogo del mattino: toccalo per aprirlo.

Nel browser e su Telegram ne compaiono due. Per le domande di Fleet restano sempre disponibili **Rispondi** e **Rifiuta**.

Le notifiche non inviano, pagano o inoltrano nulla. Una bozza si apre sempre prima dell’invio, così puoi controllarla. **Apri bozza** mostra l’attività nell’elenco con la bozza completa. **Fallo** avvia il lavoro solo per una nuova attività, mentre **Sollecita** prepara soltanto il testo del sollecito.

Nell’app per telefono, **Posticipa** e **Segna come completata** richiedono prima di sbloccare il dispositivo. Nel browser, i pulsanti aprono la dashboard, che esegue l’azione. **Posticipa** fa ricomparire l’attività dopo due ore o, per un promemoria, la mattina seguente.

Le email hanno link **Apri** (e **Posticipa** per le attività in attesa). Aprono solo la dashboard.

Toccando una notifica, oppure **Apri** in un’email o su Telegram, vedi l’attività evidenziata nel tuo elenco, ovunque si trovi: **Appena fatto**, **Fatto**, **Torna più tardi** o un’altra visualizzazione. Non apre mai la chat. Se la pagina non è ancora aggiornata, segue l’attività non appena lo è. Una notifica su qualcos’altro apre l’elemento corrispondente: una pagina pronta, una routine o una connessione a cui accedere di nuovo.

## Il riepilogo del mattino

Arriva nei giorni lavorativi all’ora impostata per **Riepilogo del mattino**, a meno che non ci sia nulla da segnalare. Se quell’ora è precedente a **I posticipi arrivano alle**, il riepilogo aspetta fino a 5 minuti dopo, così include le attività che tornano disponibili quella mattina. **Anteprima** mostra il riepilogo senza inviarlo.

Se non riesce a raggiungerti, per esempio perché il computer non è ancora tornato online, riprova ogni 5 minuti per un massimo di 3 ore, sempre durante l’orario di lavoro. Il riepilogo della sera si comporta allo stesso modo.

Per impostazione predefinita, ricevi una notifica push e un’email, brevi da leggere a colpo d’occhio:

- un saluto con le informazioni importanti della giornata, per esempio «Buongiorno Sam, ci sono 2 risposte pronte da inviare» oppure, se c’è una sola attività, «Buongiorno Sam, serve la tua approvazione: inviare il modulo d’ordine». Sono considerate pronte solo le attività con una bozza o un risultato da approvare. Un’attività che richiede prima una tua risposta non rientra nel conteggio;
- le attività conteggiate nel saluto, ciascuna con un link **Apri**, e quelle in scadenza oggi; se non ce ne sono, vengono mostrate al massimo tre cose da fare;
- fino a cinque attività che hai aggiunto tu e che aspettano una tua azione, indipendentemente da quelle conteggiate nel saluto;
- quante altre attività possono aspettare e quanto tempo ci vorrà al tuo ritmo, per esempio «Altre 12 attività possono aspettare, circa 5 min per completarle». Le attività in attesa di una tua risposta non vengono incluse nel tempo. Un’attività in scadenza oggi ma posticipata a più tardi, o su cui la Machine sta ancora lavorando, non viene conteggiata finché non aspetta una tua azione. Il totale corrisponde alle attività in attesa nel tuo elenco.
- le riunioni, riassunte in una riga.

**Apri** mostra l’attività evidenziata nel tuo elenco, anche se è completata o posticipata. Una promessa apre la relativa attività oppure, se non ce n’è ancora una, la sua pagina.

La notifica push riporta lo stesso riepilogo, senza link. Toccala, oppure tocca il link in fondo all’email, per rileggerlo in **Attività**. Su Telegram arriva con un saluto e una frase di chiusura. Tocca **Apri** sotto il messaggio per fare lo stesso.

### Un racconto

La funzione è in prova e non è ancora disponibile per tutti. Se attivi **Scrivilo come un racconto** in **Impostazioni**, **Notifiche**, sotto **Riepilogo del mattino**, il riepilogo che apri in **Attività** inizia con un breve racconto della giornata: una o due cose importanti e il motivo, cosa è cambiato dall’ultimo giorno lavorativo e cosa ti aspetta. Ogni elemento citato è un link.

Non vengono citati tutti gli elementi. Sotto trovi il solito elenco, mentre la notifica e l’email restano invariate.

**Lavoro** e **Personale** hanno ciascuno una sezione dedicata, composta solo dai propri elementi. Perciò **Copia Lavoro** non include mai elementi personali. Con il filtro **Lavoro** o **Personale** attivo, puoi vedere e copiare solo la sezione corrispondente.

**Ascolta** legge il testo ad alta voce usando la voce del dispositivo, senza inviare nulla. **Ferma** interrompe la lettura. Se il dispositivo non ha una voce per la tua lingua, il pulsante non compare.

La tua Machine verifica ogni frase rispetto alle attività e alle riunioni a cui si riferisce ed esclude quelle non attendibili. Se resta troppo poco o il racconto non è pronto in tempo, ricevi il riepilogo senza racconto. Succede lo stesso nei giorni con una sola cosa da segnalare e quando [Prudente](security-levels.md) o **Testo nelle notifiche** nasconde il testo delle attività.

## Il riepilogo della sera

Arriva una volta nei giorni lavorativi, all’ora indicata in **Orario di lavoro**. Per impostazione predefinita, arriva 15 minuti prima di **Fino alle**, con le modalità scelte nella relativa riga qui sopra. Lo ricevi solo nei giorni in cui eri presente: hai usato la dashboard o hai scelto come gestire un’attività lì, su Telegram, in chat o con la voce. Se non hai completato attività né partecipato a riunioni, non ricevi il riepilogo.

Inizia con un conteggio della giornata, per esempio «Buonasera Sam, oggi hai completato 4 attività», poi include una sezione **Lavoro** e una **Personale**. Le sezioni vuote non vengono mostrate. Gli avvisi sulla tua Machine non compaiono in nessuna delle due. Ognuna include:

- **Fatto oggi**: fino a tre attività completate da te o dalla tua Machine, poi «altre 12» e le riunioni della giornata, per esempio «altre 3 riunioni: chiamata sui prezzi e altre 2»;
- **Aperto per domani** (il prossimo giorno lavorativo, se è venerdì): le prime riunioni e le attività in scadenza.

Il riepilogo termina indicando quante attività richiedono ancora la tua attenzione. Tocca la notifica push o il link in fondo all’email per rileggerlo, con **Copia Lavoro** e **Copia Personale**. Per non riceverlo più, disattiva la relativa riga.

## Privacy

Le notifiche push vengono inviate direttamente dalla tua Machine al dispositivo, con crittografia. Le email passano dal server di posta di The Machine e dal tuo provider email. Quando [Massima riservatezza](security-levels.md) nasconde il testo delle attività nelle notifiche, le email mostrano solo i conteggi. Disattiva **Email** per un tipo di notifica per escluderlo dalle email.

Attiva le notifiche push per un dispositivo in **Questo dispositivo** oppure consulta [Installa l’app](phone-app.md). L’[app per dispositivi mobili](mobile-app.md) invia una riga di testo tramite Apple o Google, poi chiede alla tua Machine il titolo e il passaggio successivo.
