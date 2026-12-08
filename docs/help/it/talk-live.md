---
title: Parla dal vivo
area: cards
summary: Una conversazione vocale con la Machine su un’attività, con la voce di OpenAI. Funziona nella chat dell’attività e invia una bozza solo dopo la tua conferma.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 31683e45e9bfc9bc
---
## Avvia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e, se richiesto, consenti l’accesso al microfono. Quando la barra mostra **Dal vivo**, parla come durante una telefonata. La Machine ti risponde a voce. Parlale sopra per interromperla.

Conosce questa attività: i suoi messaggi, la bozza e la chat. Può anche cercare tra le tue altre attività. Di’ «segna come fatta», «posticipala a domani alle 9» o «non serve» e lo farà. Per annullare, di’ subito dopo «no, non così». Gli orari seguono il fuso orario del tuo [Orario di lavoro](work-hours.md).

Ascolta nella lingua dell’app e nelle lingue indicate dal browser. Tosse, rumori e altre lingue non ricevono risposta e non compaiono nella trascrizione.

La barra contiene **Silenzia** e **Termina**. Di’ «ciao» e la conversazione terminerà da sola. Una conversazione dura al massimo 10 minuti; nell’ultimo minuto viene mostrato un conto alla rovescia. Per continuare, avviane un’altra.

## Parla con tutte le tue attività

Tocca **Parla** nella barra laterale, oppure nel menu sul telefono. La Machine ti dice quante attività sono in attesa e passa in rassegna quelle in **Per te**, una alla volta e nell’ordine in cui compaiono nell’elenco. Ti avvisa quando un’attività con lo stato **In preparazione…** è pronta.

Parla ha una pagina dedicata: in alto trovi l’attività corrente, con la sua bozza e **Apri la chat**.

Chiedile di leggere una bozza, modificarla, posticiparla, segnarla come fatta o passare alla successiva. Quello che dici su un’attività viene aggiunto alla sua chat. Quando c’è una pausa, ti segnala le nuove attività. Di’ «aggiungi un’attività per…» per aggiungerne una senza perdere il punto in cui eri arrivato.

Chiedi informazioni su una persona, un’organizzazione, un progetto, una riunione o una promessa: le cercherà e te le mostrerà. Può leggere i messaggi inviati subito prima e dopo un messaggio, oppure elencare i messaggi in base a chi li ha inviati e quando. Può anche scartare, rinominare o riaprire attività, comprese quelle in **Fatte / scartate**. Per qualsiasi altra richiesta, la inoltra alla chat di una nuova attività e ti dice la risposta.

Ricorda le conversazioni precedenti che hai avuto con lei. Chiedi «cosa avevo deciso per il fuori sede?» e ti dirà cosa hai deciso e quando. Questa funzione è disponibile solo con Parla nella barra laterale.

Nel frattempo puoi usare altre pagine: la barra resta in basso e **Parla** ti riporta alla conversazione. Questa conversazione dura al massimo 30 minuti. Continua in background su computer e Android. Su iPhone, si interrompe quando l’app non è più sullo schermo.

## Sul tuo orologio

Su un orologio Wear OS associato, **Parla** nella schermata principale, il riquadro **Parla** o il pulsante dell’assistente che si attiva tenendolo premuto avviano la versione completa di Parla della barra laterale. Passa in rassegna le attività in **Per te**, una alla volta, e gestisce bozze, ricerche, conversazioni precedenti, «fallo» e «segnala un bug». Aprendo un’attività sull’orologio, puoi anche usare **Parla** per parlare solo di quell’attività.

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se presenti, gli auricolari Bluetooth collegati. La sessione dal vivo viene eseguita nell’app del telefono associato. Se il telefono non è connesso, sull’orologio compare **Telefono non connesso** e la sessione non si avvia.

Per l’invio valgono le stesse regole: le bozze vengono lette per intero, inclusi tutti i destinatari in Cc e Ccn, l’oggetto, i file e il testo; serve una conferma chiara; **Annulla** mostra un conto alla rovescia sullo schermo dell’orologio e a voce; le bozze troppo lunghe restano in attesa sullo schermo. L’orologio mostra **Dal vivo**, l’attività corrente, **Silenzia**, **Termina** e il conto alla rovescia dell’ultimo minuto. La conversazione continua anche a schermo spento e termina quando dici «ciao». Scopri di più nell’articolo [App Wear OS per smartwatch](wear-os.md).

## Fai una richiesta e conferma l’invio

Chiedi qualcosa, per esempio «scrivi una risposta per dire che giovedì va bene», e la Machine invierà la richiesta alla chat dell’attività come se l’avessi digitata. La chat seguirà le sue regole abituali.

La chat può anche cercare informazioni, come gli orari di apertura di un negozio. Ti mostra che sta lavorando e puoi continuare a parlare. Quando la risposta è pronta, la Machine te la comunica e ti dice dove l’ha trovata.

Per inviare una bozza, dillo. La Machine la legge ad alta voce, specificando a chi è indirizzata, tutti i destinatari in Cc e Ccn, l’oggetto, gli eventuali file e il testo. Poi chiede, per esempio: «Invio questa risposta a Sam via email?». Puoi tenere il telefono in tasca. Rispondi con un sì chiaro, come «sì, inviala», e la bozza verrà inviata.

- Invia esattamente la bozza che ha letto. Se omette una persona, un destinatario in Cc o Ccn, un file, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa ha omesso. Se lo omette due volte, la bozza resta in attesa sullo schermo. Se la bozza cambia, la legge e chiede di nuovo.
- Se una bozza è troppo lunga da leggere ad alta voce (più di 4.000 caratteri o più di 20 persone), resta in attesa sullo schermo. Se non rispondi a una domanda entro 3 minuti, la richiesta scade.
- Se la risposta non è un sì chiaro, non viene inviato nulla.
- Se hai già visto o ascoltato una bozza, non viene letta di nuovo. Ti chiede solo, per esempio: «La invio a Pat?».
- Di’ «invia tutte quelle pronte» e ti dirà tutti i destinatari in un’unica domanda. Con un solo sì le invierà tutte.
- Dopo il sì, Parla mostra **Annulla** con un conto alla rovescia. Toccalo oppure di’ «annulla» o «aspetta».
- Una volta inviata, Parla dice «Inviato». Nell’attività compare **Inviato a** seguito dalla persona e dall’ora. Se l’invio non riesce, Parla ti dice perché. Puoi chiedere «è stato inviato?» in qualsiasi momento: verificherà, senza tirare a indovinare.

Puoi anche toccare **Approva**.

Di’ «fallo» per avviare la Machine sull’attività, come con **Fallo**. Di’ «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, **Generale**, sotto **Input vocale**, scegli una **Voce** e tocca il pulsante di riproduzione per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una trascrizione nella chat

Tutto quello che dici viene aggiunto alla chat dell’attività, sotto una riga **Conversazione dal vivo**, così puoi rileggerlo in seguito.

## Requisiti

Parla dal vivo usa la voce di OpenAI, quindi la tua Machine deve avere una di queste opzioni:

- Un account ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API di OpenAI: OpenAI la addebita al minuto e la barra te lo segnala. Se hai entrambe le opzioni, la tua Machine usa la chiave.

In **Impostazioni**, **Generale**, **Input vocale** puoi vedere se Parla dal vivo è pronto. Se OpenAI non è disponibile, l’icona a forma d’onda non compare. L’audio viene inviato direttamente dal browser a OpenAI.

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono è disattivato per la Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Non è stato possibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi l’app e riprova.
- **Non è stato possibile avviare Parla dal vivo**: controlla l’accesso al tuo account ChatGPT o la chiave OpenAI e riprova.
- **L’avvio di Parla ha richiesto troppo tempo** oppure l’IA sulla tua Machine **non risponde**: riprova tra un minuto.
- **Parla dal vivo ha perso la connessione**: avvialo di nuovo. Quello che hai detto resta nella chat.
- Se dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
