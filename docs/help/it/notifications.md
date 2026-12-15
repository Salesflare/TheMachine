---
title: Notifiche
area: settings
summary: Cosa ti arriva, dove e quando: solo ciò che non può aspettare ti avvisa subito. Il resto è nel riepilogo del mattino.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: dd1a06fd9ac02a0a
---
Meno notifiche o notifiche diverse? In **Impostazioni**, **Notifiche**, scegli dove ricevere ogni tipo:

- **Nuove attività**: solo ciò che non può aspettare, come qualcosa in scadenza oggi o urgente.
- **Risultati e domande**: una risposta pronta da inviare, un accesso richiesto per un compito o una domanda di Fleet.
- **Promemoria**: attività posticipate e risposte che stai aspettando, quando tornano.
- **Riepilogo del mattino**: un breve riepilogo della giornata. Vedi sotto.
- **Riepilogo della sera**: cosa hai fatto oggi e cosa è ancora aperto per domani. Vedi sotto.

Per ogni tipo puoi attivare le notifiche su **Telefono** (nell’app per telefono o nel browser del telefono), **Computer** (nell’app desktop o nel browser del computer), **Telegram** dopo averlo configurato e **Email** su una Machine ospitata o su una Machine nella The Machine Network. Sono tutte attive, tranne i riepiloghi su Telegram. Per Telefono e Computer viene mantenuta l’impostazione del precedente interruttore **Push**.

Se non hai ancora un dispositivo in una colonna, vedrai **Ancora nessuno**. Gli interruttori resteranno in attesa finché non attivi le notifiche per un dispositivo. Sotto la tabella, ogni dispositivo è indicato come telefono o computer.

Nella stessa scheda trovi anche il tuo **Orario di lavoro**: giorni lavorativi, orari in cui possono arrivare le notifiche, quando tornano le attività posticipate, gli orari dei riepiloghi e il fuso orario. Vedi [Orario di lavoro](work-hours.md).

## Solo ciò che non può aspettare

Ricevi una notifica push, un avviso su Telegram o un’email solo per:

- un’attività in scadenza oggi o contrassegnata come urgente;
- una risposta che qualcuno aspetta, preparata e pronta da inviare;
- un compito per cui devi accedere;
- un’attività posticipata che torna all’orario scelto.

Tutto il resto compare senza avvisi nella dashboard e in silenzio su Telegram, in attesa del riepilogo del mattino. Nei giorni di riposo, ricevi avvisi solo per ciò che è urgente o in scadenza oggi. Al massimo 8 notifiche push al giorno. Se non apri la dashboard per 3 giorni, ricevi solo il riepilogo del mattino, finché non torni.

## Quando ricevi le notifiche

La dashboard controlla se la stai usando davvero, non solo se è aperta:

- Se la stai usando, cioè è in primo piano e hai fatto clic, digitato o scorso la pagina negli ultimi 10 minuti, non ricevi avvisi. Su Telegram le notifiche arrivano in silenzio. Aprire o ricaricare la dashboard non basta.
- Se non la stai usando, perché è in secondo piano, chiusa o inattiva da 10 minuti, ricevi una notifica push un minuto dopo averla lasciata, a meno che tu non sia tornato e l’abbia vista. Arriva sui telefoni, sui computer o su entrambi, in base alla riga del tipo di notifica.
- Se dopo 15 minuti non hai ricevuto nulla e la notifica non può aspettare, ricevi un’email, al massimo una all’ora. Non include ciò che hai già visto o gestito e riporta ogni attività una sola volta, con lo stato aggiornato. Nella maggior parte dei giorni, l’unica email è il riepilogo del mattino.
- Una notifica è considerata ricevuta quando viene mostrata sul telefono o nel browser, oppure quando Telegram riceve il messaggio. Un telefono spento, offline o con le notifiche disattivate non conta. Non conta nemmeno Telegram mentre usi la dashboard. Se la notifica è stata mostrata solo su un computer, ciò che è urgente o in scadenza oggi viene comunque inviato per email, perché potresti non esserci.
- Se non hai l’app per telefono, le notifiche del browser o Telegram, ricevi un’email per tutti i casi indicati sopra.
- Se Telegram non è raggiungibile, la notifica push viene comunque inviata una volta e Telegram viene riprovato automaticamente.
- Se una persona del team ti assegna un’attività e la tua Machine non può raggiungerti sul telefono o su Telegram, ricevi un’email con il titolo e un link, dopo 15 minuti se non l’hai ancora vista. Disattiva **Email** per **Risultati e domande** per non riceverla.
- Se la sessione di accesso alla tua IA termina, ricevi un avviso durante l’orario di lavoro sui canali scelti per **Risultati e domande**. La notifica push spiega cosa si interrompe. Se la tua Machine ha una pagina di configurazione o un link alla dashboard, l’email include il pulsante **Accedi di nuovo**. Se si conosce la data di scadenza del tuo accesso a Claude, l’email può arrivare fino a 3 giorni prima.
- Fuori dall’orario di lavoro non ricevi nulla. L’avviso sarà nel riepilogo del mattino.
- Una nuova attività di lavoro in un giorno di riposo aspetta l’orario del riepilogo del prossimo giorno lavorativo. L’attività indica quando ti verrà inviata, per esempio: Notifica lun 2 nov · 08:30.

Gli aggiornamenti sullo stato e le modifiche non generano notifiche. Se arriva un nuovo risultato per un’attività che non hai ancora visto, questa viene aggiornata senza una nuova notifica. Se arrivano più notifiche insieme, ne ricevi una sola. L’icona dell’app mostra quante attività richiedono la tua attenzione.

## Pulsanti nelle notifiche

Ogni notifica ha pulsanti per l’azione successiva. Nell’app per telefono:

- Nuova attività: Fallo, Posticipa, Segna come fatto.
- Bozza pronta: Apri la bozza, Posticipa, Segna come fatto.
- Risultato pronto: Apri, Segna come fatto, Posticipa.
- Richiede una risposta, è bloccato o serve un accesso: Rispondi, Apri o Accedi, poi Posticipa e Segna come fatto.
- Promemoria: Segna come fatto, Posticipa, Apri.
- Qualcuno non ha ancora risposto: Scrivi un sollecito, Posticipa, Segna come fatto. Su iPhone il primo pulsante è Fallo.
- Riepilogo del mattino: toccalo per aprirlo.

Nel browser e su Telegram vengono mostrati due pulsanti. Per le domande di Fleet sono sempre disponibili Rispondi e Rifiuta.

Dalle notifiche non viene inviato, pagato o inviato per l’approvazione nulla. Le bozze si aprono sempre prima, così puoi controllarle. Apri la bozza mostra l’attività nell’elenco con la bozza completa. Fallo avvia il lavoro solo per una nuova attività, mentre Scrivi un sollecito prepara solo una bozza.

Nell’app per telefono, Posticipa e Segna come fatto ti chiedono prima di sbloccare il dispositivo. Nel browser, i pulsanti aprono la dashboard, che esegue l’azione. Posticipa fa tornare l’attività dopo due ore o, per un promemoria, il mattino seguente.

Le email hanno link Apri e, per ciò che è in attesa, anche Posticipa. Aprono solo la dashboard.

Toccando una notifica, oppure Apri in un’email o su Telegram, vedrai l’attività evidenziata nell’elenco, ovunque si trovi in quel momento: **Appena fatto**, **Fatto**, **Torna più tardi** o un’altra vista. La chat non si apre mai. Se la pagina non è ancora aggiornata, seguirà l’attività non appena lo sarà.

## Il riepilogo del mattino

Arriva nei giorni lavorativi all’orario impostato per **Riepilogo del mattino**, a meno che non ci sia nulla da segnalare. Se quell’orario è precedente a **I posticipi arrivano alle**, il riepilogo aspetta fino a 5 minuti dopo, così include le attività che tornano quel mattino. Con **Anteprima** puoi visualizzarlo senza inviarlo. Per impostazione predefinita, arriva come notifica push e per email. È abbastanza breve da leggere a colpo d’occhio:

- un saluto con le informazioni importanti per la giornata, per esempio «Buongiorno Sam, ci sono 2 risposte pronte da inviare» oppure, se c’è una sola attività, «Buongiorno Sam, serve la tua approvazione: invia il modulo d’ordine». Sono considerate pronte solo le attività con una bozza o un risultato da approvare. Non lo è un’attività che prima richiede una tua risposta;
- le attività incluse nel saluto, ciascuna con un link Apri, e quelle in scadenza oggi. Se non ce ne sono, al massimo tre cose da fare;
- fino a cinque attività che hai aggiunto tu e che sono in attesa di una tua azione, indipendentemente da quelle incluse nel saluto;
- quante altre attività possono aspettare e quanto tempo ti servirà per gestirle al tuo ritmo, per esempio «Puoi occuparti delle altre 12 più tardi, ci vorranno circa 5 min». Le attività in attesa di una tua risposta non vengono incluse nel tempo. Un’attività in scadenza oggi ma posticipata a più tardi, o su cui The Machine sta ancora lavorando, non viene conteggiata finché non è in attesa di una tua azione. Il numero corrisponde alle attività in attesa nel tuo elenco;
- le riunioni, in una sola riga.

Apri mostra l’attività evidenziata nell’elenco, anche se è stata completata o posticipata. Una promessa apre la relativa attività oppure la sua pagina, se non ha ancora un’attività.

La notifica push contiene le stesse informazioni, senza link. Toccala, oppure usa il link in fondo all’email, per rileggere il riepilogo in **Attività**.

## Il riepilogo della sera

Arriva una volta nei giorni lavorativi, all’orario indicato in **Orario di lavoro**, per impostazione predefinita 15 minuti prima di **Fino alle**, usando i canali scelti nella relativa riga qui sopra. Arriva solo nei giorni in cui eri presente: hai usato la dashboard o hai scelto cosa fare per un’attività lì, su Telegram, in chat o con la voce. Se in quel giorno non hai completato attività né partecipato a riunioni, non ricevi il riepilogo.

Inizia con un conteggio della giornata, per esempio «Buonasera Sam, oggi hai completato 4 attività», poi mostra una sezione **Lavoro** e una **Personale**. Le sezioni vuote non vengono mostrate. Gli avvisi sulla tua Machine non rientrano in nessuna delle due. Ognuna include:

- **Fatto oggi**: fino a tre attività completate da te o dalla tua Machine, poi «altre 12» e le riunioni della giornata, per esempio «altre 3 riunioni: chiamata sui prezzi e altre 2»;
- **Aperto per domani** (il tuo prossimo giorno lavorativo, se è venerdì): le prime riunioni e le attività in scadenza.

Alla fine trovi il numero di attività che richiedono ancora la tua attenzione. Tocca la notifica push o il link in fondo all’email per rileggere il riepilogo, con **Copia Lavoro** e **Copia Personale**. Per non riceverlo più, disattiva la relativa riga.

## Privacy

Le notifiche push vengono inviate direttamente dalla tua Machine al dispositivo e sono criptate. Le email passano dal server di posta di The Machine e dal tuo provider email. Quando [Modalità attenta](security-levels.md) nasconde il testo delle attività nelle notifiche, le email mostrano solo i conteggi. Disattiva **Email** per un tipo di notifica per non riceverlo via email.

Attiva le notifiche push per un dispositivo in **Questo dispositivo** oppure consulta [Installa l’app](phone-app.md). La [app mobile](mobile-app.md) invia una breve notifica tramite Apple o Google, poi chiede alla tua Machine il titolo e il passaggio successivo.
