---
title: App per Wear OS
area: getting-started
summary: Aggiungi attività con la voce, ricevi risposte immediate, parla con The Machine, registra appunti delle riunioni e ascolta tutto il giorno (in via sperimentale) da un orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 5c96d37e0123a5e6
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già attivo sul telefono Android associato, senza bisogno di associare o accedere separatamente dall’orologio.

L’orologio non memorizza mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dall’orologio all’app del telefono tramite il livello dati Wearable di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sull’orologio Wear OS e installa The Machine dalla sezione App sul telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza dover aprire l’app. Prima che arrivi la prima attività, sull’orologio compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività**, la complicazione **Attività** sul quadrante e il riquadro **The Machine** (la piccola Machine, più avanti).

## Aggiungere un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha un riquadro dedicato. Premilo e di’ cosa bisogna fare: l’orologio ascolta subito e, quando smetti di parlare, la tua Machine la aggiunge come attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per digitare, premi **Tastiera**. Al primo utilizzo, l’orologio chiede di accedere al microfono.

Se il telefono non è nelle vicinanze, l’orologio la conserva e la invia alla tua Machine quando il telefono torna disponibile.

## Risposte immediate

Imposta The Machine come assistente digitale dell’orologio da avviare con una pressione prolungata, poi tieni premuto e fai una domanda. L’orologio risponde in circa un secondo ad alcune domande comuni, usando le attività e le riunioni già presenti, senza chiamare un’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o in ritardo.
- «Qual è la mia prossima riunione?»: la prossima riunione nelle 24 ore successive e a che ora.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, proprio come **Aggiungi un’attività**.

L’orologio riconosce queste richieste nella lingua impostata. Tocca un’attività nella risposta per aprirla oppure tocca **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, quindi ripetila lì. Le stesse richieste pronunciate con **Aggiungi un’attività** ricevono una risposta invece di diventare un’attività.

## Parla dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure fai un’altra domanda all’assistente con una pressione prolungata, per avviare la modalità Parla completa nella barra laterale. Scorre **Per te** un’attività alla volta, legge e modifica le bozze, posticipa le attività, le segna come fatte, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta i comandi «fallo» e «segnala un bug». Vedi [Conversazione dal vivo](talk-live.md#on-your-watch).

Se un’altra app apre The Machine, Parla aspetta che tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlarne soltanto (fino a 10 minuti; Parla nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure gli auricolari Bluetooth collegati, se presenti, e passa dal telefono Android associato. Parla per interrompere. Il microfono dell’orologio è attivo solo quando la modalità è **Dal vivo** e non è disattivata. L’audio non viene mai salvato. Un’attività in corso mantiene Parla attiva a schermo spento; per terminare, basta salutare.

Se il collegamento al telefono si interrompe per un momento, sull’orologio compare **Riconnessione…** e la stessa conversazione riprende. Se Parla è già aperta sul computer, l’orologio propone **Chiudilo e inizia qui**.

L’invio tramite voce segue le stesse regole della tua Machine: legge ad alta voce tutta la bozza (destinatari, Cc, Ccn, oggetto, file e testo), invia solo dopo un sì chiaro, mostra il conto alla rovescia di **Annulla** sullo schermo dell’orologio e tramite la voce, e lascia in attesa le bozze troppo lunghe finché non usi il telefono o il computer.

L’orologio non mostra le bozze né le segna come lette. Puoi leggerle dal telefono o dal computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: il numero è lo stesso che mostra **Per te** nell’app. Toccalo per aprire l’app sull’orologio. Il riquadro **Attività** mostra i primi 3 titoli, mentre l’app sull’orologio elenca tutte le attività di **Per te** nell’ordine dell’app. Le richieste della tua Fleet e le attività oltre le prime 100 restano sul telefono; in fondo alla lista è indicato quante sono.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come completata** o **Posticipa**. Sull’orologio non c’è un pulsante per inviare direttamente: l’invio avviene solo dopo la lettura e la conferma tramite Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non controlla mai gli aggiornamenti a intervalli regolari. Il telefono invia le attività aggiornate quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti quando un orologio è associato, anche se l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione e le attività sono più vecchie, l’orologio chiede al telefono di aggiornarle.

## La piccola Machine

Aggiungi il riquadro **The Machine** per vedere il robot della tua Machine al polso. Il viso a LED mostra come va: tranquillo con il conteggio di ciò che richiede la tua attenzione, ogni tanto intento a ragionare mentre lavora a un’attività **Fallo**, felice quando è tutto fatto e addormentato se hai effettuato la disconnessione sul telefono o non hai ancora ricevuto risposta. Toccalo per aprire l’app sull’orologio.

Se si addormenta perché il telefono non ha risposto, riprova automaticamente e si sveglia appena il telefono risponde. Non serve aprire l’app.

Sugli altri quadranti, la nostra complicazione è **Attività**: mostra il conteggio di ciò che richiede la tua attenzione e funziona su qualsiasi quadrante.

### Il quadrante The Machine

Su Wear OS 6 l’app per orologio include un proprio quadrante. Compare nell’elenco dei quadranti quando installi l’app, ma il quadrante attuale non cambia a meno che non lo scegli tu. Per usarlo, premi **Usa il quadrante The Machine** in fondo all’app per orologio oppure tocca e tieni premuto il quadrante e scegli **The Machine**. Wear OS chiede una volta se l’app può cambiare il quadrante; se hai detto di no, scegli il quadrante dall’elenco.

Il pulsante compare solo finché il quadrante non è ancora impostato.

Il quadrante mostra l’ora e la data, la piccola Machine al centro con un indicatore di ciò che richiede la tua attenzione e il livello della batteria in basso. The Machine fa parte del quadrante e non è una complicazione sostituibile; toccala per aprire l’app sull’orologio. Quando è tutto fatto, festeggia e poi si riposa per risparmiare batteria.

Quando qualcosa richiede la tua attenzione, assume una posa alla volta e si muove un po’ quando guardi l’orologio: saluta, legge o beve un caffè. Dopo qualche minuto la trovi in un’altra posa. Al mattino si stiracchia, a tarda sera sbadiglia e nel fine settimana ascolta musica o annaffia una pianta.

Quando la tua Machine lavora a un’attività **Fallo**, ogni tanto la trovi al lavoro: scrive, ragiona o legge il giornale. Il conteggio non cambia. Smette quando il lavoro è finito oppure dopo 10 minuti, se l’operazione dura più a lungo.

Puoi scegliere cosa mostrare nei due anelli ai lati: all’inizio mostrano il meteo (o i passi se il meteo non è disponibile) e la frequenza cardiaca. Tocca e tieni premuto il quadrante, poi premi **Personalizza** per modificarli. Tocca un anello per aprire la relativa app; l’anello della frequenza cardiaca apre l’app della frequenza cardiaca dell’orologio.

Con lo schermo sempre attivo, il quadrante diventa grigio e si attenua: niente luce, colori o movimento. La piccola Machine mantiene la posa e l’umore del momento: tranquilla con il suo conteggio, festante o addormentata. L’ora, la batteria, gli anelli e il conteggio delle attività continuano ad aggiornarsi.

## Registrare gli appunti di una riunione

Tocca **Registra riunione** sull’orologio (o nel riquadro **Parla**). Sullo schermo compare un promemoria di avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** spegne il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

La batteria dell’orologio si è esaurita, si è riavviato o si è aggiornato durante la registrazione? Gli appunti includono ciò che è stato registrato fino a quel momento (fino all’ultimo mezzo minuto), non appena l’orologio si riaccende e torna vicino al telefono. Apri The Machine sull’orologio per inviarli subito.

L’audio viene trasmesso al telefono in clip di 30 secondi. La tua Machine lo trascrive come per [l’input vocale](voice-input.md), lo associa alla riunione di calendario che si sovrappone all’orario e scrive gli appunti della riunione e le attività di follow-up. Se ci sono più riunioni sovrapposte, viene data la precedenza a una riunione con altre persone rispetto a una a cui partecipi da solo, e a una con un link Zoom, Meet o Teams rispetto a una senza. Se non c’è una riunione chiaramente corrispondente, gli appunti vengono salvati come personali.

Quando gli appunti sono pronti, il telefono e l’orologio mostrano **Note pronte**. Viene creata un’attività **Note dalla registrazione delle 14:02** (oppure **Note da** seguito dal nome della riunione) con il riepilogo completo; **Leggere le note** permette di aprirle. I passaggi successivi che nessun altro si è assunto spettano a te.

L’audio viene eliminato dall’orologio e dal telefono appena la tua Machine conferma di aver ricevuto ogni clip. Non viene inviato a terzi, a eccezione del provider IA configurato per la tua Machine.

## Ascoltare tutto il giorno

È una funzione sperimentale, disattivata finché non la attivi con `"wear_listen_all_day": true` nelle `config.json` della tua Machine. Non è disponibile altrove. Dopo averla attivata, nella schermata principale dell’orologio compare **Ascolta tutto il giorno**.

Mentre ascolta, **Ascolto tutto il giorno** è la prima voce nella schermata principale ed è contrassegnata da un punto rosso; sul quadrante compare l’icona di attività. Tocca una volta per mettere in pausa e spegnere il microfono. **Interrompi ascolto** termina l’ascolto.

L’orologio conserva solo la voce: suoni con l’altezza tipica di una persona che parla e con variazioni simili a quelle della voce. Ogni segmento di parlato, che termina dopo un minuto di silenzio o dopo 10 minuti, viene inviato alla tua Machine. Se avviene durante una riunione di calendario, il segmento viene aggiunto agli appunti della riunione.

Il resto viene conservato in modo discreto come conversazioni: i segmenti separati da pochi minuti o meno vengono raggruppati in un’unica conversazione, con una trascrizione e un insieme di appunti. Le conversazioni alimentano la ricerca, il tuo Graph e la memoria, come le altre fonti, ma non creano un’attività «Note dalla tua registrazione». Solo un vero passaggio successivo diventa un’attività, per esempio una promessa fatta da te o una richiesta rivolta a te, con la conversazione come fonte.

Il silenzio, i rumori come fruscii, passi o traffico, i ronzii costanti come quelli di un ventilatore o di un frigorifero e i suoni brevi non lasciano mai l’orologio. Lo stesso vale per un segmento con pochissima voce o per la musica con poche pause, come molta musica pop. Le conversazioni con una TV accesa o con musica di sottofondo a basso volume vengono conservate; se la musica è quasi allo stesso volume, potrebbero non esserlo. L’audio di ogni segmento viene eliminato dall’orologio e dal telefono non appena la tua Machine lo riceve.

Dopo un aggiornamento dell’app, un riavvio dell’orologio o un’interruzione per liberare memoria, Android non permette all’app di riattivare il microfono automaticamente. In questi casi, sul quadrante e nelle notifiche compare **Ascolto interrotto dopo un aggiornamento** (o dopo un riavvio). Tocca una volta per riprendere l’ascolto. Se lo hai messo in pausa o hai interrotto l’ascolto, resta così e non compare alcun avviso.

Tenere il microfono aperto consuma batteria, quindi nei momenti di silenzio l’orologio ascolta solo a intervalli: mezzo secondo ogni 5 secondi, con il microfono spento e l’orologio in sospensione nel frattempo. Appena rileva qualcosa che potrebbe essere una voce, il microfono resta acceso fino alla fine del segmento di parlato. Di solito quindi i primi 2 o 3 secondi di una conversazione non vengono rilevati, a volte fino a circa 5 secondi. I commenti brevi non venivano comunque conservati.

Il microfono si spegne anche automaticamente quando l’orologio non è al polso, in modalità riposo o in modalità teatro. La schermata principale mostra **Fuori dal polso: microfono spento** o **Modalità riposo: microfono spento**. L’ascolto riprende automaticamente quando rimetti l’orologio al polso. Non tutti gli orologi comunicano alle app quando vengono tolti.

Per ridurre il costo dell’invio, l’orologio comprime l’audio a circa un decimo delle dimensioni originali (con un’app aggiornata sul telefono) e lo invia in blocchi ogni pochi minuti anziché ogni 30 secondi. Se l’orologio è in carica, lo invia subito. Gli appunti arrivano quindi qualche minuto dopo.

Un secondo esperimento aggiuntivo, `"listen_richer_notes": true`, rende gli appunti più completi. Un segmento viene associato solo a una riunione a cui parteciperai: mai a una che hai rifiutato, a quella di un collega su un calendario condiviso a cui non partecipi o a un blocco di concentrazione. Se la riunione ha una propria trascrizione, per esempio da Google Meet, Zoom o un’altra app per riunioni, gli appunti vengono creati usando quella trascrizione una volta terminata la riunione.

Quando questa opzione è attiva, una conversazione fuori da una riunione riceve un titolo breve che ne descrive l’argomento, invece di «Conversazione».

Un terzo esperimento, `"listen_voice_labels": true`, indica chi ha detto cosa. La tua Machine distingue autonomamente le voci: i tuoi interventi vengono mostrati come «Tu», gli altri come «Interlocutore 2», «Interlocutore 3» e così via. Negli appunti, ogni promessa viene attribuita alla persona che l’ha fatta. Se gli invitati alla riunione o un nome pronunciato ad alta voce permettono di capire chi è, gli appunti riportano il nome.

La tua Machine impara a riconoscere la tua voce solo dal tuo input vocale: usalo per circa un minuto in totale. Ciò che impara resta sulla tua Machine. Puoi cancellarlo da **Impostazioni**, **Generale**, **La tua voce**, **Elimina**. Le voci degli altri vengono conservate solo durante l’elaborazione di un segmento e non vengono mai salvate; per questa funzione, l’audio non lascia la tua Machine. A volte le etichette possono essere sbagliate, soprattutto per i commenti brevi.

Sotto **Interrompi ascolto**, dopo 15 minuti l’orologio mostra il consumo della batteria all’ora, poi il livello della batteria all’inizio dell’ascolto e quello attuale. Il tempo passato in carica non viene conteggiato: la misurazione riparte da zero quando togli l’orologio dal caricabatterie. Dopo aver interrotto l’ascolto, l’ultima misurazione resta visibile. Avvisa le persone vicine quando l’ascolto è attivo.

## Quando il telefono non è vicino

Se il telefono non è nelle vicinanze, sull’orologio compare **Telefono non connesso**. La modalità Parla **Dal vivo** richiede il telefono e non si avvia finché non si riconnette. Le azioni come **Aggiungi un’attività**, **Segna come completata**, **Posticipa** e le clip delle riunioni registrate restano in coda sull’orologio e vengono inviate automaticamente quando il telefono si riconnette. Se la tua Machine non è raggiungibile, restano in coda e l’invio viene ritentato.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. **Registra riunione** la mostra con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui il telefono era collegato quando l’hai creato. Se ora sul telefono hai effettuato l’accesso a un’altra Machine, l’orologio elimina il contenuto e te lo segnala, invece di inviarlo a quella Machine.
