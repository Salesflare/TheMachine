---
title: Parla dal vivo
area: cards
summary: Una conversazione a voce con The Machine su un’attività, con la voce di OpenAI. Si svolge nella chat dell’attività e invia una bozza solo dopo che hai dato il tuo consenso.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 30b3d0a0ded33ef8
---
## Avvia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e consenti l’accesso al microfono, se richiesto. Quando la barra mostra **Dal vivo**, parla come durante una chiamata. The Machine risponde a voce. Parlale sopra per interromperla.

Conosce questa attività: i suoi messaggi, la bozza e la chat. Può anche cercare informazioni sulle altre tue attività. Di’ «segna come fatto», «posticipala a domani alle 9» o «non serve» e lo farà. Per annullare, di’ «no, non quello» subito dopo. Gli orari seguono il fuso orario del tuo [Orario di lavoro](work-hours.md).

Ascolta nella lingua dell’app e nelle lingue indicate dal browser. Colpi di tosse, rumori e altre lingue non ricevono risposta e non compaiono nella trascrizione.

La barra mostra **Silenzia** e **Termina**. Di’ «ciao» e la conversazione termina da sola. Una conversazione dura al massimo 10 minuti e nell’ultimo minuto compare un conto alla rovescia. Avviane un’altra per continuare.

## Parla di tutte le tue attività

Tocca **Parla** nella barra laterale, oppure nel menu sul telefono. The Machine ti dice quante attività sono in attesa e passa in rassegna, una alla volta, quelle in **Per te**, nell’ordine in cui compaiono nell’elenco. Ti avvisa quando un’attività contrassegnata **In preparazione…** è pronta.

La conversazione ha una pagina dedicata: l’attività di cui state parlando è in alto, con la sua bozza e **Apri la chat**.

Chiedile di leggere una bozza, modificarla, posticiparla, segnarla come fatta o passare alla successiva. Quello che dici su un’attività viene aggiunto alla sua chat. Quando c’è una pausa, ti segnala le nuove attività. Di’ «aggiungi un’attività…» per aggiungerne una senza perdere il punto in cui eri arrivato.

Quando ripulisci lo spam o le newsletter, nomina ogni email in poche parole e ti chiede cosa fare. Rispondi come faresti con una persona: «tutto spam», «tieni la seconda» oppure «salta» per lasciarla com’è. Rilegge le tue scelte e le salva solo dopo un sì esplicito, per esempio toccando **Salva le scelte**. Prima di allora non cambia nulla.

Se un passaggio non può essere completato a voce, per esempio Mantieni o Annulla per un abbonamento, un accesso o una bozza da copiare, ti dice che devi farlo sullo schermo e passa oltre. Puoi comunque segnare un’attività come fatta o posticiparla.

Chiedile di una persona, un’organizzazione, un progetto, una riunione o una promessa: farà una ricerca e ti mostrerà i risultati. Può leggere i messaggi subito prima e dopo un messaggio, oppure elencarli indicando chi li ha inviati e quando. Può anche scartare, rinominare o riaprire attività, comprese quelle in **Fatte / scartate**. Per qualsiasi altra richiesta, passa la domanda alla chat di una nuova attività e ti comunica la risposta.

Ricorda le conversazioni precedenti. Chiedi «cosa avevo deciso riguardo alla riunione fuori sede?» e ti risponde, dicendoti anche quando ne avevate parlato. Questa funzione è disponibile solo con **Parla** nella barra laterale.

Nel frattempo puoi usare le altre pagine: la barra resta in basso e **Parla** ti riporta alla conversazione. Questa conversazione dura al massimo 30 minuti. Su computer e Android continua in background. Su iPhone si interrompe quando l’app non è più sullo schermo.

Se ricarichi o chiudi la pagina, la conversazione termina. Se è ancora aperta su un altro dispositivo, scegli **Chiudilo e inizia qui**.

## Sul tuo orologio

Su un orologio Wear OS abbinato, **Parla** nella schermata principale, il riquadro **Parla** o il pulsante dell’assistente da tenere premuto sull’orologio, dopo le [risposte immediate](wear-os.md#instant-answers), avviano la conversazione completa della barra laterale. The Machine passa in rassegna le attività in **Per te**, una alla volta, gestisce le bozze, le ricerche, le conversazioni precedenti, «fallo» e «segnala un bug». Aprendo un’attività sull’orologio, puoi anche scegliere **Parla** per parlare solo di quella.

L’audio usa il microfono e l’altoparlante dell’orologio oppure gli auricolari Bluetooth collegati, se presenti. La sessione dal vivo si svolge nell’app del telefono abbinato. Se il telefono non è connesso, l’orologio mostra **Telefono non connesso** e la sessione non parte.

Parlare dall’orologio non conta come aver visualizzato una bozza sullo schermo. Per leggerla, aprila sul telefono o sul computer.

L’invio segue le stesse regole: le bozze vengono lette per intero, con ogni destinatario Cc e Ccn, l’oggetto, i file e il testo. Serve un sì esplicito. Il conto alla rovescia di **Annulla** appare sullo schermo dell’orologio e viene annunciato a voce. Le bozze troppo lunghe restano in attesa sullo schermo. L’orologio mostra **Dal vivo**, l’attività corrente, **Silenzia**, **Termina** e il conto alla rovescia dell’ultimo minuto. La conversazione continua anche con lo schermo spento e termina quando dici «ciao». Scopri di più nell’[App per smartwatch Wear OS](wear-os.md).

## Chiedi quello che ti serve e invia dopo aver dato il consenso

Chiedi qualcosa, per esempio «scrivi una risposta per dire che giovedì va bene», e The Machine invia la richiesta alla chat dell’attività come se l’avessi digitata. La chat segue le sue solite regole.

La chat può anche cercare informazioni, per esempio gli orari di apertura di un negozio. Ti mostra che sta lavorando e puoi continuare a parlare. Quando la risposta è pronta, The Machine te la comunica e ti dice dove l’ha trovata.

Per inviare una bozza, dillo. The Machine la legge ad alta voce, indicando i destinatari, tutti i destinatari Cc e Ccn, l’oggetto, gli eventuali file e il testo, poi chiede, per esempio: «Invio questa risposta via email a Sam?». Puoi tenere il telefono in tasca. Di’ chiaramente di sì, per esempio «sì, inviala», e la bozza verrà inviata.

- Invia esattamente la bozza che ha letto. Se tralascia una persona, un destinatario Cc o Ccn, un file, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa ha tralasciato. Se succede due volte, la bozza resta in attesa sullo schermo. Se la bozza cambia, la legge e chiede di nuovo il consenso.
- Le bozze troppo lunghe da leggere ad alta voce, con più di 4.000 caratteri o più di 20 persone, restano in attesa sullo schermo. Se non rispondi entro 3 minuti, la richiesta scade.
- Senza un sì esplicito non viene inviato nulla.
- Se hai già visto o ascoltato una bozza, non viene letta di nuovo. The Machine chiede solo, per esempio: «La invio a Pat?».
- Lo stesso vale per gli altri passaggi di un’attività, come aggiungere eventi, invitare persone o modificare una issue di Linear. The Machine ti dice cosa succederà e un solo sì può autorizzare più operazioni.
- Di’ «cosa ho inviato?» per ascoltare il messaggio inviato.
- Per alcune operazioni serve ancora lo schermo, per esempio per accedere, inviare un modulo o passare il lavoro a un collega. The Machine te lo dice prima e il pulsante si trova sulla scheda dell’attività.
- Di’ «invia tutte quelle pronte» e ti chiederà in un’unica domanda per quali destinatari procedere. Un solo sì le invia tutte.
- Dopo il tuo sì, la conversazione mostra **Annulla** con un conto alla rovescia. Toccalo oppure di’ «annulla» o «aspetta».
- Dopo l’invio, la conversazione dice «Inviato.» e l’attività mostra **Inviato a** con il destinatario e l’ora. Se l’invio non riesce, The Machine ti spiega perché. Chiedi «è stato inviato?» in qualsiasi momento: verifica, senza tirare a indovinare.

Puoi anche toccare **Approva**.

Di’ «fallo» per avviare The Machine sull’attività, come con **Fallo**. Di’ «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, apri **Generale** e, sotto **Input vocale**, scegli una **Voce**. Tocca Riproduci per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una registrazione nella chat

Tutto quello che viene detto compare nella chat dell’attività, sotto la voce **Conversazione dal vivo**, così puoi rileggerlo in seguito.

**Esercitati a voce** su un briefing di riunione, un’anteprima iniziale disattivata per impostazione predefinita, è l’eccezione: fai pratica con un interlocutore simulato, senza conservare nulla e senza poter cercare informazioni o inviare contenuti ([Calendario](calendar.md)).

## Cosa ti serve

La conversazione dal vivo usa la voce di OpenAI, quindi la tua Machine deve avere una di queste opzioni:

- Un accesso a ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API OpenAI: OpenAI la tariffa al minuto e la barra te lo indica. Se sono disponibili entrambe le opzioni, la tua Machine usa la chiave.

In **Impostazioni**, **Generale**, **Input vocale** indica se la conversazione dal vivo è pronta. Se OpenAI non è disponibile, l’icona dell’onda non appare. L’audio passa direttamente dal browser a OpenAI.

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo dalle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi quell’app e riprova.
- **Impossibile avviare la conversazione dal vivo**: controlla il tuo accesso a ChatGPT o la chiave OpenAI e riprova.
- **La conversazione ha impiegato troppo tempo ad avviarsi** oppure l’IA sulla tua Machine **non risponde**: riprova tra un minuto.
- **La conversazione dal vivo ha perso la connessione**: avviala di nuovo. Quello che è stato detto resta nella chat.
- Se The Machine dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
