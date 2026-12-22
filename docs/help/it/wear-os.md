---
title: App per smartwatch Wear OS
area: getting-started
summary: Aggiungi attività con la voce, ricevi risposte immediate, parla con The Machine, registra le note delle riunioni e ascolta tutto il giorno (in via sperimentale) dal tuo smartwatch Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 56b8edaedfccd616
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già attivo sul telefono Android associato, senza bisogno di associare o accedere separatamente dallo smartwatch.

Lo smartwatch non conserva l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dallo smartwatch all’app sul telefono tramite il livello dati indossabili di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sullo smartwatch Wear OS e installa The Machine dalla sezione App sul telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza dover aprire l’app. Finché non arriva la prima attività, sullo smartwatch compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività**, la complicazione **Attività** per il quadrante e il riquadro **The Machine** (la piccola Machine, qui sotto).

## Aggiungere un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dello smartwatch e ha un riquadro dedicato. Premilo e di’ cosa c’è da fare: lo smartwatch ascolta subito e, quando smetti di parlare, la tua Machine aggiunge l’attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per qualche minuto, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per digitare, premi **Tastiera**. La prima volta, lo smartwatch chiede il permesso di usare il microfono.

Se il telefono non è nelle vicinanze, l’attività resta sullo smartwatch e viene inviata alla tua Machine quando il telefono torna vicino.

## Risposte immediate

Imposta The Machine come app di assistenza digitale dello smartwatch da avviare con una pressione prolungata, poi tieni premuto e fai una domanda. Alcune domande frequenti ricevono una risposta in circa un secondo, usando le attività e le riunioni già presenti sullo smartwatch, senza chiamare l’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o già scadute.
- «Qual è la mia prossima riunione?»: la prossima riunione nelle 24 ore successive e a che ora.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, proprio come fa **Aggiungi un’attività**.

Lo smartwatch riconosce queste domande nella sua lingua. Tocca un’attività nella risposta per aprirla oppure **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, quindi ripetila lì. Se fai le stesse domande con **Aggiungi un’attività**, ricevi una risposta invece di aggiungere un’attività.

## Parla in tempo reale dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure fai un’altra domanda all’assistente con una pressione prolungata, per avviare la modalità Parla completa dalla barra laterale. Esamina **Per te** una voce alla volta, legge e modifica le bozze, posticipa le attività, le segna come completate, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Se un’altra app apre The Machine, Parla resta in attesa finché non tocchi **Parla**.

Apri un’attività sullo smartwatch e tocca **Parla** per parlarne soltanto (fino a 10 minuti; Parla dalla barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dello smartwatch oppure, se sono collegati, gli auricolari Bluetooth. Viene trasmesso tramite il telefono Android associato. Puoi interrompere l’assistente parlando. Il microfono dello smartwatch è attivo solo mentre **Dal vivo** è attivo e l’audio non è disattivato. L’audio non viene mai conservato. Un’attività in corso mantiene attivo Parla anche a schermo spento. Per terminare, saluta.

Se il collegamento al telefono si interrompe per un momento, sullo smartwatch compare **Riconnessione…** e la stessa conversazione riprende. Se Parla è già aperto sul computer, lo smartwatch propone **Termina e inizia qui**.

L’invio tramite voce segue le stesse regole della tua Machine: la bozza completa viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), viene inviata solo dopo un sì chiaro, **Annulla** mostra un conto alla rovescia sullo schermo dello smartwatch e tramite voce, e le bozze troppo lunghe restano in attesa finché non usi il telefono o il computer.

Lo smartwatch non mostra le bozze e non le segna come lette. Puoi leggerle dal telefono o dal computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: è lo stesso numero mostrato in **Per te** nell’app. Toccala per aprire l’app sullo smartwatch. Il riquadro **Attività** mostra i titoli delle prime 3 attività, mentre nell’app per smartwatch trovi tutte le attività di **Per te**, nell’ordine dell’app. Le richieste dalla tua Fleet e le attività oltre le prime 100 restano sul telefono; alla fine dell’elenco compare il numero di attività rimaste.

Tocca un’attività per leggerne il titolo, il riepilogo in una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come completata** o **Posticipa**. Sullo smartwatch non c’è un pulsante per inviare direttamente: puoi farlo solo tramite la lettura e la conferma di Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, lo smartwatch non controlla gli aggiornamenti a intervalli regolari. Il telefono invia le nuove attività quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti se è associato uno smartwatch, anche quando l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione quando le attività risalgono a più di 15 minuti prima, viene chiesto al telefono di aggiornarle.

## La piccola Machine

Aggiungi il riquadro **The Machine** per vedere il robot della tua Machine al polso. Il volto a LED mostra la situazione: è tranquillo e indica quante attività richiedono la tua attenzione, è indaffarato mentre prepara le attività su cui hai premuto **Fallo**, è felice quando è tutto fatto e dorme finché non accedi dal telefono. Toccalo per aprire l’app sullo smartwatch.

Sugli altri quadranti, la nostra complicazione si chiama **Attività**: mostra quante attività richiedono la tua attenzione e funziona su qualsiasi quadrante.

### Quadrante The Machine

Su Wear OS 6, l’app per smartwatch include un quadrante. Compare nell’elenco dei quadranti quando installi l’app, ma il quadrante attuale non cambia finché non lo scegli. Per usarlo, premi **Usa il quadrante di The Machine** in fondo all’app per smartwatch oppure tieni premuto il quadrante e seleziona **The Machine**. Wear OS chiede una volta se l’app può cambiare il quadrante; se hai risposto di no, selezionalo dall’elenco.

Il pulsante compare solo se non stai già usando questo quadrante.

Il quadrante mostra l’ora e la data, la piccola Machine al centro con un indicatore delle attività che richiedono la tua attenzione e il livello della batteria in basso. The Machine fa parte del quadrante, non è una complicazione sostituibile. Toccalo per aprire l’app sullo smartwatch. The Machine saluta quando alzi il polso, si dà da fare mentre prepara le attività e festeggia quando è tutto fatto, poi dopo circa 15 secondi si riposa per risparmiare batteria.

Puoi scegliere cosa mostrare nei due anelli laterali: all’inizio mostrano il meteo (o i passi quando non è disponibile) e la frequenza cardiaca. Tieni premuto il quadrante e premi **Personalizza** per modificarli. Tocca un anello per aprire la relativa app; quello della frequenza cardiaca apre l’app della frequenza cardiaca dello smartwatch.

In modalità sempre attiva, il quadrante diventa grigio e si attenua: niente luce, colori o animazioni. L’ora, la batteria, gli anelli e il numero delle tue attività continuano ad aggiornarsi.

## Registrare le note di una riunione

Tocca **Registra riunione** sullo smartwatch (o nel riquadro **Parla**). Sullo schermo compare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, lo smartwatch mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** spegne il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

La batteria dello smartwatch si è scaricata, si è riavviato o si è aggiornato durante la registrazione? Le note si basano su ciò che è stato registrato fino a quel momento (fino agli ultimi 30 secondi), non appena lo smartwatch si riaccende e si trova vicino al telefono. Apri The Machine sullo smartwatch per inviarle subito.

L’audio viene trasmesso al telefono in clip di 30 secondi. La tua Machine lo trascrive come descritto in [Inserimento vocale](voice-input.md), lo abbina alla riunione in calendario che si sovrappone e scrive le note e le attività da svolgere. Se si sovrappongono più riunioni, viene data la precedenza a quelle con altre persone rispetto a quelle a cui partecipi da solo, e a quelle con un link Zoom, Meet o Teams rispetto a quelle senza. Se non c’è una riunione chiaramente corrispondente, le note vengono salvate come personali.

Quando le note sono pronte, il telefono e lo smartwatch mostrano **Note pronte**. Un’attività chiamata **Note dalla registrazione delle 14:02** (o **Note da** seguito dal nome della riunione) contiene il riepilogo completo. Tocca **Leggere le note** per aprirle. Un’attività successiva di cui nessun altro si è occupato viene assegnata a te.

L’audio viene eliminato dallo smartwatch e dal telefono non appena la tua Machine conferma di aver ricevuto ogni clip. Non viene inviato a terzi al di fuori del provider IA configurato per la tua Machine.

## Ascoltare tutto il giorno

È una funzione sperimentale, disattivata finché non la attivi tu con `"wear_listen_all_day": true` nelle `config.json` della tua Machine. Non è disponibile altrove. Quando è attiva, nella schermata principale dello smartwatch compare **Ascolta tutto il giorno**.

Durante l’ascolto, **In ascolto tutto il giorno** è la prima voce nella schermata principale, con un punto rosso, e sul quadrante compare l’icona di attività. Tocca una volta per mettere in pausa e spegnere il microfono. **Interrompi ascolto** termina la funzione.

Lo smartwatch conserva solo le voci: suoni con il tono di una persona che parla, un tono che cambia come quello di una voce. Ogni segmento di parlato, che termina dopo un minuto di silenzio o comunque dopo 10 minuti, viene inviato alla tua Machine. Se si verifica durante una riunione in calendario, viene aggiunto alle note della riunione.

Gli altri segmenti vengono conservati in silenzio come conversazioni: i segmenti separati da pochi minuti o meno vengono uniti in una conversazione, con un’unica trascrizione e un unico insieme di note. Alimentano la ricerca, il tuo Graph e la memoria come le altre fonti, ma non creano un’attività «Note dalla registrazione». Solo un vero impegno successivo diventa un’attività, per esempio una promessa fatta da te o una richiesta rivolta a te, con la conversazione come fonte.

Il silenzio, i rumori come fruscii, passi o traffico, un ronzio costante come quello di un ventilatore o di un frigorifero e i suoni brevi non lasciano mai lo smartwatch. Lo stesso vale per un segmento con pochissima voce e per la musica con poche pause, come molta musica pop. Le conversazioni con la TV o con musica di sottofondo a basso volume vengono conservate; quelle con musica quasi altrettanto alta potrebbero non esserlo. L’audio di ogni segmento viene eliminato dallo smartwatch e dal telefono non appena la tua Machine lo riceve.

Dopo un aggiornamento dell’app, il riavvio dello smartwatch o un’interruzione per liberare memoria, Android non permette a un’app di riattivare il microfono da sola. In questi casi, sul quadrante e nelle notifiche compare **Ascolto interrotto dopo un aggiornamento** (o dopo un riavvio). Tocca una volta per riavviare l’ascolto. Se lo hai messo in pausa o interrotto, resta così e non viene mostrato alcun avviso.

Tenere il microfono aperto consuma batteria. Perciò, quando c’è silenzio, lo smartwatch registra solo campioni: mezzo secondo di ascolto ogni 5 secondi, con il microfono spento e lo smartwatch in sospensione nel frattempo. Non appena rileva qualcosa che potrebbe essere una voce, il microfono resta acceso finché il segmento di parlato non termina. Di solito, quindi, i primi 2 o 3 secondi di una conversazione non vengono registrati, a volte fino a circa 5 secondi. I commenti brevi non venivano comunque conservati.

Il microfono si spegne anche automaticamente quando lo smartwatch non è al polso, è in modalità sonno o in modalità teatro. La schermata principale mostra allora **Fuori dal polso: microfono spento** o **Modalità sonno: microfono spento**. L’ascolto riprende automaticamente quando rimetti lo smartwatch al polso. Non tutti gli smartwatch avvisano le app quando vengono tolti.

Per ridurre il consumo durante l’invio, con l’app del telefono aggiornata lo smartwatch comprime l’audio fino a circa un decimo delle dimensioni originali e lo invia in blocchi ogni pochi minuti, invece che ogni 30 secondi. Quando lo smartwatch è in carica, lo invia subito. Le note arrivano quindi con qualche minuto di ritardo.

Un secondo esperimento, `"listen_richer_notes": true`, rende le note più complete. Un segmento viene associato solo a una riunione a cui parteciperai, mai a una riunione rifiutata, a quella di un collega su un calendario condiviso a cui non partecipi o a un blocco di concentrazione. Se la riunione ha una sua trascrizione, da Google Meet, Zoom o un’altra app per riunioni, le note vengono ricavate da quella trascrizione al termine della riunione.

Quando è attivo, una conversazione che avviene fuori da una riunione riceve un titolo breve che ne descrive l’argomento, invece di «Conversazione».

Un terzo esperimento, `"listen_voice_labels": true`, indica chi ha detto cosa. La tua Machine distingue autonomamente le persone che parlano: i tuoi interventi sono indicati come «Tu», gli altri come «Voce 2», «Voce 3» e così via. Nelle note, ogni promessa viene attribuita alla persona che l’ha fatta. Se gli invitati alla riunione o un nome pronunciato a voce permettono di identificarla, nelle note viene usato quel nome.

La tua Machine impara a riconoscere la tua voce solo dagli input vocali che fai tu: usala prima per circa un minuto in totale. Ciò che impara resta sulla tua Machine; da **Impostazioni**, **Generale**, **La tua voce**, **Elimina** puoi farle dimenticare ciò che ha imparato. Le altre voci vengono conservate solo durante l’elaborazione di un segmento, mai salvate, e per questa funzione nessun audio lascia la tua Machine. Le etichette possono essere ogni tanto sbagliate, soprattutto per i commenti brevi.

Sotto **Interrompi ascolto**, dopo 15 minuti lo smartwatch mostra il consumo per ora, poi il livello della batteria all’inizio dell’ascolto e quello attuale. Il tempo sul caricabatterie non viene conteggiato: il calcolo riparte quando togli lo smartwatch dal caricabatterie. Dopo aver interrotto l’ascolto, il valore finale resta visibile. Avvisa le persone intorno a te quando l’ascolto è attivo.

## Quando il telefono non è vicino

Se il telefono non è nelle vicinanze, sullo smartwatch compare **Telefono non connesso**. Per usare **Parla** in tempo reale serve il telefono: la funzione non si avvia finché non si riconnette. Le azioni come **Aggiungi un’attività**, **Segna come completata**, **Posticipa** e le clip registrate delle riunioni restano in coda sullo smartwatch e vengono inviate automaticamente quando il telefono si riconnette. Se la tua Machine non è raggiungibile, restano in coda e l’invio viene ritentato.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. In **Registra riunione** la trovi con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui era collegato il telefono quando l’hai creato. Se ora il telefono è collegato a un’altra Machine, lo smartwatch elimina l’elemento e ti avvisa, invece di inviarlo a quella Machine.
