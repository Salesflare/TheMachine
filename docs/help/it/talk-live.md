---
title: Parla dal vivo
area: cards
summary: Una conversazione a voce con The Machine su un’attività, con la voce di OpenAI. Si svolge nella chat dell’attività e invia una bozza solo dopo che hai dato il tuo sì.
covers: talk-live
code: talk_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 6c7c88a4d73e144d
---
## Inizia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e, se richiesto, consenti l’accesso al microfono. Quando la barra mostra **Dal vivo**, parla come al telefono. The Machine risponde a voce. Parlale sopra per interromperla.

Conosce questa attività: i suoi messaggi, la bozza e la chat. Può anche cercare informazioni sulle altre tue attività. Di’ «segna come fatta», «posticipala a domani alle 9» oppure «non serve» e lo farà. Per annullare, di’ «no, non così» subito dopo. Gli orari seguono il fuso orario del tuo [Orario di lavoro](work-hours.md).

Ascolta nella lingua dell’app e nelle lingue elencate dal browser. Tosse, rumori e altre lingue non ricevono risposta e non vengono inseriti nella trascrizione.

La barra mostra **Silenzia** e **Termina**. Di’ «arrivederci» e la conversazione finirà da sola. Una conversazione dura al massimo 10 minuti. Nell’ultimo minuto compare un conto alla rovescia. Per continuare, inizia di nuovo.

## Parla con tutte le tue attività

Tocca **Parla** nella barra laterale, oppure nel menu sul telefono. The Machine ti dice quante attività sono in attesa e passa una per una a quelle in **Per te**, nell’ordine in cui compaiono nell’elenco. Ti avvisa quando un’attività contrassegnata con **In preparazione…** è pronta.

Parla ha una pagina dedicata: l’attività su cui state lavorando compare in alto, con la sua bozza e **Apri la chat**.

Chiedile di leggere una bozza, modificarla, posticiparla, segnarla come fatta o passare alla successiva. Quello che dici su un’attività viene inserito nella sua chat. Quando c’è una pausa, ti segnala le nuove attività. Di’ «aggiungi un’attività per...» per aggiungerne una senza perdere il punto in cui eri arrivato.

Quando riordina spam o newsletter, riassume ogni email in poche parole e ti chiede cosa fare. Rispondi come faresti con una persona: «tutto spam», «tieni la seconda» oppure «salta» per lasciarla com’è. Ti ripete le scelte e le salva solo dopo un sì chiaro, per esempio **Salva le scelte**. Prima di allora non cambia nulla.

Se un’operazione non si può fare a voce, per esempio Mantieni o Annulla per gli abbonamenti, l’accesso o una bozza da copiare, ti dice che devi farla sullo schermo e passa oltre. Puoi comunque segnare un’attività come fatta o posticiparla.

Chiedile informazioni su una persona, un’organizzazione, un progetto, una riunione o una promessa: le cercherà e te le mostrerà. Può leggere i messaggi subito prima e dopo un messaggio, oppure elencare i messaggi indicando chi li ha inviati e quando. Può anche scartare, rinominare o riaprire attività, comprese quelle in **Fatte / scartate**. Per qualsiasi altra cosa, inoltra la domanda alla chat di una nuova attività e ti comunica la risposta.

Ricorda le conversazioni precedenti. Chiedile «cosa avevo deciso per l’incontro fuori sede?» e ti dirà cosa avevi deciso e quando. Solo Parla nella barra laterale può farlo.

Nel frattempo puoi usare le altre pagine: la barra resta in basso e **Parla** ti riporta alla conversazione. Questa conversazione dura al massimo 30 minuti. Sui computer e su Android continua in background. Su iPhone si interrompe quando l’app non è più sullo schermo.

## Sull’orologio

Su un orologio Wear OS abbinato, **Parla** nella schermata principale, il riquadro **Parla** o il pulsante dell’assistente dell’orologio, tenuto premuto, avvia la funzione Parla completa della barra laterale (dopo le [risposte istantanee](wear-os.md#instant-answers)). Gestisce una per una le attività in **Per te**, le bozze, le ricerche, le conversazioni precedenti, «fallo» e «segnala un bug». Aprendo un’attività sull’orologio, puoi anche scegliere **Parla** per parlare solo di quell’attività.

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se collegati, gli auricolari Bluetooth. La sessione dal vivo si svolge nell’app del telefono abbinato. Se il telefono non è connesso, l’orologio mostra **Telefono non connesso** e la sessione non si avvia.

Parlare dall’orologio non conta come aver visualizzato una bozza sullo schermo. Per leggerla, aprila sul telefono o sul computer.

Per l’invio valgono le stesse identiche regole: le bozze vengono lette per intero, inclusi tutti i Cc, i Bcc, l’oggetto, i file e il testo. Serve un sì chiaro. Il conto alla rovescia di **Annulla** compare sullo schermo dell’orologio e si può seguire anche a voce. Le bozze troppo lunghe restano in attesa sullo schermo. L’orologio mostra **Dal vivo**, l’attività corrente, **Silenzia**, **Termina** e il conto alla rovescia dell’ultimo minuto. La conversazione continua a schermo spento e termina quando dici «arrivederci». Vedi [App per smartwatch Wear OS](wear-os.md).

## Chiedi qualcosa e invia dopo aver dato il tuo sì

Chiedi qualcosa, per esempio «scrivi una risposta dicendo che giovedì va bene», e The Machine lo inoltrerà alla chat dell’attività come se l’avessi scritto tu. La chat seguirà le sue regole abituali.

La chat può anche cercare informazioni, come gli orari di apertura di un negozio. Ti mostra che sta lavorando e puoi continuare a parlare. Quando la risposta è pronta, The Machine te la comunica e ti dice dove l’ha trovata.

Per inviare una bozza, chiediglielo. The Machine la legge ad alta voce (a chi è indirizzata, tutti i Cc e Bcc, l’oggetto, eventuali file e il testo) e ti chiede, per esempio: «Invio questa risposta via email a Sam?». Puoi tenere il telefono in tasca. Di’ un sì chiaro, per esempio «sì, inviala», e la bozza verrà inviata.

- Invia esattamente la bozza che ha letto. Se ha omesso una persona, un Cc o Bcc, un file, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa ha tralasciato. Se omette qualcosa due volte, la bozza resta in attesa sullo schermo. Se la bozza cambia, la legge e ti chiede di nuovo.
- Una bozza troppo lunga da leggere ad alta voce (più di 4.000 caratteri o più di 20 persone) resta in attesa sullo schermo. Se non rispondi a una domanda entro 3 minuti, la richiesta scade.
- Se non dai un sì chiaro, non viene inviato nulla.
- Una bozza che hai già visto o sentito non viene letta di nuovo. Ti chiede soltanto, per esempio: «La invio a Pat?».
- Di’ «invia tutte quelle pronte» e ti farà i nomi di tutti in un’unica domanda. Un solo sì le invia tutte.
- Dopo il tuo sì, Parla mostra **Annulla** con un conto alla rovescia. Toccalo oppure di’ «annulla» o «aspetta».
- Una volta inviata, Parla dice «Inviato». Nell’attività compare **Inviato a** quella persona, con l’ora. Se l’invio non è riuscito, Parla ti spiega perché. Puoi chiedere «è stata inviata?» in qualsiasi momento: controlla e non tira a indovinare.

Puoi anche toccare **Approva**.

Di’ «fallo» per avviare The Machine sull’attività, come con **Fallo**. Di’ «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, **Generale**, nella sezione **Input vocale**, scegli una **Voce** e tocca il pulsante di riproduzione per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una registrazione nella chat

Tutto quello che dici viene inserito nella chat dell’attività, sotto la voce **Conversazione dal vivo**, così puoi rileggerlo in seguito.

**Esercitati a voce** su una preparazione per una riunione (una funzione in anteprima, disattivata per impostazione predefinita) è un’eccezione: simula l’altra parte per aiutarti a fare pratica, non conserva nulla e non può cercare informazioni né inviare messaggi ([Calendario](calendar.md)).

## Requisiti

Parla dal vivo usa la voce di OpenAI. La tua Machine deve quindi avere una di queste opzioni:

- Un accesso a ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API di OpenAI: OpenAI la addebita al minuto e la barra te lo segnala. Se sono disponibili entrambe le opzioni, la tua Machine usa la chiave.

**Impostazioni**, **Generale**, **Input vocale** indica se Parla dal vivo è pronto. Senza OpenAI, l’icona dell’onda non compare. L’audio passa direttamente dal browser a OpenAI.

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo dalle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi quell’app e riprova.
- **Impossibile avviare Parla dal vivo**: controlla l’accesso a ChatGPT o la chiave OpenAI e riprova.
- **Parla ha impiegato troppo tempo ad avviarsi** oppure l’IA sulla tua Machine **non risponde**: riprova tra un minuto.
- **Parla dal vivo ha perso la connessione**: avvia di nuovo la conversazione. Quello che hai detto resta nella chat.
- Se dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
